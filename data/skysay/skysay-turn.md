# skysay/skysay-turn

## Resumen

Skysay Turn es un clasificador de audio orientado a la deteccion de fin de turno (end-of-turn, EOT) en conversaciones de voz. Lo desarrolla el autor skysay como research preview (version R08) y se construye como un cabezal de 148.467 coeficientes entrenados sobre el detector congelado ISSEN-EOT, que a su vez se apoya en Qwen3-ASR-1.7B. Su tarea es estimar si quien habla ha terminado su intervencion, de modo que un agente de voz pueda decidir cuando empezar a responder sin cortar al usuario.

El modelo combina el audio del interlocutor con la ultima pregunta completa entregada por el agente, usando multilingual E5 small para el contexto de la pregunta, y un temporizador separado (version 0.15) que traduce la puntuacion en un retardo solicitado. No genera texto ni voz: solo produce una decision de temporizacion. La relevancia actual radica en que los agentes de voz necesitan distinguir pausas continuativas de finales reales, y este trabajo documenta explicitamente que la mayor parte de la mejora frente a Smart Turn v3.2 proviene del detector base, no del cabezal propio.

El repositorio ocupa 0,0 GB y los metadatos del Hub declaran 157.728 parametros de pesos completos. No incluye AutoModel de Transformers ni endpoint alojado: la inferencia se ejecuta en local mediante un runtime Python incluido en un ZIP, con dependencias upstream fijadas de 5,54 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal clasificador (0.14 Rich) sobre detector congelado ISSEN-EOT, basado en Qwen3-ASR-1.7B; contexto de pregunta con multilingual E5 small |
| Parametros totales | 157.728 (metadatos del Hub); 148.467 coeficientes aprendidos en el cabezal Skysay |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de 668.524 bytes) |
| Idiomas soportados | multilingue (etiqueta del modelo); benchmark EOT-Bench de 14 idiomas; lista concreta no disponible |
| Licencia | skysay-research-preview (license: other, con NOTICE.md) |
| Formato de pesos | safetensors (model.safetensors) mas runtime Python en ZIP |

## Arquitectura y entrenamiento

Skysay Turn no es un modelo generativo, sino un clasificador de audio para turn-taking. El componente propio es un cabezal de 148.467 coeficientes que ajusta la salida de ISSEN-EOT, un detector congelado construido sobre Qwen3-ASR-1.7B. Para incorporar el contexto conversacional, el sistema utiliza multilingual E5 small sobre la ultima pregunta completa del agente, de modo que la misma palabra puede recibir una espera distinta segun lo que se haya preguntado. El host debe suministrar los eventos de actividad de voz (VAD) y no se necesita transcripcion del interlocutor.

El cabezal se ajusto sobre 18.964 pausas publicas de desarrollo, sin grabaciones de clientes de Skysay. El sistema se complementa con un temporizador independiente (version 0.15) que mapea la puntuacion a un retardo solicitado. El autor documenta que el scoring head sin modificar de ISSEN-EOT ya daba 660 ms en el benchmark multilingue frente a 656 ms de Skysay Turn, por lo que la mejora sobre Smart Turn v3.2 procede mayoritariamente del detector base. El runtime se probo con Python 3.12 sobre Apple Silicon MPS y requiere descargar aparte 5,54 GB de entradas upstream fijadas.

## Capacidades

- Clasificacion de audio para deteccion de fin de turno (end-of-turn) en tiempo real.
- Estimacion de si el interlocutor ha terminado de hablar, con salida de puntuacion y retardo solicitado.
- Condicionamiento por contexto: combina el audio del usuario con la ultima pregunta completa del agente.
- Funcionamiento multilingue, evaluado en un benchmark de 14 idiomas.
- No requiere transcripcion del hablante ni genera texto o voz.
- Integracion con eventos de actividad de voz suministrados por el host.
- Ejecucion completamente offline tras la preparacion de dependencias.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modulo de temporizacion, no un agente.

## Casos de uso

