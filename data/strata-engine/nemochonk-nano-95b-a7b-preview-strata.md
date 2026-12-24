# strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata es un empaquetado cuantizado del modelo MoE multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por strata-engine (18 de diciembre de 2026) para su uso con el motor de inferencia local Strata. El modelo original tiene 95.200 millones de parametros totales, de los cuales 6.700 millones estan activos por token, y acepta entrada image-text-to-text. Su ventana de contexto alcanza los 1.048.576 tokens, aunque Strata usa 131.072 por defecto y reduce automaticamente el contexto a 32.768-65.536 tokens en GPU con 12-16 GB de VRAM.

La contribucion del repositorio no es el modelo en si, sino dos packs de pesos (Ultra y Compact) mas dos ficheros opcionales: un drafter MTP con 5 pasos de decodificacion especulativa y un modulo de vision. La idea clave es que Strata mantiene en VRAM los expertos en uso y descarga el resto a RAM o disco, lo que permite ejecutar un modelo de ~95B con entre 10 y 16 GB de VRAM y 32-48 GB de RAM del sistema.

La relevancia practica esta en la tabla de calidad verificable frente al modelo de referencia (KLD 0.0097 y 98,25% de top-1 en Ultra) y en las cifras de velocidad publicadas en hardware de consumo y profesional (hasta 264 tokens por segundo en RTX PRO 6000 con draft tokens). La licencia (mistral-5-ecosystem-open-weight-license) y el requisito de Strata 0.2.35 o superior condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, derivada de mistralai/NemoChonk-Nano-95B-A7B-Preview; el empaquetado es un formato propio de Strata (ficheros .strata) |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.048.576 tokens maximo; 131.072 por defecto en Strata; 32.768-65.536 en GPU de 12-16 GB |
| Tipos de cuantizacion | Ultra (~4,26 bpw de media en el fichero) y Compact (~3,21 bpw); expertos enrutados a 4,02/2,92 bpw, router a 16,00 bpw, cabezal de salida a 8,19 bpw |
| Idiomas soportados | Unos 50, segun la lista de Mistral |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | .strata (packs Ultra y Compact; ficheros opcionales DMTP5 y Vision); tamano del repo: 91,7 GB |
| Entrada/salida | image-text-to-text (las imagenes requieren el fichero opcional Vision) |
| Nivel de razonamiento | low, high o max (por defecto high) |
| Muestreo recomendado | temperature=1.0, top_p=1.0, min_p=0.005 |
| Requisito de motor | Strata 0.2.35 o superior |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de Mistral con 95,2B parametros totales y 6,7B activos por token. Los expertos compartidos, las matrices densas de atencion, el router, los embeddings y el cabezal de salida se almacenan por separado, lo que permite cuantizar de forma diferenciada cada bloque: el router queda en 16,00 bpw, la atencion y matrices densas en 8,66 bpw, el experto compartido y el cabezal de salida en 8,19 bpw, y solo los expertos enrutados bajan a 4,02 (Ultra) o 2,92 bpw (Compact). Los parametros BF16 se conservan en algunas secciones, segun la tabla de cuantizacion del autor.

Los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion disponible; el repositorio solo documenta la relacion de cuantizacion con el modelo base. Las innovaciones tecnicas destacables son dos: la decodificacion especulativa mediante el cabezal MTP extendido a 5 pasos (fichero DMTP5, 1,08 GB), que duplica tokens candidatos por paso de verificacion con salida identica token a token en modo greedy, y el esquema de cacheo de expertos entre VRAM y RAM del sistema gestionado por Strata.

## Capacidades

