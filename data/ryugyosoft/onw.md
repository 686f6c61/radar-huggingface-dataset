# ryugyosoft/onw

## Resumen

onw (del japones "俺のNPUがこんなに動くわけない", "mi NPU no puede funcionar tan bien") es un motor de inferencia de codigo abierto desarrollado por ryugyosoft que permite ejecutar modelos de lenguaje grandes directamente sobre la NPU integrada de los procesadores Intel Core Ultra. El repositorio en Hugging Face actua como distribuidor del motor, no como un unico modelo: incluye scripts de instalacion para Windows y Ubuntu, una interfaz grafica de servidor y chat, y un catalogo de mas de una docena de modelos preconvertidos y cuantizados especificamente para la NPU.

El proyecto es relevante porque resuelve un cuello de botella practico: la mayoria de los runtimes de inferencia en local no aprovechan la NPU de Intel. onw distribuye una version modificada de OpenVINO cuyo plugin y compilador de NPU se han adaptado para ejecutar pesos de 2 bits y para evitar mantener las tablas de pesos en el grafo, lo que reduce el uso de memoria de la NPU en un modelo 27B de 2 bits de 13,8 GB a 8,7 GB.

El catalogo abarca modelos MoE y densos de entre 4B y 35B de parametros, con cuantizaciones INT4, INT8, NF4 y 2 bits, y soporte para entradas de texto, imagen y video segun el modelo. El repositorio principal ocupa 1,0 GB (el motor), mientras que los pesos de cada modelo se distribuyen en repositorios separados del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre OpenVINO modificado (plugin y compilador de NPU); el catalogo incluye modelos MoE, densos y mixtos Mamba-2/atencion |
| Parametros totales | 1,0 GB de motor; modelos de 4B a 35B en el catalogo (no aplica al motor) |
| Parametros activos | No disponible (depende del modelo ejecutado; por ejemplo 35B-A3B o 15B-A2.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4, INT8, NF4 y pesos de 2 bits (ternarios) |
| Idiomas soportados | Japones (ja) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (IR), con preparacion especifica para NPU en el primer arranque |

## Arquitectura y entrenamiento

onw no es un modelo entrenado, sino un motor de inferencia. Su arquitectura se apoya en la biblioteca OpenVINO, pero integra modificaciones propias en el plugin de NPU y en el compilador para dos propositos concretos: ejecutar correctamente operaciones con pesos de 2 bits y eliminar las tablas de pesos del grafo. Segun la model card, esto ultimo reduce el consumo de memoria NPU de un modelo ternario de 27B de 13,8 GB a 8,7 GB.

El catalogo incluye familiares de arquitecturas diversas: MoE con decodificacion especulativa de tipo MTP, DFlash 2, DSpark y EAGLE-3; modelos densos de 30B; y un modelo hibrido de NVIDIA que combina Mamba-2 con atencion, ademas de modelos con modalidad de vision y video. La model card no documenta datos de entrenamiento, proceso de RLHF o DPO, ni innovaciones de entrenamiento: solo describe optimizaciones de inferencia y cuantizacion.

## Capacidades

- Ejecucion de LLM sobre la NPU integrada de procesadores Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake).
- Catalogo amplio de modelos: Qwen4-35B-A3B, Qwen3.6-35B-A3B y su variante REAP-18B, Inkling 2 Mini, Cascade-3 30B-A3B, MiniCPM5 15B-A2.5B, Muse Glimmer 1.5 30B, gpt-oss-20b, LLM-jp 4.1/4.2, Ternary Bonsai 2 y 2.5.
- Soporte de modalidades de vision y video en varios modelos (Qwen4, Qwen3.6, Ternary Bonsai, Cascade).
- Soporte de razonamiento tipo "thinking" en LLM-jp 4.1/4.2 y otros modelos.
- Soporte de llamadas a herramientas (tool calling) en MiniCPM5 15B-A2B y otros modelos segun la documentacion del proyecto.
- Decodificacion especulativa mediante MTP, DFlash 2, DSpark y EAGLE-3 para mejorar el throughput.
- Interfaz grafica de servidor y cliente de chat accesible desde el navegador.
- Instalacion en una sola linea en Windows (PowerShell) y Ubuntu (bash).
- Ahorro energetico al usar la NPU en lugar de la GPU, con ventilacion reducida.

