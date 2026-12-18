# PP12546/Tiisu-Mahjong-MLP

## Resumen

7Neuu v4 es una política de descarte (discard policy) para Tiisu Mahjong (七子麻将), una variante de mahjong de escritorio para un jugador construida alrededor de manos con un mínimo de 7 fu, declaraciones tipo call/riichi y partidas de 4 jugadores con IA. Lo desarrolla el autor PP12546 dentro del proyecto Tiisu Mahjong y se publica en Hugging Face como `PP12546/Tiisu-Mahjong-MLP` bajo licencia MIT.

El modelo no es un LLM: es un perceptrón multicapa (MLP) de 3 capas con arquitectura `339 → 128 → 128 → 34` y funciones de activación ReLU, con aproximadamente 64 000 parámetros. Recibe 339 características hechas a mano (conteos de fichas en mano, ríos de descartes de los cuatro jugadores, melds, puntuaciones, vientos de ronda y asiento, y patrones de mano) normalizadas con z-score, y produce 34 logits correspondientes a las clases de ficha; el argmax determina el descarte.

Es relevante como referencia reproducible de una política pequeña entrenada íntegramente con self-play sobre el motor propio del juego (100 000 partidas, 2 365 513 muestras), sin datasets externos de mahjong (MCR, Tenhou u otros). Su utilidad principal es servir de línea base neutra en pruebas A/B del proyecto y como ejemplo didáctico de entrenamiento de políticas de descarte con recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas: 339 → 128 → 128 → 34, activación ReLU |
| Parametros totales | ~64 000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 339 características) |
| Tipos de cuantizacion | no disponible; pesos en FP32 |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32) y JSON de compatibilidad |

Datos adicionales de los artefactos:

| Parametro | Valor |
|---|---|
| Tamano safetensors | 261 160 bytes |
| SHA-256 safetensors | `1C7EA37E3942D2023D124BC4BF13B5FCDA97EE11915810BC77101CEC7878D2F4` |
| Tamano JSON | 1 427 116 bytes |
| SHA-256 JSON | `B3650D2819D6BD3FEC75805A83F994EDA9E7A0696F25599D14C5951C2B581680` |
| Muestras de entrenamiento | 2 365 513 |
| Partidas de self-play | 100 000 |
| Top-1 de validacion | 0.947 |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un MLP totalmente conectado de tres capas con ReLU: `fc1` de `[128, 339]`, `fc2` de `[128, 128]` y `fc3` de `[34, 128]`, cada una con su sesgo correspondiente. Junto a los pesos se almacenan los vectores `feature_mean` y `feature_std` de longitud 339 para la normalización z-score de la entrada. La salida son 34 logits, uno por clase de ficha, y el descarte se elige por argmax.

El entrenamiento se generó íntegramente con el motor propio del proyecto: 100 000 partidas de self-play con un 10 % de exploración mediante descartes legales aleatorios, lo que produjo 2 365 513 muestras. La recompensa combina la diferencia final de puntos con términos de call, shanten, misfire, deal-in, fold y lead-decay, normalizada mediante `tanh(raw / 20)`. Se aplicó label smoothing de 0.02. No se usaron datasets externos de manos (MCR, Tenhou ni otros). El script de entrenamiento es `ml/train_policy_selfplay.py`.

La entrada de 339 características se descompone así: índices 0–33, conteos de fichas en la mano propia; 34–169, ríos de descartes de los cuatro jugadores; 170–305, fichas de meld de los cuatro jugadores; 306–309, conteos de grupos de meld; 310–317, puntuaciones y diferencias de puntuación; 318, honba; 319–322, one-hot del viento de ronda; 323–326, one-hot del viento de asiento; y 327–338, características de patrón de mano (secuencias, tríos, parejas, tendencias de flush/outside, combinaciones de tres colores y parejas de honores). El modelo no ve el orden del muro ni las manos ocultas de los otros jugadores: solo el estado público de la mesa y la mano del jugador que actúa.

## Capacidades