- Generacion de texto en modo chat con control explicito del esfuerzo de razonamiento (low, high, max).
- Razonamiento multi-paso en modos high y max.
- Entrada de imagenes (image-text-to-text) mediante el fichero opcional Vision de 1,74 GB.
- Contexto muy largo: hasta 1.048.576 tokens con Tekken como tokenizador del modelo base.
- Multilingue: aproximadamente 50 idiomas segun la lista de Mistral.
- Decodificacion especulativa nativa con MTP de 5 pasos (aceptacion medida de ~1,56 tokens por paso de verificacion).
- Cuantizacion selectiva por bloque que conserva alta fidelidad en router y matrices densas.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Asistente de analisis de documentos extensos: con una ventana de hasta 1.048.576 tokens puede procesar libros tecnicos, expedientes o repositorios completos de una sola pasada, evitando chunking y recuperacion parcial.
- Revision de contratos y cumplimiento normativo: el modo de razonamiento "max" y el contexto largo permiten comparar clausulas entre documentos largos conservando referencias cruzadas.
- Atencion al cliente automatizada: conversaciones multi-turno con 131.072 tokens por defecto en Strata mantienen historial extenso sin truncar; la opcion Compact reduce el coste de memoria en despliegues modestos.
- Generacion de codigo asistida con contexto de repositorio: al cargar el indice completo del proyecto en el prompt, el modelo puede razonar sobre varios ficheros simultaneamente; el tool calling no esta acreditado en la informacion disponible.
- Analisis de imagenes y documentos escaneados: con el fichero Vision puede extraer texto y describir figuras en un pipeline de digitalizacion combinado con el texto de contexto largo.
- Tramitacion local sin datos hacia la nube: al ejecutarse en una sola GPU de 10-16 GB de VRAM con Strata, encaja en entornos regulados donde no se permite enviar informacion a proveedores externos.
- Prototipado y evaluacion de investigacion: el papel de NemoChonk en un pipeline de experimentos es viable usando el pack Compact (38,15 GB) en tarjetas de 12 GB y RAM de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica evaluacion cuantitativa publicada es la fidelidad frente al modelo de referencia (teacher-forced, Golden-36, 5.760 tokens evaluados, 262.144 tokens de vocabulario Tekken):

| Pack | Tokens | KLD media | top-1 | top-5 | Flips de alta confianza |
|---|---:|---:|---:|---:|---:|
| Ultra | 5.760 | 0,0097 | 98,25% | 99,90% | 0,00% (0/3.274) |
| Compact | 5.760 | 0,0418 | 94,58% | 99,74% | 0,09% (3/3.274) |

Velocidad medida en Strata 0.2.35, un chat a la vez, greedy, en tokens por segundo (respuesta / con draft tokens / lectura de prompt de 4.096 tokens):

| Equipo | Pack | Respuesta | Con draft tokens | Lectura de prompt |
|---|---|---:|---:|---:|
| RTX PRO 6000 | Ultra | 227 | 264 | 5.366 |
| RTX 5090 | Ultra | 214 | 238 | 2.935 |
| Apple M5 Max | Ultra | 74 | 87 | 1.949 |
| R9700 | Ultra | 64 | 77 | 435 |
| Intel Arc Pro B70 | Ultra | 36 | — | 779 |
| Strix Halo | Ultra | 32 | 33 | 410 |
| RTX PRO 6000 | Compact | 232 | 266 | 5.494 |
| RTX 5090 | Compact | 242 | 285 | 3.840 |
| Apple M5 Max | Compact | 78 | 91 | 1.922 |
| R9700 | Compact | 78 | 90 | 744 |
| Intel Arc Pro B70 | Compact | 67 | — | 1.150 |
| Strix Halo | Compact | 34 | 36 | 471 |

La fila de Intel Arc Pro B70 con Ultra incluye una primera pasada que lee expertos del disco porque Ultra no cabia en la VRAM y los 31,5 GiB de RAM del equipo; tras esa fase escribe a unos 40 tokens por segundo. La RTX 4090 no esta medida.

## Requisitos de hardware

