# Risim-hanse/VibESVC2

## Resumen

VibE-SVC2 (Vibrato Expression & Independent Pitch / Timbre Singing Voice Conversion) es un sistema de conversion de voz cantada (SVC, singing voice conversion) desarrollado por Risim-hanse y publicado originalmente por el autor castlechoi. El modelo convierte una grabacion de voz cantada en otra preservando o modificando de forma independiente el contenido melodico, la expresion de vibrato y el timbre vocal. Resuelve un problema concreto: la mayoria de sistemas SVC tratan el vibrato como parte inseparable de la melodia, lo que impide controlarlo de forma aislada; VibE-SVC2 lo descompone mediante una transformada wavelet y lo modela como un estilo independiente.

Tecnicamente se apoya en un nucleo de difusion (20 capas, 512 canales, 256 de dimension oculta, 1.000 timesteps, muestreo con dpm-solver++) combinado con un front-end de senal que incluye extraccion de F0 con RMVPE, representaciones HuBERT-soft a 16 kHz y un vocoder BigVGAN v2, todo operando a 24 kHz. El sistema se distribuye como un conjunto de checkpoints especializados: dos backbones de difusion para pitch y timbre (55,05 M parametros cada uno) y cuatro convertidores de estilo wavelet basados en DWT Daubechies-10 de 4 niveles, en variantes target-ID y zero-shot.

