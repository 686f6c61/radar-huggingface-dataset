# rakkateichou/balatro-brain

## Resumen

balatro-brain es un proyecto de inteligencia artificial para el juego Balatro que combina una red neuronal pequeña de tipo value network con un motor de simulación escrito en C++. Lo desarrolla el usuario rakkateichou como proyecto no oficial de fan, sin relación con LocalThunk ni Playstack. El modelo decide todas las acciones de una partida: qué cartas jugar o descartar, qué comprar, vender, rerollear, abrir o saltar, y en qué orden colocar los jokers.

La aproximación es de aprendizaje por refuerzo con self-play y TD-learning: la red se entrena jugando contra el propio entorno simulado, sin datos externos. El repositorio incluye dos redes (`net.bin`, 1 MB, y `gold.bin`, 4,5 MB) y el código fuente para compilarlas, entrenar y ejecutarlas. No requiere GPU: la inferencia y el entrenamiento corren en CPU, con un tiempo de decisión de referencia de 0,4 segundos por movimiento en un solo hilo.

Su relevancia es práctica y acotada: demuestra que una red de menos de 5 MB puede alcanzar tasas de victoria competitivas en un juego de gestión de recursos y azar con decisiones de largo plazo, con un motor autocontenido y un mod que la integra dentro del juego real. La licencia es MIT y el modelo está orientado exclusivamente a inglés y a la lógica del juego base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de valor (value network) entrenada con TD-learning y self-play; arquitectura exacta no disponible |
| Parametros totales | No disponible; el peso de `net.bin` ocupa 1 MB y el de `gold.bin` 4,5 MB (la red de Gold Stake es el triple de ancha, segun `-DNET_WIDTH=768`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre el estado del juego) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen como ficheros binarios `net.bin` y `gold.bin` |
| Idiomas soportados | Ingles (etiqueta `en`); no procesa lenguaje natural |
| Licencia | MIT |
| Formato de pesos | Ficheros binarios propios (`net.bin`, `gold.bin`), cargados por el ejecutable `brain` |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas. Por un lado, una red neuronal de valor que estima la calidad de los estados del juego y se usa como guía de decisión; por otro, un motor de simulación en C++ que reproduce las reglas de Balatro, permite jugar partidas completas sin pantalla y sirve tanto de entorno de entrenamiento como de banco de pruebas. La red no se apoya en un modelo de lenguaje ni en tokens: recibe la representación del estado (cartas en mano, mazo, descartes, tienda, jokers, ante, stake, etc.) y produce valores que ordenan las acciones candidatas. El autor indica que el modelo "piensa" simulando jugadas hacia adelante antes de responder, y que cada decisión se resuelve con reglas rápidas más la red.

El entrenamiento se realizó mediante self-play y TD-learning: el binario `train` permite lanzar evaluaciones de 600 partidas sin tiempo de reflexión (en segundos) y continuar el entrenamiento en paralelo con varios hilos (`--threads 8 --minutes 60`). El comando exacto de entrenamiento está documentado en la cabecera de `train.cpp`. Los datos de entrenamiento no son un corpus fijo: son las partidas generadas por el propio motor. No se mencionan técnicas como RLHF, DPO ni datos de texto. Para Gold Stake se entrenó una red específica, `gold.bin`, tres veces más ancha que `net.bin`, porque el comportamiento por debajo de ese nivel no cambió.

## Capacidades

- Toma de decisiones completa en Balatro: jugar o descartar cartas, comprar, vender, rerollear, abrir o saltar paquetes y ordenar jokers.
- Búsqueda hacia adelante limitada: el modelo simula jugadas antes de dar una respuesta, con tiempo de reflexión configurable (1 segundo por defecto, aunque el autor cita 0,4 segundos por decisión en un hilo de CPU).
- Juego autónomo de partidas completas: el modo `--play` juega hasta ganar o perder, y `--endless` continúa tras la victoria (normalmente hasta el ante 11, mejor resultado documentado ante 13).
- Conocimiento de los 150 jokers, los mazos y los stakes del juego base; no conoce reglas personalizadas de mods ni los desafíos especiales.
- Modo asistente: muestra la mejor jugada en pantalla, con marco sobre las cartas y las dos siguientes opciones en una ventana auxiliar.
- Integración con el juego real mediante mod (Lovely injector, Windows 11, Balatro 1.0.1, Lovely 0.10.0), con comunicación local en el puerto 29324 o `BALATRO_BRAIN_PORT`.
- Inferencia y entrenamiento en CPU, sin GPU; binario `brain.exe` para Windows (procesadores desde ~2013) y compilación propia con g++/clang (C++17, extensiones GNU).
- Juego "justo": no consulta el orden del mazo, las cartas boca abajo ni el contenido futuro de los paquetes; como excepción, los jokers aún no descubiertos se identifican por su nombre.

