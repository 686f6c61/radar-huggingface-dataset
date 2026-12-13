# sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt

## Resumen

Qwen4-35B-A3B UD-Q4_K_XL Russian-Fix es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). El empaquetado lo publica el usuario sergei23090 y combina la cuantizacion dinamica UD-Q4_K_XL de Unsloth con una LoRA de rango 1 orientada a corregir la fuga de idioma en la salida en ruso, un problema documentado en esta familia de modelos. El resultado se distribuye para los motores de inferencia Basalt y Basalt-Ada, no para llama.cpp ni Ollama.

El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token (de ahi el sufijo A3B), lo que permite ejecutarlo en hardware de gama alta de consumo con cuantizacion de 4 bits. La ventana de contexto alcanza 1.048.576 tokens segun la model card. El pack anade un drafter DFlash 2 para decodificacion especulativa, vision mediante un proyector BF16 y una tabla n-gram (PLE) en BF16 de 40,96 GiB.

La relevancia de este pack es doble: por un lado demuestra el ecosistema de cuantizacion y empaquetado alternativo que ha surgido alrededor de Qwen4; por otro, documenta con mediciones reproducibles (benchmark langleak) la mejora en la pureza del ruso frente al modelo original y frente a adaptadores previos. Es un artefacto muy especializado, con un formato propietario y un consumo de disco elevado (203,2 GB de repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en el pack), con drafter DFlash 2 para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Base UD-Q4_K_XL (Unsloth dynamic quant); cabecera de salida Q6_K; tabla n-gram en BF16; KV cache fp16 o int8 |
| Idiomas soportados | Multilingue; correccion especifica para ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` version 2 (no es GGUF; solo Basalt y Basalt-Ada) |
| Tamano del pack | 63,1 GiB (67.752.516.736 bytes) |
| Vision | Proyector mmproj BF16, 0,84 GiB |
| Drafter | DFlash 2, 5 capas, bloque 8, ventana deslizante 2048 |
| SHA-256 | `fa432dcd35842bf44c76784fbab35dcba8ada6ce2a47fcb554227a9c2983d0c1` |
| Descargas | 136 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. El pack conserva la estructura `qwen4exp` y distribuye los pesos en secciones: `gguf` (40,68 GiB, tensores base mas tabla n-gram PLE en BF16), `experts` (19,92 GiB, expertos enrutados en Q4_K_XL), `dense` (0,75 GiB), `vision/mmproj` (0,84 GiB), `dflash2` (0,51 GiB) y `hc8` (0,34 GiB, copias int8 de hiperconexion). La mayor parte del tamano corresponde a la tabla n-gram de 40,96 GiB en BF16, que el motor lee desde SSD por defecto.

El proceso de conversion documentado en la seccion `meta` del pack incluye: dequantizacion de tensores leidos como BF16 (matrices de hiperconexion y SSM) de Q8_0 a BF16 con redondeo al par mas cercano; fusion de una LoRA de rango 1 (alpha 1) en `lm_head` derivada del detector de idioma `eu_cyrl` del adaptador multilingual-fix de LPFchan, con enmascaramiento especifico para ruso (penalizaciones de -5,5 a -4,0 para ingles intruso segun estilo de caso, -6,0 para CJK y -5,0 a -5,5 para otros alfabetos); sustitucion de la tabla PLE de IQ4_NL por la BF16 de ISTA-DASLab; e incorporacion del drafter DFlash 2 de RadixArk. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multilingue, con correccion especifica de la salida en ruso (eliminacion de palabras en ingles, empalmes de alfabetos y caracteres chinos).
- Generacion de codigo: los controles del benchmark incluyen 3/3 respuestas de codigo correctas sin degradacion por la LoRA.
- Traduccion: control de traduccion al ingles superado (6/6 en el benchmark).
- Tool calling / function calling: 6/6 llamadas a herramientas correctas en los controles.
- Vision: soporte de imagenes mediante el proyector mmproj BF16 de 0,84 GiB.
- Decodificacion especulativa con drafter DFlash 2 integrado (5 capas, bloque 8, ventana deslizante 2048).
- Modo thinking: la model card menciona que el benchmark se ejecuto con thinking desactivado, lo que implica que el modelo base dispone de esa capacidad.
- Preservacion de LaTeX, acronimos tecnicos y alfabeto cirilico sin alteraciones por la LoRA.
- Contexto largo de hasta 1.048.576 tokens.

## Casos de uso

- Generacion de contenido en ruso de calidad editorial: el pack elimina palabras en ingles intrusas y empalmes de alfabetos, por lo que es adecuado para redactar articulos, documentacion o respuestas de atencion al cliente en ruso sin fugas de idioma.
- Atencion al cliente multilingue con contexto largo: la ventana de 1.048.576 tokens permite mantener historiales de conversacion extensos y documentacion de producto en el mismo contexto, con salida en ruso limpia.
- Asistentes de codigo en produccion: los controles de codigo pasan 3/3 y el modelo soporta tool calling, lo que permite integrarlo en pipelines de CI/CD o en asistentes de IDE que necesiten ejecutar funciones.
- Traduccion tecnica y localizacion: el control de traduccion al ingles pasa 6/6 y la LoRA no toca LaTeX ni acronimos, lo que lo hace util para localizar documentacion tecnica y cientifica.
- Procesamiento de documentos con imagenes: el proyector de vision permite extraer y describir contenido de capturas, diagramas o PDFs escaneados en flujos de digitalizacion.
- Agentes multi-paso con herramientas: la combinacion de tool calling verificado y decodificacion especulativa (108,7 tok/s de mediana) permite desplegar agentes que encadenan llamadas a APIs con latencia razonable.
- Investigacion sobre fuga de idioma: el pack y su benchmark asociado sirven como referencia reproducible para estudiar tecnicas de correccion de idioma mediante LoRA de rango 1 en modelos MoE.

## Benchmarks y rendimiento

Resultados del benchmark langleak (2026-12-12) sobre el pack, con 36 peticiones (6 prompts principales en ruso mas 6 controles, 3 semillas cada una), temperatura 0,7, top_p 0,8, top_k 20, thinking off:

| Metrica | Resultado |
|---|---|
| Respuestas con fuga (18 respuestas juzgadas) | 1 / 18 (5,6%) |
| Elementos de fuga por 1000 palabras | 0,3 |
| Caracteres CJK, empalmes de alfabeto, idioma incorrecto, respuestas truncadas | 0 |
| Controles superados | 18 / 18 (codigo 3/3, idioma 6/6, nombres 3/3, herramientas 6/6) |
| Velocidad mediana (respuestas de 100+ tokens) | 108,7 tok/s |

Comparativa publicada en el mismo benchmark (columna ru, 36 respuestas por idioma, llama.cpp):

| Variante | Respuestas con fuga en ruso |
|---|---|
| Stock (Qwen4-35B-A3B) | 24 / 36 (66,7%) |
| LPFchan v3.2 (merge reemplazado) | 29 / 36 (80,6%) |
| baguvics adapter v1.0 | 9 / 36 (25,0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 63,1 GiB en disco; con KV cache en int8 (recomendado) y lectura de la tabla n-gram desde SSD, la VRAM necesaria se reduce respecto a cargar todo en memoria, pero no se especifica una cifra exacta en la informacion disponible.
- GPU recomendadas: el drafter DFlash 2 esta pensado para usarse en una sola tarjeta; por el tamano del pack se requieren GPU de datacenter como A100 (80 GB) o H100, o configuraciones multi-GPU.
- GPU de consumo: no cabe en tarjetas consumer tipicas de 24 GB (RTX 4090) con el pack completo; la lectura de la tabla n-gram desde SSD mitiga el uso de RAM pero no reduce el resto de secciones.
- Opciones de despliegue: exclusivamente Basalt y Basalt-Ada. llama.cpp, Ollama y LM Studio no pueden leer el formato `.basalt`.
- Latencia y throughput: mediana de 108,7 tok/s en respuestas de 100+ tokens medida en un servidor Basalt-Ada con este pack.
- Almacenamiento: el repositorio ocupa 203,2 GB; el archivo del pack son 63,1 GiB, mas espacio para la tabla n-gram leida desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B Russian-Fix) | 35B totales / 3B activos | 1.048.576 | `.basalt` | Apache-2.0 | Fuga en ruso 5,6%; solo Basalt |
| Qwen4-35B-A3B stock | 35B totales / 3B activos | 1.048.576 | GGUF y otros | Apache-2.0 | Fuga en ruso 66,7%; compatible con llama.cpp |
| Qwen4-35B-A3B + baguvics adapter v1.0 | 35B totales / 3B activos | 1.048.576 | GGUF | Apache-2.0 | Fuga en ruso 25,0%; compatible con llama.cpp |
| Qwen4-35B-A3B + LPFchan v3.2 | 35B totales / 3B activos | 1.048.576 | GGUF | Apache-2.0 | Fuga en ruso 80,6%; merge reemplazado por este pack |

## Limitaciones y advertencias

- Formato propietario: el pack solo carga en Basalt y Basalt-Ada; no es compatible con llama.cpp, Ollama ni LM Studio, lo que limita su portabilidad.
- Tamano elevado: 63,1 GiB de pack y 203,2 GB de repositorio, con una tabla n-gram de 40,96 GiB que conviene leer desde SSD.
- Fuga residual: aunque baja (5,6%), persiste al menos un caso documentado de palabra en ingles sin traducir en una respuesta en ruso («blackout»).
- La LoRA de rango 1 se aplica solo a `lm_head`; no corrige sesgos ni comportamientos del resto del modelo.
- Un redondeo adicional en la cabecera de salida (dequantizacion Q6_K, fusion en float32 y recuantizacion a Q6_K) introduce un error de redondeo extra.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; aplican los riesgos habituales del modelo base.
- Idiomas: la correccion esta orientada al ruso; el resto de idiomas mantiene el comportamiento del modelo base, sin garantias especificas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento del pack en produccion.
- El benchmark se ejecuto con thinking desactivado; el rendimiento con thinking activo no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Benchmark langleak: https://github.com/baguvics/langleak-bench
- Resultados langleak para Qwen4-35B-A3B: https://github.com/baguvics/langleak-bench/tree/main/results/qwen4-35b-a3b
- Issue de QwenLM sobre fuga de idioma: https://github.com/QwenLM/Qwen4/issues/15
