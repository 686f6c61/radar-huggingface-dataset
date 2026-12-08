# noctem-alveare/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una conversión al formato GGUF del modelo RadixArk/Qwen4-35B-A3B-NVFP4, una versión cuantizada en NVFP4 de Qwen4-35B-A3B de Qwen. El trabajo lo publica el usuario noctem-alveare y su objetivo es permitir la ejecución del modelo en llama.cpp, incluyendo su tabla PLE (engram) y la cabeza MTP para decodificación especulativa. La arquitectura es un transformer MoE con 40 capas más una capa MTP, 256 expertos con enrutamiento top-8, dimensión oculta de 2048 y FFN de experto de 512. La longitud de contexto declarada es de 1.048.576 tokens.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware de consumo y profesional sin necesidad de re-cuantizar los expertos: conserva los códigos NVFP4 calibrados de RadixArk y sus escalas de activación por experto, mientras que las capas densas se almacenan en Q8_0. La tabla PLE se mantiene en FP8 E4M3 con su escala escalar y el proyector visual (torre Qwen3-VL) en BF16. El repositorio ocupa 65,6 GB y se distribuye en tres ficheros GGUF.

Es relevante porque demuestra una ruta práctica para servir un modelo MoE de 20.480.458.753 parámetros reales en tarjetas de 16, 24 y 32 GB mediante offload selectivo de la tabla PLE a CPU y decodificación especulativa con la cabeza MTP. La licencia es Apache-2.0 y el idioma declarado en la model card es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp) con 40 capas + 1 capa MTP, 256 expertos, top-8 |
| Parametros totales | 20.480.458.753 (dato real de safetensors) |
| Parametros activos | no disponible (top-8 sobre 256 expertos; el autor no publica el recuento activo) |
| Longitud de contexto | 1.048.576 tokens (declarada); en la práctica 4k-128k según VRAM |
| Tipos de cuantizacion | Expertos NVFP4 (W4A4) con escalas por experto; capas densas Q8_0; PLE en FP8 E4M3; MTP y torre visual en BF16 |
| Idiomas soportados | en (inglés, según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), tres ficheros: backbone 22,1 GB, PLE 20,5 GB, mmproj 903 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas más una capa de predicción multi-token (MTP), 256 expertos con activación top-8, dimensión oculta de 2048 y FFN de experto de 512. La capa MTP se exporta como `blk.40.*` y habilita la decodificación especulativa mediante `--spec-type draft-mtp`. La tabla PLE (engram, n-gram) tiene forma 128 × 160.003.584 en FP8 E4M3 con una escala escalar de 0,005126953125. Los 120 tensores de expertos NVFP4 ocupan 18,1 GB del backbone y conservan tanto las escalas por experto (256 valores) como las escalas de entrada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. Esta conversión no reentrena, no recalibra ni recuantiza los expertos: solo cambia el formato de contenedor desde el release NVFP4 de RadixArk. Las innovaciones técnicas destacables son el uso de tensor cores FP4 nativos en Blackwell (sm_120/sm_121) para W4A4, la cabeza MTP para decodificación especulativa y la separación de la tabla PLE en un fichero independiente que puede residir en CPU mediante `-ot per_layer_token_embd=CPU`.

## Capacidades

- Generación de texto y razonamiento general, con resultados de coherencia verificados en pruebas de sanidad (por ejemplo, `17 * 23 = 391`).
- Procesamiento multimodal: incluye proyector visual basado en la torre Qwen3-VL en BF16 (fichero `mmproj`).
- Decodificación especulativa mediante cabeza MTP, con aceptación de borrador medida entre 0,49 y 0,86 según prompt.
- Contexto largo: ventana declarada de 1.048.576 tokens, viable en la práctica hasta 128k con offload de expertos.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la model card.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia local en estación de trabajo: con una RTX PRO 4500 Blackwell de 32 GB y la PLE en CPU se obtienen 226-229 t/s de generación a contextos de 4k a 64k, suficiente para asistentes interactivos de baja latencia.
- Procesamiento de documentos largos: la ventana de 128k con `-ncmoe 6` y caché KV q8_0 permite resumir o extraer información de contratos, informes o código extenso en una sola pasada.
- Análisis de imágenes con texto: el proyector Qwen3-VL en BF16 permite tareas de descripción, OCR o respuesta a preguntas sobre imágenes dentro del mismo servidor llama.cpp.
- Despliegue en tarjetas de 24 GB: el conjunto corre a 4k-32k sin offload de expertos, adecuado para prototipos y entornos de desarrollo con GPUs de gama profesional.
- Evaluación de cuantización NVFP4: sirve como referencia para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base en pipelines de investigación.
- Generación asistida con decodificación especulativa: la cabeza MTP aporta un 18,7 % de mejora de generación (226,7 frente a 191,8 t/s en la prueba del autor), útil en cargas de trabajo de alto throughput.
- Servicio HTTP compatible con la API de endpoints: el uso de `llama-server` permite exponer el modelo como endpoint compatible con clientes OpenAI.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en RTX PRO 4500 Blackwell (32 GB, PLE en CPU, contexto 4k), no benchmarks de calidad académica:

| Prueba | Resultado |
|---|---|
| Procesamiento de prompt (corto) | 501 t/s |
| Procesamiento de prompt (bench de 641 tokens) | 2926 t/s |
| Generación de tokens | 129-132 t/s sin MTP; 224-229 t/s con MTP |
| Carga del par completo (43 GB) | menos de un minuto (mmap + lazy) |

| Cabeza MTP | gen t/s (3 prompts) | Aceptación de borrador | Longitud media aceptada |
|---|---|---|---|
| Previa al 7-12-2026 | 191,8 / 204,3 / 157,7 | 0,56 / 0,60 / 0,39 | 2,56 |
| Re-publicación 7-12-2026 | 226,7 / 255,2 / 175,4 | 0,75 / 0,86 / 0,49 | 3,10 |

| Contexto | `-ncmoe` | KV | VRAM | gen t/s |
|---|---|---|---|---|
| 4k | 0 | f16 | 21,6 GB | 229 |
| 8k | 0 | f16 | 21,7 GB | 224 |
| 16k | 0 | f16 | 22,0 GB | 227 |
| 32k | 0 | f16 | 22,5 GB | 226 |
| 64k | 0 | f16 | 23,6 GB | 229 |
| 128k | 6 | q8_0 | 22,1 GB | 162 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,6 GB a contexto 4k con PLE en CPU; 23,6 GB a 64k; 22,1 GB a 128k con `-ncmoe 6` y KV q8_0.
- GPU recomendadas: RTX PRO 4500 Blackwell (32 GB) para el conjunto completo; RTX PRO 4000 Blackwell (24 GB) para 4k-32k sin offload; GPUs Blackwell sm_120/sm_121 para aceleración FP4 nativa.
- En GPUs anteriores a Blackwell, llama.cpp ejecuta NVFP4 con activaciones Q8: se mantiene el ahorro de memoria pero se pierde la aceleración FP4.
- Cabe en GPU de consumo: en 16 GB con `-ncmoe 20-24` y contexto reducido a 8192, con generación de 90-110 t/s.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` y NVFP4 (imagen `ghcr.io/ggml-org/llama.cpp:full-cuda13`, build 12973 o superior); requiere además build `b8d5e84` (7-12-2026) o posterior para la cabeza MTP re-publicada.
- Latencia y throughput: 129-132 t/s sin MTP y 224-229 t/s con MTP en RTX PRO 4500; 162 t/s a 128k con offload de expertos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | 20.480.458.753 | 1.048.576 | GGUF NVFP4/Q8_0/FP8 | apache-2.0 | Conversión llama.cpp con PLE y MTP separados |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 (ModelOpt) | apache-2.0 | Modelo base del que deriva esta conversión |
| Qwen4-35B-A3B (original) | no disponible | no disponible | safetensors | no disponible | Modelo original de Qwen; sin datos de cuantización en la información disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los expertos están en 4 bits: la calidad esperada es la del release NVFP4 de RadixArk, no la del modelo original en precisión completa.
- El idioma declarado es únicamente inglés; el rendimiento en castellano no está verificado.
- La cabeza MTP anterior al 7-12-2026 produce borradores incorrectos sin aviso en builds antiguos; es obligatorio usar `b8d5e84` o posterior.
- El conversor upstream pierde la escala de la tabla PLE (`per_layer_token_embd.scale`) con `--ple-only`, lo que introduce un error de 195× en el engram si no se aplica el parche local del autor.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero requiere atribución a RadixArk y Qwen.
- El despliegue exige una build de llama.cpp con soporte `qwen4exp` y NVFP4; las builds estándar no cargarán el modelo.
- La ventana de 1.048.576 tokens no es alcanzable en hardware de consumo; en la práctica el límite es 128k con offload.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noctem-alveare/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de contenedor: ghcr.io/ggml-org/llama.cpp:full-cuda13
- Script de conversión: `convert_hf_to_gguf.py` de llama.cpp