## Casos de uso

- Automatización de partidas de Balatro para investigación en RL: el motor `arena` permite lanzar 8.000 ejecuciones por stake y mazo (con resultados porcentuales de victoria) y usar el entorno como banco de pruebas reproducible de algoritmos de refuerzo sin GPU.
- Asistente en tiempo real dentro del juego: el mod muestra la mejor acción y un botón (F8) la ejecuta, útil para jugadores que quieren aprender optimización en stakes altos o verificar decisiones óptimas.
- Entrenamiento y ajuste fino con datos propios: la herramienta `train` permite continuar el entrenamiento con más hilos o minutos y evaluar de forma rápida (600 partidas sin tiempo de reflexión en segundos) cambios en la red o en las reglas.
- Evaluación comparativa de políticas: el repositorio documenta la comparación entre la red actual y un asesor escrito a mano que solo ganaba 3 de 24 partidas en White Stake, lo que permite medir el salto de rendimiento de un enfoque aprendido frente a uno heurístico.
- Investigación sobre planificación con simulación limitada: el modelo sirve de caso de estudio para medir cuánto ayuda el tiempo de reflexión (por ejemplo, `--ms 3000` frente a 1 segundo) en un dominio con aleatoriedad y horizonte largo.
- Uso offline y en equipos modestos: todo el sistema (red, motor y entrenamiento) funciona en CPU y sin conexión, lo que permite experimentar en portátiles o máquinas sin tarjeta gráfica, y desplegarlo en Windows, Linux/Steam Deck o Mac con compilación propia.
- Análisis de equilibrio y balanceo de juego: modificando las reglas del motor C++ se pueden estudiar tasas de victoria por mazo y stake (por ejemplo, Red Deck con stake 8, 8,8 %; Black Deck con stake 8, 3,5 %) para diseñar o evaluar variantes.

## Benchmarks y rendimiento

Resultados en partidas completas del juego real (código del juego sin pantalla, 0,4 segundos por decisión en un hilo de CPU):

| Mazo y stake | Partidas ganadas |
|---|---|
| Red Deck, White Stake | 22 de 24 |
| Blue Deck, stake 4 | 80 de 84 |
| Red Deck, stake 4 | 32 de 40 |
| Red Deck, Gold Stake | 77 de 216 |
| Black Deck, Gold Stake | 33 de 240 |

Notas del autor: `net.bin` (1 MB) gana 50 de las mismas 216 partidas con Red Deck y 21 de 240 con Black Deck; `gold.bin` (4,5 MB) es la red específica para Gold Stake. El asesor heurístico anterior ganaba 3 de 24 en White Stake. Para Gold Stake se comprobó en 288 partidas nuevas: 50 de 144 con Red Deck y 16 de 144 con Black Deck. El autor advierte que estos juegos sirvieron también para seleccionar las redes, por lo que las cifras son "ligeramente halagadoras".

Sin tiempo de reflexión, con reglas rápidas más la red, en el motor propio (8.000 partidas por configuración, porcentaje de victorias):

| Stake | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Red Deck | 82,8 | 78,5 | 61,7 | 55,4 | 49,1 | 24,2 | 13,0 | 8,8 |
| Black Deck | 70,6 | 62,6 | 42,7 | 37,2 | 26,6 | 11,4 | 5,2 | 3,5 |

Tras una victoria, el modo endless suele llegar al ante 11 y, como mejor resultado documentado, al ante 13.

## Requisitos de hardware

