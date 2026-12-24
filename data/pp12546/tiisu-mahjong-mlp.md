# PP12546/Tiisu-Mahjong-MLP

## Resumen

7Neuu v4 es una red de política neuronal (policy network) muy pequena —un perceptrón multicapa de 3 capas y unos 64 000 parámetros— desarrollada por el usuario PP12546 para elegir descartes en Tiisu Mahjong (七子麻将), una variante de mahjong para un solo jugador de escritorio construida en torno a manos con un mínimo de 7 fu, declaraciones tipo call/riichi y partidas contra 4 IA.

El modelo recibe 339 características hechas a mano (z-score normalizadas) del estado público de la mesa y de la mano propia del jugador, y devuelve 34 logits correspondientes a las 34 clases de ficha; la clase con mayor logit es el descarte recomendado. Se entrenó íntegramente con auto-partidas (self-play) generadas por el motor del propio proyecto: 100 000 partidas, 2 365 513 muestras y una precisión top-1 de 0,947 en validación frente al profesor de self-play.

Es relevante ahora porque ilustra un enfoque de IA de juego offline extremadamente ligero y reproducible: pesa 261 160 bytes en safetensors FP32 y se ejecuta dentro de la aplicación de escritorio en C#, sin dependencias de GPU ni de servicios externos. El propio autor lo describe como una política de referencia, no como una promesa de nivel experto, y ya anuncia una versión futura con salidas para chi, peng, gang y hu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas: 339 → 128 → 128 → 34, activación ReLU |
| Parametros totales | Aproximadamente 64 000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrega es una única evaluación por turno) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 |
| Idiomas soportados | Inglés (en metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32) y JSON de compatibilidad |
| Tamano del fichero safetensors | 261 160 bytes (SHA-256 `1C7EA37E3942D2023D124BC4BF13B5FCDA97EE11915810BC77101CEC7878D2F4`) |
| Tamano del fichero JSON | 1 427 116 bytes (SHA-256 `B3650D2819D6BD3FEC75805A83F994EDA9E7A0696F25599D14C5951C2B581680`) |
| Entrada | 339 características, z-score normalizadas (medias y desviaciones almacenadas junto a los pesos) |
| Salida | 34 logits de clase de ficha; argmax = descarte |
| Muestras de entrenamiento | 2 365 513 |
| Precisión top-1 en validación | 0,947 |

## Arquitectura y entrenamiento

La arquitectura es un MLP sencillo de tres capas completamente conectadas: `fc1` de [128, 339], `fc2` de [128, 128] y `fc3` de [34, 128], con sesgos y activación ReLU. El vector de entrada de 339 dimensiones se compone de conteos de fichas en mano propia (0-33), ríos de descartes de los cuatro jugadores (34-169), fichas de melds de los cuatro jugadores (170-305), número de grupos de melds (306-309), puntuaciones y diferencias de puntuación (310-317), honba (318), one-hot de viento de ronda (319-322), one-hot de viento de asiento (323-326) y 12 características de patrones de mano (secuencias, tríos, parejas, tendencias de flush/outside, combinaciones de tres colores y parejas de honores, 327-338). El modelo no ve el orden del muro ni las manos ocultas de los rivales: solo estado público y mano propia.

El entrenamiento se hizo íntegramente con el motor del propio proyecto, sin MCR, Tenhou ni otros conjuntos de manos externos. Se generaron 100 000 partidas de self-play con un 10 % de exploración mediante descartes legales aleatorios, lo que produjo 2 365 513 muestras. La recompensa combina la diferencia final de puntos con términos de call, shanten, fallo, deal-in, fold y decaimiento de la ventaja, normalizada como `tanh(raw / 20)`. Se aplicó suavizado de etiquetas de 0,02 y la normalización z-score de características se guarda junto a los pesos. El script de entrenamiento es `ml/train_policy_selfplay.py` y la documentación de procedencia está en `docs/SELFPLAY_TRAINING.md` y `docs/ML-PROVENANCE.md`.

## Capacidades

- Selección de descarte: dada una mano de 14 fichas y el estado público de la mesa, elige una de las 34 clases de ficha como descarte.
- Decisión por argmax sobre 34 logits, con normalización z-score aplicada a las 339 características de entrada.
- Extracción de características de patrones de mano: secuencias, tríos, parejas, tendencias de flush y outside, combinaciones de tres colores y parejas de honores.
- Modelado del estado público completo: ríos de descartes, melds, puntuaciones, honba y vientos de ronda y asiento de los cuatro jugadores.
- Ejecución offline en la aplicación de escritorio en C# mediante `NeuralPolicyAi.ChooseDiscard(context, weightsPath)`.
- Carga con mecanismo de reserva: si safetensors no está disponible, la aplicación usa el JSON de compatibilidad; espejo de descarga en `hf-mirror.com`.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni visión, ni audio.

## Casos de uso

- IA de oponentes en la aplicación de escritorio Tiisu Mahjong: el modelo sustituye a la política de descarte por defecto en los tres oponentes controlados por la máquina, evaluando la mesa en cada turno con un coste de inferencia inferior a 64 000 parámetros y sin GPU.
- Referencia para investigación en políticas de self-play pequeñas: sirve de línea base reproducible con 100 000 partidas y un pipeline documentado para comparar variantes de características o de arquitectura sin necesidad de infraestructura de entrenamiento distribuido.
- Integración de reserva en clientes ligeros: al publicarse en safetensors y JSON, puede embeberse en clientes multiplataforma o en scripts de análisis sin dependencias de runtimes de aprendizaje profundo.
- Experimentación con variantes de rol y persona: el proyecto usa v4 como referencia neutral en pruebas A/B, de modo que las variantes experimentales se comparan contra una política fija y conocida.
- Análisis offline de partidas: los logits por turno pueden registrarse para estudiar qué descartes prioriza la política en situaciones concretas de shanten, flush o parejas de honores.
- Validación de implementaciones del motor: la política permite reproducir partidas deterministas con un peso de origen verificable (SHA-256 publicado), útil para detectar regresiones en el motor de reglas del juego.
- Didáctica de entrenamiento por imitación: la combinación de self-play con exploración aleatoria del 10 %, normalización z-score persistida y suavizado de etiquetas de 0,02 es un ejemplo compacto y documentado de un pipeline completo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión top-1 en validación frente al profesor de self-play | 0,947 |
| Partidas de self-play para generar datos | 100 000 |
| Muestras de entrenamiento | 2 365 513 |
| Exploración aleatoria durante self-play | 10 % de descartes legales aleatorios |

No se han publicado resultados de benchmarks en la información disponible. El propio autor advierte de que el 0,947 mide la imitación del profesor de self-play y no la fuerza frente a jugadores humanos; las pruebas A/B del proyecto tratan v4 como una referencia neutral.

## Requisitos de hardware

- VRAM estimada: no necesita GPU; los pesos en FP32 ocupan 261 160 bytes y la inferencia requiere apenas kilobytes de memoria adicional para las activaciones.
- GPU recomendadas: no aplica. La aplicación de escritorio está escrita en C# y carga los pesos localmente; cabe en cualquier CPU.
- Cabida en GPU de consumo: sí, en cualquiera, y también ejecutable solo en CPU.
- Opciones de despliegue: carga directa desde safetensors o JSON dentro de la aplicación C# (`NeuralPolicyAi.ChooseDiscard`). La ruta de descarga del fichero es `%APPDATA%\TiisuMahjong\models\policy_weights_v4.safetensors`, con reserva en JSON y espejo `hf-mirror.com`.
- Latencia y rendimiento estimados: no se han publicado medidas de latencia ni de throughput; con 3 capas de dimensiones 339 → 128 → 128 → 34, el coste por turno es del orden de decenas de miles de operaciones, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 7Neuu v4 (Tiisu-Mahjong-MLP) | Aproximadamente 64 000 | No aplica (evaluación por turno) | Top-1 0,947 frente al profesor de self-play | MIT | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables publicados en la información proporcionada para esta variante específica de mahjong (Tiisu Mahjong) ni para políticas de descarte de tamaño semejante del mismo proyecto.

## Limitaciones y advertencias

- Entrenado en una variante no estándar de mahjong (Tiisu Mahjong); no debe asumirse que su fuerza en riichi estándar sea equiparable.
- Solo elige descartes. Las llamadas (chi, peng, gang), las declaraciones de riichi/call y las decisiones de victoria quedan en la capa de reglas del juego.
- No modela psicología del rival a largo plazo ni búsqueda completa del árbol de juego; no es un agente de búsqueda.
- La precisión top-1 de 0,947 no garantiza una tasa de victoria ni fuerza humana; el autor lo califica explícitamente como referencia, no como promesa de nivel experto.
- El autores lo declara no apto para juego en línea, para apuestas con dinero real ni para ocultar información a los oponentes.
- Si falta el fichero de pesos, la aplicación cae a una IA que solo descarta y no contabiliza la partida.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento exclusivo con el motor del proyecto y sin conjuntos externos limita la diversidad de estilos de juego representados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de decisión subóptima cuando la mesa se aleja de la distribución de self-play.
- Restricciones de licencia: MIT para el modelo; el autor remite a `LICENSE` y `THIRD-PARTY-NOTICES.md` del repositorio principal para los activos y los textos de reglas.
- El repositorio presenta un tamaño registrado de 0,0 GB y 0 descargas y 0 likes, lo que sugiere una publicación reciente (creado el 2026-12-09, actualizado el 2026-12-23) sin validación independiente de terceros.
- Existe un aviso del autor de que una versión futura tendrá salidas para chi, peng, gang y hu, con nueva arquitectura y un sistema de población con entrenamiento teacher-student zero-shot; la arquitectura y comportamiento de esa versión no están publicados.

## Enlaces

- Hugging Face: https://huggingface.co/PP12546/Tiisu-Mahjong-MLP
- Repositorio de la aplicación C# de escritorio: https://github.com/Pub-Polaris/Tiisu-Mahjong-CSharp
- Repositorio principal y de reglas: https://github.com/Pub-Polaris/Tiisu-Mahjong-main
