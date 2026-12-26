# runmyai/Qwen4-35B-A3B-TokenWing

## Resumen

Qwen4-35B-A3B-TokenWing es una distribucion cuantizada del modelo Qwen4 35B A3B de Alibaba, adaptada por runmyai para su motor de inferencia TokenWing. El modelo base es un transformer MoE de 35.000 millones de parametros totales (56,4 GB en pesos completos segun metadatos del Hub) con solo 3.000 millones de parametros activos por token, y una ventana de contexto de hasta 1 millon de tokens. Acepta entradas multimodales de texto e imagen mediante el proyector de vision en BF16.

La relevancia de esta variante radica en su estrategia de despliegue: TokenWing predice que expertos MoE se necesitaran para cada token y los transfiere desde una SSD NVMe a memoria RAM justo antes de usarlos, de modo que el modelo no necesita residir completo en RAM ni VRAM. El autor indica que 16 GB de RAM son suficientes para inferencia util en un PC sin tarjeta grafica, con requisitos de NVMe PCIe 3.0 o superior y Windows o Linux.

El repositorio ocupa 37,1 GB y se distribuye en dos ficheros GGUF (pesos en cuantizacion UD-Q4_K_XL con el layout del primer fichero modificado para lectura directa de expertos desde SSD, mas la tabla de n-gramas del modelo), el proyector de vision y ficheros de datos propios de TokenWing. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); tamano de expertos no disponible |
| Parametros totales | 35B (56.376.690.560 en metadatos de pesos completos del Hub) |
| Parametros activos | 3B por token (segun la model card) |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (pesos), mmproj en BF16 (vision), KV cache soportada en q8_0 segun el ejemplo de uso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos ficheros (dividido como -00001-of-00002), mas fichero mmproj GGUF para vision y ficheros JSON de datos de TokenWing |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE compuesto por multiples expertos pequenos, de los cuales solo unos pocos se activan por token (3B activos frente a 35B totales). La distribucion de esta ficha no modifica los pesos de la cuantizacion de Unsloth: cambia el layout del primer fichero GGUF para permitir la lectura directa de los expertos desde la SSD y anade la tabla de n-gramas del modelo en el segundo fichero y los datos auxiliares de TokenWing (lista de VRAM, semilla de uso y orden de capas).

El autor no documenta datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. La innovacion tecnica destacable no esta en el entrenamiento sino en el sistema de ejecucion: TokenWing anticipa los expertos que se usaran a continuacion y los transmite desde almacenamiento a memoria justo antes de necesitarlos, con opciones como `--moe-stream model` y `--moe-stream-elastic`. El modelo admite entrada multimodal de texto e imagen mediante un proyector de vision BF16 que se puede cargar bajo demanda (`--mmproj-on-demand`).

## Capacidades

