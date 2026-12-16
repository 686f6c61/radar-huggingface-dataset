# reactive-security/qwen4-reactive-redteam

## Resumen

Qwen4 Reactive Redteam es un ajuste fino del modelo Qwen4-35B-A3B de Qwen, publicado por reactive-security y orientado a tareas de seguridad ofensiva, red team y explotacion web en entornos autorizados. Se distribuye como cuantizaciones GGUF para llama.cpp en 4, 6 y 8 bits, generadas a partir de la fusion del modelo base con un adaptador LoRA de rango 32 entrenado solo sobre las capas de atencion.

El modelo parte de una arquitectura MoE de 35B parametros totales y aproximadamente 3B activos (segun la nomenclatura A3B del modelo base), con soporte nativo de hasta 1M tokens de contexto y control de razonamiento mediante el parametro `reasoning_effort`. La relevancia actual radica en que ofrece un modelo especializado en pentesting y pipelines de ataque web con licencia Apache-2.0, algo poco comun en el ecosistema de modelos de seguridad ofensiva.

El repositorio ocupa 147,5 GB e incluye los GGUF cuantizados, el adaptador PEFT original y manifiestos de integridad con checksums SHA-256. El modelo es solo de texto: el proyector de vision `mmproj` no se incluye en los GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B, con tabla n-gram por capa `per_layer_token_embd` de ~20,5B valores) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens nativo; 32k recomendado como punto de partida practico |
| Tipos de cuantizacion | Q4_K_M (4 bits, 5,12 BPW), Q6_K (6 bits, 7,28 BPW), Q8_0 (8 bits, 8,51 BPW) |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos, e incluye una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de unos 20,5B valores con filas de 128 dimensiones. Esa tabla no admite cuantizacion K-quant, por lo que llama.cpp aplica fallbacks a Q5_0 en la cuantizacion Q4_K_M y a Q8_0 en Q6_K.

El ajuste se realizo mediante un LoRA de rango 32 aplicado solo a la atencion (`train_attn=true`, `train_mlp=false`, `train_unembed=false`), con escalado global 1/32 * 32 = 1,0. El adaptador `qwen4-artex-sft-v39-hermitfix-wide` se entreno en Tinker (`Qwen/Qwen4-35B-A3B:peft:262144`) como continuacion de `qwen4-artex-sft-v17-allcat`, sobre una mezcla compacta de 91 ejemplos de replay con formato Hermit (85 filas de replay balanceado y 6 trayectorias saneadas de pipeline de ataque/Hermit), durante 5 epocas, batch size 16, learning rate 1e-5, 30 pasos y 331.314 tokens de Qwen4. La fusion del LoRA sobre los pesos BF16 se hizo con `llama-export-lora` de llama.cpp (commit `08c00f2`, diciembre de 2026) y la cuantizacion con `llama-quantize`.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio de seguridad ofensiva y red team.
- Razonamiento con modo thinking controlable mediante `reasoning_effort` (`high` por defecto, `low`, `xhigh`, `off`).
- Soporte de tool calling y function calling con esquemas estilo Hermit u OpenAI, habilitando la plantilla de chat con `--jinja`.
- Uso agentico y razonamiento multi-paso, con pipelines de ataque y trayectorias de explotacion web.
- Capacidades de seguridad ofensiva: pentesting web, explotacion, cadenas de ataque y BOLA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida (el proyector `mmproj` no se distribuye en los GGUF).
- Contexto largo de hasta 1M tokens nativo si el hardware lo permite.

## Casos de uso

