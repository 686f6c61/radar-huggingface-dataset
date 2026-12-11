# obprojects/whisper-small-tanglish

## Resumen

whisper-small-tanglish es un ajuste fino de openai/whisper-small realizado por obprojects para el reconocimiento automatico de habla en llamadas telefonicas donde el tamil y el ingles se mezclan dentro de la misma frase (code-switching), transcritas en alfabeto latino. Ademas de la transcripcion, el modelo inserta marcas que indican cambios de hablante, reutilizando el token especial de inicio de linea para delimitar los turnos.

El modelo mantiene la arquitectura transformer encoder-decoder original de Whisper, con 241,7 millones de parametros y una ventana de audio de 30 segundos por segmento, lo que permite ejecutarlo en un telefono Android mediante whisper.cpp en una cuantizacion de 8 bits de 264 MB. Su interes practico radica en cubrir un nicho poco atendido: el Tanglish hablado en conversaciones telefonicas reales, con un formato de salida que facilita la separacion de intervenciones sin necesidad de un diarizador externo.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y en formato GGML lo hacen atractivo para prototipos de transcripcion offline. No obstante, sus cifras de error (WER del 51,1% con ortografia exacta) y el hecho de que las referencias fueron generadas por Gemini, no por personas, obligan a tratarlo como una herramienta exploratoria mas que como un sistema de transcripcion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, openai/whisper-small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper); el autor recomienda fragmentos de unos 25 segundos cortados en pausas |
| Tipos de cuantizacion | GGML 8 bits (q8_0); safetensors en precision original |
| Idiomas soportados | tamil (ta) e ingles (en), con salida en alfabeto latino para el Tanglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGML (ggml-small-tanglish-q8_0.bin) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con 241,7 millones de parametros que procesa espectrogramas de 30 segundos y genera tokens de texto de forma autoregresiva. El ajuste fino conserva esa arquitectura y anade un uso particular: el token especial de inicio de linea (identificador 50360) se reutiliza como marcador de cambio de hablante, de modo que la secuencia de salida intercala texto y delimitadores de turno.

El entrenamiento se realizo sobre aproximadamente 136 horas de grabaciones telefonicas privadas con transcripciones generadas por Gemini. Se completaron tres epocas en total, y los marcadores de turno de hablante se incorporaron unicamente en la ultima. Ni las grabaciones ni las transcripciones se han publicado. El autor indica que el modelo se entreno con el token de idioma `en` porque la salida es en alfabeto latino, y que no se usaron marcas de tiempo.

## Capacidades

- Transcripcion de habla con mezcla de tamil e ingles en la misma frase, con salida en alfabeto latino.
- Marcado de cambios de hablante mediante el token de inicio de linea, sin identificar quien habla.
- Reconocimiento de habla telefonica de banda estrecha y ruido moderado dentro de la distribucion de entrenamiento.
- Ejecucion offline en dispositivos moviles a traves de whisper.cpp con el fichero GGML cuantizado.
- Integracion con la libreria transformers para inferencia y ajuste fino adicional.
- Soporte de los modos estandar de Whisper (transcribe), con la recomendacion de desactivar marcas de tiempo.
- No dispone de tool calling, function calling, capacidades de agente ni vision.

## Casos de uso

- Transcripcion offline de llamadas de atencion al cliente en el sur de la India: el modelo procesa fragmentos de 25 segundos en un telefono Android con whisper.cpp, lo que permite transcribir sin enviar audio a la nube y reduce el riesgo de exposicion de datos personales.
- Analisis de calidad de conversaciones en centros de llamadas: las marcas de cambio de hablante permiten segmentar la interaccion agente-cliente para calcular tiempos de habla, silencios y alternancias, aunque no atribuyan la identidad de cada interlocutor.
- Generacion de subtitulos para contenido audiovisual en Tanglish: util para creadores que publican videos con mezcla de tamil e ingles y necesitan subtitulos en alfabeto latino sin depender de servicios comerciales.
- Prototipado de asistentes de voz para mercados tamil: el modelo sirve como etapa de reconocimiento en un pipeline que despues aplique traduccion o busqueda, al poder ejecutarse en hardware modesto.
- Investigacion en code-switching: al estar disponible con licencia Apache 2.0 y pesos abiertos, permite reproducir experimentos y comparar tecnicas de ajuste fino en habla mezclada.
- Archivado y busqueda de grabaciones internas: transcripcion por lotes de llamadas historicas para indexar contenido y localizar menciones, aceptando la necesidad de revision humana por la tasa de error.
- Demostraciones educativas de ASR multilingue: su tamano reducido (264 MB en q8_0) facilita talleres y pruebas en portatiles sin GPU.

