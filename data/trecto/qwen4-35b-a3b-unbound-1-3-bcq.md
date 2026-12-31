# Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ

## Resumen
Qwen4-35B-A3B-Unbound-1.3-BCQ es una cuantizacion en formato BCQ v3.0 de la variante sin censura `nokeepai/Qwen4-35B-A3B-Unbound` (v1.3), un fine-tune de Qwen4-35B-A3B desarrollado por Trecto. El paquete esta pensado para ejecutarse exclusivamente en el runtime PreonStar (`p36`) sobre GPU AMD BC-250 con soporte Vulkan, y prioriza la eficiencia de memoria: ocupa 11,80 GiB residentes gracias a una combinacion de cuantizacion agresiva de expertos MoE, cabezal de salida con filas "calientes" en 8 bits y "frias" en NF4, y una tabla PLE mapeada en memoria del host.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B y las capacidades del fine-tune Unbound, que elimina las capas de seguridad del modelo base y reentrena los cabezales MTP y `lm_head` (con una correccion multilingue notable: 22,5 % de diferencia relativa). Es relevante porque demuestra cuantizacion extrema con degradacion medible y muy contenida frente al profesor BF16: KL de 0,0513 y acuerdo top-1 del 93,87 % sobre 47.398 tokens de evaluacion, con velocidades de decodificacion de 96,5–96,8 t/s (sin MTP) y 146,5–148,4 t/s (con decodificacion especulativa) en una BC-250.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda Qwen4-35B-A3B: 40 capas, 256 expertos enrutados por capa) con atencion y proyecciones GatedDeltaNet; cabezal MTP para decodificacion especulativa |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre del modelo indica 35B-A3B heredados del base |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | ~128K seguros en BC-250 de 16 GB con cuantizacion Q8/Q4; ~180K seguros con Q4/Q4 y MTP desactivado |
| Tipos de cuantizacion | BCQ v3.0 nativo (no GGUF): expertos y trunk cuantizados, cabezal con 58.969 filas en `q8r` y 189.351 en `nf4b`, PLE ngram opcional en Q8_0 (20,27 GiB mmap en host); vision en q6r (338 MiB) o q8r (444 MiB) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingue |
| Licencia | apache-2.0 (con NOTICE de nokeep; aplican sus terminos de atribucion) |
| Formato de pesos | BCQ v3.0: `experts/` por capa en safetensors, `ple/` (tabla mmap), `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`; mmproj de vision en safetensors (`vision/mmproj-Qwen4-35B-A3B-q6r.safetensors` o `q8r`) |

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen4-35B-A3B: un transformer con mezcla de expertos de 256 expertos enrutados por capa a lo largo de 40 capas, proyecciones de atencion q/k/v/o, proyecciones de entrada/salida GatedDeltaNet, un experto compartido y un cabezal MTP para decodificacion especulativa. La cuantizacion BCQ v3.0 reparte la precision de forma no uniforme: un cabezal "bucketed" mantiene 58.969 filas calientes en `q8r` (21.446 filas que concentran el 99,5 % de la masa eval6 del Unbound mas 37.523 filas para el 99,5 % de la masa en un set de calibracion de Wikipedia en 20 idiomas) y envia 189.351 filas frias a `nf4b`. La tabla PLE se mapea en memoria del host en formato Q8_0.

El fine-tune Unbound redondeo todos sus componentes respecto a Qwen/Qwen4-35B-A3B: los 256 expertos enrutados x 40 capas (gate_up 0,7 %, down 3,8 % de diferencia relativa maxima), las proyecciones de atencion y GatedDeltaNet y el experto compartido (hasta 3,9 %), `lm_head` (22,5 %, correspondiente a una correccion multilingue de nokeep), el cabezal MTP completo (31 tensores, hasta 34 %) y `embed_tokens`, routers y PLE. El cabezal MTP reentrenado hace que la decodificacion especulativa conserve casi toda su ganancia (solo −5 % frente al base). No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La evaluacion publicada compara contra el profesor BF16 del propio Unbound (top-4096, sin cuantizacion KV en runtime).

