# Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2

## Resumen

Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2 es una cuantizacion GGUF del modelo Qwen4-35B-A3B publicada por el usuario Ooriginador (ArkheionNet) bajo el pipeline denominado ACX-03. Se trata de un corte de entrenamiento en el paso 3675 exportado desde un checkpoint Rust/HIP propio, no de una cuantizacion post-entrenamiento (PTQ) convencional, y se distribuye como artefacto de investigacion para reproducibilidad y evaluacion posterior.

El modelo base es un transformer hibrido de tipo MoE con 40 capas: 30 capas de atencion lineal GatedDeltaNet y 10 capas de atencion completa GQA, con 256 expertos enrutados (top-8) y un experto compartido. Los metadatos del Hub indican 55.518.065.792 parametros totales en pesos completos, aunque el nombre comercial del modelo base hace referencia a 35B-A3B (35.000 millones totales, 3.000 millones activos). El archivo GGUF ocupa 16.785.487.808 bytes (~15,63 GiB) y emplea un layout mixto de tensores: 373 en Q2_0 ternario personalizado de ArkheionNet, 324 en Q8_0, 324 en F32 y 1 en F16.

Su relevancia es limitada y experimental: no es un lanzamiento oficial de Qwen, no declara convergencia ni superioridad frente a la linea base PTQ, y requiere un fork especifico de llama.cpp con soporte para la arquitectura `qwen4exp` y el tipo de tensor Q2_0 propietario. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`qwen4exp`): 30 capas GatedDeltaNet (linear attention) + 10 capas GQA (full attention), Hyper-Connections, PLE n-gram layer |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible de forma explicita; el nombre del modelo base indica A3B (~3B activos) |
| Longitud de contexto | No disponible en la model card; los ejemplos de validacion usan `-c 2048` y `-c 4096` |
| Tipos de cuantizacion | Layout mixto: Q2_0 (ternario personalizado de ArkheionNet, enum 42), Q8_0, F32, F16 |
| Idiomas soportados | Ingles, portugues, chino, multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF v3, monolito unico (`qwen4-35b-a3b-arkcompact-v2-step3675-q2_0.gguf`) |

## Arquitectura y entrenamiento

El modelo conserva la topologia del Qwen4-35B-A3B: 40 capas hibridas, de las cuales 30 son capas `linear_attention` de tipo GatedDeltaNet y 10 son capas `full_attention` con GQA. El bloque MoE emplea 256 expertos enrutados con enrutamiento top-8 y un experto compartido, junto con Hyper-Connections y una capa PLE de n-gramas. El runtime de ArkheionNet anade soporte MTP (multi-token prediction).

El proceso de entrenamiento se realizo en el pipeline soberano Rust/HIP de ArkheionNet (ACX-03) y este repositorio corresponde al corte del paso 3675, exportado con la herramienta `ark-compact qwen4-export` el 17 de diciembre de 2026. El autor compara este corte con uno anterior del paso 3300 y confirma que los nombres y formas de los tensores son identicos, pero el payload del tensor `blk.0.ffn_gate_exps.weight` difiere, lo que indica que se trata de datos entrenados y no de un simple renombrado de metadatos. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor indica explicitamente que se trata de un release de investigacion sin declaracion de convergencia.

## Capacidades

- Generacion de texto conversacional en ingles, portugues y chino, con soporte multilingue adicional.
- Razonamiento y generacion de codigo: el modelo base Qwen4 esta orientado a tareas de codigo y matematicas, aunque la model card no detalla capacidades especificas de este corte.
- Soporte de tool calling y function calling a traves del servidor OpenAI-compatible (`--jinja` habilita el chat template).
- Modo de razonamiento: en la prueba de humo se observaron 16 tokens de razonamiento; la model card no especifica etiquetas think ni un modo thinking formal.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Vision, audio: no disponibles.
- MTP (multi-token prediction) soportado en el runtime de ArkheionNet.

## Casos de uso

- Evaluacion de cuantizaciones ternarias Q2_0: el artefacto sirve como referencia reproducible para medir el impacto de la cuantizacion ternaria mixta frente a la linea base PTQ en tareas de generacion.
- Investigacion sobre atencion lineal hibrida: las 30 capas GatedDeltaNet permiten estudiar el comportamiento de modelos hibridos linear-attention/full-attention en contextos cortos y medios.
- Despliegue experimental en GPU de gama media: con el override de tensores a CPU, el modelo puede cargarse en una GPU consumer de 8 GB (validado en AMD Radeon RX 6600M) para pruebas de integracion de servidores OpenAI-compatible.
- Pruebas de compatibilidad de runtimes: util para validar forks de llama.cpp con soporte `qwen4exp` y tipo Q2_0, y para verificar la interoperabilidad de servidores tipo `llama-server` con clientes OpenAI.
- Generacion multilingue en portugues e ingles: adecuado para prototipos de chat conversacional en esos idiomas con prompts cortos.
- Reproducibilidad de checkpoints: el archivo incluye `provenance.json` y `checksums.sha256`, lo que permite auditar la cadena de exportacion desde el paso 3675.
- Ajuste fino posterior (fine-tuning) sobre un modelo MoE compacto: el layout mixto Q8_0/F32 en capas sensibles facilita experimentos de adaptacion con menor perdida de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion reportada es una prueba de humo en una AMD Radeon RX 6600M (gfx1030, ROCm/HIP) con `llama-server`:

