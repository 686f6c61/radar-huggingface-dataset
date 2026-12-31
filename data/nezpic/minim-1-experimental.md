# Nezpic/Minim-1-experimental

## Resumen

Minim-1-experimental es un modelo de lenguaje de 409 millones de parámetros desarrollado por Nezpic como proyecto de investigación experimental sobre fusión de modelos entre arquitecturas y "trasplante funcional" de modelos. Parte de SmolLM2-360M-Instruct como modelo receptor y utiliza Qwen3-0.6B como profesor para supervisión cruzada, sin copiar capas del modelo profesor al checkpoint final.

La versión v0.1.5 (Study 12) se centra en una habilidad concreta: dado un mapa corto de pares clave-valor, el modelo busca una clave y devuelve su dígito asociado, o "X" si la clave no está presente. En una evaluación sintética de 192 prompts, respondió correctamente 154 (80,2%), frente a 59 (30,7%) de la versión v0.1.0 en los mismos prompts. La mejora más pronunciada se produjo cuando cambiaron tanto los nombres de las claves como la redacción de la instrucción.

El checkpoint completo en FP32 tiene 409.007.040 parámetros y funciona en Transformers estándar sin profesor, router externo, adaptador ni código de modelo personalizado. Es relevante ahora como caso reproducible de estudio sobre si un modelo pequeño puede adquirir un comportamiento específico procedente de otra arquitectura y utilizarlo de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de SmolLM2-360M-Instruct, con proyección de salida independiente) |
| Parámetros totales | 409.007.040 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de SmolLM2-360M-Instruct y mantiene su arquitectura transformer tipo Llama, pero separa (desata) la proyección de salida, lo que explica el aumento del recuento de parámetros hasta 409 millones. El entrenamiento combinó dos aproximaciones: supervisión cruzada con Qwen3-0.6B, que aportó etiquetas y puntuaciones centradas para ajustar las filas de salida A y B sobre 32 ejemplos cortos de reseñas y soporte, y una fusión estadística de regresiones compartidas para colores, animales y ejemplos negativos (Study 11).

La versión v0.1.5 combina el grupo de atención del experimento de preservación en el bloque 17 (grupo 2) con un lector sensible a instrucciones en el bloque 31 (grupo 4). El lector aplica la corrección `middle48` sobre las filas de valor 20–30, ajustada a una señal medida en el bloque 17, y conserva los pesos de salida originales de fin de secuencia (EOS). La variante experimental se denomina `no_stop` porque se omitió una edición adicional de parada; la generación normal de EOS sigue habilitada. La model card subraya que no se copió ninguna capa de Qwen al checkpoint y que los experimentos no demuestran que se haya trasplantado un circuito de Qwen ni que Qwen causara las mejoras en la búsqueda.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Búsqueda determinista en mapas cortos: devuelve el dígito asociado a una clave o "X" si la clave está ausente.
- Transferencia a nombres nuevos (incluidos fragmentos de palabra de un solo token) y a una plantilla de instrucción reformulada.
- Manejo parcial de valores intercambiados entre claves (37/48 en la condición correspondiente).
- Respuestas exactas de un dígito o "X" seguidas inmediatamente de EOS.
- Investigación y reproducción en Transformers estándar (4.53.3) con decodificación voraz.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación reproducible de investigación: usar los 192 prompts sintéticos y las condiciones de evaluación para comparar versiones del modelo o replicar el estudio de fusión y trasplante.
- Validación de transferencia léxica: comprobar cómo el modelo generaliza a nombres de clave nuevos, útil para estudiar si los modelos pequeños retienen habilidades tras cambios de vocabulario.
- Pruebas de fusión de modelos en laboratorio: integrar el checkpoint en pipelines de comparación entre variantes (v0.1.0 frente a v0.1.5) con puntuación determinista.
- Experimentos de decodificación voraz frente a scoring: replicar la comprobación de concordancia entre generación greedy y puntuación de búsqueda sobre subconjuntos de 32 prompts.
- Estudio de edición interna de pesos: examinar las correcciones aplicadas en los bloques 17 y 31 y sus efectos en la continuidad de la generación.
- Dataset de pruebas para tutores o estudiantes de ingeniería: una tarea de memorización contextual de baja complejidad con métricas objetivas y umbrales claros.
- Punto de partida para experimentos de destilación de conocimiento: reutilizar el esquema de supervisión con etiquetas de un profesor de mayor tamaño (Qwen3-0.6B) sobre un modelo pequeño.

## Benchmarks y rendimiento

Evaluación emparejada con las mismas 12 asignaciones de mapa reservadas y cuatro preguntas relacionadas por condición:

