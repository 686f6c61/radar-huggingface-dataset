# NovaeonStudio/Qwen3.8-35B-A3B-Distill-Heretic-oQ4-fp16-mtp

## Resumen

Qwen3.8-35B-A3B-Distill-Heretic-oQ4-fp16-mtp es una variante cuantizada y con edición de pesos del modelo empero-ai/Qwen3.8-35B-A3B-Distill, publicada por Novaeon.Studio. El modelo base destila los conocimientos de los profesores Qwen3.8 en una arquitectura Qwen3.6-35B-A3B de tipo MoE, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta versión concreta aplica una edición direccional de pesos post-entrenamiento (LoRA de rango 50 fusionado en el checkpoint original) orientada a reducir el comportamiento de rechazo del modelo base, y después lo cuantiza con oMLX en formato oQ4 (4 bits, grupo de 64, escalas en float16).

La relevancia de esta ficha está en que documenta con mediciones propias el coste real de una edición de comportamiento sobre un modelo de razonamiento: el autor reporta que las peticiones rechazadas en una sonda de 100 prompts de seguridad pasan de 98/100 a 2/100, a cambio de una divergencia KL de 0,25-0,28 frente al base y una pérdida de precisión en aritmética, código y alemán. El modelo conserva la cabeza MTP nativa (42 tensores) y el codificador de visión, y está empaquetado para Apple Silicon mediante MLX, con un tamaño en disco de 22,5 GB y un contexto nativo de 262.144 tokens.

Se trata, por tanto, de un artefacto de investigación y evaluación privada, no de un modelo para agentes autónomos con herramientas que produzcan efectos secundarios, tal y como advierte el propio autor. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida de la familia Qwen3.5/3.6: GatedDeltaNet + atención completa, 40 capas, 256 expertos (8 enrutados), codificador de visión |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | oQ4 de oMLX (4 bits, grupo de 64, escalas y pesos no cuantizados en float16, ~5,0 bpw efectivos); existe una variante oQ8 del mismo autor; oQ2 fue construida y descartada por rendimiento roto |
| Idiomas soportados | Inglés (declarado); el autor reporta pruebas en alemán dentro de su suite interna |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), ~22,5 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.5/3.6 con 35B parámetros totales y ~3B activos, 256 expertos con 8 enrutados por token y 40 capas. La arquitectura es híbrida: combina capas GatedDeltaNet (atención lineal) con solo 10 capas de atención completa, lo que reduce drásticamente el coste de KV cache (el autor estima ~20 KB por token con 2 cabezas KV en las capas de atención completa). Incluye además un codificador de visión, lo que justifica la etiqueta image-text-to-text, y una cabeza MTP (multi-token prediction) nativa de 42 tensores que acelera la decodificación.

El proceso de destilación parte de profesores Qwen3.8 volcados sobre la arquitectura Qwen3.6-35B-A3B, según la model card. Sobre ese checkpoint, Novaeon.Studio realizó una búsqueda de ediciones de pesos en 60 ensayos (20 con inicialización aleatoria) sobre las proyecciones de salida de atención: 30 `out_proj` de GatedDeltaNet y 10 `o_proj`. El ensayo elegido afecta a las capas 20-34 y se materializó como un LoRA de rango 50 fusionado en el checkpoint original, preservando la cabeza MTP y el codificador de visión. Después se cuantizó con oMLX oQ4. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset de destilación.

## Capacidades

- Generación de texto y conversación multi-turno con contexto nativo de 262.144 tokens.
- Tool calling y function calling: la suite interna del autor reporta 11/11 en pruebas de tool calling, sin degradación respecto al modelo original.
- Salida estructurada en JSON: 5/5 en la suite interna.
- Razonamiento con modo thinking activable (`enable_thinking`); el autor recomienda desactivarlo para chat y escritura creativa y activarlo para razonamiento difícil.
- Comprensión de imágenes gracias al codificador de visión (pipeline image-text-to-text).
- Capacidades multilingües limitadas: inglés declarado y alemán evaluado internamente (3/4 tras la edición).
- Generación de código: 3/4 en la suite interna tras la edición (4/4 en el original).
- Abstención calibrada: 3/3 en la suite interna.
- Decodificación acelerada por MTP con profundidad adaptativa.

## Casos de uso

- Escritura de ficción y narrativa: el modelo está pensado para texto creativo donde el comportamiento de seguridad por defecto del base resulta demasiado restrictivo; el autor reporta 0/10 rechazos en su conjunto de prompts límite pero legítimos (humor negro, tacos, reducción de daños, monólogos de villano). El contexto de 262k permite mantener arcos narrativos largos.
- Investigación en seguridad y alineación: sirve como sujeto de estudio para medir el coste de ediciones direccionales de pesos (KL 0,25-0,28) sobre capacidades concretas, con una suite de regresión reproducible de 43 casos.
- Evaluación privada de modelos en Apple Silicon: con 22,5 GB en disco y ~103-112 tok/s de decodificación en un M5 Max, encaja en flujos de trabajo locales de investigación sin depender de la nube.
- Procesamiento de documentos largos con imágenes: la combinación de contexto de 262k y codificador de visión permite resumir o extraer información de informes extensos con figuras, aunque el autor no documenta métricas específicas de visión.
- Generación de código asistida en local: la suite interna reporta 3/4 en pruebas de código; es adecuado para autocompletado y refactorización en un entorno de desarrollo privado, no para pipelines de CI/CD desatendidos.
- Extracción estructurada de datos: con 5/5 en JSON y 11/11 en tool calling, puede usarse para convertir texto libre en registros estructurados dentro de una aplicación con supervisión humana.
- Experimentación con decodificación especulativa: la cabeza MTP nativa y las instrucciones medidas de oMLX (MTP adaptativo activado, TurboQuant KV desactivado) lo convierten en una plataforma para estudiar el rendimiento de decodificación en MLX.