- No necesita GPU: inferencia y entrenamiento corren en CPU. El binario `brain.exe` está compilado para procesadores desde aproximadamente 2013.
- Latencia de referencia: 0,4 segundos por decisión en un hilo de CPU, con 1 segundo de reflexión por defecto (configurable con `--ms`, por ejemplo 3.000 ms).
- Entrenamiento: `train` admite varios hilos (`--threads 8`) y duraciones por minutos; la evaluación sin tiempo de reflexión (600 partidas) tarda segundos.
- Memoria: los pesos son de 1 MB y 4,5 MB, por lo que el requisito de RAM/VRAM es despreciable frente a cualquier equipo convencional; no se detallan cifras exactas.
- Sistema probado: Windows 11 con Balatro 1.0.1 y Lovely 0.10.0, sin otros mods. Linux y Steam Deck (Balatro por Proton con `WINEDLLOVERRIDES="winmm=n,b" %command%`) y macOS deberían funcionar con un binario compilado por el usuario, pero el autor no lo ha probado.
- Compilación: g++ o clang con C++17 y extensiones GNU; en Windows, MinGW y `-static`. Se recomienda `-march=native -ffast-math -fno-finite-math-only`; en Windows el `brain.exe` publicado se compiló con `-march=x...` (el texto está cortado en la documentación).
- Opciones de despliegue: ejecutables nativos `brain`, `arena` y `train`; integración con el juego mediante el mod de Lovely y el script `play.py` (Python 3.8 o superior). No hay versiones para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.

## Comparativa con modelos similares

La información disponible solo incluye una comparación interna con un asesor heurístico escrito a mano: 3 de 24 partidas ganadas en White Stake frente a 22 de 24 de la red actual (y 77 de 216 en Gold Stake para `gold.bin` frente a 50 de 216 de `net.bin`). No se proporcionan datos de otros agentes o modelos comparables de Balatro.

| Sistema | Partidas ganadas (entorno indicado) | Licencia | Disponibilidad |
|---|---|---|---|
| `gold.bin` (red Gold Stake, 4,5 MB) | 77/216 en Red Deck Gold Stake; 33/240 en Black Deck Gold Stake | MIT | Repositorio del autor |
| `net.bin` (red general, 1 MB) | 50/216 en Red Deck Gold Stake; 21/240 en Black Deck Gold Stake; 22/24 en Red Deck White Stake | MIT | Repositorio del autor |
| Asesor heurístico previo | 3/24 en White Stake | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos y alucinaciones: al ser una value network sin lenguaje, no genera texto ni alucina contenido factual; el riesgo está en la calidad de la política aprendida, que puede sobreestimar jugadas en estados poco frecuentes durante el entrenamiento.
- La política está entrenada sobre las reglas del juego base: con mods que añaden cartas o cambian reglas su consejo es "como mucho una suposición", y no conoce las reglas especiales de los desafíos.
- No es un modelo de propósito general: no se puede usar para generación de texto, código ni diálogo; las etiquetas de pipeline (`reinforcement-learning`) y el formato de pesos son específicos del proyecto.
- El autor advierte que las cifras de victorias son "ligeramente halagadoras" porque las partidas del juego real también sirvieron para seleccionar entre redes.
- Licencia MIT, permisiva para uso comercial, pero el proyecto no incluye activos del juego original (ficheros, arte, sonido ni fuentes) y es un proyecto de fan no endorsado por LocalThunk ni Playstack.
- Riesgo en el juego real: los movimientos ejecutados con F8 o `--play` cuentan como propios y desbloquean logros y estadísticas de Steam, algo irreversible. Se recomienda usar un perfil separado si no se quiere ensuciar el propio.
- El mod escucha únicamente en local (puerto 29324 o `BALATRO_BRAIN_PORT`) y no hace nada sin un programa conectado; aun así, requiere instalar `winmm.dll` de Lovely en la carpeta del juego.
- Compatibilidad: Linux, Steam Deck y macOS no han sido probados por el autor. La compilación en Windows con `-march=x...` puede limitar la portabilidad del binario publicado.
- El modelo identifica por su nombre los jokers que el jugador aún no ha descubierto, lo que supone una pequeña fuga de información respecto al juego "justo".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rakkateichou/balatro-brain
- Juego Balatro (enlace del autor): https://www.playbalatro.com/
- Lovely injector (mod loader): https://github.com/ethangreen-dev/lovely-injector
- Descargas de Lovely para Windows: https://github.com/ethangreen-dev/lovely-injector/releases
- Descarga de Python (requisito para `play.py`): https://www.python.org/downloads/