| Condición | v0.1.0 | Study 12 preservation | v0.1.5 |
|---|---:|---:|---:|
| Nombres familiares | 42/48 | 46/48 | 43/48 |
| Nombres nuevos | 12/48 | 35/48 | 39/48 |
| Nombres nuevos con instrucción reformulada | 1/48 | 5/48 | 35/48 |
| Valores intercambiados entre claves | 4/48 | 24/48 | 37/48 |
| Total de respuestas exactas | 59/192 (30,7%) | 110/192 (57,3%) | 154/192 (80,2%) |
| Las cuatro preguntas relacionadas correctas | 7/48 | 17/48 | 23/48 |

Datos adicionales de la model card:

- Claves ausentes en mapas familiares: 19/24 correctas en v0.1.5, frente a 21/24 en v0.1.0 y 24/24 en preservation.
- Solo 2 de 12 asignaciones superaron las 16 preguntas.
- Comprobación breve de copia: v0.1.5 repitió exactamente 3 de 6 numerales, frente a 4 de 6 en v0.1.0.
- Se cribaron nueve configuraciones sobre 128 prompts distintos. Las versiones con y sin edición adicional de EOS empataron en selección; una prueba posterior sobre los mismos 192 prompts de confirmación dio predicciones idénticas. En 12 prompts adicionales de escritura, la edición terminaba cuatro invitaciones justo tras la introducción; al eliminarla, las cuatro continuaban. La decisión final se tomó tras revisar los resultados.

No hay resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K ni similar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB en FP32 para 409 millones de parámetros; no se han publicado cifras de lanzamiento ni de memoria real medida.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM debería poder cargar el checkpoint en FP32.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas actuales con 2 GB o más de VRAM, aunque no se documenta en la model card.
- Opciones de despliegue: Transformers 4.53.3 con PyTorch (método probado por el autor, revisión `v0.1.5`); se listan tags de text-generation-inference y endpoints_compatible, sin instrucciones de uso para esos servicios. No hay documentación para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el Hub: 3,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nezpic/Minim-1-experimental | 409 M | no disponible | 154/192 (80,2%) en búsqueda en mapa sintética | Apache 2.0 | Hugging Face (47 descargas, 2 likes) |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M | no disponible en la información dada | no comparable en la tarea de búsqueda; es el modelo base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 600 M | no disponible en la información dada | usado como profesor (etiquetas y puntuaciones); no se ofrecen cifras en la tarea | no disponible en la información dada | Hugging Face |

La comparación directa con alternativas queda limitada porque las métricas publicadas de Minim-1-experimental corresponden a una tarea sintética propia, no a benchmarks estándar.

## Limitaciones y advertencias

- Los prompts comparten mapas; los nombres nuevos son cadenas de un solo token, en ocasiones fragmentos de palabra, y la condición de reformulación emplea una única plantilla adicional. Los resultados miden una transferencia muy estrecha sobre prompts sintéticos.
- Las claves ausentes siguen siendo difíciles: 19/24 en mapas familiares, por debajo de la variante preservation (24/24), y solo 2 de 12 asignaciones superaron las 16 preguntas.
- Respuestas cortas correctas no implican explicaciones fiables: en la comprobación de copia repitió exactamente 3 de 6 numerales, peor que v0.1.0 (4/6).
- La calidad de chat general, el razonamiento y la seguridad no se han establecido.
- El modelo puede inventar respuestas y generar texto sesgado o inseguro.
- No se ha demostrado trasplante de circuitos de Qwen ni causalidad de Qwen en las mejoras; la propia model card lo advierte.
- Uso previsto: investigación y reproducibilidad; evitar aplicaciones de alto riesgo.
- El modelo solo declara inglés, con 47 descargas y 2 likes, lo que indica uso muy reducido y poca validación externa.
- El autor fija Transformers 4.53.3 y la revisión `v0.1.5`; otras versiones podrían comportarse de forma distinta, y la temperatura debe ser 0 (decodificación voraz) para resultados alineados con las cifras publicadas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no está validado para producción.
- No se documenta longitud de contexto máxima ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nezpic/Minim-1-experimental
- Revisión v0.1.5: https://huggingface.co/Nezpic/Minim-1-experimental/tree/v0.1.5
- Revisión v0.1.0: https://huggingface.co/Nezpic/Minim-1-experimental/tree/v0.1.0
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/a10cc1512eabd3dde888204e902eca88bddb4951
- Modelo profesor Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Archivo de investigación Study 12: https://github.com/nezpik/minim-zero/tree/a9dd8e0/matching
