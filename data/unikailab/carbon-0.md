# UnikAILab/Carbon-0

## Resumen

Carbon 0 es un modelo de lenguaje conversacional de pequeno tamano desarrollado por UnikAI Lab (Vihaan Agrawal), construido sobre la arquitectura bioinspirada BIB-3. Su rasgo diferencial es que se entrena integramente con reglas de aprendizaje local, sin retropropagacion en ninguna etapa, y dispone de un mecanismo de consolidacion durante el "sueno" que transfiere hechos nuevos a una capa personal por usuario. El modelo opera a nivel de caracter (49 simbolos) y esta orientado a generacion de texto en ingles.

La relevancia de Carbon 0 es principalmente investigadora: demuestra que un modelo de 25,27 millones de sinapsis hacia adelante (47,67 millones en total con retroalimentacion) puede aprender hechos nuevos durante una fase de sueno y recuperarlos en sus propias palabras con un 69% de acierto (92% en eleccion multiple entre 11 opciones), sin reglas de memoria escritas a mano. Todo el entrenamiento se realizo en aproximadamente 7,5 horas sobre una GPU gratuita de Kaggle, con unos 232 millones de caracteres de datos.

Es un lanzamiento de investigacion: el modelo es pequeno, su calidad linguistica es limitada y sus propios autores senalan que las limitaciones forman parte del resultado. La licencia es Apache 2.0 para codigo y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BIB-3 brain architecture: corteza con credito local, hipocampo, sueno y voces de memoria |
| Parametros totales | 25,27 M sinapsis hacia adelante; 47,67 M en total (con retroalimentacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria de las ultimas 8 palabras y traza de grupos de letras recientes) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (`.pt`): `carbon0_device.pt` (170 MB) y `carbon0_base.pt` (938 MB) |

## Arquitectura y entrenamiento

Carbon 0 se basa en la arquitectura BIB-3, compuesta por seis capas de 2048 neuronas que aprenden unicamente a partir de senales locales. Los errores se propagan hacia abajo mediante conexiones de retroalimentacion separadas y aprendidas, no mediante retropropagacion. El sistema incorpora una traza decreciente de grupos de letras recientes y una memoria de las ultimas 8 palabras para seguir el hilo de una frase, un hipocampo que almacena los momentos de cada conversacion y una fase de sueno que reproduce los momentos del dia mezclados con conversacion general y los transfiere a la capa personal del usuario.

El entrenamiento sigue etapas vitales: infancia (texto general), escuela (lecciones), practica (aprendizaje por recompensa) y base congelada, tras lo cual cada usuario dispone de una vida propia con su capa personal acotada y su memoria. Los datos de entrenamiento suman aproximadamente 232 millones de caracteres procedentes de dialogos y texto simple con licencia abierta (OpenAssistant/oasst2, allenai/soda, google/Synthetic-Persona-Chat y roneneldan/TinyStories). El entrenamiento completo requirio unas 7,5 horas en una GPU gratuita de Kaggle. Una noche de aprendizaje en CPU (4 hilos) tarda 37,5 segundos y anade 2,8 MB.

## Capacidades

- Generacion de texto conversacional en ingles a nivel de caracter (49 simbolos).
- Aprendizaje de hechos nuevos durante la fase de sueno (`/sleep`) y recuperacion en conversaciones posteriores.
- Recuperacion en palabras propias: 69% de acierto con reglas de memoria desactivadas; 92% en eleccion multiple entre 11 opciones.
- Memoria personal por usuario, persistida en `~/.carbon0/<name>.pt`.
- Comandos de gestion de sesion: `/sleep`, `/new`, `/forget`, `/quit`.
- Ejecucion en CPU con PyTorch.
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre aprendizaje sin retropropagacion: Carbon 0 sirve como banco de pruebas reproducible para estudiar reglas de aprendizaje local, credito local y consolidacion tipo sueno en modelos pequenos.
- Estudio de aprendizaje continuo por usuario: el mecanismo de capa personal permite experimentar con memorizacion de hechos a largo plazo y medir su degradacion (por ejemplo, retencion del 75% a 5 dias y del 42% a 15 dias).
- Experimentos de consolidacion durante el sueno: la fase `/sleep` permite comparar estrategias de repeticion y mezcla con conversacion general, con metricas de dano a la charla general (+0,051 bits en una noche).
- Docencia y divulgacion: al ejecutarse en CPU y entrenarse en horas sobre hardware gratuito, es adecuado para demostraciones en aula de arquitecturas bioinspiradas y aprendizaje local.
- Prototipado de asistentes con memoria personal: aunque la calidad linguistica es limitada, el diseno de capa personal por usuario sirve como referencia para sistemas que deban recordar hechos entre sesiones.
- Analisis de eficiencia de memoria: la comparativa frente a un Transformer de 24,14 M parametros (2,8 MB extra frente a 1550,8 MB por noche de aprendizaje) lo convierte en un caso de estudio sobre coste de almacenamiento en aprendizaje continuo.
- Evaluacion de riesgos de memorizacion: la comprobacion de fuente (7/12 aciertos con momentos almacenados desactivados frente a 1/12 solo con momentos) permite estudiar si el recuerdo proviene de los pesos o de texto almacenado.

