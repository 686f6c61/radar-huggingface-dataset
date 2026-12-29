# nikhilunni/stem-fission-safetensors

## Resumen

Stem Fission es un modelo de separación de fuentes musicales (source separation) desarrollado por Meta, publicado en el paper arXiv:2612.27694 "Stem Fission: Source Separation Using Pre-learned Embeddings" (Dunn, Polisi, Qian, Cheng y Yang, 2026). El modelo toma una mezcla musical como entrada y devuelve las pistas separadas (stems) como salida, lo que lo convierte en una herramienta de audio-a-audio orientada a producción musical, remezclado y análisis.

La ficha que nos ocupa, `nikhilunni/stem-fission-safetensors`, es una conversión no oficial de los pesos originales de Meta a formato safetensors y precisión de 16 bits, pensada para su uso desde Rust y en el navegador. Incluye tres variantes: `v1-Small` (0,9 GB), `v1-Large` (2,1 GB) y `dereverb-v1-Large` (1,8 GB), con un tamaño total de repositorio de 4,8 GB.

Su relevancia radica en que facilita el despliegue de los modelos de separación de fuentes de Meta fuera del ecosistema PyTorch, manteniendo los nombres y formas de los tensores originales y una fidelidad de salida de entre 42 y 69 dB respecto a los pesos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de separacion de fuentes de audio basado en embeddings preaprendidos, segun el titulo del paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (conversion desde float32); no se indican otros formatos |
| Idiomas soportados | no disponibles (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El titulo del paper, "Stem Fission: Source Separation Using Pre-learned Embeddings", indica que el enfoque se basa en el uso de embeddings preaprendidos para la separacion de fuentes. Los pesos de los codificadores de audio (`stem-fission-*-encoder-*`) derivan de PupuM2D, proyecto tambien bajo licencia MIT.

El modelo original fue entrenado y publicado por Meta; los detalles de datos de entrenamiento, numero de tokens o horas de audio, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada. La conversion aqui descrita no altera el entrenamiento: unicamente transforma los checkpoints `.pt` a safetensors y redondea cada tensor de float32 a float16, manteniendo nombres y formas. Segun el autor, el redondeo introduce una diferencia de entre 42 y 69 dB (relacion senal-diferencia) en los stems de una cancion procesada con `v1-Small` frente a la salida upstream.

## Capacidades

- Separacion de fuentes musicales (source separation) a partir de una mezcla de audio.
- Variante `dereverb-v1-Large` orientada a eliminacion de reverberacion.
- Salida en formato audio-to-audio (pipeline `audio-to-audio`).
- Ejecucion desde Rust y en el navegador gracias al formato safetensors y a la mitad de precision.
- No se documentan capacidades de texto, vision, tool calling, agentes ni multilingues (el modelo es exclusivamente de audio).

## Casos de uso

- Produccion musical y remezclado: separar una mezcla en stems (voces, bateria, bajo, etc.) para reequilibrar niveles o aplicar procesado independiente a cada pista sin acceder a las sesiones originales.
- Karaoke y pistas de acompanamiento: aislar la pista vocal para generar versiones instrumentales o extraer voces para practica.
- Limpieza de grabaciones: usar `dereverb-v1-Large` para reducir la reverberacion de grabaciones caseras o de sala antes de mezclarlas.
- Herramientas de escritorio o web sin Python: la conversion a safetensors permite integrar la separacion en aplicaciones Rust o en el navegador sin depender de PyTorch, reduciendo el tamano de distribucion a la mitad.
- Analisis musical y MIR (music information retrieval): obtener stems como paso previo para transcripcion, deteccion de tempo o analisis armonico por instrumento.
- Investigacion en procesamiento de audio: reproducir resultados del paper de Meta con pesos ligeros y verificables mediante los ficheros `SHA256SUMS`.
- Prototipado rapido en entornos con poca memoria: la variante `v1-Small` (0,9 GB) permite pruebas en equipos modestos antes de pasar a `v1-Large`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la fidelidad de la conversion: los stems de `v1-Small` calculados en float32 desde estos pesos quedan entre 42 y 69 dB por encima de su diferencia respecto a los stems que el modelo upstream calcula con sus propios pesos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia, el peso en disco es de 0,9 GB (`v1-Small`), 2,1 GB (`v1-Large`) y 1,8 GB (`dereverb-v1-Large`) en float16, por lo que la VRAM de inferencia sera del orden del tamano del modelo mas los buffers de audio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al menos `v1-Small` (0,9 GB) en tarjetas de 4-8 GB; no se confirma en la documentacion.
- Opciones de despliegue: uso desde Rust y en el navegador (motivo principal de la conversion); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de separacion de fuentes.

## Limitaciones y advertencias

- Conversion no oficial: los autores del modelo original (Meta) no la respaldan; para resultados que deban coincidir exactamente con el upstream, usar los checkpoints `.pt` originales.
- Perdida de precision: el redondeo a float16 introduce diferencias de 42 a 69 dB en los stems de `v1-Small`; puede ser relevante en aplicaciones sensibles a la fidelidad.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa, pero la separacion puede generar artefactos o bleeding entre stems; no se documenta su magnitud.
- Restricciones de licencia: MIT, uso comercial permitido; los codificadores derivan de PupuM2D, tambien MIT.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria; verificar los hashes con `SHA256SUMS` antes de desplegar.
- No se documentan requisitos de audio (frecuencia de muestreo, duracion maxima) ni idiomas aplicables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nikhilunni/stem-fission-safetensors
- Modelo base: https://huggingface.co/facebook/stem-fission
- Codigo upstream: https://github.com/facebookresearch/stem-fission
- Paper: https://arxiv.org/abs/2612.27694
- PupuM2D: https://github.com/sizigi/PupuM2D
- Safetensors: https://github.com/huggingface/safetensors
