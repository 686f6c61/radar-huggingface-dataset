# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja v1.0 CrispASR GGUF Q3-mixed es una cuantizacion mixta Q3_K/Q2_K del modelo de reconocimiento automatico del habla (ASR) Haas-ja v1.0, desarrollado originalmente por Third Intelligence y convertido a GGUF por el usuario cstr. Esta version la publica strangelab para su uso con el motor CrispASR, una implementacion CLI de inferencia ASR que emplea el backend parakeet. El modelo esta especializado exclusivamente en japones y genera transcripciones con marcas de tiempo nativas en formato SRT, lo que lo hace util para subtitulado automatico.

El paquete ocupa 295,1 MB en disco, un 23,6% menos que el archivo Q4_K equivalente de CrispASR (386,4 MB). Con 615.896.096 parametros totales, se trata de un modelo compacto que prioriza el despliegue ligero sobre la precision maxima. La cuantizacion mixta aplica Q2_K solo a las 48 matrices feed-forward de las capas 4 a 15 del encoder, manteniendo Q3_K en el resto, una estrategia que reduce el tamano sin degradar en exceso la calidad.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion agresiva con evaluacion empirica de degradacion: el autor compara las ediciones de caracteres frente al Q4_K original en cuatro conjuntos de prueba, mostrando una perdida de precision muy contenida (por ejemplo, 78 frente a 76 ediciones en 1.809 caracteres de referencia). Es un ejemplo util de como evaluar el compromiso entre tamano y calidad en ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en encoder; backend parakeet en CrispASR) |
| Parametros totales | 615.896.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K mixto con Q2_K en 48 matrices feed-forward de capas 4-15 del encoder |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original Haas-ja v1.0 de Third Intelligence. La model card indica que CrispASR lo ejecuta con el backend parakeet y que la cuantizacion se realizo con la herramienta `crispasr-quantize`, que aplica reglas de precision especificas por arquitectura. El autor no realizo ningun entrenamiento: esta publicacion es unicamente una cuantizacion del archivo F16 convertido por cstr a partir de los pesos originales de Third Intelligence.

La innovacion tecnica de esta version es la cuantizacion mixta: se seleccionan las 48 matrices feed-forward (`ff1.linear1`, `ff1.linear2`, `ff2.linear1`, `ff2.linear2`) de las capas 4 a 15 del encoder para cuantizarlas a Q2_K, mientras el resto del modelo permanece en Q3_K. Esta decision se basa en que esas capas intermedias toleran mejor la reduccion de precision. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en japones con salida de texto.
- Generacion nativa de subtitulos en formato SRT con marcas de tiempo ordenadas, de duracion positiva y dentro de rango.
- Manejo de audio continuo: probado en lecturas ininterrumpidas de LibriVox y en una emision de radio FM de siete minutos.
- Deteccion de silencio: en la prueba de ocho segundos de silencio aislado, ambos modelos (Q4_K y mixto) emitieron texto vacio.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al japones.

## Casos de uso

- Subtitulado automatico de videos en japones: el modelo genera directamente archivos SRT con marcas de tiempo, lo que permite integrarlo en flujos de postproduccion sin herramientas adicionales de alineacion.
- Transcripcion de podcasts y lecturas: las pruebas con lecturas de LibriVox y una emision de radio de siete minutos demuestran su viabilidad para audio hablado continuo de una sola voz.
- Despliegue en entornos con recursos limitados: con 295 MB en disco, cabe en dispositivos de borde, contenedores pequenos o portatiles sin GPU dedicada, usando el CLI de CrispASR.
- Generacion de subtitulos para archivos de audio locales en pipelines por lotes: el comando `crispasr --backend parakeet ... -osrt` permite procesar `input.wav` y producir `subtitles.srt` de forma reproducible.
- Prototipado rapido de ASR japones: al ser un GGUF ejecutable con CrispASR, sirve para validar flujos de reconocimiento antes de invertir en modelos mayores o servicios en la nube.
- Archivado y accesibilidad de contenido en japones: transcripcion de grabaciones para hacerlas buscables o accesibles, aceptando la ligera degradacion frente al Q4_K a cambio de menor huella de almacenamiento.
- Integracion en herramientas de edicion de subtitulos que acepten GGUF y el motor CrispASR (no las entradas estandar de Subtitle Edit, segun advierte el autor).

