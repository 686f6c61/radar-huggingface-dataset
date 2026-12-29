# semihbceylan/SBC-Bilge-9B-Instruct-GGUF

## Resumen
SBC-Bilge-9B-Instruct-GGUF es la distribucion en formato GGUF del modelo SBC-Bilge-9B-Instruct, un modelo de chat en turco afinado sobre Bilge-9B-Base, desarrollado por TUBITAK BILGEM. La conversion y publicacion corre a cargo de semihbceylan como trabajo comunitario independiente, sin vinculo ni aprobacion de TUBITAK. El modelo resuelve la necesidad de un asistente conversacional nativo en turco que pueda ejecutarse localmente sin conexion en hardware de consumo, ya que los GGUF permiten inferencia en CPU o GPU con llama.cpp y Ollama.

Cuenta con 9.031.693.312 parametros en pesos completos y un modo de razonamiento hibrido: puede responder directamente o generar un bloque de pensamiento (etiquetas think) antes de la respuesta final, activandolo o desactivandolo segun la necesidad. El repositorio ofrece cinco cuantizaciones, desde BF16 de 18,1 GB hasta Q2_K de 3,6 GB, con Q4_K_M (5,5 GB, perplexity 13,75 en Wikipedia turca) como opcion recomendada. La longitud de contexto no se especifica en la informacion disponible.