- Selección de descarte: elige una ficha de entre las 14 de la mano actual mediante argmax sobre 34 logits de clase de ficha.
- Evaluación de estado público: incorpora ríos de descartes, melds, puntuaciones, honba y vientos de ronda y asiento de los cuatro jugadores.
- Detección de patrones de mano: secuencias, tríos, parejas, tendencias de flush/outside, combinaciones de tres colores y parejas de honores.
- Integración en la aplicación de escritorio: el cargador en C# acepta safetensors o JSON mediante `NeuralPolicyAi.ChooseDiscard(context, weightsPath)`.
- Compatibilidad de formato: exportación en safetensors FP32 con metadatos y copia JSON legible por humanos.
- Alcance limitado: solo decide descartes; las llamadas, melds, declaraciones tipo riichi/call y decisiones de victoria las gestiona la capa de reglas del juego.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- IA de descarte en la aplicación de escritorio Tiisu Mahjong: el modelo se descarga a `%APPDATA%\TiisuMahjong\models\policy_weights_v4.safetensors` y responde a cada turno con un índice de ficha; su tamaño de 261 KB permite cargarlo al instante en el arranque.
- Línea base neutra en pruebas A/B del proyecto: la model card indica que las pruebas A/B propias tratan v4 como referencia neutra frente a variantes experimentales de rol/persona, lo que permite medir si una variante mejora o empeora respecto a una política fija.
- Referencia de investigación para políticas pequeñas de self-play: con ~64 000 parámetros y un pipeline documentado (`ml/train_policy_selfplay.py`, `docs/SELFPLAY_TRAINING.md`), sirve para reproducir o comparar métodos de entrenamiento por imitación sobre datos de self-play.
- Fallback operativo ante ausencia de pesos: si el archivo de pesos falta, la aplicación entra en modo de IA que solo descarta y no cuenta la partida; el modelo define el comportamiento nominal de ese componente.
- Integración en motores de juego propios: al ser un MLP con entrada fija de 339 características y salida de 34 logits, puede portarse a otros lenguajes o motores que reproduzcan el mismo esquema de características y la normalización z-score almacenada.
- Evaluación de pipelines de exportación de pesos: la pareja safetensors/JSON con SHA-256 publicados permite verificar la integridad de la descarga y probar rutas de carga alternativas (incluido el mirror `hf-mirror.com`).

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| Top-1 de validacion | 0.947 | Concordancia con el profesor de self-play; mide imitación, no fuerza frente a humanos |
| Partidas de self-play | 100 000 | 10 % de exploración con descartes legales aleatorios |
| Muestras de entrenamiento | 2 365 513 | Generadas por el motor propio |
| Parametros | ~64 000 | MLP 339 → 128 → 128 → 34 |

No se han publicado resultados de benchmarks adicionales (win-rate, Elo, comparativas frente a otros motores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en FP32 (261 160 bytes en safetensors); el modelo cabe en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para la inferencia de un MLP de ~64 000 parámetros.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; el cuello de botella no es el modelo sino el motor del juego.
- Opciones de despliegue: carga nativa desde la aplicación C# de escritorio mediante `NeuralPolicyAi.ChooseDiscard`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera una inferencia de microsegundos a milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo pertenece a la categoría de políticas de descarte para mahjong entrenadas por self-play, y la model card no cita alternativas ni resultados frente a motores externos.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 7Neuu v4 (Tiisu-Mahjong-MLP) | ~64 000 | no aplica (339 características) | top-1 0.947 frente al profesor de self-play | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre una variante no estándar de mahjong (Tiisu Mahjong, con mínimo de 7 fu); no debe asumirse su fuerza en riichi estándar.
- Solo elige descartes: llamadas, melds, declaraciones tipo riichi/call y decisiones de victoria quedan fuera del modelo y las resuelve la capa de reglas.
- No modela psicología del oponente a largo plazo ni búsqueda completa del juego.
- La precisión de validación (0.947) mide imitación del profesor de self-play y no garantiza tasa de victoria.
- El modelo no ve el orden del muro ni las manos ocultas de los demás jugadores; su información se limita al estado público y a la mano propia.
- Si falta el archivo de pesos, la aplicación cae a una IA que solo descarta y no cuenta la partida.
- Uso previsto restringido: partidas offline para un jugador en la aplicación de escritorio e investigación; no para juego online, apuestas con dinero real ni para ocultar información a los oponentes.
- Licencia MIT: permite uso comercial, pero los assets y textos de reglas del repositorio principal se rigen por `LICENSE` y `THIRD-PARTY-NOTICES.md`.
- El repositorio en Hugging Face registra 0 descargas y 0 likes, y el tamano reportado es 0.0 GB; conviene verificar la integridad de los archivos con los SHA-256 publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PP12546/Tiisu-Mahjong-MLP
- Codigo fuente de la aplicacion de escritorio en C#: https://github.com/Pub-Polaris/Tiisu-Mahjong-CSharp
- Repositorio de reglas principal: https://github.com/Pub-Polaris/Tiisu-Mahjong-main
- Documentacion del pipeline de entrenamiento (en el repositorio principal): `docs/SELFPLAY_TRAINING.md`
- Procedencia de los pesos (en el repositorio principal): `docs/ML-PROVENANCE.md`
- Script de entrenamiento (en el repositorio principal): `ml/train_policy_selfplay.py`
- Mirror de descarga alternativo: `hf-mirror.com`
