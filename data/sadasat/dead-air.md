# sadasat/dead-air

## Resumen

Dead Air es un conjunto de políticas de juego personalizadas entrenadas mediante refuerzo, imitación y aprendizaje online, distribuidas en un repositorio de Hugging Face con **28.364 bytes de pesos originales**. Lo desarrolla el usuario `sadasat` y no es un modelo de lenguaje ni un checkpoint basado en Transformers: se trata de redes muy pequeñas orientadas a un juego de consola propio con fines de estudio de predicción, transferencia y diseño de juegos.

El repositorio contiene cinco archivos binarios que implementan dos políticas Q-learning para duelos (Hunter y Guide), un clasificador compartido de respuestas legales (Challenger) y tres políticas para puzles (Wayfinder, Longtail y Lodestone). Todo el entrenamiento y la evaluación provienen de simulación; los archivos distribuidos están congelados y no almacenan memoria ni partidas de jugadores.

Su relevancia es conceptual y didáctica: con apenas decenas de kilobytes demuestra cómo modelar predicción de acciones, aprendizaje online y transferencia entre tareas, con ejemplos ejecutables en JavaScript y Python/NumPy para reproducir los experimentos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales pequeñas específicas de dominio: tablas Q-learning (políticas Hunter y Guide) y perceptrones multicapa con activaciones ReLU o tanh (Challenger, Wayfinder, Longtail y Lodestone); no es un Transformer |
| Parametros totales | No disponible como número unificado; el repositorio pesa 28.364 bytes en 5 archivos binarios (224 bytes `eye.bin`, 19.980 bytes `challenger.bin`, 1.248 bytes `wayfinder.bin`, 3.264 bytes `longtail.bin`, 3.648 bytes `lodestone.bin`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; no es un modelo de contexto secuencial, sino de estados y características del juego |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en enteros de 1 byte por estado (políticas Q) y float32 little-endian (redes de puzles) |
| Idiomas soportados | No disponibles (políticas de juego, no modelos de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Binarios propios (`.bin`) con enteros de 1 byte y float32 little-endian; ejemplos e implementaciones en JavaScript (Node.js) y Python con NumPy |

## Arquitectura y entrenamiento

El componentes principal, **Challenger**, es un scorer que asigna probabilidad a cada respuesta legal del juego a partir de 44 dimensiones de entrada, con dos capas ReLU de 64 y 32 neuronas y una readout lineal sin sesgo (dimensiones 44, 64 y 32 al inicio del fichero). Se entrenó minimizando entropía cruzada sobre 187.756 elecciones simuladas (semilla 6420371), con dos clasificadores online de decaimiento distinto que resumen el historial personal. El juego elige el par (respuesta, cue) con mayor probabilidad condicional.

**Hunter** y **Guide** son dos políticas Q-learning entrenadas con 12.000 duelos generados cada una (semilla 7192711), una para capturar y otra para escapar; almacenan una acción ganadora por estado para 112 estados (1 byte cada uno).

**Wayfinder** (11 características de entrada), **Longtail** (8 adicionales) y **Lodestone** (12 adicionales) forman el conjunto de políticas de puzles. Cada red tiene 24 unidades tanh en float32; se entrenaron con una solución A* por tablero sobre 3.000 tableros por juego fuente (semillas 8101–8103), omitiendo movimientos forzados. Longtail y Lodestone aprenden correcciones separadas sobre las activaciones congeladas de Wayfinder. Ninguna red se entrenó sobre el puzle combinado Crossfade.

## Capacidades

- Predicción de la siguiente acción legal del jugador en juego simulado (Challenger alcanza 83,01 % de acierto en 33.751 elecciones no forzadas de 2.304 partidas retenidas).
- Políticas de duelo basadas en Q-learning (Hunter, Guide) con manejo de rank público y rank privado de salidas legales.
- Aprendizaje online mediante clasificadores con decaimiento del historial personal.
- Resolución de puzles con tres especialistas apilables (Wayfinder, Longtail, Lodestone) mediante suma directa en `foundry/policy.js`.
- Reproducción de experimentos y regeneración de datasets simulados con Alice/Node y NumPy.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni soporte multilingüe.

## Casos de uso

- Estudio de predicción de acciones en juegos: evaluar cuánta información sobre la intención del jugador puede capturar un scorer de 44 dimensiones antes de tener contexto conversacional.
- Aprendizaje online en dispositivos con recursos mínimos: los clasificadores con decaimiento permiten adaptar el comportamiento en local con pesos de 19.980 bytes.
- Investigación sobre transferencia entre puzles: comparar la tasa de resolución con y sin Longtail (58 vs 39 a 64 movimientos; 83 vs 119 a 256 movimientos) y analizar cuándo un especialista perjudica.
- Diseño de juegos con IA ligera embebida: integrar los binarios en una consola JavaScript sin dependencias externas.
- Reproducción de experimentos de RL clásico (Q-learning tabular con 112 estados) para docencia o validación metodológica.
- Validación de pipelines de entrenamiento deterministas con `SHA256SUMS`, semillas fijas y scripts reproductibles en Node.js y Python/NumPy.
- Benchmarks comparativos entre políticas aprendidas, aprendices online y heurísticas sin pesos (flood fill).

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Challenger, acierto en predicción (33.751 elecciones no forzadas, 2.304 partidas) | 83,01 % |
| Aprendiz online con Hunter, mismo entorno | 71,37 % |
| Longtail / puzle a 64 movimientos (todas las habilidades aplicables) | 58 |
| Longtail / puzle a 64 movimientos (sin Longtail) | 39 |
| Flood fill sin pesos / puzle a 64 movimientos | 40 |
| Crossfade a 256 movimientos (todas las habilidades aplicables) | 83 |
| Crossfade a 256 movimientos (sin Longtail) | 119 |
| Crossfade a 256 movimientos (flood fill sin pesos) | 70 |

Estas cifras están filtradas por un solver acotado para tableros resolubles y no generalizan a puzles arbitrarios; además existe un controlador ajustado en el juego cuyos resultados no aparecen aquí.

## Requisitos de hardware

- Muy ligero: 28.364 bytes en disco; no requiere GPU dedicada, funciona en CPU en computadoras de escritorio o incluso microcontroladores con margen amplio.
- Servidores con A100, H100 o RTX 4090 no son necesarios ni aprovechan el modelo por su naturaleza tabular y de perceptrón pequeño.
- Cabe en cualquier GPU de consumidor y en entornos sin GPU; la ejecución depende de JavaScript (Node.js 24.12 o superior) y Python con NumPy 2.3.3.
- Opciones de despliegue: Node.js, Python/NumPy, integración como parte del juego en navegador; no aplican vLLM, llama.cpp, Ollama ni TGI, dado que no son pesos de Transformers.
- Latencia y throughput: no se documentan mediciones específicas; el coste computacional es despreciable frente a la lógica del propio juego.

## Comparativa con modelos similares

| Modelo | Params / tamaño | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dead Air (`sadasat/dead-air`) | 28.364 bytes en 5 binarios | No aplica | 83,01 % de acierto en predicción; 58/64 en puzle con Longtail | MIT | Hugging Face + demo en Spaces |
| Políticas Q-learning tabulares comparables | Depende del juego | No aplica | No disponible | Variable | No disponible |
| Perceptrones pequeños para juegos (sin publicar) | No disponible | No aplica | No disponible | No disponible | No disponible |

No se han localizado en la información proporcionada modelos comparables publicados con la misma arquitectura o el mismo objetivo.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un checkpoint de Transformers, pese a aparecer en Hugging Face; no debe tratarse como tal en pipelines de NLP.
- Los pesos distribuidos están congelados y no contienen memoria ni partidas de jugadores; los ejemplos pueden no reflejar el comportamiento de un aprendiz online en producción.
- Las políticas dependen de las acciones legales del juego y de características diseñadas a mano; no extraen características crudas.
- Los datos de benchmark proceden de simulación filtrada por un solver acotado, por lo que no garantizan generalización a puzles o juegos arbitrarios.
- En Crossfade, añadir Longtail ayudó a resolver 27 salas pero empeoró 63 que una política más simple resolvía; conviene evaluar ablaciones antes de aplicar los especialistas en conjunto.
- El entrenamiento puede diferir entre runtimes y versiones de BLAS por aritmética en coma flotante; conviene verificar contra `SHA256SUMS` y las semillas fijadas.
- Los scripts `console/train-eye.mjs` y `foundry/train.mjs` sobrescriben cuatro de los binarios y el manifiesto del puzle; usarlos solo en copias desechables.
- No dispone de soporte multilingüe, de tool calling ni de razonamiento en lenguaje natural; cualquier aplicación que requiera esas capacidades debe combinarse con otro componente.
- La licencia MIT permite uso comercial siempre que se conserve el aviso de derechos de autor y la copia de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadasat/dead-air
- Demo interactiva (Signal Lab): https://huggingface.co/spaces/sadasat/dead-air
- Consola del juego: https://sadasant.github.io/dead-air/console/
- Repositorio del modelo con ejemplos y scripts de entrenamiento: disponible dentro del propio repositorio Hugging Face (no se ha proporcionado URL adicional)
- Paper o blog técnico: no disponible