- Agentes de voz en atencion al cliente: el clasificador decide cuando el cliente ha terminado su intervencion para que el agente empiece a responder; el estudio reporta 1.496 ms de espera media en el servicio en ingles de Singapur frente a 1.560 ms de Smart Turn v3.2.
- Sistemas de reservas telefonicas: el temporizador distingue respuestas cortas completas (un numero de personas) de entradas que continuan (un codigo de seis digitos), con 704 ms de espera tras el recuento y 1.984 ms tras el primer digito de un codigo en la prueba offline.
- IVR y enrutamiento de llamadas: al detectar el final de turno con menos decisiones prematuras (570 frente a 641 en 12.637 respuestas de servicio), se reducen las interrupciones durante menus y confirmaciones.
- Asistentes de voz multilingues: el modelo se evaluo en 14 idiomas con una espera media de 656 ms en el mejor punto de corte con hasta un 5% de cortes, lo que permite desplegar un unico modulo de temporizacion en mercados con varios idiomas.
- Prototipado de pipelines de voz en local: el ZIP incluye codigo, ejemplos, inventario del modelo y temporizador, y permite ejecutar comprobaciones del reloj sin descargar ningun modelo base, util para validar la integracion antes de montar el stack completo.
- Investigacion sobre turn-taking: el repositorio publica resultados agregados, por idioma y CSV de telefonos, junto con check_results.py para recalcular medias y diferencias ponderadas sin GPU, lo que facilita reproducir la aritmetica publicada.
- Filtro previo a la sintesis: al medir cuando puede empezar una respuesta antes de la generacion de texto, la sintesis de voz y la latencia de red, sirve para dimensionar presupuestos de latencia en agentes conversacionales.

## Benchmarks y rendimiento

| Prueba offline | Skysay Turn | Smart Turn v3.2 int8 |
|---|---:|---:|
| EOT-Bench de 14 idiomas, mejor espera media con <=5% de cortes | 656 ms | 886 ms |
| Servicio en ingles de Singapur, media en 11.801 exitos compartidos | 1.496 ms | 1.560 ms |
| Decisiones prematuras sobre 12.637 respuestas de servicio | 570 | 641 |
| 51 juegos de rol telefonicos grabados, espera ponderada incluyendo fallos | 1.756 ms | 1.518 ms |
| Finales perdidos sobre 1.680 finales telefonicos etiquetados | 62 | 48 |

Datos adicionales del estudio: en las repeticiones telefonicas el temporizador concedio respuesta en el 6,94% de las pausas continuativas frente al 10,73% de Smart Turn, ponderado por llamada e idioma; ninguno alcanzo el objetivo del 5%. En el benchmark multilingue, LiveKit Full v1.1 lidero con 517 ms y el scoring head sin modificar de ISSEN-EOT dio 660 ms. Un temporizador de servicio fijo logro simultaneamente esperas mas cortas y menos decisiones prematuras en solo 6 de los 14 idiomas.

## Requisitos de hardware

