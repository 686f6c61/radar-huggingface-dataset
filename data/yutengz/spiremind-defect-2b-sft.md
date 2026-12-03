# yutengz/SpireMind-Defect-2B-SFT

## Resumen

SpireMind Defect 2B (SFT) es un ajuste fino de Qwen3.5-2B desarrollado por el usuario yutengz para tomar las decisiones fuera de combate del personaje Defect en *Slay the Spire 2* (version del juego v0.113.1, rama public-beta, Ascension 10). Cubre recompensas de cartas, tienda, eventos, lugares de descanso, rutas del mapa, seleccion de cartas (mejora, eliminacion, transformacion, encantamiento), recompensas de combate, cofres y paquetes iniciales. No juega cartas durante el combate: esa tarea recae en la red de aprendizaje por refuerzo *student e* de AlphaDefect.

El modelo se obtuvo por destilacion de la politica fuera de combate de AlphaDefect, un agente PPO, usando etiquetas suaves sobre las opciones etiquetadas con letras. Se trata de un fine-tune completo (texto unicamente) sobre Qwen3.5-2B, con 2.213.241.664 parametros y una torre de vision heredada del modelo base que se mantiene sin cambios para que el checkpoint cargue igual. La relevancia actual radica en que demuestra que un modelo pequeno de 2B puede aproximar con alta fidelidad la politica de un agente RL especializado en un dominio acotado, recuperando aproximadamente el 95% de las victorias del profesor.

El modelo esta pensado para simulacion headless sobre el motor del juego, no para operar en tiempo real en la ventana del juego, ya que no existe un metodo publico para ello. Requiere que la entrada se genere con el renderizador propio del proyecto (formato r3 o r4) y responde con una sola letra entre las opciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), fine-tune completo, multimodal con torre de vision sin cambios |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_model_len usado en vLLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar, pero no se documentan variantes oficiales) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y se somete a un fine-tune completo en texto, manteniendo la torre de vision intacta para conservar la compatibilidad de carga con el modelo base. El entrenamiento se realizo sobre 1.028.146 decisiones extraidas de 10.000 partidas jugadas por el profesor (AlphaDefect) en las semillas propias del proyecto. Cada ejemplo consiste en el estado del juego renderizado, las opciones etiquetadas con letras y las probabilidades del profesor sumadas por letra.

La funcion de perdida combina la divergencia KL entre profesor y modelo sobre las letras legales, mas 0.1 veces la entropia cruzada sobre la letra elegida por el profesor, calculada unicamente en la posicion de respuesta. El entrenamiento se hizo en 1 epoca, 4.017 pasos de 256 decisiones, con learning rate 1e-5 (coseno, 3% de warm-up) y bf16, sobre 8 GPU NVIDIA L40S con FSDP2. La innovacion destacable es la destilacion de una politica RL (PPO) a un modelo de lenguaje pequeno mediante etiquetas suaves restringidas a las opciones legales, lo que permite decodificacion restringida a letras.

## Capacidades

- Toma de decisiones fuera de combate en *Slay the Spire 2*: recompensas de cartas, tienda, eventos, lugares de descanso, rutas del mapa, seleccion de cartas (mejora, eliminacion, transformacion, encantamiento), recompensas de combate, cofres y paquetes iniciales.
- Respuesta de una sola letra entre las opciones legales presentadas, con decodificacion restringida a los tokens de dichas letras.
- Razonamiento implicito sobre el estado completo del juego (acto, piso, HP, oro, pociones, reliquias, mazo con texto de cartas, mapa).
- No incluye tool calling ni function calling.
- No soporta agentes multi-paso de forma nativa; cada decision es un unico mensaje de usuario sin memoria entre turnos.
- Capacidades multilingues limitadas al ingles.
- No incluye modo thinking: el chat template se aplica con thinking desactivado.
- No juega cartas en combate; esa funcion corresponde a la red RL student e de AlphaDefect.

## Casos de uso

- Simulacion de partidas completas en el motor headless: el modelo toma todas las decisiones fuera de combate mientras student e juega los combates, permitiendo evaluar estrategias a gran escala sobre las primeras 1.000 semillas del pool RV1 de AlphaDefect.
- Investigacion en destilacion de politicas RL: sirve como caso de estudio de como un modelo de 2B aproxima la politica de un agente PPO con un 92% de acuerdo en la eleccion principal del profesor.
- Evaluacion comparativa de agentes: al recuperar aproximadamente el 95% de las victorias del profesor (722 frente a 756 de 1.000), permite medir el coste de sustituir una red RL por un modelo de lenguaje en un dominio acotado.
- Generacion de datos sinteticos de decision: las decisiones del modelo sobre estados renderizados pueden usarse para aumentar datasets de entrenamiento o para estudiar la distribucion de elecciones en distintos tipos de decision (mapa 96,3%, evento 95,0%, descanso 95,0%, recompensa de carta 94,0%).
- Analisis de decisiones contestadas: con un 84,5% de acuerdo en decisiones donde el profesor tiene una confianza inferior a 0,9, el modelo es util para identificar estados ambiguos y estudiar donde la politica RL es menos determinista.
- Docencia y divulgacion sobre IA para videojuegos: el modelo ilustra de forma concreta como se combina un modelo de lenguaje pequeno con un motor de juego para automatizar decisiones de alto nivel sin necesidad de grandes recursos de computo.
- Pruebas de robustez de renderizadores: al depender estrictamente del formato r3/r4, permite validar que el renderizador produce entradas consistentes (el acuerdo bajo r4 es del 91,9%, practicamente identico al de r3).