| Metrica | Valor |
|---|---|
| Carga del modelo hasta socket de escucha | ~6,77 s |
| Prompt processing | 6,53 tok/s (38 tokens) |
| Decode | 3,73 tok/s (16 tokens) |
| Tensores en el GGUF | 1.022 |
| Estado `/health` y `/v1/chat/completions` | HTTP 200 |

El autor advierte que esta prueba no constituye una evaluacion de perplejidad ni una comparacion de calidad frente a la linea base PTQ.

## Requisitos de hardware

- VRAM estimada: el autor propone una configuracion conservadora de 8 GB de VRAM enrutando a CPU los tensores de expertos enrutados (`\.ffn_.*_exps\.`), PLE (`per_layer_token_embd`), embeddings (`token_embd`) y la cabeza de salida (`output.weight`), con `-ngl 40` y `-nkvo`.
- GPU recomendadas: no hay recomendaciones oficiales. La validacion se realizo en AMD Radeon RX 6600M (gfx1030) con ROCm/HIP. Para ejecucion completa en GPU se requeriria VRAM suficiente para el archivo de ~15,63 GiB mas el overhead de contexto.
- GPU consumer: cabe en tarjetas de 8 GB solo con el override de tensores a CPU; en tarjetas de 16 GB o superiores podria reducirse el offload a CPU, segun el autor.
- Opciones de despliegue: llama.cpp con fork de ArkheionNet (soporte `qwen4exp` y Q2_0); `llama-server` con API OpenAI-compatible. Stock llama.cpp y stock Ollama pueden fallar por arquitectura o tipo de tensor no soportados.
- Latencia y throughput: ~6,53 tok/s en prompt processing y ~3,73 tok/s en decode sobre RX 6600M con la configuracion de prueba; el tiempo de carga hasta socket fue de ~6,77 s.
- Variables de entorno requeridas en el host de prueba ROCm: `HSA_OVERRIDE_GFX_VERSION=10.3.0`, `HSA_ENABLE_SDMA=0`, `HIP_VISIBLE_DEVICES=0`, `LLAMA_FLASH_ATTN_TYPE_DISABLED=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2 (este) | 55.518.065.792 totales (metadatos Hub) | No disponible | Apache 2.0 | GGUF en Hugging Face, requiere fork de ArkheionNet | Corte de entrenamiento paso 3675, layout mixto Q2_0/Q8_0/F32/F16 |
| Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF (linea base PTQ) | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face | Referencia PTQ reproducible; layout semantico 4 KiB shardeado |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B (segun nombre) | No disponible | Apache 2.0 | Pesos completos en Hugging Face | Modelo original sin cuantizar del que derivan ambos GGUF |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Release de investigacion sin declaracion de convergencia: el autor indica explicitamente que no se afirma mejora de calidad ni superioridad frente a la linea base PTQ.
- Requiere un fork especifico de llama.cpp (ArkheionNet) con soporte para la arquitectura `qwen4exp` y el tipo de tensor Q2_0 personalizado (enum 42); las builds estandar de llama.cpp u Ollama pueden fallar.
- El campo `general.file_type` del GGUF es 7 (Q8_0), por lo que `llama-server` puede reportar `ftype=Q8_0` en `/v1/models`, lo que no refleja el layout mixto real.
- La cuantizacion Q2_0 ternaria puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones de perplejidad ni benchmarks que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un corte de entrenamiento temprano (paso 3675) sin evaluacion de calidad, el riesgo es desconocido.
- Idiomas: solo se declaran ingles, portugues, chino y multilingue; no hay garantia de calidad en otros idiomas.
- Contexto: no se especifica la longitud maxima de contexto del modelo; los ejemplos usan `-c 2048` y `-c 4096`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fork de runtime deben verificarse por separado.
- El archivo monolito de ~15,63 GiB requiere RAM y VRAM considerables; la configuracion de 8 GB de VRAM implica offload significativo a CPU y throughput bajo (~3,73 tok/s en decode en RX 6600M).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Linea base PTQ: https://huggingface.co/Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF
