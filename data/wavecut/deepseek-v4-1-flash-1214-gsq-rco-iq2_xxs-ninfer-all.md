# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214 es una actualizacion de 14 de diciembre de un modelo de mezcla de expertos (MoE) de DeepSeek que procesa texto e imagenes. WaveCut publica aqui una conversion a su runtime propietario NInfer v4 en cuantizacion IQ2_XXS con el esquema GSQ-RCO, empaquetando en un unico fichero de 133,50 GiB los pesos de texto, la torre de vision de la release y el drafter DSpark para decodificacion especulativa.

La relevancia practica del artefacto radica en la ingenieria de cuantizacion: los expertos enrutados (123,0 GiB) se mantienen en memoria de host o en disco mientras el modelo se ejecuta sobre una unica tarjeta de 24 GB, lo que permite servir un MoE de gran tamano en hardware consumer o de gama profesional. Requiere la tabla Engram adicional (103,32 GiB en IQ4_NL) y el runtime NInfer-all 2026-12-23.4 o posterior, y solo funciona en Linux o Windows con CUDA 13.4.

La ficha oficial no publica numero de parametros totales ni activos, longitud de contexto ni lista de idiomas, por lo que esos datos figuran como no disponibles. La licencia declarada es MIT, aunque el modelo base procede de DeepSeek y de cuantizaciones de terceros (Atomic Chat, ISTA-DASLab, beamster), lo que conviene verificar antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision, tabla Engram y drafter DSpark para decodificacion especulativa |
| Parametros totales | No disponible |
| Parametros activos | No disponible (el autor indica unicamente que es un MoE con expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS con esquema GSQ-RCO (imatrix, precision mixta); tabla Engram en IQ4_NL; drafter en STQ a 1,75 bpp |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v4); el base se distribuye como GGUF/Safetensors |
| Tamano del fichero de pesos | 133,50 GiB |
| Tamano del repo | 290,8 GB |
| Tabla Engram requerida | 103,32 GiB (IQ4_NL) |
| Runtime requerido | NInfer-all 2026-12-23.4 o posterior |
| Pipeline | image-text-to-text |
| Calculo | CUDA 13.4 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE para el tronco de texto, complementada con una torre de vision que habilita entrada imagen-texto. Funge como actualizacion de la linea DeepSeek-V4.1-Flash fechada el 14 de diciembre y, segun la model card, es la release que introduce la tabla Engram y el drafter DSpark, presentado como unica cabeza de borrador disponible.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del corpus ni si hubo RLHF, DPO u otra fase de ajuste por preferencias. Tampoco se especifican innovaciones de atencion (ventana deslizante, atencion lineal) ni dimensiones de la capa de experto. El unico dato de entrenamiento indirecto es la perplexity medida en NInfer sobre una muestra de 16 KB de WikiText: 1,848 para este artefacto IQ2_XXS, 2,036 para el IQ1_M (117,48 GiB) y 1,850 para la variante Uncensored (134,09 GiB). Atomic Chat reporta ademas, en llama.cpp y frente a los pesos originales, perplexity de 2,854 contra 2,515 (85,2% de coincidencia top-1) en texto neutro y 2,093 contra 1,896 (90,3%) en codigo, medido sobre 12 ventanas de 4.096 tokens.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen junto con texto (pipeline image-text-to-text) mediante torre de vision incluida en el fichero.
- Generacion de codigo, con calidad medida sobre 12 ventanas de 4.096 tokens y 90,3% de coincidencia top-1 del GGUF frente a los pesos originales.
- Decodificacion especulativa mediante la cabeza DSpark, integrada en el mismo artefacto.
- Recuperacion de conocimiento mediante tabla Engram externa, que debe descargarse aparte.
- Soporte de tool calling, function calling y razonamiento agentico de varios pasos: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo de razonamiento con etiquetas think: no disponible.
- Compresion cuantizada mixta (GSQ-RCO, imatrix) orientada a ejecucion con expertos fuera de VRAM.

## Casos de uso

- Analisis de imagenes con texto en tarjetas de 24 GB: el fichero unico contiene la torre de vision y el tronco de texto, de modo que una unica GPU consumer puede hacer inferencia尔多modal descargando los expertos a memoria de host o a disco.
- Despliegue de un MoE grande en estaciones de trabajo sin GPU de 80 GB: los 123,0 GiB de expertos enrutados pueden residir en RAM del sistema o en almacenamiento, lo que permite probar el modelo completo en un workstation con una RTX 4090 o similar.
- Generacion de codigo asistida en entornos locales: el autor mide 90,3% de coincidencia top-1 en codigo frente a los pesos originales, suficiente para autocompletado y refactorizacion en un IDE con la ventaja de no enviar codigo a la nube.
- Aceleracion de la inferencia mediante decodificacion especulativa: el drafter DSpark va incluido en el mismo `.ninfer`, sin descarga adicional, y reduce el coste por token en un runtime ya optimizado para ese esquema.
- Evaluacion comparativa de cuantizaciones: el autoreporte de perplexity (1,848 frente a 2,036 del IQ1_M y 1,850 del Uncensored) permite a un equipo justificar el gasto extra de 16 GiB de expertos o elegir la variante Uncensored segun necesidades.
- Recuperacion de conocimiento especifico mediante la tabla Engram: al ser un componente externo que se descarga por separado (103,32 GiB en IQ4_NL), puede sustituirse o versionarse sin tocar los pesos principales, algo util en puestas al dia controladas.
- Pipelines de investigacion sobre cuantizacion extrema: el propio flujo (ISTA-DASLab -> Atomic Chat -> WaveCut) documenta un procedimiento reproducible de conversion IQ2_XXS con imatrix, aplicable a otros modelos de la familia DeepSeek.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas presentes son de fidelidad a la cuantizacion y se recogen en la siguiente tabla.

| Metrica | Este artefacto (IQ2_XXS GSQ-RCO) | Referencia | Contexto |
|---|---|---|---|
| Perplexity WikiText 16 KB (NInfer) | 1,848 | IQ1_M: 2,036 / Uncensored: 1,850 | Menor es mejor |
| Perplexity texto neutro (llama.cpp) | 2,854 | Pesos originales: 2,515 | 12 ventanas de 4.096 tokens |
| Perplexity codigo (llama.cpp) | 2,093 | Pesos originales: 1,896 | 12 ventanas de 4.096 tokens |
| Coincidencia top-1 texto neutro | 85,2% | — | Frente a pesos originales |
| Coincidencia top-1 codigo | 90,3% | — | Frente a pesos originales |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM: el autor indica que se ejecuta en una tarjeta de 24 GB, con los 123,0 GiB de expertos enrutados en memoria de host o en disco. El fichero de pesos ocupa 133,50 GiB y la tabla Engram, ubicada aparte, 103,32 GiB.
- GPU recomendadas: no se listan modelos concretos; se menciona una tarjeta NVIDIA de 24 GB (RTX 4090 o equivalente) y CUDA 13.4 como requisito.
- Cabe en GPU consumer: si, en tarjetas de 24 GB, siempre que el host disponga de memoria o almacenamiento para los expertos.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-23.4 o posterior, con builds para Linux y Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No hay soporte declarado para llama.cpp, vLLM, TGI ni Ollama en esta conversion (el base GGUF si estaba pensado para llama.cpp).
- Latencia y throughput: no disponibles; el autor confirma que la decodificacion especulativa esta activa via DSpark, pero no publica tokens por segundo.
- Memoria de host estimada: al menos 123,0 GiB para mantener los expertos en RAM si se evita la lectura desde disco; con la tabla Engram deserializada, el pico puede acercarse al total del repo de 290,8 GB en disco.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Perplexity WikiText 16 KB (NInfer) | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (este) | `.ninfer` | 133,50 GiB (123,0 GiB expertos) | 1,848 | NInfer-all, CUDA 13.4 |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M | `.ninfer` | 117,48 GiB (107,0 GiB expertos) | 2,036 | Mismo Engram, drafter y torre de vision |
| DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO IQ2_XXS | `.ninfer` | 134,09 GiB (123,0 GiB expertos) | 1,850 | 62 matrices editadas por OpenUncensored |
| AtomicChat DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF | GGUF | No disponible | No disponible | Base de esta conversion; ligado al runtime NInfer |

No se han facilitado comparaciones contra modelos de otras familias del mismo tramo de parametros, por lo que la comparativa se limita a variantes de cuantizacion de la propia release.

## Limitaciones y advertencias

- Runtime propietario y unico soportado: no se puede cargar en llama.cpp, vLLM, Ollama ni TGI; exige NInfer-all 2026-12-23.4 o posterior y CUDA 13.4.
- Dependencia externa critica: la tabla Engram (103,32 GiB en IQ4_NL) es obligatoria y se distribuye en otro repositorio; sin ella el modelo no opera correctamente.
- Perdida de fidelidad por cuantizacion extrema: IQ2_XXS frente a los pesos originales da 85,2% de coincidencia top-1 en texto neutro y sube la perplexity de 2,515 a 2,854 en esa muestra, con implicaciones directas en tareas de razonamiento y matematicas.
- Consumo de memoria de host o disco muy alto: 123,0 GiB de expertos fuera de VRAM implicaria latencias mayores si no hay RAM suficiente, dato de throughput que el autor no publica.
- Licencia: se declara MIT, pero el modelo base es de DeepSeek y sobre el confluyen cuantizaciones de Atomic Chat, ISTA-DASLab y beamster 1215; conviene revisar las condiciones de cada eslabon antes de uso comercial.
- Idiomas soportados no documentados: no hay lista de idiomas oficial, por lo que el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada: se desconoce la ventana maxima soportada por esta conversion.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; dado el esquema de cuantizacion extrema y la ausencia de evaluaciones de seguridad, deben verificarse en produccion.
- Variante Uncensored: es un artefacto distinto (134,09 GiB) con 62 matrices editadas por OpenUncensored; no debe confundirse con este y reduce las salvaguardas del modelo.
- El autor solicita patrocinio economico para mantener el proyecto; a efectos de planificacion, conviene asumir riesgo de continuidad del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Fichero de pesos: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all/blob/main/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-ninferall-v4.ninfer
- Tabla Engram requerida: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Variante IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Variante Uncensored IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Drafter STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Metricas del GGUF base: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-23.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.4
- Guia de despliegue DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#deepseek-v41-flash-1214
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4`
- Contacto del autor: https://selit.ski/#contact
