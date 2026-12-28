# turkishai/freya-tts-small

## Resumen

FreyaTTS-small es un modelo text-to-speech (TTS) en turco de 183,2 millones de parametros, desarrollado por freyavoice (repositorio original) y redistribuido en el Hub por turkishai. Es el miembro abierto bajo licencia Apache-2.0 de la familia FreyaTTS: sintetiza voz turca a partir de texto sin tokenizador fonetico ni G2P, operando directamente a nivel de caracter (vocabulario de 92 simbolos) y generando audio a 48 kHz mono.

El modelo emplea un diffusion transformer (DiT) no autorregresivo con flow matching condicional en el espacio latente congelado de AudioVAE2 (25 Hz, 64 dimensiones), con un solver Euler ODE de 32 pasos y sin classifier-free guidance. Su interes actual radica en que ofrece pesos, codigo de inferencia y pipeline de entrenamiento completos bajo licencia permisiva, con un coste computacional muy bajo (1,5 GB de VRAM en RTX 4090).

En la evaluacion Freya-TR-Eval obtiene un WER del 8,0 % y un CER del 3,0 %, situandose en tercera posicion entre los modelos TTS turcos abiertos por debajo de 1000 millones de parametros, por delante de XTTS-v2 y F5-TTS. La voz es un unico hablante objetivo, sin clonacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) no autorregresivo con flow matching condicional, 32 pasos de Euler ODE, sin CFG |
| Parametros totales | 183,2 millones (183.198.145 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el model card no detalla variantes cuantizadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo 0,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusion para flow matching condicional, no autorregresivo, que parte de ruido gaussiano y resuelve un ODE de Euler en 32 pasos hasta obtener el latente de audio. La entrada es texto turco a nivel de caracter con un vocabulario de 92 simbolos, sin phonemizer ni conversion grafema-fonema, lo que elimina dependencias de G2P externo. La salida se genera en un espacio latente de 64 dimensiones a 25 Hz proporcionado por AudioVAE2 (openbmb/VoxCPM2, Apache-2.0), con codificacion a 16 kHz y decodificacion a 48 kHz; el audio final es mono a 48 kHz.

El entrenamiento se realizo desde cero sobre datos de voz en turco, en dos fases: un preentrenamiento seguido de dos etapas de SFT (stage 1 y stage 2) orientadas al bloqueo de voz (voice lock) y a mejorar la cobertura de enunciados cortos. El modelo se concibe como un sintetizador de un unico hablante objetivo, sin capacidad de clonacion de voz. El model card no detalla el numero de tokens de audio ni la composicion completa del dataset de entrenamiento.

## Capacidades

- Sintesis de voz en turco a 48 kHz mono a partir de texto a nivel de caracter.
- Prosodia sensible a la puntuacion: el model card documenta con un experimento comparativo la diferencia de entonacion entre una misma frase con punto y con interrogacion, manteniendo la misma identidad de hablante.
- Procesamiento sin tokenizador fonetico ni G2P, lo que simplifica el pipeline de inferencia y evita errores de conversion grafema-fonema.
- Inferencia con velocidad de tiempo real en GPU y CPU de sobremesa: RTF 0,10-0,11 en RTX 4090 y 0,70 en CPU de un Apple M3 (fp32).
- Concurrencia: 9,4 segundos de audio por segundo a concurrencia 4 en RTX 4090.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio de entrada: es estrictamente un modelo TTS de texto a voz.
- No soporta clonacion de voz ni control de hablante; el modelo genera una unica voz objetivo.

## Casos de uso

- Audiolibros y narracion en turco: el modelo genera audio a 48 kHz con una voz consistente y prosodia sensible a la puntuacion, adecuado para convertir texto largo en narracion sin necesidad de fonemas manuales.
- Sistemas de atencion al cliente por voz en turco: integrable en pipelines de telefonia o de chat con voz mediante Inferencia de bajo coste (1,5 GB de VRAM y TTFT de ~0,5 s en RTX 4090), lo que permite desplegar respuestas habladas en tiempo real en servidores modestos.
- Lectura automatica de notificaciones y alertas: al no requerir G2P y admitir inferencia en CPU de portatil Apple M3 (RTF 0,70), puede ejecutarse localmente en aplicaciones de escritorio o movil para leer mensajes en voz alta.
- Accesibilidad para personas con discapacidad visual: la baja huella de memoria (0,7 GB de repo, 1,5 GB de VRAM) permite embebido en entornos con recursos limitados para leer contenido en turco.
- Generacion de audio para contenido educativo o e-learning: el control prosodico via puntuacion facilita la produccion de enunciados, preguntas y exclamaciones con entonacion adecuada sin ajuste manual.
- Prototipado rapido de interfaces de voz y agentes conversacionales: al publicarse bajo Apache-2.0 con codigo de inferencia y pipeline de entrenamiento, sirve como base para experimentos academicos o de producto en turco, incluyendo fine-tuning sobre el pipeline liberado.
- Generacion de datos sinteticos de audio en turco: puede usarse para aumentar datasets de ASR o de reconocimiento de voz en turco, dado el WER del 8,0 % reportado en la evaluacion.

## Benchmarks y rendimiento

Los datos disponibles en el model card se refieren a la evaluacion Freya-TR-Eval. No se han publicado resultados de benchmarks estandar como MMLU o HumanEval (no aplican a un modelo TTS) en la informacion disponible; los resultados publicados son de fidelidad de transcripcion de la voz sintetizada y de velocidad.

| Metrica | FreyaTTS-small | XTTS-v2 | F5-TTS |
|---|---|---|---|
| WER en Freya-TR-Eval | 8,0 % | 11,1 % | 24,3 % |
| CER en Freya-TR-Eval | 3,0 % | no disponible | no disponible |
| Posicion entre modelos TTS turcos abiertos < 1B | 3 de 7 | no disponible | no disponible |

| Metrica de rendimiento | Valor |
|---|---|
| RTF en RTX 4090 | 0,10-0,11 |
| TTFT en RTX 4090 | ~0,5 s |
| VRAM en RTX 4090 | 1,5 GB |
| Throughput en RTX 4090 (concurrencia 4) | 9,4 s de audio/s |
| Comparativa frente a VoxCPM2 (2B) | ~3,2x mejor RTF y ~3,7x menos VRAM |
| RTF en CPU de Apple M3 (fp32) | 0,70 |
| RTF en Apple M3 con Core ML | ~0,12 extremo a extremo |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB en RTX 4090 segun el model card; el modelo tiene 183,2 millones de parametros y pesos safetensors en un repo de 0,7 GB, por lo que en fp32 rondaria ~0,75 GB de pesos mas el decodificador de audio (AudioVAE2) y buffers intermedios.
- GPU recomendadas: RTX 4090 segun las mediciones publicadas; el perfil de memoria permite GPUs consumer ampliamente, aunque el model card no detalla resultados en otras GPU.
- Cabe en GPU consumer: si, el model card confirma ejecucion en RTX 4090 con 1,5 GB de VRAM; el tamano de pesos permite inferencia en GPU consumer de gama media-alta sin datos especificos publicados.
- CPU: RTF 0,70 en CPU de Apple M3 en fp32; ~0,12 con Core ML en Apple silicon. En CPU x86 no hay datos publicados.
- Opciones de despliegue: libreria propia `freyatts` (pip install tras clonar el repo), con `FreyaTTS.from_pretrained` y `tts.synthesize`; exportacion a Core ML para Apple silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de ~0,5 s y 9,4 s de audio por segundo a concurrencia 4 en RTX 4090; RTF de 0,10-0,11.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Rendimiento (WER) | Disponibilidad |
|---|---|---|---|---|---|
| FreyaTTS-small | 183,2 M | Turco | Apache-2.0 | 8,0 % en Freya-TR-Eval | Pesos abiertos en Hugging Face y repo GitHub |
| FreyaTTS-large | no disponible | Turco | comercial (acceso bajo contacto) | no disponible; superior naturalidad y expresividad segun el autor | Acceso comercial |
| XTTS-v2 | no disponible | Multilingue | no disponible | 11,1 % en Freya-TR-Eval | no disponible en la informacion |
| F5-TTS | no disponible | no disponible | no disponible | 24,3 % en Freya-TR-Eval | no disponible en la informacion |
| VoxCPM2 (AudioVAE2) | 2 B | no disponible | Apache-2.0 | no disponible | Usado como componente de espacio latente; FreyaTTS-small reporta ~3,2x mejor RTF y ~3,7x menos VRAM |

En la comparativa de modelos TTS turcos abiertos por debajo de 1000 millones de parametros, FreyaTTS-small ocupa la tercera posicion de siete evaluados en Freya-TR-Eval.

## Limitaciones y advertencias

- Un solo hablante: el modelo esta entrenado con una voz objetivo fija y no admite clonacion de voz ni seleccion de hablante; cualquier aplicacion que requiera identidades vocales distintas no es cubierta por este modelo.
- Solo turco: el model card declara el idioma `tr`; el comportamiento en otros idiomas no esta documentado ni validado, por lo que no debe asumirse capacidad multilingue.
- Riesgo de errores de pronunciacion y alucinacion: aunque el WER es del 8,0 %, persisten errores en nombres propios, prestamos, numeros y abreviaturas, propios de modelos sin G2P; en produccion conviene revisar textos con contenido numerico o extranjero.
- Prosodia dependiente de la puntuacion: el model card presenta la sensibilidad a la puntuacion como una caracteristica experimental, no como una garantia; no se documenta control fino de duracion, pausa, enfasis o velocidad.
- Calidad inferior a la version comercial: FreyaTTS-small es el miembro abierto y compacto; FreyaTTS-large se describe con mayor naturalidad y expresividad, lo que implica que el modelo abierto no es el techo de calidad de la familia.
- Restricciones de licencia: Apache-2.0 permite uso comercial e integrarlo en productos con atribucion; debe conservarse el aviso de licencia y el archivo NOTICE/cambios si se modifica o redistribuye. No obstante, esta copia en el Hub es una redistribucion hecha por turkishai; el autor recomienda atribuir la obra original de freyavoice y consultar el commit referencia.
- Estado del repo: el perfil en Hugging Face es un espejo de freyavoice/freya-tts-small; los identificadores antiguos `freyavoice/freya-tts` y `freyavoice/Freya-TTS` redirigen al actual, lo que puede afectar a pipelines que usen identificadores antiguos.
- Caveat de produccion: la inferencia depende de la libreria propia `freyatts` instalada desde el repositorio, no de un runtime estandar de vLLM o llama.cpp; la ausencia de cuantizaciones documentadas puede dificultar el despliegue en entornos con restricciones de memoria muy estrictas o en plataformas moviles.

## Enlaces

- Modelo en Hugging Face (esta copia): https://huggingface.co/turkishai/freya-tts-small
- Modelo original: https://huggingface.co/freyavoice/freya-tts-small
- Version original concreta: https://huggingface.co/freyavoice/freya-tts-small/tree/fd42f4f23a4f477f24138eb487ff0226b9e56913
- Repositorio GitHub: https://github.com/freyavoiceai/FreyaTTS
- Dataset de evaluacion Freya: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Dataset de evaluacion turca (Turkish AI): https://huggingface.co/datasets/mihuai/turkish-tts-eval
- Informe tecnico arXiv:2607.09530: https://arxiv.org/abs/2607.09530
- Componente AudioVAE2 (openbmb/VoxCPM2): https://huggingface.co/openbmb/VoxCPM2
- Tarjeta de experimento: https://turkishai-blog.static.hf.space/kartlar/freya-tts-small.html
- Articulo relacionado (turce ses verisi): https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Listado de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Sitio del desarrollador original: https://freyavoice.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
