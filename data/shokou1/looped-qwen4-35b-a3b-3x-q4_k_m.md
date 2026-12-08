# Shokou1/LOOPED-Qwen4-35B-A3B-3X-Q4_K_M

## Resumen

LOOPED-Qwen4-35B-A3B-3X-Q4_K_M es una variante experimental del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario independiente Shokou1. No se trata de un modelo entrenado desde cero, sino de un parche de runtime para llama.cpp que ejecuta el bloque de capas 20 a 23 (indexadas desde cero) tres veces en total, compartiendo los pesos originales y manteniendo cachés de atención y estados recurrentes independientes en cada pasada. El objetivo es estudiar si repetir un bloque intermedio de un transformer con pesos congelados mejora la eficiencia de tokens en tareas de razonamiento y reparación de código.

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 55.518.065.792 parámetros totales, capacidades multimodales (image-text-to-text) y licencia Apache 2.0. Esta edición concreta se distribuye en formato GGUF con cuantización Q4_K_M, pensada para inferencia local en GPUs de 24 GB de VRAM. El paquete incluye los pesos cuantizados, el parche de runtime, los scripts de lanzamiento y las trazas de prueba.

La relevancia de esta ficha radica en que documenta una técnica de investigación (looping de capas con pesos compartidos, inspirada en el informe técnico de GLM-5.4) aplicada a un modelo abierto, con resultados medidos aunque limitados: una mejora del 3,7 % en tokens generados en un único caso de reparación de código, y un empeoramiento en GPQA Diamond sin modo de razonamiento (54 aciertos frente a 66 del modelo original sobre 156 preguntas emparejadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (QSA + Gated DeltaNet) y bucle de runtime sobre capas 20-23 |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el modelo base es A3B, pero no se detalla el número exacto en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta edición); variantes 2x-q4, 3x-q4, 2x-q3, 3x-q3 en la colección del autor |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atención QSA (con caché de claves/valores e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. Sobre esa base, esta edición no reentrena nada: aplica un parche de runtime en llama.cpp que ejecuta el bloque de cuatro capas correspondiente a los índices 20 a 23 tres veces en total. El grafo resultante ejecuta 48 pasos de capa mientras almacena los 40 niveles de parámetros originales, es decir, no añade pesos nuevos.

Cada pasada adicional mantiene su propia caché QSA de claves/valores e indexador, así como su propio estado recurrente y convolucional de Gated DeltaNet, de modo que las pasadas no comparten estado de inferencia aunque sí pesos. La inspiración declarada es el informe técnico de GLM-5.4, que repite 28 capas intermedias y continúa el entrenamiento con una compuerta de escritura por token para evitar la amplificación de normas de activación; en este caso, al no haber entrenamiento, la variante 3x aplica el bloque a plena intensidad con pesos congelados y la variante 2x incorpora un coeficiente de writeback fijo. Los pesos se obtienen del GGUF Q4_K_M original de ggml-org, que el script de descarga recupera y verifica. Las pruebas de humo indicadas usan pesos congelados, inferencia solo de texto y decodificación especulativa MTP desactivada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque las pruebas documentadas por el autor son solo de texto.
- Razonamiento con modo de pensamiento (thinking), mencionado en las pruebas de GPQA Diamond con y sin modo de razonamiento.
- Reparación y generación de código: el caso medido resuelve un fallo en MSW v2.11.0 añadiendo una línea ejecutable.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Reparación de código en producción: el modelo puede recibir un test fallido y fragmentos de código fuente, y proponer un parche; el caso medido con MSW demuestra que resuelve el fallo en la primera respuesta con 8.557 tokens generados.
- Inferencia local en estación de trabajo con GPU de 24 GB: la cuantización Q4_K_M y el tag 24gb-vram permiten ejecutar el modelo en hardware de consumo alto sin servidores dedicados.
- Investigación sobre eficiencia de tokens: comparar la variante 3x frente a la original en tareas de razonamiento permite estudiar el efecto del looping de capas sobre la longitud de las respuestas.
- Evaluación de técnicas de pesos compartidos: sirve como banco de pruebas reproducible para estudiar recurrent-depth y weight-sharing sobre un MoE abierto.
- Análisis multimodal exploratorio: aunque las pruebas publicadas son de texto, el pipeline image-text-to-text permite experimentar con entradas de imagen en entornos de investigación.
- Docencia y divulgación: el paquete incluye trazas de prueba y scripts de lanzamiento, lo que facilita reproducir el experimento en un curso o taller.
- Prototipado de asistentes en inglés y chino: el soporte bilingüe permite construir demos conversacionales en ambos idiomas.

## Benchmarks y rendimiento

| Prueba | Original 1x | Fixed 3x | Notas |
|---|---:|---:|---|
| Vitest (reparación MSW) | 6/6 | 6/6 | Mismo resultado, menos tokens |
| Tokens generados (con razonamiento) | 8.888 | 8.557 | -331 (-3,7 %) |
| Tiempo de generación | 88,25 s | 87,76 s | Prácticamente igual |
| Velocidad de decodificación | 100,7 tok/s | no disponible | Solo se publica la del original |
| GPQA Diamond, sin thinking, 156 preguntas emparejadas | 66 aciertos | 54 aciertos | Solo 156 de 198 preguntas; con thinking pendiente |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Los datos de GPQA corresponden a un subconjunto emparejado y el propio autor indica que la medición con razonamiento largo está pendiente.

## Requisitos de hardware

- VRAM estimada: el tag del repositorio indica 24 GB de VRAM para la cuantización Q4_K_M; el tamaño del repo es de 37,3 GB, por lo que se recomienda espacio en disco suficiente para pesos y runtime.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para mayor margen; el autor apunta explícitamente a 24 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090; no se documenta su comportamiento en tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp con el parche incluido y los scripts `serve.py` (por ejemplo, `serve.py 3x-q4`); el paquete incluye lanzadores y el script de descarga del GGUF original.
- Latencia y throughput: el caso medido reporta 100,7 tok/s en decodificación para el modelo original; para la variante 3x no se publica la tasa, aunque el tiempo total de generación fue de 87,76 s frente a 88,25 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| LOOPED-Qwen4-35B-A3B-3X-Q4_K_M | 55,5 B totales | no disponible | Q4_K_M | Apache 2.0 | Parche de runtime con bucle 3x sobre capas 20-23 |
| Qwen4-35B-A3B (original) | 55,5 B totales | no disponible | Q4_K_M disponible en ggml-org | Apache 2.0 | Referencia base; 66 aciertos en GPQA sin thinking frente a 54 del 3x |
| Variante 2x-q4 del mismo autor | 55,5 B totales | no disponible | Q4_K_M | Apache 2.0 | Bucle 2x con coeficiente de writeback fijo |
| GLM-5.4 (referencia metodológica) | no disponible | no disponible | no disponible | no disponible | Repite 28 capas intermedias con entrenamiento y compuerta por token |

La comparación directa con otros modelos de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los resultados publicados son muy limitados: un único caso de reparación de código y un subconjunto de 156 preguntas de GPQA Diamond; no hay evidencia suficiente para generalizar.
- En GPQA sin modo de razonamiento, la variante 3x obtiene 54 aciertos frente a 66 del original, un empeoramiento notable en razonamiento científico.
- El bucle se aplica a pesos congelados, sin entrenamiento, por lo que no se corrige la posible amplificación de normas de activación que el informe de GLM-5.4 aborda con una compuerta aprendida.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- El paquete requiere aplicar un parche a llama.cpp y usar los scripts incluidos; no es un GGUF estándar que funcione en cualquier runtime sin modificaciones.
- La decodificación especulativa MTP está desactivada en el comando de lanzamiento 3x, aunque el paquete incluye la cabeza MTP para reutilización.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta variante.
- No se documentan sesgos conocidos ni evaluaciones de seguridad para esta edición.
- La licencia Apache 2.0 permite uso comercial, pero al ser un parche de investigación conviene validar su estabilidad antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-3X-Q4_K_M
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Informe técnico de GLM-5.4: https://z.ai/blog/glm-5.4?lang=en
- Paper Parallel Reconsideration: https://arxiv.org/abs/2611.05724
