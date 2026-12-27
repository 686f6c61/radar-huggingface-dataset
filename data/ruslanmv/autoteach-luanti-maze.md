# ruslanmv/autoteach-luanti-maze

## Resumen

`autoteach-luanti-maze` es un agente de aprendizaje por refuerzo e imitación orientado a videojuegos, desarrollado por el usuario `ruslanmv`, que opera dentro del juego libre Luanti (Minetest). El sistema percibe únicamente la imagen renderizada del juego y actúa pulsando teclas reales, sin acceso a la API interna del motor. Combinando dos redes neuronales pequeñas entrenadas (una de percepción y otra de locomoción) con un módulo simbólico escrito a mano de mapeado y planificación, el agente es capaz de explorar laberintos planos desconocidos, construir un mapa incremental y reencontrar un lugar señalado a partir de una única fotografía.

La relevancia de este modelo radica en su enfoque híbrido (*neuro-simbólico*) y en la metodología de evaluación, con reglas definidas antes del test y ejecución en laberintos nuevos: el agente localiza el objetivo en 19 de 20 laberintos, frente a 6 de 20 sin su mapa interno y 0 de 20 con el método anterior basado en memorizar un único camino. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un agente perceptual embebido en un *entorno de desarrollo de pruebas* (`dev-test-world`), con pesos publicados en formato PyTorch bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida neuro-simbólica: dos redes neuronales pequeñas (percepción y locomoción) más un módulo de mapeado y planificación codificado a mano |
| Parámetros totales | No disponible (la model card describe las redes como "pequeñas" sin cifras concretas) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (agente perceptual en tiempo real; no hay ventana de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas y mensajes del agente no se detallan) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explícitamente; biblioteca declarada: PyTorch |
| Pipeline (Hugging Face) | image-classification |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Descargas / Likes | 0 / 0 |
| Fecha de creación | 2026-12-27 |

## Arquitectura y entrenamiento

El agente se descompone en tres componentes según la model card:

- **Percepción ("ojos")**: una red neuronal aprendida que transforma cada fotograma de la imagen del juego en una representación numérica utilizable para reconocer lugares ya visitados.
- **Locomoción ("piernas")**: una segunda red neuronal aprendida que permite recorrer pasillos sin colisionar con paredes, emitiendo las pulsaciones de teclas.
- **Mapa y planificación**: módulo determinista escrito a mano que registra cada lugar visitado y cada camino aún no explorado, y decide el siguiente objetivo.

El entrenamiento combina componentes aprendidos (vision y control) con razonamiento simbólico explícito (grafo de lugares y planificación). No se detalla en la información disponible el número de tokens, episodios, ni el algoritmo exacto de optimización (RL, imitación, etc.). Tampoco se indica si se aplicaron técnicas de regularización específicas, decodificación especulativa, atención lineal u otras innovaciones de arquitectura más allá del enfoque híbrido descrito.

El flujo de uso es: el agente explora el laberinto durante unos dos minutos, dibuja su propio mapa, recibe después una fotografía de un lugar secreto y debe reencontrarlo.

## Capacidades

- Exploración autónoma de laberintos planos no vistos previamente en Luanti.
- Construcción incremental de un mapa interno de lugares y caminos.
- Reconocimiento de lugares visitados a partir de la imagen renderizada.
- Navegación sin colisiones por pasillos mediante control de bajo nivel.
- Reidentificación de un punto secreto a partir de una única fotografía.
- Replanificación cuando un camino conocido se cierra: 10 de 10 en el experimento descrito (9 de ellos sin acercarse primero a la pared).
- Percepción puramente visual (sin acceso a estado interno del juego) y actuación mediante teclas reales.
- No dispone de capacidades de lenguaje, tool calling, agentes multi-paso en sentido conversacional, visión general fuera del juego, audio ni razonamiento en texto.

## Casos de uso

- **Investigación en navegación y SLAM embebido**: sirve como banco de pruebas reproducible para estudiar enfoques híbridos neuro-simbólicos de mapeado y localización sobre entornos controlados como Luanti.
- **Benchmark de generalización en entornos de juego**: la evaluación sobre 20 laberintos nuevos y el experimento con caminos cerrados permiten medir la robustez del agente frente a cambios del entorno.
- **Docencia y divulgación de IA en videojuegos**: el carácter "runnable" (percepción visual y teclado real) lo hace útil para demostrar en directo cómo un agente aprende a orientarse sin acceso a la API del motor.
- **Prototipado de bots para servidores Luanti**: puede integrarse con la app BOT-MMORPG-AI (botón ▶ Play) para tener un personaje que explore mazmorras o laberintos construidos por administradores.
- **Investigación sobre combinación percepción aprendida + planificación simbólica**: separa claramente las partes aprendidas (ojos y piernas) de las deterministas (mapa y plan), facilitando el análisis de errores por módulo.
- **Generación de datos para entrenar agentes adicionales**: las trayectorias registradas por el módulo de mapeado pueden servir como dataset de imitación para otras tareas dentro del mismo juego.