Su relevancia practica radica en el rendimiento en turco reportado: con el archivo Q8_0 y medicion greedy, obtiene un 74,0% en GSM8K-TR en modo con razonamiento, frente al 56,2% del modelo base. Está publicado bajo la Bilge Community License 1.0 y se integra directamente con llama.cpp (desde la version b13209) y Ollama (0.40.23 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas y atencion no disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Turco (tr) |
| Licencia | TUBITAK Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
SBC-Bilge-9B-Instruct se obtiene a partir de Bilge-9B-Base (TUBITAK BILGEM), al que se ha aplicado un adaptador LoRA y posteriormente una fusion de pesos para obtener el modelo instruct. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; esos datos se remiten a la pagina del modelo base y del modelo instruct original. El comportamiento observado corresponde a un transformer decoder-only con tokenizador propio denominado `bilge` y una plantilla de chat incluida en los archivos GGUF.

La innovacion principal es el modo de razonamiento hibrido: en preguntas complejas el modelo genera primero un bloque de pensamiento (etiquetas think) y luego la respuesta, y este comportamiento puede desactivarse con `enable_thinking: false` en llama.cpp o con `/set nothink` en Ollama. Los archivos Q3_K_M y Q2_K se generaron con una imatrix calculada sobre texto de Wikipedia en turco, mientras que BF16, Q8_0 y Q4_K_M se produjeron sin imatrix. Las cuantizaciones se elaboraron con `convert_hf_to_gguf.py` (commit `5303dd9c7` de llama.cpp) y `llama-quantize`.

## Capacidades
- Generacion de texto y conversacion multiturno en turco, con plantilla de chat integrada.
- Razonamiento hibrido: modo con pensamiento previo (etiquetas think) y modo de respuesta directa.
- Razonamiento matematico con mejoras medidas en GSM8K-TR: 67,4% sin pensamiento y 74,0% con pensamiento, frente al 56,2% del modelo base.
- Sentido comun y comprension lectora en turco: ARC-TR 76,3% con pensamiento (71,3% sin pensamiento) y PIQA-TR 69,8% sin pensamiento.
- Integracion con llama.cpp y Ollama, incluida la exposicion de un servidor compatible con la API de OpenAI mediante `llama-server`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso
- Asistentes conversacionales en turco ejecutados localmente: con Q4_K_M (5,5 GB, unos 6 GB de memoria) el modelo corre en un portatil con Mac M4 a unos 19 tokens/s, sin conexion a internet.
- Atencion al cliente en turco: el modo de respuesta directa (`enable_thinking: false`) reduce latencia en conversaciones rutinarias, y la plantilla de chat incluida en los GGUF evita configuracion manual en Ollama o llama-server.
- Resolucion de problemas matematicos escolares en turco: el modo con pensamiento eleva GSM8K-TR al 74,0%, lo que lo hace util en tutoria o correccion automatica de ejercicios.
- Despliegue en infraestructura ligera: las cuantizaciones Q3_K_M (4,5 GB) y Q2_K (3,6 GB) permiten servir el modelo en equipos con 4-5 GB de memoria libre.
- Integracion en aplicaciones propias via API: `llama-server` expone una interfaz compatible con OpenAI en localhost:8080, facil de conectar con clientes existentes.
- Procesamiento de texto en turco fuera de linea en entornos con requisitos de privacidad, como analisis de documentos internos o prototipos de investigacion, al no requerir envio de datos a servicios externos.
- Evaluacion y comparacion de cuantizaciones: el repositorio publica perplexity por archivo (13,48 en Q8_0; 13,75 en Q4_K_M; 15,14 en Q2_K) y hashes SHA256, lo que facilita la validacion de descargas y la eleccion del compromiso calidad-memoria en produccion.

## Benchmarks y rendimiento

Resultados medidos con el archivo Q8_0 de este repositorio, en conjuntos de test completos en turco y decodificacion greedy:

| Test | Bilge-9B-Base | Instruct, sin pensamiento | Instruct, con pensamiento |
|---|---|---|---|
| GSM8K-TR (1314 preguntas) | 56,2% | 67,4% | 74,0% |
| ARC-TR (1167 preguntas) | 76,0% | 71,3% | 76,3% |
| PIQA-TR (1833 preguntas) | 69,7% | 69,8% | no disponible |

Perplexity medida sobre texto de Wikipedia en turco (menor es mejor):

| Cuantizacion | Perplexity |
|---|---|
| BF16 | no medida |
| Q8_0 | 13,48 |
| Q4_K_M | 13,75 |
| Q3_K_M | 14,00 |
| Q2_K | 15,14 |

## Requisitos de hardware

| Cuantizacion | Tamano en disco | Memoria estimada (RAM/VRAM) |
|---|---|---|
| BF16 | 18,1 GB | ~19 GB |
| Q8_0 | 9,6 GB | ~10,5 GB |
| Q4_K_M | 5,5 GB | ~6 GB |
| Q3_K_M | 4,5 GB | ~5 GB |
| Q2_K | 3,6 GB | ~4 GB |

- En GPU de consumo, Q4_K_M (~6 GB de memoria) cabe en tarjetas de 8 GB o superiores; Q8_0 (~10,5 GB) requiere 12 GB o mas; BF16 (~19 GB) queda fuera de la mayoria de GPU de consumo.
- Para servidores, Q8_0 y BF16 son viables en GPU de 24 GB o superiores (por ejemplo, serie A100/H100 o equivalentes), aunque la model card no ofrece recomendaciones especificas de GPU.
- En CPU, el modelo funciona via llama.cpp; el rendimiento reportado es de unos 19 tokens/s con Q4_K_M en un Apple M4 (sin detallar la configuracion exacta).
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`, version b13209 o superior) y Ollama (0.40.23 o superior, `ollama run semihbceylan/sbc-bilge-9b-instruct`).
- Latencia y throughput en otras plataformas no estan disponibles. Los ajustes recomendados (temperature 0,6; top_p 0,9; repeat-penalty 1,0) vienen prescritos en los archivos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (9B en turco). La unica referencia directa es el modelo base y el modelo instruct sin cuantizar del mismo autor:

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| SBC-Bilge-9B-Instruct-GGUF | 9.031.693.312 | GGUF (5 cuantizaciones) | bilge-community-1.0 | Hugging Face, 5765 descargas, 2 likes |
| SBC-Bilge-9B-Instruct | No disponible | No disponible (pesos originales) | bilge-community-1.0 | Hugging Face |
| Bilge-9B-Base | No disponible | No disponible | bilge-community-1.0 | Hugging Face (BILGEM-AI) |

## Limitaciones y advertencias
- Modelo afinado exclusivamente en turco: los datos de idiomas solo indican `tr`, por lo que el rendimiento en otros idiomas no esta documentado y no debe asumirse.
- La longitud de contexto no se especifica, lo que impide planificar tareas de contexto largo sin verificacion previa.
- En ARC-TR, el modo sin pensamiento (71,3%) rinde por debajo del modelo base (76,0%); el razonamiento previo es necesario para superar al base en esa tarea.
- La cuantizacion Q2_K presenta una perdida de calidad apreciable (perplexity 15,14 frente a 13,48 en Q8_0) y la propia model card la desaconseja salvo en dispositivos con poca memoria.
- Riesgo de alucinacion inherente a modelos generativos de 9B: no hay documentacion de mitigaciones ni de tasas de alucinacion medidas.
- Licencia `bilge-community-1.0` con Acceptable Use Policy adicional: las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en bilge.gov.tr/license antes de un despliegue en produccion.
- El autor indica explicitamente que es un trabajo comunitario sin afiliacion ni respaldo de TUBITAK, lo que implica ausencia de soporte oficial.
- Requiere versiones minimas de las herramientas: llama.cpp b13209 o posterior y Ollama 0.40.23 o posterior; versiones anteriores no soportan el modelo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo instruct original: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Demo en navegador (Space): https://huggingface.co/spaces/semihbceylan/SBC-Bilge-9B-Instruct
- Licencia: https://bilge.gov.tr/license
- Descarga de Ollama: https://ollama.com/download
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
