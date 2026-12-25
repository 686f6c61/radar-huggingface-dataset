# WaveCut/Edge0-120B-q3k-NInfer-v3

## Resumen

Edge0-120B-q3k-NInfer-v3 es la conversion al runtime NInfer del modelo Edge0-120B-q3k, un modelo de mezcla de expertos (MoE) desarrollado por Edge0 sobre Qwen3.8-Flash-Next. WaveCut publica esta version empaquetada en un unico fichero `.ninfer` que incluye los pesos, el bloque de borrador MTP (multi-token prediction) para decodificacion especulativa y la torre de vision, de modo que el modelo completo —texto, imagen y video— se ejecuta con `ninfer-serve` sobre una sola GPU NVIDIA.

El modelo tiene 48 capas, cada una con 512 expertos enrutados organizados en 8 grupos. El rasgo arquitectonico distintivo es que los codificadores y decodificadores de grupo proyectan entre los 2.560 valores del espacio del modelo y los 1.280 en los que computan sus expertos, lo que reduce mucho el coste de los expertos y permite cargar la parte enrutada en RAM de host o en disco. El repo pesa 74,3 GB y el fichero de pesos NInfer v4 ocupa 34,59 GiB, una cuantizacion q3k que lo hace viable en tarjetas de 24 GB (expertos en host o disco) y de 48 GB (todos los expertos en GPU, unos 36 GB antes de contar el contexto).

Es relevante ahora porque el autor publica una correccion importante: los codificadores y decodificadores de las versiones v3 anteriores tenian un defecto, documentado por Edge0, que se manifestaba en tareas de agente con conversaciones largas y llamadas a herramientas. La version v4 que describe esta ficha usa los codificadores y decodificadores corregidos publicados el 16 de noviembre de 2026, y requiere NInfer-all 2026-12-17.1 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ("latent MoE"): 48 capas, 512 expertos enrutados por capa en 8 grupos, proyeccion grupo entre 2.560 y 1.280 dimensiones |
| Parametros totales | 120B nominales (segun el nombre del modelo); no disponible el numero exacto en la informacion proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en las pruebas de velocidad del autor; 32.768 tokens en los ejemplos de `ninfer-serve` |
| Tipos de cuantizacion | q3k (cuantizacion del fichero NInfer v4, 34,59 GiB); tabla n-gram FP8 opcional (48,38 GiB) o IQ4_NL (26,92 GiB) |
| Idiomas soportados | no disponible |
| Licencia | other (edge0-community-model-license-1.0) |
| Formato de pesos | `.ninfer` (formato propio del runtime NInfer v4); el repo base Edge0/Edge0-120B-q3k usa etiqueta GGUF |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos basado en Qwen3.8-Flash-Next. Cada una de las 48 capas contiene 512 expertos enrutados repartidos en 8 grupos, y el codificador y el decodificador de cada grupo proyectan desde las 2.560 dimensiones del modelo a las 1.280 en las que se computan los expertos y de vuelta, de modo que los expertos operan sobre un vector latent de mitad de tamano. El runtime soporta tres modos de residencia de expertos: en GPU completa (32 GB o mas), en memoria de host con los mas usados en cache de GPU (`--expert-residency host`, 28,6 GB de RAM mapeados) o en disco (`--expert-residency disk`).

Incluye un bloque de borrador MTP (multi-token prediction) para decodificacion especulativa, activable con `--spec mtp --draft-tokens 3 --draft-min-p 0.5`, y una torre de vision que consume 0,9 GB de memoria de GPU al activarse con `--vision`. Ademas, NInfer usa una tabla de n-gramas externa para decodificacion asistida: el motor lee 16 filas de la tabla por token directamente desde fichero, por lo que la tabla ocupa espacio en disco y no en VRAM. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento y contexto largo (hasta 65.536 tokens en las pruebas del autor).
- Procesamiento de imagen y video: el pipeline declarado es `image-text-to-text` y la torre de vision se carga con `--vision`.
- Llamada a herramientas (tool calling) y flujos de agente, si bien el autor advierte de que el defecto de las versiones anteriores de los codificadores se manifestaba precisamente en trabajo de agente con conversaciones largas y llamadas a herramientas.
- Decodificacion especulativa integrada mediante bloque MTP y decodificacion asistida por tabla de n-gramas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Agentes con tool calling de larga duracion: la version v4 corrige el defecto de codificadores/decodificadores que Edge0 reporto en conversaciones extensas con llamadas a herramientas, y la ventana de 65.536 tokens permite mantener el historial de ejecucion casi completo en contexto.
- Asistentes sobre documentos y capturas de pantalla: con `--vision` el modelo atiende entradas de imagen y video junto con texto, lo que sirve para extraer informacion de capturas, diagramas o grabaciones y responder preguntas sobre ellas.
- Despliegue en infraestructura de un solo nodo: el fichero unico `.ninfer` con torre de vision y bloque MTP integrados simplifica el despliegue en una estacion con GPU de 48 GB o en una de 24 GB con `--expert-residency host` o `disk` y 28,6 GB de RAM.
- Procesamiento por lotes de texto con inferencia codiciosa: el runtime del autor esta orientado a peticiones codiciosas secuenciales, adecuado para tareas de extraccion, clasificacion o resumen donde no hace falta muestreo divergente.
- Analisis de video en entornos con VRAM limitada: la torre de vision cuesta 0,9 GB y los expertos pueden residir en disco, lo que permite mantener el modelo en tarjetas consumer de 24 GB a cambio de latencia.
- Evaluacion e investigacion de arquitecturas MoE con proyeccion latent: la estructura de 512 expertos en 8 grupos con compresion 2.560→1.280 y los modos de residencia de expertos configurables la hacen util para研究者 que midan el equilibrio entre memoria y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta datos de velocidad (release 2026-12-24.3, `ninfer-serve`, contexto de 65.536 tokens, peticiones codiciosas secuenciales, 256 tokens nuevos, una ejecucion por fila), pero la tabla queda truncada en la informacion suministrada, por lo que no se reproduce ningun valor.

