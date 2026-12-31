# ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4

## Resumen

Volta 12X AmPLIfy DeepSeek-V4.1-Flash-1214 es un empaquetado de cuantizacion y despliegue del checkpoint DeepSeek-V4.1-Flash-1214 (arquitectura MoE de DeepSeek), publicado por el usuario ProprietaryLegal / PLI Labs (Nick Mermiges) el 25 de diciembre de 2026. No es un modelo entrenado desde cero: es una conversion del checkpoint base a un formato propio (NVFP4/MXFP4) dispuesto en tres etapas de pipeline y cuatro tarjetas por etapa (PP3xTP4), pensado para ejecutarse en doce NVIDIA V100-SXM2 de 32 GB repartidas en tres placas NVLink.

El paquete va acompanado de un motor de inferencia propio, el V100 Megaspeed Honeypot engine, y de un drafter DSpark para decodificacion especulativa. El interes practico reside en que permite ejecutar un modelo MoE de gran tamano en hardware Volta (SM70) sin tensor cores de cuarta generacion, un escenario historicamente descartado por los formatos de cuantizacion modernos (NVFP4 nativo requiere GPUs mas recientes). El repo ocupa 414,8 GB y se distribuye bajo licencia MIT.

Conviene subrayar que este repositorio no es un checkpoint general: los pesos estan troceados y reorganizados para un motor concreto y no cargan en Transformers, llama.cpp, Ollama, LM Studio ni vLLM estandar. La modalidad es solo texto: el vision tower del modelo base no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base DeepSeek-V4.1-Flash-1214), con tablas Engram en capas 1 y 14 y drafter DSpark para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card indica 15.360 expertos enrutados en MXFP4, sin cifra de parametros activos) |
| Longitud de contexto | no disponible como limite oficial; se reportan mediciones a 128K tokens |
| Tipos de cuantizacion | NVFP4 (origen) y MXFP4 (expertos enrutados), con valores identicos al origen NVFP4; pesos densos en GGUF |
| Idiomas soportados | ingles (segun metadatos de la model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (solo para el drafter), GGUF (pesos densos: atencion, expertos compartidos, routers, embedding y head), ficheros binarios propios (expertos por capa/tarjeta y tablas Engram), manifiesto JSON y SHA256SUMS |

Desglose de ficheros publicado por el autor:

| Fichero | Contenido | Tamano |
|---|---|---:|
| `experts/L00-r0-hot.bin` a `L39-r3-hot.bin` | Expertos enrutados, 40 capas x 4 tarjetas por etapa | 160 x 1,80 GB |
| `experts/L..-r.-cold.bin` | Vacio; reservado para builds con expertos en memoria de host | 0 |
| `experts/manifest.json` | Mapa de expertos por fichero, tamanos y checksums | < 1 MB |
| `engram.bin`, `engram.json` | Tablas Engram de capas 1 y 14 y sus offsets | 110,6 GB |
| `dense.gguf` | Atencion, expertos compartidos, routers, embedding y head | 7,47 GB |
| `drafter/` | Drafter DSpark para decodificacion especulativa | 7,93 GB |
| `base/` | Configuracion, tokenizer e indice del checkpoint original | 22 MB |
| `even-counts.npz` | Tabla de unos para ranking de expertos por uso (aqui desactivado) | 123 KB |
| `complete`, `SHA256SUMS` | Marcador de descarga completa y sumas SHA-256 | 0 |
| Total | | 415 GB |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un Mixture-of-Experts de DeepSeek con 15.360 expertos enrutados. El empaquetado de ProprietaryLegal no altera los valores numericos de los pesos: los expertos se almacenan en MXFP4 conservando exactamente los valores del origen NVFP4, mientras que el resto de pesos (atencion, expertos compartidos, routers, embedding y head) se agrupan en un unico `dense.gguf` de 7,47 GB. Ademas de los modulos habituales, el checkpoint incluye dos tablas Engram (capas 1 y 14, 110,6 GB en total) que el motor consulta en cada respuesta, lo que exige almacenamiento NVMe rapido.

El despliegue se organiza en tres etapas de pipeline de cuatro tarjetas cada una (PP3xTP4) sobre doce V100-SXM2 de 32 GB en tres placas NVLink de cuatro. El paquete incorpora un drafter DSpark de 7,93 GB para decodificacion especulativa, almacenado en safetensors locales, y un fichero `even-counts.npz` que permite al motor ordenar expertos por frecuencia de uso (en esta configuracion, sin ranking activo). No hay datos publicados sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni hiperparametros del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, en modalidad exclusivamente textual.
- Razonamiento y generacion de codigo, segun las mediciones del autor (escritura de codigo a 360 tokens/s en un chat y 916 tokens/s en tres concurrentes).
- Decodificacion especulativa mediante el drafter DSpark incluido, orientada a reducir latencia en generacion autoregresiva.
- Atencion a contextos largos: el autor reporta mediciones a 128K tokens (lectura a 15.239 tokens/s).
- Ejecucion en hardware Volta (SM70) mediante el motor propio y el formato NVFP4/MXFP4 convertido.
- Capacidades de vision, audio, tool calling, function calling y agentes: no disponibles en este empaquetado (el vision tower del checkpoint base no se incluye y no hay documentacion al respecto).

## Casos de uso

- Servicio de generacion de texto de alto rendimiento en flotas de V100 existentes: con doce V100-SXM2 ya amortizadas, este paquete permite servir un MoE de gran escala sin migrar a H100/H200, con 15.239 tokens/s de lectura reportados a 128K de contexto.
- Generacion de codigo asistida en entornos con infraestructura Volta heredada: los 360 tokens/s en chat individual y 916 tokens/s con tres conversaciones concurrentes lo hacen viable para autocompletado y refactorizacion en IDE.
- Investigacion sobre cuantizacion NVFP4/MXFP4 en GPUs sin soporte nativo: el paquete documenta la conversion de expertos enrutados y permite reproducir el proceso con `scripts/install.sh --convert` a partir del checkpoint de 429 GB.
- Estudio de decodificacion especulativa con drafter separado: el DSpark de 7,93 GB y los scripts del repositorio permiten medir el impacto del drafter en latencia con y sin concurrencia.
- Evaluacion de tablas Engram en inferencia de larga duracion: las tablas de capas 1 y 14 (110,6 GB) obligan a leer disco en cada respuesta, lo que convierte este despliegue en un caso de estudio de cuellos de botella de E/S en inferencia.
- Despliegue on-premise con requisitos de privacidad: al ejecutarse con un motor local y licencia MIT sobre el empaquetado, encaja en organizaciones que ya disponen de nodos de doce V100 y no quieren enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta mediciones de inferencia propias tomadas el 29 de diciembre de 2026 con el motor V100 Megaspeed Honeypot:

| Metrica | Valor reportado |
|---|---:|
| Lectura a 128K tokens | 15.239 tokens/s |
| Escritura de codigo, un chat | 360 tokens/s |
| Escritura de codigo, tres chats concurrentes | 916 tokens/s agregados |
| Tamano del checkpoint convertido | 415 GB (429 GB el original) |
| Descarga del checkpoint de DeepSeek | 510 GB |
| Espacio en disco necesario para build | 1,1 TB |

No hay comparativa con el checkpoint base en GPU moderna ni con otras configuraciones de doce tarjetas mas alla de mencionar pruebas en cuatro, ocho y doce tarjetas.

## Requisitos de hardware

- Doce NVIDIA V100-SXM2 de 32 GB obligatorias, organizadas en tres placas NVLink de cuatro tarjetas (PP3xTP4). No se documenta ejecucion en otras GPUs.
- No cabe en GPU de consumo: la configuracion minima publicada son doce tarjetas profesionales.
- Almacenamiento: aproximadamente 450 GB para motor y modelo descargado, 1,1 TB para compilar desde el checkpoint original y disco NVMe rapido para `MODEL_DIR` (el servidor lee `engram.bin` en cada respuesta).
- Sistema operativo: Ubuntu 24.04, con los paquetes de `config/apt-packages.txt`.
- Motor de ejecucion: V100 Megaspeed Honeypot engine (antiguo 1Cat-vLLM), descargado por `scripts/install.sh`. No hay soporte para vLLM estandar, llama.cpp, Ollama, LM Studio ni Transformers, pese a que el tag `vllm` aparezca en los metadatos.
- Rendimiento: 15.239 tokens/s de lectura a 128K y 360-916 tokens/s de escritura segun concurrencia, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Volta 12X AmPLIfy DeepSeek-V4.1-Flash-1214 (este repo) | no disponible (MoE, 15.360 expertos enrutados) | no disponible; mediciones a 128K | MIT | NVFP4/MXFP4, GGUF denso, binarios propios, safetensors para drafter | Hugging Face, solo con motor propio en 12x V100-SXM2 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | safetensors | Hugging Face, uso general |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | no disponible | NVFP4 | Hugging Face, uso general en epoca reciente |
| DeepSeek-V4.1-Flash-1214-NVFP4 (revision cfb4d6fa, origen de los 48 shards) | no disponible | no disponible | no disponible | safetensors (48 shards) | Hugging Face, suministra la base a este empaquetado |

Los datos de contexto y parametros de los modelos comparables no figuran en la informacion proporcionada; las cifras de rendimiento no son comparables entre si porque el autor solo publica mediciones en su configuracion de doce V100.

## Limitaciones y advertencias

- No es un checkpoint general: los ficheros estan cortados para tres etapas de pipeline y cuatro tarjetas por etapa, y solo los lee el motor propio o el 1Cat-vLLM del autor. Transformers, llama.cpp, Ollama, LM Studio y vLLM estandar no pueden cargarlos.
- `dense.gguf` nombra a los expertos enrutados pero no almacena sus pesos, de modo que los binarios `experts/` son imprescindibles.
- El vision tower del modelo base no se incluye: el empaquetado es solo texto.
- Idioma: la model card solo declara ingles; no hay evidencia de rendimiento multilingue en la informacion disponible.
- El cambio de nombre de la pagina el 28 de diciembre de 2026 (de "Volta 12X AmPLIfy" al nombre actual) rompe enlaces antiguos.
- El empaquetado depende de un proyecto de autor unico; la citada fecha limite del README esta truncada en la informacion proporcionada, por lo que no se puede verificar el calendario de soporte.
- Riesgos habituales de un MoE de gran tamano sin evaluacion independiente: no hay benchmarks publicados que permitan estimar alucinacion, sesgos o calidad frente al checkpoint base.
- La licencia MIT se aplica al empaquetado; conviene verificar por separado los terminos del checkpoint base de DeepSeek y del repositorio de origen para uso comercial.
- Requiere hardware muy especifico (doce V100-SXM2 en tres placas NVLink): el coste de entrada y la complejidad operativa son altos en comparacion con servir el checkpoint original en GPUs modernas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack NVFP4 de LibertAIDAI: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Revision de origen de los shards: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4/tree/cfb4d6faf18e4cd5738649c5b4e941d691ef8f79
- Repositorio del despliegue V-12: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4
- Motor V100 Megaspeed Honeypot: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-Engine
- Mediciones de velocidad: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4#speed
- Sitio del autor (PLI Labs): https://proprietarylegal.ai/labs.html
- Sitio del autor: https://proprietarylegal.ai