## Benchmarks y rendimiento

El autor publica resultados sobre 1.134 segmentos (7,5 horas) procedentes de 80 llamadas no incluidas en el entrenamiento. Las referencias fueron escritas por Gemini, por lo que las cifras miden concordancia con ese sistema, no con transcripciones humanas.

| Metrica | WER | CER |
|---|---|---|
| Ortografia exacta | 51,1% | 29,5% |
| Variantes ortograficas unificadas | 47,2% | 27,8% |

En cuanto a los turnos de hablante, el modelo marco 6.247 cambios frente a los 5.883 de las referencias; no se ha medido la precision posicional de cada marca. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp32 para los 241,7 millones de parametros; menos de 500 MB con la cuantizacion q8_0.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) para inferencia en transformers; el modelo tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en CPU con llama.cpp/whisper.cpp.
- Despliegue: whisper.cpp (fichero GGML), transformers en Python, y potencialmente otros runners compatibles con GGML; no se mencionan vLLM ni TGI, que no estan orientados a Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que es lo bastante pequeno para ejecutarse offline en un Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| obprojects/whisper-small-tanglish | 241,7 M | 30 s por segmento | ta, en (Tanglish) | Apache 2.0 | Marcado de turnos, WER 51,1% frente a referencias de Gemini |
| openai/whisper-small | 241,7 M | 30 s por segmento | multilingue (99 idiomas) | Apache 2.0 | Modelo base; sin ajuste a Tanglish ni marcado de turnos |
| openai/whisper-medium | 769 M | 30 s por segmento | multilingue | Apache 2.0 | Mayor capacidad y coste computacional; sin especializacion en Tanglish |
| whisper-large-v3 | 1.550 M | 30 s por segmento | multilingue | Apache 2.0 | Mejor calidad general, pero no cabe en moviles ni en GPUs de gama baja |

No se dispone de datos comparativos de WER entre estos modelos sobre el mismo conjunto de llamadas en Tanglish.

## Limitaciones y advertencias

- Tasa de error elevada: WER del 51,1% con ortografia exacta; no es fiable para nombres, numeros, fechas ni cantidades.
- Las referencias de evaluacion fueron generadas por Gemini, por lo que las metricas miden acuerdo con ese sistema y no exactitud frente a humanos.
- El Tanglish carece de ortografia estandar, lo que infla el WER incluso cuando la transcripcion es foneticamente correcta.
- El marcado de turnos indica que cambia el hablante, pero no quien es; no sustituye a un sistema de diarizacion.
- Puede repetir frases o inventar texto en audio ruidoso o silencioso.
- Entrenado con una unica coleccion de llamadas telefonicas; otros acentos, temas o microfonos pueden degradar el rendimiento.
- Requiere fijar el idioma en `en` y desactivar las marcas de tiempo; en el modo por defecto de whisper.cpp se pierden la mayoria de los turnos.
- Los datos de entrenamiento son privados y no se han publicado, lo que limita la reproducibilidad.
- Riesgo de sesgos derivado del corpus telefonico concreto y de las transcripciones de Gemini; no se documentan analisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de la necesidad de obtener consentimiento de las personas grabadas.
- Alucinacion y errores frecuentes hacen recomendable la revision humana en cualquier flujo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obprojects/whisper-small-tanglish
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales especificos de este modelo.