## Casos de uso

- Asistentes locales en portatiles Core Ultra: ejecutar un modelo de 8B a 17-28 tok/s de generacion con unos 6,5-9 GB de memoria, habilitando chat privado sin nube en un portatil de consumo.
- Razonamiento con modelos de 35B en equipos ligeros: Qwen4-35B-A3B en Panther Lake alcanza 14-17 tok/s generando con unos 23-26 GB de memoria, lo que permite tareas de analisis complejo sin GPU dedicada.
- Contenido multimodal desde portatil: modelos con entrada de imagen y video (Qwen4-35B-A3B, Qwen3.6-35B-A3B, Ternary Bonsai 2, Cascade-3) permiten descripcion de imagenes y analisis de video en local.
- Desarrollo de codigo asistido con tool calling: MiniCPM5 15B-A2.5B y otros modelos registrados ofrecen llamadas a herramientas, integrables en asistentes de programacion con 23-57 tok/s de generacion.
- Procesos en japones e ingles: LLM-jp 4.1/4.2 y los modelos del catalogo cubren japones e ingles, utiles en procesamiento documental y atencion en estos idiomas.
- Inferencia de bajo consumo en produccion ligera: Cascade-3 30B-A3B (25 tok/s en Panther Lake) y gpt-oss-20b (9 tok/s en Arrow Lake) sirven para servicios de chat o resumen con carga moderada, sin recurrir a GPU.
- Experimentacion con cuantizacion de 2 bits: Ternary Bonsai 2.5 27B y 2 9B permiten evaluar modelos ternarios en hardware de consumo con 11 y 3,5 GB de memoria respectivamente.

## Benchmarks y rendimiento