Es relevante porque ofrece control continuo y desacoplado de parametros expresivos (extension y tasa de vibrato, tecnicas vocales como belt, breathy o vocal fry) sobre una licencia MIT, algo poco habitual en el ecosistema SVC, donde predominan licencias restrictivas. Los checkpoints suman aproximadamente 3,02 GiB y el repositorio completo 3,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (20 capas, 512 canales, 256 hidden) + front-end RMVPE/HuBERT-soft + vocoder BigVGAN v2 + convertidores de estilo wavelet DWT db10 de 4 niveles |
| Parametros totales | Backbone pitch: 55.049.798; backbone timbre: 55.050.822; convertidor pitch/energy target-ID: 35.327.233 cada uno; convertidor zero-shot: 18.680.321 cada uno (discriminadores opcionales no incluidos en el computo de inferencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo audio-to-audio; opera por segmentos de audio, no por contexto de tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la salida depende del contenido vocal de entrada; no se documenta cobertura linguistica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con ficheros `config.yaml` asociados |

## Arquitectura y entrenamiento

El sistema es un pipeline hibrido de conversion audio-a-audio. La senal de entrada se procesa a 24 kHz con hop de 256; la F0 se extrae con RMVPE y las representaciones de contenido con HuBERT-soft (16 kHz, hop 320, 256 canales). El nucleo es un modelo de difusion de 20 capas y 512 canales que genera contornos de pitch y de energia, y la sintesis final la realiza BigVGAN v2. El muestreo usa dpm-solver++ con un factor de aceleracion de 10x sobre los 1.000 timesteps de entrenamiento. Una innovacion central es la descomposicion wavelet de la F0 con Daubechies-10 (ventana 1024, hop 256) en 4 niveles, que separa el contorno de vibrato de la melodia base y permite escalar de forma independiente la extension y la tasa del vibrato con perfiles `global`, `inc_linear`, `dec_linear` y `sinusoidal`.

El entrenamiento se realizo en dos fases sobre datasets publicos. Los backbones de pitch y timbre se entrenaron 200.000 pasos sobre VocalSet (20 hablantes; 2 estilos de pitch y 4 estilos de timbre: straight, belt, breathy, vocal fry). Los convertidores de estilo wavelet target-ID (35,33 M parametros) se entrenaron 100.000 pasos (pitch) y 60.000 pasos (energy) sobre VocalSet, mientras que las variantes zero-shot (18,68 M parametros) se entrenaron 100.000 pasos sobre GTSinger con 3 hablantes. Se incluye una correccion de subarmonicos que suprime saltos de octava y caidas a no sonoro durante la extraccion de F0 en registros creaky o vocal fry. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Conversion de voz cantada audio-a-audio preservando el contenido melodico y linguistico de la fuente.
- Control independiente de la expresion de vibrato: extension y tasa ajustables de forma continua.
- Descomposicion wavelet de la F0 que separa vibrato de melodia base.
- Conversion conjunta de pitch y energia con convertidores de estilo dedicados.
- Transferencia de timbre vocal entre hablantes.
- Estilos vocales multiples: straight, belt, breathy y vocal fry.
- Modo target-ID con 20 hablantes de VocalSet (estilos straight y vibrato).
- Modo zero-shot con transferencia de referencia desde GTSinger (3 hablantes).
- Conversion conjunta de estilo y timbre (`vibe_timbre` combinado con contornos de pitch y energia convertidos).
- Correccion de subarmonicos para registros creaky y vocal fry.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Produccion musical y maquetas de voz: sustituir la voz de un cantante de referencia por la de otro interprete manteniendo la melodia, util para generar demos antes de la grabacion final con el interprete definitivo.
- Edicion expresiva de vibrato en postproduccion: ajustar la extension y la tasa del vibrato de una toma ya grabada sin re-grabar, gracias a los perfiles `global`, `inc_linear`, `dec_linear` y `sinusoidal`.
- Doblaje cantado y localizacion: adaptar una interpretacion vocal a otro registro o timbre conservando la curva melodica original, con el modo zero-shot para voces no presentes en el conjunto de entrenamiento.
- Creacion de coros y capas armonicas: generar variaciones de timbre de una misma linea vocal para construir coros sinteticos con coherencia melodica.
- Investigacion en sintesis y conversion de voz: el pipeline es reproducible y esta bajo MIT, lo que permite experimentar con la descomposicion wavelet de F0 y los convertidores de estilo como linea base.
- Prototipado de herramientas de entrenamiento vocal: usar los estilos straight, belt, breathy y vocal fry para ilustrar tecnicas vocales a estudiantes con ejemplos sintetizados a partir de su propia voz.
- Restauracion o reestilizacion de grabaciones: convertir tomas con tecnicas vocales no deseadas (por ejemplo, vocal fry no intencionado) hacia un estilo straight o belt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los checkpoints de inferencia (generadores) suman aproximadamente 2,04 GiB en disco; en FP32 el conjunto de generadores ronda los 2 GB de pesos, por lo que con overhead de activaciones y el vocoder BigVGAN v2 se puede estimar un consumo en torno a 4-6 GB de VRAM, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: no disponibles de forma oficial. Por tamano de pesos, una GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) deberia poder ejecutar la inferencia; para procesamiento por lotes se recomiendan A100 o H100.
- Cabe en GPU consumer: previsiblemente si, en modelos con 8 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: el modelo se distribuye como checkpoints PyTorch (`.pt`) con `config.yaml`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio). El despliegue requiere el codigo del repositorio GitHub del autor.
- Latencia y throughput: no disponibles. El muestreo con dpm-solver++ ofrece una aceleracion de 10x sobre los 1.000 timesteps, pero no se publican cifras de tiempo real ni de factor en tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| VibE-SVC2 | 55,05 M (backbone) + convertidores de estilo | 24 kHz, hop 256 | MIT | Hugging Face, ModelScope, Google Drive |
| Modelos SVC de difusion tipo DiffSinger / DiffSVC | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |
| Modelos SVC basados en HuBERT + vocoder (familia So-VITS-SVC) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento objetivo frente a alternativas no esta cuantificado.
- El modelo se entrena sobre VocalSet (20 hablantes) y GTSinger (3 hablantes); la generalizacion a voces fuera de esos conjuntos depende del modo zero-shot y puede degradarse.
- No se documenta cobertura linguistica; el modelo opera sobre representaciones HuBERT-soft y no garantiza fidelidad fonetica en idiomas poco representados en los datos de entrenamiento.
- Riesgo de artefactos en registros extremos (creaky, vocal fry) pese a la correccion de subarmonicos; el autor la incluye precisamente porque los saltos de octava y las caidas a no sonoro son un problema conocido.
- La licencia MIT permite uso comercial, pero los datasets de origen (VocalSet, GTSinger) pueden tener sus propias condiciones que conviene revisar antes de un despliegue comercial.
- El repositorio es un espejo de una release en Google Drive; la procedencia y el mantenimiento dependen del autor original (castlechoi), no del uploader en Hugging Face.
- No hay cuantizaciones publicadas (GGUF, etc.), lo que limita el despliegue en entornos de muy baja VRAM.
- El pipeline requiere multiples componentes (RMVPE, HuBERT-soft, BigVGAN v2) y ficheros de configuracion; un error de versionado entre ellos puede producir salidas corruptas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Risim-hanse/VibESVC2
- Hugging Face (dataset): https://huggingface.co/datasets/Risim-hanse/VibESVC2
- ModelScope (modelo): https://www.modelscope.ai/models/Risim-Hanse/VibESVC2
- ModelScope (dataset): https://www.modelscope.ai/datasets/Risim-Hanse/VibESVC2
- Paper: https://arxiv.org/abs/2606.17126
- Trabajo previo: https://arxiv.org/abs/2505.20794
- Codigo: https://github.com/castlechoi/VibE-SVC2
- Demo de audio: https://castlechoi.github.io/VibE-SVC2-demo/
- Release original (Google Drive): https://drive.google.com/drive/folders/1HJfU-MVYvlJVV1jkeXln8jJfdHAbC0N0
- Licencia: https://huggingface.co/Risim-hanse/VibESVC2/blob/main/LICENSE