## Benchmarks y rendimiento

Resultados offline de acuerdo con el profesor RL (V1: 2.198 decisiones de partidas reservadas, aproximadamente 300 por tipo de decision; puntuaciones con vLLM restringido a las letras legales):

| Modelo | Coincide con la eleccion principal del profesor | KL(profesor ‖ modelo) | Decisiones contestadas (top del profesor < 0,9, n = 1.132) |
|---|---|---|---|
| Aleatorio uniforme | 33,0% | — | 26,8% |
| Qwen3.5-2B zero-shot | 40,7% | 1,06 | 31,9% |
| SFT piloto (2% de los datos) | 75,4% | 0,29 | 60,9% |
| **Este modelo** | **92,0%** | **0,041** | **84,5%** |

Desglose por tipo de decision: mapa 96,3%, evento 95,0%, lugar de descanso 95,0%, recompensa de carta 94,0%, recompensas de combate 90,7%, seleccion de carta 90,3%, tienda 80,0%, cofre 100%.

Partidas completas (primeras 1.000 semillas del pool de evaluacion RV1 de AlphaDefect; este modelo toma las decisiones fuera de combate y student e juega cada combate de forma codiciosa):

| Decisiones fuera de combate por | Victorias / 1.000 | Piso medio alcanzado |
|---|---|---|
| Aleatorio uniforme | 0 | 12,1 |
| Qwen3.5-2B zero-shot | 0 | 18,8 |
| **Este modelo** | **722** | 46,8 |
| Politica propia de AlphaDefect (el profesor) | 756 | 47,3 |

Enfrentamiento por pares contra el profesor en las mismas semillas: 104 semillas ganadas solo por este modelo y 138 solo por el profesor (McNemar exacto p = 0,034). El modelo recupera aproximadamente el 95% de las victorias del profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GB o mas es comodo para el modelo de 2B con contexto de 16k segun la model card.
- GPU recomendadas: NVIDIA L40S (usadas en entrenamiento), asi como A100, H100 o RTX 4090 para inferencia; cualquier GPU con al menos 12 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (por ejemplo RTX 3060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM (metodo documentado, con `enable_prefix_caching=True`, `limit_mm_per_prompt` a cero imagenes y videos, `max_logprobs=64` y `logprobs_mode="processed_logprobs"`), y en general cualquier runtime compatible con transformers y safetensors.
- Tambien se requiere Linux o WSL, el SDK de .NET 9 en `~/.dotnet`, Python 3.12 y varios nucleos de CPU para el motor del juego.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpireMind Defect 2B (SFT) | 2.213.241.664 | 16.384 | 92,0% de acuerdo con el profesor; 722/1.000 victorias | apache-2.0 | Hugging Face |
| Qwen3.5-2B zero-shot (base) | 2B (aproximado) | no disponible | 40,7% de acuerdo; 0/1.000 victorias | no disponible | Hugging Face |
| AlphaDefect (politica RL, profesor) | no disponible | no disponible | 756/1.000 victorias | no disponible | GitHub (AlphaDefect-Public) |

No se dispone de datos de otros modelos de lenguaje comparables entrenados para esta tarea concreta.

## Limitaciones y advertencias

- El modelo solo funciona con la entrada generada por el renderizador del proyecto (`spiremind/render/render.py`, formato r3 o r4); sin ese formato no tiene razon para funcionar, ya que solo ha visto ese formato exacto.
- Esta atado a la version v0.113.1 del juego en la rama public-beta; la rama publica actual es v0.111.1 y la beta ha avanzado a v0.114.0, por lo que hay que descargar v0.113.1 por manifiesto (por ejemplo, con DepotDownloader: app 2868840, depot 2868841, manifiesto 8445808044584180628, `-branch public-beta`).
- No existe un metodo publico para que el modelo opere en tiempo real en la ventana del juego; solo se soporta simulacion headless.
- No juega cartas en combate; depende de la red student e de AlphaDefect para los combates.
- El modelo solo habla ingles y esta especializado en el personaje Defect en Ascension 10.
- Riesgo de alucinacion: aunque la decodificacion se restringe a letras legales, la eleccion puede ser suboptima en estados poco representados (la tienda es el tipo de decision con menor acuerdo, 80,0%).
- Sesgos conocidos: no documentados de forma explicita; al destilarse de un agente PPO entrenado en semillas propias, puede heredar las preferencias y sesgos de esa politica.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo requiere una copia propia del juego en Steam y no incluye archivos del juego; el repositorio ni SpireMind contienen ficheros del juego.
- Para produccion: la dependencia estricta del renderizador, de la version exacta del juego y de la decodificacion restringida limita su uso fuera del pipeline de SpireMind.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yutengz/SpireMind-Defect-2B-SFT
- Repositorio de codigo, pipeline de datos y evaluacion: https://github.com/yutengzhang03/SpireMind
- AlphaDefect (agente PPO profesor): https://github.com/hmty-CHEN/AlphaDefect-Public
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