| Modelo / modo | Generacion (tok/s) | Prompt (tok/s) | Memoria |
|---|---|---|---|
| Qwen4-35B-A3B NF4 (Panther Lake) | 14-17 | ~1.070 (2K) | 23-26 GB |
| Ternary Bonsai 2.5 27B (2 bits) | ~5 | ~75 (0,8K) | ~11 GB |
| Inkling 2 Mini NF4 | 16-26 | ~170 (4K) | ~15 GB |
| Cascade-3 30B-A3B NF4 | ~25 | 730-740 (2K) | ~18 GB |
| MiniCPM5 15B-A2.5B NF4 | 23-57 | ~1.360 (1K) | ~9 GB |
| Muse Glimmer 1.5 30B NF4 | 7-28 | ~410 (1K) | ~18 GB |
| LLM-jp 4.2 8B NF4 | 17-28 | ~320 (2,5K) | ~6,5 GB |
| Qwen4-35B-A3B INT4 (Arrow Lake) | 5,4 | No disponible | ~23 GB |
| Ternary Bonsai 2 9B (2 bits) | 14,5 | No disponible | ~3,5 GB |
| Ternary Bonsai 2 4B (2 bits) | 26-30 | No disponible | No disponible |

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); las cifras anteriores corresponden a mediciones de throughput y memoria. Por tanto, no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: PC con Intel Core Ultra y NPU (series 1 y 2: Meteor Lake, Arrow Lake, Lunar Lake; serie 3: Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o superior; en Ubuntu se requiere el driver `linux-npu-driver` de Intel version 1.38 o posterior.
- VRAM/RAM: no hay VRAM de GPU; el consumo es de memoria compartida. La model card indica aproximadamente 6,5 GB (LLM-jp 4.2 8B) hasta 23-26 GB (Qwen4-35B-A3B) segun el modelo.
- Espacio en disco: unos 1 GB de motor mas entre 2 y 31 GB para los modelos.
- GPU: no aplica, el proyecto esta orientado a la NPU de Intel.
- GPU de consumo: no es un requisito de este proyecto ejecutar en GPU; el objetivo es funcionar sin GPU dedicada.
- Despliegue: instalador de una linea para Windows y Ubuntu, ventana de servidor, cliente de chat web y pesos OpenVINO en repositorios Hermes del autor.
- Latencia y throughput: consultar la tabla de benchmarks; la primera carga del modelo en la NPU tarda entre minutos y unos 30 minutos.
- Modelo de referencia de las mediciones: Panther Lake (Core Ultra X7 358H, 64 GB de RAM) y Arrow Lake.

## Comparativa con modelos similares

| Aspecto | onw | llama.cpp | Ollama |
|---|---|---|---|
| Objetivo | LLM en NPU de Intel | Inferencia CPU/GPU universal | Inferencia simplificada CPU/GPU |
| Aceleracion NPU Intel | Si, mediante OpenVINO modificado | No disponible | No disponible |
| Modelos en el paquete | Mas de 12 preconvertidos | Amplio catalogo GGUF | Amplio catalogo GGUF |
| Cuantizacion 2 bits | Si, con optimizacion de memoria NPU | Si (Q2), sin optimizacion NPU | Si (Q2), sin optimizacion NPU |
| Modalidades | Texto, imagen y video segun modelo | Texto y vision segun modelo | Texto y vision segun modelo |
| Idiomas | Japones e ingles | Multilingue segun modelo | Multilingue segun modelo |
| Licencia | Apache 2.0 | MIT | MIT |
| Disponibilidad | Hugging Face del autor | GitHub y PyPI | GitHub y Ollama.com |

## Limitaciones y advertencias

- Requiere si o si una NPU de Intel Core Ultra; no funciona en AMD, Apple Silicon ni GPU dedicadas, segun la documentacion del proyecto.
- El primer arranque exige una preparacion para NPU que puede tardar entre unos minutos y 30 minutos.
- La cuantizacion (INT4, INT8, NF4 y 2 bits) degrada la calidad respecto del modelo original; el impacto no esta documentado en la model card.
- Los idiomas soportados oficialmente son japones e ingles; el comportamiento en castellano no esta verificado.
- No hay datos de benchmarks estandar, por lo que no se puede comparar la calidad de respuesta con modelos de referencia.
- El rendimiento depende fuertemente del modelo y del chip: por ejemplo, un modelo 35B en Arrow Lake genera 5,4 tok/s, lejos de los 14-17 tok/s en Panther Lake.
- Existen archivos marcados como KNOWN_ISSUES.md y CHANGELOG.md en el repositorio, pero su contenido no esta incluido en la informacion disponible.
- No se documenta el uso comercial ni restricciones especificas mas alla de la licencia Apache 2.0; los modelos subyacentes pueden tener sus propias licencias.
- El proyecto tiene pocas descargas (96) y 4 likes, y la documentacion principal esta en japones; el soporte comunitario es limitado.
- La instalacion ejecuta scripts remotos via `iex` o `curl | bash`; conviene revisar `install.ps1`, `install.sh` y las dependencias antes de usarlos en entornos gestionados.

## Enlaces

- Repositorio principal: https://huggingface.co/ryugyosoft/onw
- Modelo Qwen4-35B-A3B NF4: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- Modelo Qwen4-35B-A3B INT4: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Modelo Ternary Bonsai 2.5 27B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onw
- Modelo Ternary Bonsai 2 9B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-9B-onw
- Modelo Inkling 2 Mini NF4: https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw
- Modelo Cascade-3 30B-A3B NF4: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw
- Modelo MiniCPM5 15B-A2.5B NF4: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw
- Modelo Muse Glimmer 1.5 30B NF4: https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw
- Modelo LLM-jp 4.2 8B NF4: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw
- Driver NPU Linux de Intel: https://github.com/intel/linux-npu-driver
- Documentacion interna referenciada: README_en.md, MANUAL.md, DETAILS.md, KNOWN_ISSUES.md, CHANGELOG.md, TECHNICAL.md (en el propio repositorio)