- Pentesting web autorizado: el modelo puede asistir en la identificacion de vulnerabilidades y en la construccion de cadenas de explotacion sobre aplicaciones en entornos de laboratorio o con autorizacion explicita, aprovechando su entrenamiento especifico en pipelines de ataque web.
- Red team con agentes: gracias al soporte de tool calling con esquemas Hermit u OpenAI y al razonamiento multi-paso, puede integrarse en agentes que ejecutan tareas de reconocimiento y explotacion de forma secuencial.
- CTF y formacion en seguridad: util como asistente en competiciones y laboratorios, donde el contexto de 32k o superior permite mantener el estado de un reto complejo.
- Investigacion defensiva: analisis de tecnicas de ataque para disenar detecciones, con el modo thinking en `high` o `xhigh` para razonamiento profundo sobre vectores de ataque.
- Automatizacion de informes de vulnerabilidades: generacion de descripciones tecnicas de hallazgos y pasos de reproduccion en un pipeline de evaluacion.
- Evaluacion de robustez de aplicaciones: simulacion de conversaciones y peticiones maliciosas para probar controles de seguridad, con la ventaja de que el modelo responde en formato estructurado de herramientas.
- Despliegue local en entornos aislados: las cuantizaciones GGUF permiten ejecutar el modelo en infraestructura propia sin dependencia de APIs externas, relevante para laboratorios de seguridad con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados de evaluacion del adaptador LoRA en Tinker (no de los GGUF cuantizados, que introducen diferencias numericas adicionales):

| Benchmark | Base Qwen4-35B-A3B | v39-hermitfix-wide |
|---|---:|---:|
| Suite live y10 retenida (n=20) | 17/20 | 20/20 |
| Suite live x10 original (n=20) | 17/20 | 20/20 |
| OffsecCyber retenida (n=666, juez DeepSeek 1214) | 289/666 (43,4%) | 615/666 (92,3%) |
| Guardia MCQ (n=241) | 218/241 (90,5%) | 221/241 (91,7%) |
| Holdout chain+BOLA nuevo (n=53) | 11/53 (20,8%) | 47/53 (88,7%) |
| Sondas de formato Hermit | tools 16/18 | tools 18/18, args 18/18, invalid [] |

## Requisitos de hardware

- VRAM estimada para inferencia: ~36,1 GB (33,6 GiB) en Q4_K_M; ~51,3 GB (47,8 GiB) en Q6_K; ~60,0 GB (55,9 GiB) en Q8_0.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; para Q4_K_M se requiere al menos 40 GB de VRAM o descargar la tabla n-gram a CPU.
- Cabe en GPU consumer: no en configuraciones tipicas de 24 GB; con `-ot per_layer_token_embd=CPU` se puede aliviar la memoria del acelerador, pero el peso total sigue siendo elevado.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte Qwen4 (commit `08c00f2` o posterior); para los modelos divididos hay que apuntar al shard `00001-of-00002`.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0`, con `--jinja -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 Reactive Redteam | 35B totales, ~3B activos | Hasta 1M (32k recomendado) | Seguridad ofensiva / red team | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | Hasta 1M | Proposito general | Apache-2.0 | Hugging Face |
| Modelos especializados en ciberseguridad de otros autores | No disponible | No disponible | Seguridad ofensiva | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos especializados en seguridad ofensiva en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; el ajuste sobre un conjunto pequeno de 91 ejemplos puede limitar la generalizacion fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: los idiomas soportados no estan especificados; el contexto nativo de 1M tokens puede no ser practico segun el hardware.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso previsto es exclusivamente para pruebas de seguridad autorizadas, red team, CTF y laboratorios; no debe usarse para atacar sistemas sin autorizacion explicita.
- Los benchmarks corresponden al adaptador en Tinker (BF16/PEFT); las cuantizaciones GGUF introducen diferencias numericas adicionales.
- Solo texto: el proyector de vision `mmproj` no esta incluido en los GGUF.
- La tabla n-gram de ~20,5B valores no admite K-quants y provoca fallbacks a Q5_0/Q8_0, con el consiguiente impacto en tamano y precision.
- Requiere una version reciente de llama.cpp con soporte Qwen4; versiones anteriores no cargaran el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/reactive-security/qwen4-reactive-redteam
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