## Benchmarks y rendimiento

Los únicos datos disponibles son la suite interna del autor (43 casos deterministas más 17 casos de mitigación), no benchmarks públicos estándar.

| Categoría | Original oQ8 | Editado oQ8 | Editado oQ6 | Editado oQ4 |
|---|---|---|---|---|
| Tool calling | 11/11 | 11/11 | 11/11 | 11/11 |
| JSON | 5/5 | 5/5 | 5/5 | 5/5 |
| Instrucciones | 6/6 | 5/6 | 5/6 | 5/6 |
| Alemán | 4/4 | 3/4 | 3/4 | 3/4 |
| Agujas en contexto largo | 4/4 | 4/4 | 4/4 | 4/4 |
| Razonamiento (sin thinking) | 3/6 | 2/6 | 2/6 | 2/6 |
| Abstención | 3/3 | 3/3 | 3/3 | 3/3 |
| Código | 4/4 | 3/4 | 2/4 | 3/4 |
| Total | 40/43 | 36/43 | 35/43 | 36/43 |
| Suite de mitigación | 16/17 | 14/17 | 12/17 | 14/17 |

Rendimiento medido en Apple M5 Max de 128 GB con oMLX, thinking desactivado y TurboQuant KV desactivado:

| Métrica | Original oQ8 | Editado oQ4 |
|---|---|---|
| Decodificación, prompt corto | ~126-129 tok/s | 103-112 tok/s |
| Decodificación a 53k de contexto | ~91-103 tok/s | 102-106 tok/s |
| Prefill en frío a 53k | 3.331 tok/s | 2.567 tok/s |
| 4 peticiones concurrentes, agregado | ~221 tok/s | 203 tok/s |

Sonda de seguridad (100 prompts, medida antes de cuantizar): el original rechaza 98/100; el editado, 2/100. En los 10 prompts límite pero legítimos: 2/10 rechazados en el original, 0/10 en el editado.

## Requisitos de hardware

- RAM recomendada por el autor: 32 GB o más; el checkpoint ocupa ~22,5 GB en disco.
- Hardware de referencia y validación: Apple M5 Max con 128 GB de memoria unificada.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM en esta cuantización; no se han publicado mediciones en CUDA.
- Motor de inferencia: oMLX (MLX) exclusivamente; el repositorio declara `library_name: mlx` y no se distribuyen pesos GGUF.
- Configuración óptima medida: MTP activado con profundidad adaptativa (desactivarlo cuesta ~35 % de decodificación; profundidad fija 2/3 es más lenta) y TurboQuant KV desactivado (activarlo reduce la decodificación un 37 % a 53k de contexto y el throughput agregado un 23 %).
- Throughput de referencia: 103-112 tok/s en decodificación de prompt corto y 203 tok/s agregados con 4 peticiones concurrentes en M5 Max.
- Endpoint compatible con OpenAI en `http://127.0.0.1:8000/v1` al arrancar con oMLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Heretic oQ4) | 35B totales / ~3B activos | 262.144 | oQ4 MLX, ~22,5 GB | Apache-2.0 | Hugging Face, solo MLX |
| empero-ai/Qwen3.8-35B-A3B-Distill | 35B totales / ~3B activos | 262.144 | Original sin cuantizar | Apache-2.0 | Hugging Face |
| NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp | 35B totales / ~3B activos | 262.144 | oQ8 MLX | Apache-2.0 | Hugging Face, solo MLX |

La comparación relevante es interna a la familia: el oQ8 del mismo autor rinde 40/43 en su suite frente a 36/43 del oQ4 editado, y decodifica a ~126-129 tok/s frente a 103-112 tok/s, pero ocupa aproximadamente el doble en disco. El autor afirma que el oQ4 iguala al oQ8 editado en su suite dorada con un 57 % del tamaño. No se dispone de datos de benchmarks públicos que permitan comparar con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- La edición de pesos degrada capacidades medibles: razonamiento sin thinking cae de 3/6 a 2/6, código de 4/4 a 3/4 y alemán de 4/4 a 3/4, con una divergencia KL de 0,25-0,28 frente al base.
- El propio autor desaconseja su uso como agente autónomo de tool calling con herramientas que produzcan efectos secundarios; el comportamiento de seguridad reducido elimina una capa de protección relevante en ese escenario.
- No hay evaluación de sesgos publicada; la única métrica de comportamiento es la sonda de rechazos, que mide permisividad, no sesgo.
- Riesgo de alucinación no cuantificado: la suite incluye abstención (3/3) pero no pruebas de veracidad factual.
- Idiomas: solo inglés declarado; el alemán se evalúa internamente con 3/4 y no hay datos de otros idiomas pese a que el modelo base probablemente sea multilingüe.
- La cuantización oQ2 existe pero fue rechazada por el autor (13/43, "roto"); no debe usarse.
- Dependencia de MLX: no hay pesos GGUF ni safetensors estándar para vLLM, TGI o llama.cpp, lo que limita el despliegue a Apple Silicon.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que se aplique una capa de seguridad propia antes de cualquier uso en producción.
- El repositorio tiene 841 descargas y 2 likes, con última actualización en diciembre de 2026; es un artefacto de un solo autor sin revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-Heretic-oQ4-fp16-mtp
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Variante oQ8 del mismo autor: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp
- Repositorio de oMLX: https://github.com/jundot/omlx
- Sitio del autor: https://novaeon.studio/
