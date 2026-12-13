# oswaldqi/Lumine2

## Resumen

Lumine 2 es un agente generalista multimodal para videojuegos desarrollado por LumineResearch, construido mediante ajuste fino del modelo base Qwen3.5-9B. A diferencia de agentes anteriores limitados a entornos sinteticos o juegos retro, Lumine 2 observa la pantalla a 720p y 5 Hz, emite acciones de teclado y raton a 30 Hz y razona de forma adaptativa cuando la situacion lo requiere, reproduciendo el comportamiento de un jugador humano. Se presenta como el primer agente abierto capaz de completar las tramas principales completas de juegos AAA modernos, incluidos titulos no vistos durante el entrenamiento.

El modelo emplea la arquitectura de Qwen3.5-9B, que combina Gated DeltaNet con atencion completa, y anade cinco tokens especiales para estructurar pensamientos y acciones. Su ventana de contexto de 128K tokens le permite mantener hasta 120 fotogramas recientes (24 segundos) y 15 episodios de razonamiento previos, gestionados mediante inferencia SASH para sostener partidas de decenas de horas sin degradacion del contexto.

La relevancia actual de Lumine 2 radica en su eficiencia de despliegue: funciona en tiempo real en una unica GPU de consumo RTX 5090 compartida con el propio juego, con un pico de 14,1 GB de VRAM y una latencia media de 136 ms por paso. El modelo se distribuye con licencia Apache 2.0, lo que facilita su reproduccion e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (Gated DeltaNet + atencion completa) |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128K tokens (hasta 120 fotogramas recientes + 15 episodios de razonamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lumine 2 parte de Qwen3.5-9B, un transformer hibrido que intercala capas de Gated DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion completa. Sobre esta base, el ajuste fino introduce cinco tokens especiales que delimitan pensamientos y acciones: etiquetas thought, etiquetas action y un separador de accion. Cada paso produce opcionalmente un pensamiento seguido de exactamente una accion compuesta por un campo de raton y seis fragmentos de teclas, cubriendo los siguientes 200 ms de juego.

El entrenamiento utiliza el dataset LumineResearch/Lumine2-data y sigue una receta de ajuste supervisado sobre trazas de juego, aunque la model card no detalla el numero exacto de tokens ni la composicion completa del corpus. La innovacion principal es el modo Adaptive Thinking, en el que el primer token de cada paso decide si el modelo razona antes de actuar; los pasos con razonamiento se almacenan como episodios en memoria de largo plazo, y el servidor de inferencia fuerza un pensamiento si han transcurrido 119 pasos consecutivos sin razonar (unos 24 segundos). La gestion de esta memoria dual (fotogramas recientes y episodios pasados) se realiza mediante inferencia SASH.

## Capacidades

- Percepcion visual de capturas de pantalla a 720p con frecuencia de 5 Hz.
- Emision de acciones de teclado y raton a 30 Hz, con un campo de movimiento de raton y seis fragmentos de teclas por paso.
- Razonamiento adaptativo: decide cuando pensar y cuando actuar directamente, con modo Instant alternativo.
- Memoria de dos escalas temporales: 24 segundos de fotogramas recientes mas episodios de razonamiento que abarcan minutos.
- Generalizacion a juegos no vistos durante el entrenamiento, incluidos contenidos descargables de titulos conocidos.
- Comprension de interfaces de juego en ingles y chino, con pensamiento interno habitualmente en chino en la version estandar.
- Ejecucion autonoma de tramas principales completas de juegos AAA durante decenas de horas.
- Capacidad multimodal de entrada imagen-texto y salida conversacional estructurada.

## Casos de uso

- Investigacion en agentes autonomos: reproducir los resultados del informe tecnico ejecutando el modelo sobre Cyberpunk 2077 o Genshin Impact, gracias a que la version estandar es la evaluada en el paper y mantiene el mismo pipeline de inferencia.
- Benchmarking de agentes generalistas: utilizar las 35 partidas evaluadas (14 de ellas no vistas) como suite de referencia para comparar nuevos agentes de juego con una linea base reproducible y de codigo abierto.
- Automatizacion de pruebas de videojuegos: un agente que juega de forma autonoma durante horas puede detectar bloqueos, errores de progresion o problemas de interfaz en fases tempranas del desarrollo, operando en tiempo real sobre una GPU de consumo.
- Investigacion en memoria de largo plazo: el esquema de episodios y fotogramas recientes con inferencia SASH sirve como banco de pruebas para estudiar como los modelos mantienen coherencia durante decenas de horas sin agotar el contexto.
- Estudios de razonamiento adaptativo: el modo Adaptive Thinking permite analizar cuando un agente decide pensar frente a actuar por reflejo, con umbrales configurables y forzado automatico tras 119 pasos sin razonamiento.
- Demostraciones y divulgacion: al caber en una RTX 5090 compartida con el juego, el modelo permite montar demos en vivo de agentes que juegan en tiempo real sin infraestructura de centro de datos.
- Desarrollo de asistentes de juego para usuarios: la version Lumine2-EN, con mayor proporcion de ingles, esta pensada para jugadores angloparlantes que quieran pensamientos en ingles en juegos con interfaz en ingles.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks numericos al estilo MMLU o HumanEval, sino resultados de evaluacion en entornos de juego. Los datos disponibles son los siguientes:

| Metrica | Resultado |
|---|---|
| Cyberpunk 2077 (trama principal completa) | 23,7 h, mas rapido que el jugador humano medio |
| Marvel's Spider-Man 2 (trama principal) | ~23 h |
| Genshin Impact (arco de Mondstadt, cuenta nueva) | 14,3 h |
| World of Warcraft (personaje nuevo a nivel 31) | 21 h |
| Juegos evaluados | 35 (14 no vistos en entrenamiento) |
| Frecuencia de percepcion | 5 Hz (720p) |
| Frecuencia de acciones | 30 Hz |
| Latencia media por paso | 136 ms |
| VRAM pico | 14,1 GB (RTX 5090 D v2 compartida con el juego) |

No se han publicado resultados de benchmarks estandar de lenguaje en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,1 GB en pico segun la model card, con pesos en safetensors de aproximadamente 19,3 GB en el repositorio (el pico medido corresponde al despliegue real del agente).
- GPU recomendada: una unica RTX 5090 (probada la variante RTX 5090 D v2), suficiente para ejecutar el modelo en tiempo real junto al juego.
- Cabe en GPU de consumo: si, en RTX 5090; no se han documentado pruebas en GPU de gama inferior.
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; la model card menciona un servidor de inferencia propio con gestion SASH.
- Latencia y throughput: 136 ms de media por paso, con percepcion a 5 Hz y acciones a 30 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 | ~9,65 mil millones | 128K | Agente generalista de juego multimodal | Apache 2.0 | Hugging Face |
| Lumine2-EN | ~9,65 mil millones (misma receta) | 128K | Variante con mayor proporcion de ingles | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9 mil millones | no disponible | Modelo de lenguaje y vision general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros agentes de juego en la informacion proporcionada. La comparativa con el modelo base se limita a la relacion de derivacion, ya que Lumine2 anade tokens especiales y ajuste especifico para juego.

## Limitaciones y advertencias

- La version estandar Lumine2 piensa habitualmente en chino aunque la interfaz del juego este en ingles; para pensamientos en ingles debe usarse Lumine2-EN, que no ha sido evaluada con el mismo rigor.
- El modelo esta especializado en juego y no se ha validado como asistente general; su uso fuera de entornos de juego no esta documentado.
- Los resultados de generalizacion se limitan a los 35 juegos evaluados; el comportamiento en generos o motores no representados puede degradarse.
- Riesgo de alucinacion en el razonamiento interno: los episodios de memoria pueden contener decisiones erroneas que persistan durante minutos.
- La latencia de 136 ms por paso y el pico de 14,1 GB se midieron en una RTX 5090 D v2 concreta; en hardware inferior el rendimiento en tiempo real no esta garantizado.
- Aunque la licencia es Apache 2.0, el uso comercial del agente sobre videojuegos puede estar sujeto a los terminos de servicio de cada titulo, que no se abordan en la model card.
- No se documentan sesgos especificos ni tecnicas de alineacion mas alla del ajuste supervisado descrito.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oswaldqi/Lumine2
- Repositorio original del autor: https://huggingface.co/LumineResearch/Lumine2
- Variante en ingles: https://huggingface.co/LumineResearch/Lumine2-EN
- Pagina del proyecto: https://www.lumine2-ai.org/
- Repositorio GitHub: https://github.com/LumineResearch/Lumine2
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Informe tecnico (arXiv 2612.02332): https://arxiv.org/abs/2612.02332
- Referencia adicional (arXiv 2511.08892): https://arxiv.org/abs/2511.08892
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