## Capacidades
- Generacion de texto y conversacion multi-turno en contexto largo (hasta ~128K seguros en 16 GB).
- Razonamiento y resolucion de problemas matematicos: la evaluacion incluye un dominio `math` con PPL 1,808 y acuerdo top-1 del 95,66 %.
- Generacion y edicion de codigo en contextos agente (`agentic_code`, PPL 2,367, top-1 93,75 %).
- Uso de herramientas y function calling (`tools`, el dominio con mejor fidelidad frente al profesor: KL 0,0200).
- Razonamiento de varios pasos y comportamiento entre agentes, implicito en el dominio agentic_code.
- Capacidades multimodales de imagen a texto mediante el mmproj de vision (q6r o q8r), compartido entre todos los repos BCQ/BCQ-M de Qwen4.
- Multilingue real en en, zh, pt, es, ja, ko, ru y ar; el cabezal bucketizado pierde algo mas de precision en zh y ko (KL 0,0049 y 0,0078 frente a 0,0016–0,0025 en el resto).
- Modo de pensamiento y decodificacion especulativa con cabezal MTP (hasta 148 t/s con draft 5 y margen 1,0).
- Comportamiento sin censura: sigue instrucciones dañinas que el Qwen4 stock rechaza y no incorpora capa de seguridad.

## Casos de uso
- Orquestacion de agentes con herramientas en equipos con BC-250: el modelo mantiene una fidelidad muy alta respecto al profesor en el dominio `tools` (KL 0,0200, top-1 97,44 %) y soporta function calling, lo que permite arrancar agentes multi-paso con 11,80 GiB residentes y 128K de contexto en una unica GPU de bajo coste.
- Asistentes de codigo agente en local: el dominio `agentic_code` (95,66 % top-1 frente al profesor en `math` y PPL 2,367 en codigo) junto con el runtime `p36-server` permite servir un modelo MoE de codigo con 96,5–148 t/s de decodificacion en Vulkan, sin depender de CUDA ni de APIs externas.
- Analisis de imagenes con texto en pipelines locales: cargando el mmproj q6r (338 MiB, ~2 veces mas rapido de codificar que el GGUF de 586 MiB) se puede hacer image-to-text en la misma BC-250 sin duplicar pesos, reutilizando el mmproj entre todos los repos Qwen4 BCQ.
- Investigacion sobre cuantizacion de MoE: el pack incluye scripts y metricas reproducibles (`bcq_eval6.py`, `gguf-tools/bcq_pack_head_bucket.py`), lo que sirve para estudiar el impacto de la precision bucketizada por fila en el cabezal y el equilibrio entre tamaño y KL.
- Servicios multilingues de mediate una moda (pt, es, ja, ko, ru, ar) con memoria limitada: la traduccion de un solo pack `ple/*` entre releases permite hardlinkear la tabla PLE y desplegar varias variantes Qwen4 BCQ sin duplicar los 20,27 GiB de la tabla.
- Redaccion de contenido sin restricciones editoriales: el fine-tune Unbound retira las negativas del Qwen4 stock, por lo que encaja en flujos internos de redaccion creativa o analisis de contenido sensible donde se aplica moderacion propia en lugar de la del modelo.
- Servidores de larga conversacion: ~180K de contexto seguros con Q4/Q4 y MTP desactivado permiten atender hilos extensos en un solo modelo y una sola GPU, con un coste de memoria de 11,80 GiB fijos.

## Benchmarks y rendimiento
Evaluacion eval6 en tokens de turno del asistente contra el profesor BF16 de Unbound (top-4096, evaluador torch `bcq_eval6.py`, sin cuantizacion KV en runtime):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens del asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

Referencia: la misma receta sobre Qwen4-35B-A3B base arroja KL 0,0671 y acuerdo top-1 del 92,79 % frente a su profesor, de modo que Unbound se mantiene mas cerca de su profesor que el base.

Impacto del cabezal bucketizado (KL frente al mismo pack con el cabezal completo en `q8r`, p36, Wikipedia en held-out):

| pt | es | zh | ja | ru | ar | ko | Todos |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 (top-1 98,87 %) |

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 3 repeticiones intercaladas):

