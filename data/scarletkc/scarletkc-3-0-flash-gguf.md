# ScarletKc/ScarletKc-3.0-Flash-GGUF

## Resumen

ScarletKc-3.0-Flash-GGUF es el repositorio de cuantizaciones GGUF del modelo ScarletKc/ScarletKc-3.0-Flash, un modelo conversacional de arquitectura Mixture of Experts (MoE) dispersa basado en Qwen4-35B-A3B y afinado a partir de OpenUncensored/Qwen4-35B-A3B-Uncensored. El autor, ScarletKc, publica las versiones cuantizadas para su uso con llama.cpp; el modelo está orientado a roleplay y companía emocional, con soporte de entrada conjunta imagen-texto.

El peso completo del modelo alcanza los 55.518.065.792 parámetros, con 220 de 1.466 tensores modificados respecto al modelo base, conservando intactos los 256 expertos enrutados, el codificador de visión, la tabla PLE (Per-Layer Embedding) y la cabeza MTP (Multi-Token Prediction). Las cuantizaciones incluyen Q4_K_S, Q4_K_M, Q6_K, Q8_0 y BF16, calibradas con una matriz de importancia (imatrix) bilingüe chino-inglés sobre corpus de prosa, diálogo, código y matemáticas.

Es relevante porque ofrece una vía práctica para ejecutar en local un MoE de ~55B orientado a diálogo y roleplay con soporte multimodal y decodificación especulativa, bajo licencia Apache 2.0. Cuenta con 112.200 descargas y 27 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) dispersa, arquitectura qwen4moe en llama.cpp; transformer con vision encoder, tabla PLE y cabeza MTP |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | ~35B A3B segun denominacion del modelo base Qwen4-35B-A3B (no confirmado en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo; no se indica máximo oficial) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16; proyector de visión F16; cabeza MTP Q8_0 |
| Idiomas soportados | en, zh, ja (segun tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible; el modelo base BF16 se distribuye tambien en GGUF) |

## Arquitectura y entrenamiento

Arquitectura MoE dispersa derivada de Qwen4-35B-A3B, con 256 expertos enrutados y una tabla de Per-Layer Embedding (PLE) de aproximadamente 20,5B de parámetros (`per_layer_token_embd.weight`). Incluye un codificador de visión para entrada imagen-texto y una cabeza MTP (Multi-Token Prediction) opcional para decodificación especulativa. El ajuste se realizó modificando 220 de 1.466 tensores de OpenUncensored/Qwen4-35B-A3B-Uncensored, conservando byte a byte los 256 expertos enrutados, el codificador de visión, la tabla PLE n-gram y la cabeza MTP.

El modelo soporta cuatro niveles de razonamiento (`off`, `low`, `high`, `xhigh`) mediante `--reasoning-budget` o `chat_template_kwargs` (`enable_thinking`, `reasoning_effort`) y utiliza etiquetas think en el template de chat. Las cuantizaciones Q4_K_S, Q4_K_M y Q6_K se calibraron con una matriz de importancia bilingüe (120 fragmentos de prosa, diálogo, código Python y matemáticas STEM en chino e inglés) sin valores NaN/Inf, manteniendo los pesos sensibles `ple_conv1d` en BF16. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional orientado a roleplay y compañía emocional.
- Razonamiento con cuatro niveles configurables (`off`, `low`, `high`, `xhigh`) y etiquetas think.
- Entrada multimodal imagen-texto mediante el proyector `mmproj-F16.gguf`.
- Capacidades de código y matemáticas presentes en el corpus de calibración (seinfiere del imatrix, no confirmado como capacidad específica).
- Decodificación especulativa mediante la cabeza MTP opcional.
- Multilingüe en inglés, chino y japonés.
- Compatibilidad con endpoints OpenAI mediante `llama-server --jinja`.
- No se menciona soporte explícito de tool calling, function calling ni uso en agentes multi-paso en la información disponible.

## Casos de uso

