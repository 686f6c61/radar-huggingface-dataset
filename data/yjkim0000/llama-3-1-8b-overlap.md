# yjkim0000/Llama-3.1-8B-Overlap

## Resumen

Llama-3.1-8B-Overlap es un checkpoint de investigación derivado de meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario yjkim0000 en Hugging Face. No es un modelo nuevo entrenado desde cero: es una variante del Llama 3.1 8B Instruct en la que se han modificado las transformaciones de query/key (Q/K) y las frecuencias RoPE para permitir una compresión agresiva de la caché KV durante la inferencia. El objetivo es reducir el coste de memoria de la caché KV en contextos largos sin degradar sustancialmente la calidad, mediante agrupación de pares de frecuencias y entrenamiento de rotaciones y escalas recíprocas.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 (8.030.261.312 parámetros) y el tokenizador original, pero introduce un mapa RoPE personalizado (`rope_map.qkt`) y un runtime específico (fork de llama.cpp con soporte de tipos de caché mixtos y una extensión CUDA propietaria). Se distribuye en dos formatos: GGUF F16 con caché cuantizada en tiempo de ejecución (K `q2_0_q4_0_head`, V `q3_0`, residuales de 128) y un export PyTorch con safetensors que requiere un loader personalizado (`RokiForCausalLM`).

La relevancia del checkpoint es fundamentalmente metodológica: documenta un protocolo de selección de grupos de frecuencias RoPE, entrenamiento en tres etapas (R/P/S) con ventanas disjuntas de PG-19 y una evaluación en LongBench-E a 32K con 13 tareas y 3.668 ejemplos (media 53,1992 frente a 52,6303 del checkpoint de comparación). Está pensado para el rebatimiento de un artículo, no como modelo de producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con transformaciones Q/K aprendidas y mapa RoPE personalizado |
| Parámetros totales | 8.030.261.312 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de generación documentado; diagnóstico hasta 128K en el export PyTorch |
| Tipos de cuantización | Pesos F16 o BF16; caché KV mixta en runtime: K `q2_0_q4_0_head`, V `q3_0`, residuales K/V de 128 |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.1, sin confirmación explícita) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (9 shards + índice), GGUF F16 |

## Arquitectura y entrenamiento

La base es el transformer decoder-only de Llama 3.1 8B Instruct, sin cambios en el número de capas ni en la dimensión del modelo. La modificación se concentra en el mecanismo de atención: se agrupan pares de frecuencias RoPE y se aprenden rotaciones (etapa R), un ordenamiento de canales por importancia de par (etapa P) y escalas recíprocas Q/K (etapa S). La agrupación se calibra con WikiText-2 usando ventanas separadas A4/B8/C4 sobre prefijos de 2K, 8K, 16K, 32K, 64K y 128K; A4 clasifica outliers, B8 selecciona grupos y C4 queda fuera de las decisiones greedy. La búsqueda integrada de solapamiento puede sacar un par de su grupo al evaluar el siguiente, y la pertenencia final es disjunta con frecuencia de ancla por grupo.

El entrenamiento R/P/S usa ventanas disjuntas de train, validación y test de PG-19 (32/8/8 ventanas por longitud). R aprende rotación durante 1.024 pasos, P ordena canales por importancia de par y S aprende escalas recíprocas Q/K durante 1.024 pasos, con Adam, learning rate pico 5e-4, 32 pasos de warmup, decaimiento coseno hasta 5e-5 y 16 queries por actualización. La pérdida compara la contribución de cada cabeza KV tras la proyección de salida contra un profesor FP16 nativo, normalizada por el error C0 sin agrupar. La reselección final evalúa 17 candidatos S guardados en validación retenida con V3 y residual relativo a query de 128. El resultado son los ajustes de caché en runtime K `q2_0_q4_0_head`, V `q3_0` y residuales de 128.

## Capacidades

- Generación de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento multi-turno y respuesta a instrucciones en el estilo del modelo base.
- Compresión de caché KV en contextos largos: el checkpoint está diseñado para operar con tipos de caché mixtos y residuales, reduciendo la huella de memoria frente a una caché FP16 convencional.
- Evaluación en tareas de contexto largo: LongBench-E a 32K con 13 tareas.
- Diagnóstico de perplejidad condicional y comparación de logits en ventanas de 4K a 128K en el export PyTorch.
- Tool calling y function calling: no documentado en la información disponible para este checkpoint (el modelo base los soporta, pero no se confirma aquí).
- Capacidades de agente y multi-step reasoning: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre compresión de caché KV: el checkpoint sirve como referencia reproducible para comparar estrategias de cuantización de K/V en contextos largos, con métricas documentadas en LongBench-E y perplejidad condicional.
- Evaluación de contextos largos en 32K: adecuado para reproducir experimentos de recuperación de información y razonamiento sobre documentos extensos, dado que el protocolo de evaluación está publicado con 13 tareas y 3.668 ejemplos.
- Rebatimiento académico y auditoría de métodos: el autor lo publica explícitamente como checkpoint seleccionado para un rebatimiento, con metadatos de evaluación y sumas de verificación, lo que facilita la verificación por terceros.
- Desarrollo de runtimes de inferencia: útil para validar forks de llama.cpp con tipos de caché mixtos y la implementación RoPE personalizada, así como la extensión CUDA del proyecto ROKI.
- Diagnóstico de atención y frecuencias: el export PyTorch permite inspeccionar transformaciones Q/K fusionadas, frecuencias por cabeza y comparaciones de logits entre ventanas de contexto.
- Prototipado de despliegue con memoria limitada: la combinación de pesos F16 con caché K/V comprimida puede interesar en escenarios donde la VRAM es el cuello de botella, siempre que se acepte la dependencia de un runtime no estándar.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| LongBench-E (media, 13 tareas, 3.668 ejemplos) | 32K, checkpoint GGUF final | 53,1992 |
| LongBench-E (media, checkpoint de comparación) | 32K, V FP16 y residual cero | 52,6303 |
| Perplejidad condicional WikiText D128 | 4K–128K, export PyTorch | diagnóstico por ventana, sin puntuación agregada publicada |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. El autor advierte que el export PyTorch no comparte puntuación de benchmark por implicación con el resultado del GGUF, y que reproducir la puntuación reportada requiere el runtime de evaluación histórico, el protocolo de prompts y el manifiesto del dataset.