## Benchmarks y rendimiento

Aprendizaje de hechos nuevos en sueno, recuperados en palabras propias (reglas de memoria desactivadas; cada hecho contado 3 veces, 4 lineas de otra charla, una noche de sueno, 48 preguntas):

| Condicion | Palabras propias | Eleccion multiple | Dano a charla general |
|---|---|---|---|
| Sin aprendizaje (control) | 4% | 8% | +0,000 bits |
| Una noche de sueno | 69% | 92% | +0,051 bits |

Retencion de hechos frente a un Transformer del mismo tamano (eleccion multiple, chat y texto guardado borrados antes de preguntar):

| Prueba | Carbon 0 | Transformer (24,14 M, ajustado cada noche con replay) |
|---|---|---|
| Color ligado al objeto correcto / intercambiado | 98% / 2% | 95% / 5% |
| Nombre | 83% | 100% |
| Gustos | 97% | 100% |
| Evento | 67% | 100% |
| Hechos a 5 dias | 75% | 96% |
| Hechos a 15 dias | 42% | No medido |
| Hechos a 40 dias (por edad 0-9 / 10-19 / 20-29 / 30-39 dias) | 17,5 / 15 / 32,5 / 25% | 60 / 70 / 72,5 / 70% |
| Dano a charla general a 5 / 40 dias | +0,024 / +0,030 bits | +0,044 / +0,052 bits |
| Una noche de aprendizaje (4 hilos CPU) | 37,5 s, 2,8 MB extra | 128,3 s, 1550,8 MB extra |

Aprendizaje durante la conversacion sin sueno (reglas de memoria desactivadas): no produce recuerdo en palabras propias y todas las tasas de aprendizaje probadas danaron la charla general por encima del limite de +0,05 bits (mejor caso: 46% en eleccion multiple, 6% en palabras propias, +0,087 bits).

Lenguaje: bits por caracter en dialogo SODA retenido (menor es mejor): Carbon 0 1,118; Transformer 0,808.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecutarse en CPU con PyTorch (`carbon0_device.pt` ocupa 170 MB; `carbon0_base.pt`, 938 MB).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una GPU gratuita de Kaggle.
- Cabe en cualquier GPU de consumo y en CPU; una noche de aprendizaje tarda 37,5 s en 4 hilos de CPU y anade 2,8 MB.
- Opciones de despliegue: script propio `carbon0_chat.py` con PyTorch y NumPy (`pip install torch numpy`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon 0 | 25,27 M (47,67 M con retroalimentacion) | No disponible (memoria de 8 palabras) | 69% palabras propias / 92% eleccion multiple en hechos aprendidos en sueno; 1,118 bits por caracter en SODA | Apache 2.0 | Hugging Face y GitHub |
| Transformer de referencia (24,14 M) | 24,14 M | No disponible | 95-100% en eleccion multiple a corto plazo; 60-72,5% a 40 dias; 0,808 bits por caracter en SODA | No disponible | No disponible |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte de que Carbon 0 es un lanzamiento de investigacion: es pequeno y su lenguaje es tosco.
- La model card incluye reglas escritas a mano en el chat por defecto (`carbon0_chat.py`): una regla de recuperacion que busca las palabras del usuario en el chat guardado, copia de palabras nuevas letra a letra, respuestas fijas a preguntas como "quien eres" y "no lo se todavia, puedes decirmelo?" para preguntas personales. Ninguno de los resultados publicados usa estas reglas; deben desactivarse con `--pure` para evaluar lo aprendido en los pesos.
- Aprender durante la conversacion sin sueno no produce recuerdo en palabras propias y dana la charla general por encima del limite de +0,05 bits.
- La retencion de hechos decae con el tiempo: 75% a 5 dias y 42% a 15 dias; a 40 dias, entre 15% y 32,5% segun la edad del hecho.
- La calidad linguistica medida en bits por caracter (1,118) es peor que la de un Transformer del mismo tamano (0,808).
- Solo soporta ingles y opera a nivel de caracter, lo que limita la fluidez.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; el modelo puede producir texto incorrecto por su baja calidad linguistica.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de calidad para produccion.
- La model card esta truncada en la seccion de limitaciones ("Needs repeti..."), por lo que puede haber advertencias adicionales no recogidas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/UnikAILab/Carbon-0
- GitHub (codigo, notebooks, logs y paper): https://github.com/tgakathunderr/Carbon-0