Un unico dato objetivo de calidad aparece en la model card: usar la tabla IQ4_NL de Qwen3.8-Flash-Next (26,92 GiB) en lugar de la tabla FP8 (48,38 GiB) empeora la perplejidad un 0,26 %.

## Requisitos de hardware

- GPU de 48 GB (por ejemplo A6000, L40S o A100/H100, aunque el autor solo indica "one 48 GB card"): todos los expertos en GPU, unos 36 GB antes del contexto; la configuracion de referencia usa `--max-context 32768`.
- GPU de 24 GB (por ejemplo RTX 3090, RTX 4090 o 4090D) con `--expert-residency host`: requiere mapear 28,6 GB de memoria de host para el fichero de expertos y cachea en GPU los mas usados.
- GPU de 24 GB con `--expert-residency disk`: no necesita la RAM de host para los expertos, con penalizacion de latencia por lectura de disco.
- Torre de vision: 0,9 GB adicionales de memoria de GPU al activar `--vision`.
- Tabla de n-gramas obligatoria: 48,38 GiB en disco (FP8) o 26,92 GiB (IQ4_NL); el motor lee 16 filas por token desde fichero, por lo que no ocupa VRAM.
- Espacio en disco: el repo pesa 74,3 GB; el fichero de pesos NInfer v4, 34,59 GiB.
- Opciones de despliegue: exclusivamente el runtime NInfer-all (`ninfer-serve`), version 2026-12-17.1 o posterior para leer ficheros v4; binarios para Linux y Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada (la tabla de velocidad del autor aparece truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|
| WaveCut/Edge0-120B-q3k-NInfer-v3 (esta ficha) | 120B nominales, MoE 48 capas / 512 expertos por capa | 65.536 tokens en pruebas; 32.768 en ejemplos | edge0-community-model-license-1.0 | Solo NInfer-all, fichero `.ninfer` de 34,59 GiB |
| Edge0/Edge0-120B-q3k | 120B nominales, misma arquitectura | no disponible | Edge0 community (segun la model card) | Repo base en GGUF segun etiquetas; codificadores/decodificadores corregidos el 16-11-2026 |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Modelo de referencia sobre el que Edge0 construyo el 120B |
| WaveCut/Edge0-120B-q3k-NInfer-all | 120B nominales (mismo modelo, empaquetado v4) | 32.768 tokens en ejemplos | edge0-community-model-license-1.0 | `.ninfer` v4 de 34,59 GiB, requiere NInfer-all 2026-12-17.1+ |

No se dispone en la informacion proporcionada de resultados de benchmarks que permitan comparar el rendimiento de estos modelos.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: el fichero `.ninfer` no es un formato estandar y no puede cargarse con llama.cpp, vLLM, Ollama ni TGI. La model card indica que solo se ejecuta en NInfer-all 2026-12-17.1 o posterior.
- Defecto corregido: los codificadores y decodificadores de versiones anteriores presentaban un fallo reportado por Edge0 que aparecia en trabajo de agente con conversaciones largas y llamadas a herramientas. Hay que descargar el fichero correcto (`Edge0-120B-q3k-ninferall-v4.ninfer` o el v3 corregido segun indique la correspondencia de versiones), porque el nombre antiguo `Edge0-120B-q3k-ninfer-v3.ninfer` sigue en el repositorio para lanzadores de versiones previas y conserva los codificadores defectuosos.
- Requiere una tabla de n-gramas externa obligatoria: sin ella no se cumplen los ejemplos de la model card. Ocupa 48,38 GiB en disco (FP8) o 26,92 GiB (IQ4_NL, con 0,26 % peor perplejidad).
- Licencia `edge0-community-model-license-1.0`: no se detallan en la informacion disponible las restricciones para uso comercial ni las condiciones, hay que leer el fichero LICENSE antes de desplegar.
- Muchos huecos sin datos publicados: parametros activos, idiomas soportados, benchmarks de calidad y latencia/throughput no estan disponibles.
- Riesgo de alucinacion: no hay datos de evaluacion de fiabilidad publicados; en un modelo cuantizado a q3k con contexto de 65.536 tokens conviene medir el comportamiento en tareas de agente antes de llevarlo a produccion.
- El autor solicita desde la propia model card financiacion o computo para mantener las reservas de GPU de NInfer-all, lo que implica que la continuidad del runtime depende de un mantenedor unico.
- La cuantizacion q3k puede degradar calidad respecto al modelo base sin cuantizar; no se documenta una curva de perdida de perplejidad frente al base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Revision concreta de los pesos base: https://huggingface.co/Edge0/Edge0-120B-q3k/tree/fc07184a793ecf07a250ad2531f7bfa14dab9179
- Discusion sobre el defecto de codificadores/decodificadores: https://huggingface.co/Edge0/Edge0-120B-q3k/discussions/2
- Modelo de referencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Ultima release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release que probo los pesos v4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Guia de configuracion de Edge0: https://iamwavecut.github.io/ninfer-all/docs/edge0.html
- Pesos NInfer v4 (34,59 GiB): https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all/blob/main/Edge0-120B-q3k-ninferall-v4.ninfer
- Tabla n-gram FP8 obligatoria: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL alternativa: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