- El cabezal Skysay es minimo (668.524 bytes en safetensors), pero la inferencia exige cargar ISSEN-EOT sobre Qwen3-ASR-1.7B y multilingual E5 small: el autor indica que hacen falta 5,54 GB adicionales de entradas upstream fijadas, descargadas aparte.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los modelos base (1,7B mas E5 small) se situa en el orden de varios GB, aunque el autor no publica cifra de VRAM.
- GPU recomendadas: no disponible. El entorno probado es Python 3.12 con Apple Silicon MPS; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el unico hardware mencionado es Apple Silicon.
- Opciones de despliegue: cargador local incluido en el ZIP (skysay-turn-r08.zip); no hay AutoModel de Transformers, ni endpoint alojado, ni soporte declarado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de throughput; las esperas reportadas (656 ms en EOT-Bench, 1.496 ms en el servicio de Singapur) son tiempos de decision de turno, no latencia de inferencia del modelo.
- Las comprobaciones del reloj (check_clock.py) y el recalculo de resultados (check_results.py) pueden ejecutarse sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento EOT (14 idiomas, <=5% cortes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skysay Turn (R08) | 157.728 en el cabezal; detector ISSEN-EOT sobre Qwen3-ASR-1.7B | no disponible | 656 ms | skysay-research-preview | Hugging Face, runtime local en ZIP |
| Smart Turn v3.2 int8 | no disponible | no disponible | 886 ms | no disponible | no disponible |
| LiveKit Full v1.1 | no disponible | no disponible | 517 ms | no disponible | no disponible |
| ISSEN-EOT (scoring head sin modificar) | no disponible | no disponible | 660 ms | no disponible | Hugging Face (isseninc/issen-eot) |

## Limitaciones y advertencias

- Licencia skysay-research-preview (license: other): es una vista previa de investigacion; deben revisarse NOTICE.md y las condiciones antes de cualquier uso comercial.
- En los 51 juegos de rol telefonicos grabados el modelo fue peor que Smart Turn v3.2 int8 (1.756 ms frente a 1.518 ms) y perdio mas finales (62 frente a 48 de 1.680), por lo que no domina todos los escenarios.
- La tasa de decisiones prematuras en llamadas telefonicas fue del 6,94%, por encima del objetivo del 5% fijado por el autor; el sistema en vivo se mantuvo sin cambios.
- La mejora sobre Smart Turn procede en su mayor parte del detector base ISSEN-EOT, no del cabezal Skysay, segun el propio estudio.
- El archivo model.safetensors por si solo no puede realizar inferencia: requiere el runtime y 5,54 GB de dependencias upstream fijadas que deben revisarse antes de cargar.
- No hay AutoModel de Transformers ni endpoint alojado; solo se probo Python 3.12 con Apple Silicon MPS, y voces, sistemas operativos y hardware pueden alterar la salida.
- El ejemplo incluido es una ilustracion separada del protocolo de benchmark; el autor advierte de no ejecutar herramientas, pagos ni acciones externas a partir de una decision del temporizador.
- Riesgo de alucinacion no aplicable en el sentido generativo (no produce texto), pero si existe riesgo de decision erronea de fin de turno que corte al usuario.
- Sesgos conocidos y lista concreta de idiomas soportados: no disponibles.
- El estudio mide cuando puede empezar una respuesta antes de la generacion de texto, la sintesis de voz y la latencia de red; no refleja la latencia extremo a extremo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skysay/skysay-turn
- Licencia (NOTICE.md): https://huggingface.co/skysay/skysay-turn/blob/main/NOTICE.md
- Informe de seis paginas (PDF): https://huggingface.co/skysay/skysay-turn/resolve/main/Skysay-Turn.pdf
- Estudio y limitaciones (REPORT.md): https://huggingface.co/skysay/skysay-turn/blob/main/REPORT.md
- Modelo y runtime Python (ZIP): https://huggingface.co/skysay/skysay-turn/resolve/main/skysay-turn-r08.zip
- Guia de instalacion (QUICKSTART.md): https://huggingface.co/skysay/skysay-turn/blob/main/QUICKSTART.md
- Pesos (model.safetensors): https://huggingface.co/skysay/skysay-turn/resolve/main/model.safetensors
- Fuentes fijadas (pins.json): https://huggingface.co/skysay/skysay-turn/blob/main/pins.json
- Script de comparacion (compare.py): https://huggingface.co/skysay/skysay-turn/resolve/main/compare.py
- Script de verificacion (check_results.py): https://huggingface.co/skysay/skysay-turn/resolve/main/check_results.py
- Resultados agregados (results.json): https://huggingface.co/skysay/skysay-turn/blob/main/results.json
- Resultados por idioma (eot-bench.csv): https://huggingface.co/skysay/skysay-turn/resolve/main/eot-bench.csv
- Sumas de verificacion (SHA256SUMS.txt): https://huggingface.co/skysay/skysay-turn/resolve/main/SHA256SUMS.txt
- Imagen de ejemplo (four.png): https://huggingface.co/skysay/skysay-turn/resolve/main/four.png
- Modelo base ISSEN-EOT: https://huggingface.co/isseninc/issen-eot
- Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- multilingual E5 small: https://huggingface.co/intfloat/multilingual-e5-small