- Chat de roleplay en local: ejecutar conversaciones multi-turno con personajes mediante `llama-server --jinja` y la plantilla Qwen4, aprovechando los cuatro niveles de razonamiento para ajustar coste y profundidad.
- Compañero emocional conversacional: diálogo continuado en inglés, chino o japonés, con contexto de hasta 32.768 tokens para mantener historia de conversación.
- Aplicaciones de escritorio con presupuesto de VRAM limitado: usar Q4_K_S (34,21 GB) o Q4_K_M (35,52 GB) con offload parcial de PLE y expertos a CPU.
- Despliegue híbrido GPU+CPU: usar Q6_K (50,60 GB) en equipos con 64 GB o más de RAM o en configuraciones GPU+CPU, ofreciendo calidad cercana a la pérdida.
- Inferencia multimodal: análisis de imágenes combinado con diálogo mediante `--mmproj` con el proyector F16 de 0,90 GB.
- Aceleración de generación: incorporar la cabeza MTP Q8_0 (2,01 GB) para decodificación especulativa y reducir latencia por token.
- Evaluación y fine-tuning de referencia: usar las versiones Q8_0 (59,08 GB) o BF16 (111,09 GB) como base de precisión para benchmarks o destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q4_K_S ~34,21 GB, Q4_K_M ~35,52 GB, Q6_K ~50,60 GB, Q8_0 ~59,08 GB (dos shards de 39,77 + 19,31 GB), BF16 ~111,09 GB (cuatro shards). Añadir 0,90 GB si se usa el proyector de visión y 2,01 GB si se usa la cabeza MTP.
- GPU recomendadas: GPUs de 40-48 GB para Q4_K_M completo; GPUs de 80 GB (A100, H100) para Q6_K, Q8_0 o BF16; configuraciones híbridas GPU+CPU permiten modelos mayores.
- GPUs de consumo: no cabe completo en RTX 4090 (24 GB) ni en tarjetas de 24 GB; es necesario offload de PLE (`-ot "(per_layer_token_embd\.weight)=CPU"`) y/o de expertos (`-ot ".ffn_.*_exps.=CPU"`), o streaming con `--lazy-mode auto`.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), compatible con endpoints OpenAI; no se mencionan vLLM, TGI, Ollama ni otros backends en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-GGUF | 55,5B totales (MoE A3B) | 32.768 tokens (ejemplo) | Sin benchmarks publicados | Apache 2.0 | GGUF en HF, llama.cpp |
| Qwen4-35B-A3B (referencia base) | ~35B A3B | No disponible | No disponible | No disponible | No disponible |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B A3B | No disponible | No disponible | No disponible | No disponible en la información |
| Otros GGUF MoE de rango 30-50B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos comparativos cuantitativos; solo se identifican como referencias el modelo oficial Qwen4-35B-A3B y el modelo sin censura del que deriva.

## Limitaciones y advertencias

- Sesgos: no se documentan; al estar alineado desde un modelo "Uncensored", podría presentar menor rechazo ante contenidos sensibles.
- Riesgo de alucinación: no se cuantifica en la información disponible; los modelos conversacionales MoE de este tamaño presentan riesgo estándar.
- Limitaciones de idioma: soporte declarado solo en inglés, chino y japonés; el castellano no figura como idioma soportado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio por atribuciones adicionales.
- Advertencia técnica: requiere una build reciente de llama.cpp con soporte de arquitectura `qwen4moe` y plantilla de chat Qwen4 nativa; versiones antiguas no cargarán el modelo.
- Parámetros de muestreo: los modos con y sin razonamiento usan parámetros distintos (temp 1,0 vs 0,7); usar los valores incorrectos puede degradar la calidad.
- Huella de memoria elevada: incluso Q4_K_S requiere ~34 GB, lo que excluye GPUs de consumo sin offload híbrido.
- Sharding: Q8_0 y BF16 están divididos en shards; debe pasarse el shard `00001-of-0000N.gguf`.
- El tamaño del repositorio (543,8 GB) implica coste de almacenamiento en clústeres de descarga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base (no cuantizado): https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Licencia: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF/blob/main/NOTICE
- Modelo de referencia de alineación: OpenUncensored/Qwen4-35B-A3B-Uncensored (sin enlace directo confirmado en la información disponible)
