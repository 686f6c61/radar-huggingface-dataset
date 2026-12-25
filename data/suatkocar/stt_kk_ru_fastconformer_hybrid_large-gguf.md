# suatkocar/stt_kk_ru_fastconformer_hybrid_large-GGUF

## Resumen

`suatkocar/stt_kk_ru_fastconformer_hybrid_large-GGUF` es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `nvidia/stt_kk_ru_fastconformer_hybrid_large`, publicado por NVIDIA y redistribuido por el usuario suatkocar para su uso en la aplicación de dictado Talkzz. Detecta y transcribe voz en kazajo, una lengua con recursos limitados en el ecosistema ASR, y está pensado para funcionar en local en equipos Mac sin conexión a internet.

El modelo conserva los pesos del checkpoint original `.nemo` (commit `210ec964`) sin reentrenamiento adicional: únicamente se han reescrito en GGUF y las matrices grandes se han cuantizado a 8 bits (Q8_0). Se ha eliminado el segundo decodificador CTC del modelo híbrido original, de modo que la inferencia utiliza solo la cabecera de transcripción principal.

Con aproximadamente 114 millones de parámetros en un único archivo de 135 MB, es un modelo compacto pensado para reconocimiento offline en dispositivos de gama alta de consumo. Su relevancia radica en el escenario poco cubierto del ASR en kazajo ejecutable localmente mediante la librería `transcribe.cpp` y el ejecutable `transcribe-cli`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer Hybrid Large (encoder Conformer con atención de longitud variable y decodificadores de transcripción; se omite el decodificador CTC) |
| Parametros totales | 114.096.262 |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de audio; la ventana efectiva depende del encoder, no se documenta en la información proporcionada) |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | Kazajo (`kk`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (un único archivo `nvidia-fastconformer-kazakh-russian-Q8_0.gguf`, 135 MB) |

## Arquitectura y entrenamiento

Se trata de un modelo FastConformer Hybrid Large de NVIDIA. La arquitectura FastConformer es una variante del encoder Conformer (atención multicabezal, convoluciones y atención de longitud variable) optimizada para procesar audio de forma más eficiente que el Conformer estándar. El checkpoint original es híbrido porque incorpora dos decodificadores: uno de transcripción ARPA/autoregresivo y otro CTC; la conversión a GGUF conserva solo el primero, por lo que no se dispone de decodificación CTC en esta versión.

No hubo entrenamiento ni ajuste adicional en la conversión. Según la model card, los números del fichero `.nemo` original (commit `210ec964`) se escribieron en formato GGUF y las matrices grandes se redondearon a 8 bits; cualquier detalle sobre el proceso de entrenamiento, datos usados o técnicas de regularización debe consultarse en la página del modelo original de NVIDIA. El script de conversión está disponible en el repositorio `Talkzz-models` del autor.

## Capacidades

- Reconocimiento automático del habla (ASR) en kazajo a partir de audio WAV de 16 kHz mono.
- Transcripción de voz a texto, orientada a dictado.
- Ejecución local sin conexión a internet mediante `transcribe.cpp`.
- Funcionamiento en equipos Mac (macOS) según la model card.
- No se documentan capacidades de traducción, detección de idioma automática, puntuación, marcas de tiempo ni diarización en la información disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Dictado de voz en kazajo en escritorio: la aplicación Talkzz integra este archivo GGUF para convertir dictado en texto sin enviar audio a la nube, lo que es adecuado por su tamaño reducido (135 MB) y su ejecución local en Mac.
- Procesamiento offline de grabaciones en entornos sin acceso a internet: gracias al formato GGUF y a `transcribe.cpp`, se puede transcribir audio directamente en la máquina con `transcribe-cli`, sin dependencias de red.
- Transcripción de audio en sistemas con recursos limitados: con 114 millones de parámetros en Q8_0, cabe en equipos de consumo y se puede usar como paso previo a indexación o búsqueda en archivos de audio en kazajo.
- Integración en pipelines locales de `transcribe.cpp`: el archivo GGUF se consume directamente desde la línea de comandos (`transcribe-cli -m ... recording.wav`), lo que permite encadenarlo en scripts de automatización de transcripción.
- Prototipado de aplicaciones ASR para kazajo: es un punto de partida ligero para desarrolladores que necesiten evaluar transcripción en kazajo antes de adoptar el modelo NVIDIA completo con sus dos decodificadores.
- Conservación y archivado de audio digital: permite convertir grabaciones históricas o de campo en kazajo a texto en un equipo personal sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al rendimiento documentado por NVIDIA en la página del modelo base `nvidia/stt_kk_ru_fastconformer_hybrid_large`; no se reproduce ninguna métrica (WER u otras) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del archivo (135 MB en Q8_0) la huella de memoria es muy reducida y compatible con ejecución en CPU.
- GPU recomendadas: la model card indica ejecución en Mac; no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Cabida en GPU de consumo: por los parámetros (114M) y la cuantización Q8_0 es razonable esperar que quepa en cualquier GPU de consumo actual, aunque este dato no está documentado en la información proporcionada.
- Opciones de despliegue: `transcribe.cpp` (librería y CLI `transcribe-cli`); no se documentan despliegues con vLLM, TGI, Ollama u otros.
- Latencia y throughput estimados: no disponibles. El formato de entrada habitual es WAV a 16 kHz y un canal.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `suatkocar/stt_kk_ru_fastconformer_hybrid_large-GGUF` | 114.096.262 | GGUF (Q8_0) | kk | CC BY 4.0 | Hugging Face |
| `nvidia/stt_kk_ru_fastconformer_hybrid_large` | 114.096.262 | NeMo `.nemo` | kk (modelo base: kk y ru) | CC BY 4.0 | Hugging Face (modelo base) |
| Otros modelos ASR para kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base de NVIDIA corresponde al same conjunto de pesos antes de la conversión a GGUF y conserva el decodificador CTC; la versión GGUF de suatkocar renuncia a ese segundo decodificador a cambio de un archivo único y ligero consumible por `transcribe.cpp`. No se dispone de comparativas con modelos alternativos de ASR para kazajo.

## Limitaciones y advertencias

- La conversión elimina el decodificador CTC del modelo híbrido original; solo se dispone de la decodificación principal.
- Está indicado expresamente que el modelo no se ha entrenado ni ajustado; los sesgos y errores de alucinación son los del checkpoint base de NVIDIA y no se han mitigado en esta versión.
- El idioma objetivo es el kazajo; el modelo base incluye kazajo y ruso, pero la model card de la versión GGUF solo declara `kk`. La calidad en otros idiomas no está garantizada.
- La precisión se ha reducido a 8 bits (Q8_0), lo que puede afectar a la transcripción en comparación con el modelo `.nemo` original.
- El formato de audio esperado es WAV, 16 kHz, mono; audio en otros formatos o frecuencias de muestreo requiere conversión previa.
- La licencia CC BY 4.0 permite uso comercial siempre que se mantenga la atribución; la model card pide conservar de forma explícita los créditos de NVIDIA y la indicación "Converted for Talkzz. Nothing was trained further."
- Es un modelo de reciente publicación (0 descargas, 0 likes en el momento de la consulta); no se dispone de evidencia pública de su comportamiento en producción.
- Para incidencias con la conversión (archivo mal formado, etc.) el autor remite al repositorio `Talkzz-models/issues`; las preguntas sobre el modelo en sí corresponden a NVIDIA.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/suatkocar/stt_kk_ru_fastconformer_hybrid_large-GGUF
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_kk_ru_fastconformer_hybrid_large
- Repositorio de conversión `Talkzz-models`: https://github.com/suatkocar/Talkzz-models
- Scripts de conversión a GGUF: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Incidencias del archivo GGUF: https://github.com/suatkocar/Talkzz-models/issues
- Librería `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Aplicación Talkzz: https://talkzz.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