- VRAM minima: 10 GB en ambos packs (Ultra y Compact), siempre que el sistema tenga RAM de 32 GB (Compact) o 48 GB (Ultra).
- VRAM recomendada: 12 GB + 32 GB de RAM para Compact; 16 GB o mas + 48 GB de RAM para Ultra.
- Caben en tarjetas consumer de gama media-alta: RTX 5090 (Ultra a 214 tok/s), R9700 (64-78 tok/s), Intel Arc Pro B70 (36-67 tok/s) y plataformas sin GPU dedicada como Strix Halo (32-36 tok/s) o Apple M5 Max (74-91 tok/s).
- Mejor rendimiento en GPU profesional: RTX PRO 6000 (Ultra 227 tok/s, Compact 232 tok/s).
- Opciones de despliegue: exclusivamente Strata 0.2.35 o posterior (aplicacion de escritorio para Windows, Linux y Mac, o instalacion por terminal con install.sh / install.ps1); no se documentan conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: ficheros .strata de 50,70 GB (Ultra) y 38,15 GB (Compact), mas 1,08 GB del drafter DMTP5 y 1,74 GB del modulo Vision.
- Latencia estimada: lectura de prompt de 4.096 tokens entre 410 y 5.494 tokens por segundo segun equipo; el throughput y la latencia por peticion en produccion, con concurrencia y batching, no estan documentados.
- El modo de razonamiento "max" y contextos largos incrementan el coste de memoria y tiempo; Strata reduce el contexto automaticamente (32.768-65.536 tokens) en tarjetas de 12-16 GB.

## Comparativa con modelos similares

| Aspecto | NemoChonk-95B-A7B-Strata (Ultra) | NemoChonk-Nano-95B-A7B-Preview (original) | Alternativas de la categoria MoE ~100B |
|---|---|---|---|
| Parametros totales | 95,2B | 95,2B | No disponible en la informacion proporcionada |
| Parametros activos | 6,7B | 6,7B | No disponible |
| Contexto | 1.048.576 tokens | 1.048.576 tokens | No disponible |
| Formato | .strata (Ultra 4,26 bpw / Compact 3,21 bpw) | Peso nativo Mistral (BF16/FP16) | No disponible |
| Fidelidad al original | KLD 0,0097, top-1 98,25% | Referencia | No disponible |
| Idiomas | ~50 (lista de Mistral) | ~50 | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license | Licencia de Mistral | No disponible |
| Motor de ejecucion | Strata 0.2.35+ | Multiples (no detallados) | No disponible |

El registro consultado no incluye modelos comparables de la misma categoria; la comparacion solo puede establecerse con el modelo base.

## Limitaciones y advertencias

- Licencia: mistral-5-ecosystem-open-weight-license; no es una licencia permisiva (MIT/Apache) y sus condiciones para uso comercial, redistribucion y modelos derivados deben revisarse antes de llevar este empaquetado a produccion.
- Dependencia del motor: los pesos .strata no son directamente portables a vLLM, llama.cpp, Ollama o TGI; requieren Strata 0.2.35 o posterior, lo que limita la portabilidad y la disponibilidad en servidores gestionados.
- Cobertura de hardware de Strata: la documentacion del autor reconoce que la RTX 4090 aun no esta medida y que algunos backends (por ejemplo, Intel) todavia carecen de decodificacion especulativa.
- Rendimiento muy dependiente de la memoria: el esquema de cacheo de expertos entre VRAM y RAM/almacenamiento anade una variabilidad grande (casos de 32 tok/s en Strix Halo frente a 227-264 tok/s en RTX PRO 6000).
- Compact presenta una perdida no trivial medible: KLD 0,0418 frente a 0,0097 de Ultra, con un 94,58% de top-1; para tareas sensibles a la fidelidad del modelo original (generacion estructurada, codigo, desplazamientos probabilisticos) es preferible Ultra.
- El modelo base es de tipo Preview segun su propio identificador; no hay garantia de que sus pesos y capacidades finales coincidan con una version estable futura.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad, sesgo ni toxicidad; se debe tratar como un modelo sin calibracion acreditada fuera de la tarea de fidelidad reportada.
- El modulo Vision es opcional y pesa 1,74 GB; sin el, el pipeline image-text-to-text declarado en la ficha no opera completam­ente.
- La documentacion no detalla la longitud real de contexto utilizable por token de entrada con el precio de memoria: ventanas cercanas a 1M de tokens son posibles segun el autor, pero el comportamiento en tareas de recuperacion concreta no esta evaluado.
- Dato de licencia declarado con doble etiqueta: `other` en los tags y `mistral-5-ecosystem-open-weight-license` en el campo license; verificar el fichero LICENSE.md del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de Strata: https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases
- Descarga del motor Strata (frontend alternativo): https://www.stratat.com/en/download
- Descarga del motor Strata (version china): https://www.stratat.com/zh/download