- Generacion de texto conversacional y razonamiento en contextos largos, con ventana de hasta 1M de tokens.
- Comprension de imagenes mediante el proyector de vision integrado (pipeline `image-text-to-text`).
- API compatible con OpenAI a traves del servidor de TokenWing (`llama-server`).
- Ejecucion offline, local y sin dependencia de GPU.
- Los tag de Hugging Face indican compatibilidad con endpoints (`endpoints_compatible`), pero no se detalla la implementacion.
- Soporte de tool calling, agentes y modo de pensamiento: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional local sin GPU: el modelo se ejecuta integramente en un PC con 16 GB de RAM y SSD NVMe usando TokenWing, lo que permite uso privado y offline para tareas de chat y consulta sobre documentos largos.
- Analisis de documentos extensos: con ventana de 1M de tokens y soporte de streaming de expertos desde SSD, es adecuado para preguntas y resumenes sobre repositorios, informes o transcripciones de gran longitud sin dividir el contexto.
- Procesamiento de capturas de pantalla y documentos escaneados: la entrada image-text-to-text permite extraer informacion de imagenes y combinarla con texto en una misma conversacion.
- Integracion con aplicaciones existentes mediante API compatible con OpenAI: cualquier cliente desarrollado para la API de OpenAI puede apuntar a `http://localhost:8080` del servidor local.
- Prototipado de prototipos en entornos sin GPU: equipos de desarrollo que quieran evaluar un modelo MoE de 35B en estaciones de trabajo modestas pueden usar esta distribucion evitando inferencia en la nube.
- Despliegue privado en entornos con restricciones de conectividad: al ser offline y con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del equipo.
- Experimentacion con decodificacion MoE en SSD: investigadores que quieran estudiar el rendimiento de la carga selectiva de expertos con las opciones `--moe-stream` de TokenWing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima recomendada por el autor: 16 GB; con menos memoria el modelo sigue funcionando, pero mas lento.
- Almacenamiento: SSD NVMe en PCIe 3.0 o superior; el repositorio ocupa 37,1 GB.
- GPU: no necesaria. El ejemplo de uso para PC sin GPU incluye `--device none` y omite `--moe-stream-vram-experts-file`.
- GPU opcional: el fichero `Qwen4-35B-A3B-UD-Q4_K_XL.vram-experts.json` permite mantener expertos en VRAM, pero no se especifica el modelo ni la cantidad de VRAM requerida.
- Sistemas operativos soportados: Windows y Linux.
- Motor de despliegue: TokenWing (binario `llama-server` derivado de llama.cpp) y la aplicacion Run My AI; tambien expone API compatible con OpenAI. Compatibilidad con vLLM, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles; el autor solo cualifica el rendimiento como "usable" a partir de 16 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-TokenWing (esta ficha) | 35B totales, 3B activos | Hasta 1M tokens | Apache 2.0 | GGUF preparado para TokenWing, 37,1 GB |
| Qwen4-35B-A3B (modelo base, Alibaba) | 35B totales, 3B activos | Hasta 1M tokens | Apache 2.0 | Pesos originales del autor (disponible en el Hub) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | Hasta 1M tokens | Apache 2.0 (heredada) | GGUF en cuantizaciones UD (incluye UD-Q4_K_XL) |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; no hay datos sobre alineacion o sesgos demograficos.
- Riesgo de alucinacion no cuantificado por el autor; como todo modelo generativo, requiere validacion en produccion.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Rendimiento dependiente del almacenamiento: la estrategia de streaming exige SSD NVMe PCIe 3.0 o superior; discos mas lentos degradaran la latencia.
- Consumo de RAM y velocidad: 16 GB es el minimo sugerido; el autor advierte que con menos memoria la inferencia es mas lenta.
- La cuantizacion UD-Q4_K_XL introduce perdida de precision respecto a los pesos originales; no hay evaluaciones publicadas del impacto.
- Compatibilidad de licencia: Apache 2.0 permite uso comercial, pero la model card remite a los terminos de uso de runmyai.org para el software TokenWing; los terminos de los modelos de Qwen aplican al modelo base.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento, por lo que no se deben asumir estas capacidades en produccion sin verificar.
- La distribucion esta optimizada para TokenWing; los ficheros GGUF tienen un layout modificado, por lo que su carga directa en otros motores GGUF no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/runmyai/Qwen4-35B-A3B-TokenWing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor TokenWing (repositorio): https://github.com/runmyai/tokenwing
- Releases de TokenWing: https://github.com/runmyai/tokenwing/releases/latest
- Guia de inicio: https://github.com/runmyai/tokenwing/blob/main/docs/getting-started.md
- Aplicacion Run My AI (descarga): https://runmyai.org/download
- Aplicacion Run My AI (repositorio): https://github.com/runmyai/run-my-ai
- Web del proyecto: https://runmyai.org
- Explicacion tecnica: https://runmyai.org/developers
- Terminos de uso: https://runmyai.org/terms
- Testimonios: https://runmyai.org/what-people-say
- Discord: https://runmyai.org/discord