| Decodificacion | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP desactivado | 96,4–96,8 t/s | 96,5–96,8 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 153,3–155,3 t/s | 146,5–148,4 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- GPU recomendada: AMD BC-250 con 16 GB y soporte Vulkan; es el objetivo de diseno del formato BCQ v3.0.
- Memoria residente: 11,80 GiB en la BC-250, lo que deja margen para el contexto (128K con Q8/Q4; 180K con Q4/Q4 y MTP desactivado).
- PLE: la tabla `ple_ngram_q8_0.gguf` opcional ocupa 20,27 GiB mapeados en memoria del host, no en VRAM; el repo completo suma 47,4 GB.
- Vision: 338 MiB (q6r) o 444 MiB (q8r) adicionales en mmproj; el mmproj GGUF tambien es compatible.
- Despliegue: exclusivamente en PreonStar (`p36`), compilado desde `github.com/Trecto34/PreonStar`; hace falta el commit `4882b3d` o posterior para el cabezal bucketizado y `9c7d94e` o posterior para PLE en Q8_0. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF.
- Rendimiento: 96,5–96,8 t/s sin MTP y 146,5–148,4 t/s con `--mtp-draft 5 --mtp-margin 1.0` en BC-250 (2K de contexto). No hay datos de latencia de prefill ni de throughput fuera de la BC-250.
- Servidor: `./p36-server --vulkan -m <dir> -c 65536 --mtp-draft 5 --mtp-margin 1.0 --host 127.0.0.1 --port 8080`; con vision, `P36_VISION_KEEP_CACHE=1` y `--vision <mmproj>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.3-BCQ (este) | 35B-A3B (20.480.458.752 pesos en Hub) | ~128K seguros (16 GB BC-250) | KL 0,0513, top-1 93,87 % vs su profesor BF16; 96,5–148 t/s en BC-250 | apache-2.0 | Hugging Face, solo runtime PreonStar |
| Qwen4-35B-A3B-BCQ v3.0 (base) | 35B-A3B | ~128K seguros | KL 0,0671, top-1 92,79 % vs su profesor; 96,4–155,3 t/s en BC-250 | apache-2.0 | Hugging Face, solo PreonStar |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | Modelo de referencia; sin cuantizar | no disponible | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B-A3B | no disponible | Profesor de esta cuantizacion; sin censura | no disponible | Hugging Face, nokeep.ai |

No se han facilitado datos de modelos comparables de terceros de la categoria (por ejemplo, otras cuantizaciones GGUF de Qwen4-35B-A3B), por lo que no se incluyen cifras.

## Limitaciones y advertencias
- Riesgo de seguridad: el modelo sigue instrucciones daninas que Qwen4-35B-A3B rechaza y no incorpora ninguna capa de seguridad; no debe exponerse a usuarios finales sin moderacion propia.
- Formato propietario: BCQ v3.0 no es GGUF y solo se ejecuta en PreonStar (`p36`); no hay ruta de despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Versiones minimas de runtime: `4882b3d`+ para el cabezal bucketizado y `9c7d94e`+ para PLE en Q8_0; una compilacion antigua produce resultados incorrectos o no carga el pack.
- Perdida de precision en el cabezal: el bucketizado penaliza especialmente zh y ko (KL 0,0049 y 0,0078); si se necesita un corte multilingue del 99,9 % hay que reempaquetar el cabezal con `bcq_pack_head_bucket.py` y un `--extra-hot` mayor (unas 26K filas mas en 8 bits, unos +26 MiB).
- Sin evaluacion directa en `p36` para este pack: los numeros eval6 proceden del evaluador torch; en los packs base y ThinkingCap la diferencia con `p36` es de +-6 %.
- Memoria del host: la tabla PLE Q8_0 ocupa 20,27 GiB de mmap; sin suficiente RAM del sistema la ejecucion puede sufrir paginacion.
- Contexto: las cifras de 128K y 180K son "seguros" en BC-250 de 16 GB y dependen de la mezcla de cuantizacion; no hay datos de rendimiento a esas longitudes.
- Datos de entrenamiento no disponibles: se desconoce el volumen de tokens, la composicion del dataset y si hubo RLHF o DPO en el fine-tune Unbound.
- Licencia: apache-2.0 sobre el pack, pero aplican los terminos de atribucion del NOTICE de nokeep y la licencia del Qwen4 base no figura en la informacion disponible.
- Alucinacion: no se aportan medidas de tasas de alucinacion; el KL de 0,0714 en `chat` indica la mayor desviacion frente al profesor y conviene evaluar antes de ponerlo en produccion en ese dominio.
- Descarga: 399 descargas y 0 likes en el Hub; el pack es reciente (creado el 11 de diciembre de 2026) y su soporte depende de un unico maintainer.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Runtime PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Repositorio de Qwen4-35B-A3B (referencia): https://huggingface.co/Qwen/Qwen4-35B-A3B