## Benchmarks y rendimiento

Los únicos datos disponibles son los experimentos reportados por el autor, con reglas fijadas antes de la evaluación:

| Escenario | Resultado |
|---|---|
| Agente completo en laberintos nuevos | 19 de 20 |
| Mismo agente sin su mapa | 6 de 20 |
| Método anterior (memorizar un camino) | 0 de 20 |
| Agente completo con un camino conocido cerrado | 10 de 10 (9 de ellos, sin acercarse primero a la pared) |
| Repetición vía botón ▶ Play en la app | 11 de 12 laberintos nuevos |
| Tiempo hasta localizar el objetivo (laberinto 100111) | 217 segundos |

No se han publicado resultados de benchmarks en la información disponible más allá de los experimentos del propio autor. No hay MMLU, HumanEval, GSM8K ni equivalentes aplicables, pues el modelo no es un LLM.

## Requisitos de hardware

- **VRAM estimada**: no disponible. Las redes se describen como pequeñas y el repositorio ocupa 0.0 GB en Hugging Face, lo que sugiere que la inferencia cabe ampliamente en GPU consumer, pero no se aportan cifras de VRAM.
- **GPU recomendadas**: no disponibles; no se especifican modelos concretos (A100, H100, RTX 4090, etc.). Por el contexto de videojuego en tiempo real sobre red neuronal pequeña, se espera que cualquier GPU moderna en consumer sea suficiente, pero es una inferencia no confirmada por la documentación.
- **¿Cabe en GPU consumer?**: previsiblemente sí, aunque no se documenta con datos numéricos.
- **Opciones de despliegue**: inferencia PyTorch dentro de la aplicación BOT-MMORPG-AI, ejecutando Luanti con el paquete "Minetest Game". No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no está orientado a texto).
- **Latencia y throughput**: no disponibles. El único dato temporal es que en el laberinto 100111 el agente tardó 217 segundos en encontrar el objetivo tras explorar previamente durante unos dos minutos.
- **Sistemas operativos**: solo Linux (Windows está pendiente de su propia prueba).

## Comparativa con modelos similares

No se conocen modelos de la misma categoría publicados en la información disponible con los que hacer una comparativa directa.

| Modelo | Tipo | Resultado en tarea comparable | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ruslanmv/autoteach-luanti-maze` | Agente neuro-simbólico en Luanti | 19/20 laberintos nuevos | Apache-2.0 | Hugging Face + GitHub |
| Método anterior del autor | Agente con un camino memorizado | 0/20 | No disponible | Descrito en el repositorio |
| Otros agentes de navegación | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Alcance del entorno**: solo se ha probado en laberintos planos de Luanti; no hay pruebas en paisajes con colinas, bosques, combates ni en otros videojuegos.
- **Sistema operativo**: únicamente Linux; Windows requiere una validación propia todavía no realizada.
- **Dependencia externa**: requiere la "próxima versión" de BOT-MMORPG-AI, que aún no está en la lista de descargas de la app. Sin esa versión no es ejecutable desde el menú.
- **Requisitos de entorno**: se necesita instalar Luanti y el paquete "Minetest Game" por separado (la model card aclara que el juego no se distribuye con el modelo).
- **Licencias del entorno**: Luanti es LGPL-2.1, sus texturas CC BY-SA 3.0 y el paquete Minetest Game tiene licencias libres propias; el modelo es Apache-2.0, pero el uso conjunto debe respetar cada licencia.
- **Sesgos y alucinación**: no aplica en el sentido habitual; no obstante, la percepción aprendida puede confundir lugares visualmente similares, y el módulo de planificación puede revisitar zonas si el mapa contiene información ambigua.
- **Cuantización**: no se documentan cuantizaciones soportadas, por lo que no se puede asumir despliegue en formatos reducidos (GGUF, etc.).
- **Metodología de evaluación**: los resultados provienen de un único autor y de un número reducido de pruebas (20 + 12 + 10 episodios), sin réplicas independientes.
- **Sin capacidades conversacionales ni de tool calling**: no debe utilizarse como modelo de lenguaje ni integrarse en pipelines NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-luanti-maze
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Reglas, código y resultados del motor de exploración: https://github.com/ruslanmv/BOT-MMORPG-AI/blob/ultimate/docs/explore-engine.md
- Descarga de Luanti: https://www.luanti.org/downloads/
- Vídeo de evidencia (último minuto del laberinto 100111): `evidence.mp4` dentro del repositorio del modelo en Hugging Face
