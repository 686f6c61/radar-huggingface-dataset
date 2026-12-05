# toeniant/Qwen-SEA-LION-v5-27B-NVFP4A16

## Resumen

Qwen-SEA-LION-v5-27B-NVFP4A16 es una cuantizacion NVFP4 del modelo multimodal aisingapore/Qwen-SEA-LION-v5-27B, desarrollada por el usuario toeniant y publicada el 5 de diciembre de 2026. El modelo base lo desarrolla AI Singapore (AI Products Pillar) a partir de un ajuste fino de Qwen/Qwen3.8-27B, y esta disenado especificamente para el sudeste asiatico, cubriendo nueve idiomas de la region ademas del ingles y el chino. La version cuantizada reduce el peso de 55,6 GB en BF16 a 21 GB en tres shards, un factor de aproximadamente 2,7x.

El checkpoint emplea una receta de precision mixta de NVIDIA TensorRT ModelOpt 0.48 (W4A16 NVFP4 en capas MLP y lm_head, FP8 W8A8 en proyecciones de atencion, BF16 en el encoder visual y las normas, y cache KV en FP8). Esto permite servir el modelo en vLLM 0.26 o superior con deteccion automatica del formato `modelopt_mixed`, sin necesidad de pasar el flag `--quantization`.

Es relevante porque combina un contexto de 262.144 tokens (extensible a aproximadamente 1M con YaRN), capacidades de vision y un rendimiento medido de unos 70 tokens/s en decodificacion de un solo flujo sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q, con licencia MIT heredada del modelo base. La ficha se centra en el checkpoint cuantizado; los datos de evaluacion del modelo original remiten a la model card de aisingapore.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; atencion hibrida (full attention + linear attention) segun la receta `qwen3_5` |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (extensible a ~1M con YaRN) |
| Tipos de cuantizacion | NVFP4 W4A16 (MLP y lm_head), FP8 W8A8 (proyecciones de atencion), BF16 (vision encoder, embeddings, normas, gates y conv1d), cache KV en FP8 |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (ModelOpt mixed precision, `quant_method: modelopt`, `quant_algo: MIXED_PRECISION`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con encoder de vision y atencion hibrida: combina capas de atencion completa con capas de atencion lineal, tal como refleja la receta de cuantizacion de NVIDIA para la arquitectura `qwen3_5`. El checkpoint cuantizado conserva esa estructura y aplica precision mixta: las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y `lm_head` usan pesos NVFP4 con activaciones BF16 (W4A16, tamano de bloque 16, escalas calibradas por MSE); las proyecciones de atencion completa y lineal usan FP8 W8A8 con escalas estaticas; el encoder de vision, los embeddings, las normas, los gates de atencion lineal (`in_proj_a` / `in_proj_b`) y `conv1d` permanecen en BF16. La cache KV se castea a FP8.

La calibracion PTQ utilizo 512 muestras de `cnn_dailymail` con un barrido de escalas FP8 por MSE para los pesos NVFP4. El modelo base fue ajustado por AI Singapore a partir de Qwen/Qwen3.8-27B con financiacion de la National Large Language Model Funding Initiative de Singapur (NRF e IMDA). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (etiquetas think), desactivable mediante `enable_thinking: False`.
- Comprension de imagenes (pipeline `image-text-to-text` con encoder de vision), verificado en la model card con prompts de texto, imagen e indonesio.
- Soporte de tool calling / function calling mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Soporte de agentes y razonamiento multi-paso a traves del parser de razonamiento `qwen3`.
- Capacidades multilingues en nueve idiomas: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Generacion de codigo y matematicas: no se documenta explicitamente en la informacion disponible, aunque el parser de tool calling `qwen3_coder` sugiere soporte para tareas de codigo.

## Casos de uso

- Atencion al cliente multilingue en el sudeste asiatico: el modelo cubre indonesio, malayo, filipino, tailandes, vietnamita, birmano, tamil, chino e ingles, y con 262.144 tokens de contexto puede mantener historiales de conversacion largos sin truncar.
- Tramitacion documental con imagenes: al aceptar entrada image-text-to-text, puede extraer datos de facturas, formularios o documentos escaneados y responder preguntas sobre ellos en el idioma del usuario.
- Asistentes de comercio transfronterizo: la model card incluye un ejemplo de consulta sobre exportacion de durian congelado de Medan a Singapur, escenario tipico donde el modelo explica requisitos documentales, tiempos de transito y riesgos de cadena de frio.
- Agentes con tool calling en produccion: integrable en vLLM con `--enable-auto-tool-choice` y el parser `qwen3_coder` para orquestar llamadas a APIs, busquedas o bases de datos en flujos multi-paso.
- Analisis de documentos largos: con contexto de 262k tokens puede resumir o responder preguntas sobre contratos, informes o expedientes completos en una sola pasada.
- Despliegue en hardware Blackwell de workstation: con 21 GB de pesos y unos 70 tokens/s en una RTX PRO 6000 Blackwell Max-Q, es viable para prototipos y servicios internos en estaciones de trabajo con GPU profesional.
- Razonamiento con modo thinking para tareas analiticas: activando `enable_thinking` se obtiene traza de razonamiento separada del contenido final, util para auditoria de decisiones en dominios regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este checkpoint no ha sido evaluado en SEA-HELM y remite a la model card del modelo base y al leaderboard de SEA-LION para las puntuaciones del modelo original y las comparaciones FP8 / INT4 publicadas.

Los unicos datos de rendimiento medidos son de la verificacion en hardware: carga en vLLM 0.26.0 como `modelopt_mixed` con 20 GiB de pesos, respuestas correctas en texto, imagen e indonesio, y aproximadamente 70 tokens/s en decodificacion de un solo flujo sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q (97,9 GB). La cache KV en FP8 ocupa unos 8,6 GB a 256k tokens (16 capas de atencion completa).

## Requisitos de hardware

- VRAM estimada para inferencia: 21 GB de pesos en disco y 20 GiB cargados en vLLM; con cache KV FP8 a 256k tokens se anaden unos 8,6 GB, por lo que se recomienda al menos 32-40 GB de VRAM para contexto completo.
- GPU recomendadas: NVIDIA Blackwell para kernels FP4 nativos (RTX PRO 6000 Blackwell, B200, GB200). En sm_120 (RTX PRO / workstation Blackwell) las capas W4A16 se ejecutan mediante kernels Marlin weight-only.
- Cabe en GPU consumer: no confirmado; el requisito de kernels FP4 apunta a Blackwell profesional o de centro de datos, y la model card no documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM >= 0.26 (deteccion automatica como `modelopt_mixed`, o `--quantization modelopt_fp4` si no se detecta). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 70 tokens/s en decodificacion de un solo flujo sobre RTX PRO 6000 Blackwell Max-Q. No se publican datos de throughput por lotes.
- Ajuste de memoria: la model card senala que la utilizacion por defecto de 0.90 es mas que suficiente para 256k tokens; si se observa degradacion en contexto largo o razonamiento, la primera prueba recomendada es eliminar `--kv-cache-dtype fp8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-27B-NVFP4A16 (este) | 27B | 262.144 (ext. ~1M) | NVFP4 W4A16 + FP8 attn, 21 GB | MIT | Hugging Face, vLLM >= 0.26 |
| aisingapore/Qwen-SEA-LION-v5-27B (base) | 27B | 262.144 (ext. ~1M) | BF16, 55,6 GB | MIT | Hugging Face |
| nvidia/Qwen3.6-27B-NVFP4 | 27B | no disponible | NVFP4 con la misma receta `qwen3_5` | no disponible | Hugging Face |

El modelo base comparte arquitectura y contexto con este checkpoint, pero ocupa 55,6 GB en BF16 frente a los 21 GB de la version cuantizada. El checkpoint de NVIDIA se cita en la model card como referencia de la receta de cuantizacion aplicada, al compartir arquitectura; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio ajuste fino de seguridad y medidas de proteccion adicionales.
- Riesgo de alucinacion e generacion de contenido irrelevante, comun en modelos de lenguaje; se recomienda validar las respuestas antes de usarlas en produccion.
- La cuantizacion anade un riesgo adicional de degradacion, mas visible en contexto largo o en usos con mucho razonamiento. Si aparece, la primera prueba es desactivar `--kv-cache-dtype fp8`, ya que el casteo FP8 de la receta usa escalas constantes de 1.0.
- El checkpoint no ha sido evaluado en SEA-HELM; las puntuaciones de referencia deben tomarse de la model card del modelo base y del leaderboard de SEA-LION.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y no cubre posibles restricciones de los datos de entrenamiento originales, no detalladas en la informacion disponible.
- El soporte de kernels FP4 esta limitado a hardware NVIDIA Blackwell; en otras GPU el comportamiento no esta documentado.
- No se detallan los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO), lo que limita la evaluacion de sesgos conocidos.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/toeniant/Qwen-SEA-LION-v5-27B-NVFP4A16
- Modelo base: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de NVIDIA citado: https://huggingface.co/nvidia/Qwen3.6-27B-NVFP4
- Repositorio vLLM: https://github.com/vllm-project/vllm
- NVIDIA TensorRT Model-Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Leaderboard SEA-LION: https://leaderboard.sea-lion.ai/
- Licencia MIT: https://mit-license.org/
- Contacto del modelo base: sealion@aisingapore.org