## Benchmarks y rendimiento

El autor publica una evaluacion de ediciones de caracteres (inserciones, borrados y sustituciones tras normalizacion Unicode y eliminacion de puntuacion y espacios) comparando el Q4_K original con la exportacion mixta Q3/Q2:

| Evaluacion | Caracteres de referencia | Ediciones Q4_K | Ediciones Q3/Q2 mixto |
|---|---:|---:|---:|
| 48 clips japoneses leidos y actuados | 1.809 | 76 | 78 |
| 48 clips adicionales leidos y actuados | 1.844 | 70 | 73 |
| Dos lecturas ininterrumpidas de LibriVox | 1.109 | 186 | 194 |
| Una emision de FM Amagasaki de siete minutos | 2.540 | 217 | 201 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre corpus publicos) en la informacion disponible. Las pruebas no miden precision frente a fronteras de subtitulo editadas manualmente ni establecen precision en bandas sonoras de anime, musica o habla superpuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 615,9 M de parametros y cuantizacion Q3_K/Q2_K, el peso en disco es de 295,1 MB, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponibles; el autor probo el CLI de CrispASR en macOS arm64 (CPU/GPU integrada Apple Silicon).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 1 GB de VRAM libre, aunque no se documenta una lista concreta.
- Opciones de despliegue: CrispASR 0.8.56 o superior con backend parakeet, usando `--hf-repo` o `-m /path/to/model.gguf`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Haas-ja v1.0 CrispASR Q3-mixed (este) | 615,9 M | no disponible | ja | Apache 2.0 | GGUF | 295,1 MB; 78/73/194/201 ediciones en las cuatro pruebas |
| Haas-ja v1.0 CrispASR Q4_K | no disponible | no disponible | ja | Apache 2.0 | GGUF | 386,4 MB; 76/70/186/217 ediciones |
| Haas-ja v1.0 F16 (cstr) | no disponible | no disponible | ja | Apache 2.0 | GGUF | Conversion F16 de referencia, mayor tamano |
| Modelos ASR japoneses alternativos (Whisper, etc.) | no disponible | no disponible | multi | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa directa solo es posible frente a las otras variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos ASR competidores.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; no soporta otros idiomas.
- La cuantizacion mixta introduce una degradacion medible frente al Q4_K: entre 1 y 8 ediciones de caracteres adicionales segun el conjunto, con mejora inesperada en la emision de radio (201 frente a 217).
- Las pruebas no cubren bandas sonoras de anime, musica ni habla superpuesta, por lo que el rendimiento en esos escenarios es desconocido.
- No se midio la precision de las fronteras de subtitulo frente a ediciones humanas; solo se verifico que las marcas sean ordenadas, de duracion positiva y dentro de rango.
- El paquete esta pensado para el CLI de CrispASR; las entradas estandar de Haas en Subtitle Edit usan otros archivos y no son compatibles con esta exportacion.
- Riesgo de alusionacion y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original de Third Intelligence y de la conversion de cstr.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base GGUF (cstr): https://huggingface.co/cstr/Haas-ja-v1.0-GGUF/tree/607fa1450398d589643fbb0e8bb1d0424af68d11
- Modelo original (Third Intelligence): https://huggingface.co/third-intelligence/Haas-ja-v1.0/tree/660728d39019e5e065046154beca44ac9a66a540
- CrispASR v0.8.56: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.56
- Kokoro Speech Dataset 1.3: https://github.com/kaiidams/Kokoro-Speech-Dataset/releases/tag/1.3
- Datos de Amagasaki (Koniwa): https://github.com/koniwa/koniwa/tree/e2a6b4ff74e36805a7721342af210b4bf5b989e0/data/amagasaki