## Requisitos de hardware

- VRAM estimada para pesos: en F16, aproximadamente 16 GB solo para los pesos (8.030 millones de parámetros × 2 bytes); en el GGUF F16 el tamaño del archivo es coherente con esa cifra.
- Caché KV: el diseño reduce la huella frente a FP16 gracias a K `q2_0_q4_0_head`, V `q3_0` y residuales de 128, pero el ahorro exacto depende de la longitud de contexto y del runtime; no se publica una cifra de VRAM total.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, una GPU de 24 GB (RTX 4090, A10G) podría alojar los pesos F16, pero no se confirma compatibilidad ni rendimiento.
- Cabe en GPU consumer: probablemente sí en cuanto a pesos (24 GB), pero el requisito de un fork CUDA específico de llama.cpp limita el despliegue a entornos donde se pueda compilar ese runtime.
- Opciones de despliegue: llama.cpp únicamente a través del fork ROKI (`yejin00/rope_specinfer_roki.cpp`, revisión `5834e82f1900a4c50cadbaa949d1d450d9fff6bf`), con `-ctk q2_0_q4_0_head -ctv q3_0 --k-residual-length 128 --v-residual-length 128`; y PyTorch con el loader `RokiForCausalLM` de `yejin00/roki-pytorch` (revisión `6db355cfa171385aeef599f0b0b7146d4ffc875b`). vLLM, TGI, Ollama y llama.cpp genérico no están soportados según la model card.
- Latencia y throughput: no disponibles.
- Entorno de referencia PyTorch: Python 3.11, PyTorch 2.8.0+cu128, Transformers 4.56.1, CUDA toolkit 12.9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de caché KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Overlap | 8,03B | 32K documentado (hasta 128K en diagnóstico) | Compresión aprendida K/V con mapa RoPE propio | llama3.1 | Hugging Face, runtime propietario |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Caché KV FP16 estándar | llama3.1 | Hugging Face, ecosistema amplio |
| Otros derivados de compresión KV de Llama 3.1 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (derivados de Llama 3.1 8B con compresión de caché KV) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es el runtime: el Overlap exige un fork específico y un mapa RoPE adyacente, mientras que el Instruct original funciona en vLLM, TGI, llama.cpp y Ollama sin modificaciones.

## Limitaciones y advertencias

- El modelo requiere un runtime propietario: el fork ROKI de llama.cpp o el loader `RokiForCausalLM`. Un llama.cpp genérico puede carecer de las opciones y campos GGUF necesarios.
- Los repositorios de código fuente (`yejin00/rope_specinfer_roki.cpp` y `yejin00/roki-pytorch`) requieren acceso autorizado, lo que limita la reproducibilidad por terceros.
- El GGUF necesita el archivo adyacente `rope_map.qkt`; sin él, la inferencia no es correcta. Hay que mantener juntos el índice safetensors, los nueve shards, tokenizer, config, `roki_config.json`, `roki_frequencies.safetensors` y el mapa RoPE.
- La puntuación de LongBench-E (53,1992) corresponde al checkpoint GGUF con un protocolo de ejecución concreto; reproducirla exige el runtime histórico, el protocolo de prompts y el manifiesto del dataset. No debe extrapolarse al export PyTorch.
- El export PyTorch solo ofrece diagnósticos por ventana (perplejidad condicional D128 y comparación de logits de 4K a 128K), no una puntuación de benchmark agregada.
- Riesgo de alucinación: heredado del modelo base Llama 3.1 8B Instruct; no se documentan mitigaciones adicionales.
- Sesgos: no documentados en la información disponible; se asumen los del modelo base.
- Idiomas: no se confirma la cobertura multilingüe de este checkpoint concreto.
- Licencia llama3.1: impone restricciones de uso comercial y obligaciones de atribución heredadas de la Llama 3.1 Community License; conviene revisar los términos antes de cualquier despliegue en producción.
- El checkpoint está publicado como artefacto de investigación para un rebatimiento, con 116 descargas y 0 likes; no hay evidencia de validación independiente.
- No se documentan soporte de tool calling, agentes ni modo thinking para este checkpoint específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yjkim0000/Llama-3.1-8B-Overlap
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Metadatos de evaluación (referenciados en la model card): `gguf/EVALUATION.json` dentro del repositorio
- Sumas de verificación GGUF: `gguf/SHA256SUMS` dentro del repositorio
- Manifiesto de artefactos: `ARTIFACTS.json` dentro del repositorio
- Sumas de verificación PyTorch: `pytorch/SHA256SUMS` dentro del repositorio
- Fork de llama.cpp ROKI: `yejin00/rope_specinfer_roki.cpp`, revisión `5834e82f1900a4c50cadbaa949d1d450d9fff6bf` (acceso autorizado requerido)
- Loader PyTorch ROKI: `yejin00/roki-pytorch`, revisión `6db355cfa171385aeef599f0b0b7146d4ffc875b` (acceso autorizado requerido)
- Licencia Llama 3.1: archivo `LICENSE` dentro del repositorio
