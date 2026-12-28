# wm9kkk/Chessy-D3

## Resumen

Chessy D3 es un motor de ajedrez ligero pensado para ejecutarse en CPU, publicado por el usuario wm9kkk en Hugging Face. Se trata de una exportación a ONNX de los pesos de TinyPawn David v1, proyecto de Xavier Tardy, con una lógica de búsqueda de tres plies integrada directamente en el grafo. El modelo cuenta con 880.538 parámetros compartidos y no requiere ningún motor de ajedrez externo para generar jugadas legales.

El modelo resuelve un problema concreto: disponer de un jugador de ajedrez autónomo, de tamaño muy reducido y ejecutable en CPU sin dependencias pesadas. Una sola llamada a ONNX explora dos movimientos candidatos por posición durante tres plies, hasta un máximo de 15 posiciones incluyendo la raíz, y combina los valores propagados con la evaluación propia de la red. Se distribuye únicamente en inglés y bajo licencia MIT, con el formato de pesos ONNX como único formato disponible.

Su relevancia actual reside en el reducido coste computacional: la variante Turbo procesa una posición en aproximadamente 29,60 ms de mediana en CPU de un solo hilo, lo que lo hace adecuado para entornos embebidos, pruebas automatizadas o aplicaciones educativas donde no se puede depender de Stockfish ni de GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo transformer con atención relativa, lógica de búsqueda de 3 plies integrada en el grafo ONNX |
| Parametros totales | 880.538 parámetros compartidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un tablero codificado como int64 [1,67] más una lista de movimientos [1,N]) |
| Tipos de cuantizacion | FP32 (D3Turbo.onnx) e INT8 dinámica (D3Int8.onnx) |
| Idiomas soportados | Inglés (etiqueta de idioma de la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (D3.onnx, D3Turbo.onnx, D3Int8.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente proviene de TinyPawn David v1, un modelo transformer con mecanismos de atención relativa adaptado al dominio del ajedrez. Chessy D3 no realiza ningún entrenamiento nuevo: reutiliza sin cambios los pesos originales en FP32 y aporta como contribución propia la lógica de selección de movimientos y el grafo de despliegue. La búsqueda de tres plies se construye directamente dentro del grafo ONNX, de modo que el runtime genera respuestas legales y combina los valores propagados con la evaluación de la red.

La variante Turbo precalcula los desplazamientos de atención relativa y simplifica las normalizaciones para que el runtime de CPU pueda fusionar operaciones. La variante INT8 aplica cuantización dinámica a las multiplicaciones de matrices. Las tres exportaciones comparten el mismo historial de entrenamiento. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO.

## Capacidades

- Generación de jugadas legales de ajedrez estándar a partir de posiciones no terminales.
- Búsqueda integrada de tres plies con dos movimientos candidatos por posición, hasta 15 posiciones incluyendo la raíz.
- Evaluación de posiciones mediante la red neuronal, combinada con los valores propagados de la búsqueda.
- Generación de respuestas a jugadas concretas, como por ejemplo una réplica legal a 1. e4.
- Gestión de repeticiones mediante el historial del tablero que debe mantener la aplicación anfitriona.
- Enmascarado de promociones menores: las subpromociones quedan excluidas.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Motor de ajedrez embebido en aplicaciones de escritorio o móviles: el modelo genera jugadas legales en CPU sin dependencias externas, lo que simplifica la distribución y reduce el tamaño del paquete.
- Análisis de posiciones en lotes offline: al procesar una posición en torno a 30 ms en un solo hilo, se pueden analizar miles de posiciones por hora en hardware modesto para estudios estadísticos o generación de datasets.
- Aplicaciones educativas de ajedrez: el modelo permite mostrar al estudiante una respuesta razonable y legal sin necesidad de integrar Stockfish, con un coste de mantenimiento mínimo.
- Pruebas automatizadas de interfaces de ajedrez: sirve como oponente determinista y ligero para validar reglas, notación y flujos de la interfaz en pipelines de integración continua.
- Investigación sobre motores neuronales pequeños: al ser un modelo de menos de un millón de parámetros con búsqueda integrada, resulta útil como línea base para experimentos de destilación o poda.
- Demostraciones interactivas en navegador o entornos limitados: la exportación ONNX y la cuantización INT8 permiten ejecutar el modelo en dispositivos sin GPU y con memoria muy restringida.
- Comparación de variantes de optimización: las exportaciones Original, Turbo e INT8 permiten medir el impacto de la fusión de operaciones y la cuantización en latencia y fuerza de juego.

## Benchmarks y rendimiento

Evaluación contra Stockfish 19 con UCI_LimitStrength activado, UCI_Elo 2500 y 15.000 nodos por jugada. Cada exportación disputó 120 partidas desde 60 aperturas con colores invertidos. El Elo es una estimación de rendimiento relativa a esa configuración y no mide ratings FIDE ni en línea. Los intervalos del 95 % usan bootstrap emparejado y excluyen la incertidumbre de calibración.

| Exportación | Victorias / Tablas / Derrotas | Puntuación | Elo aproximado | IC 95 % |
|---|---|---|---|---|
| Original | 46 / 42 / 32 | 55,83 % | 2541 | 2497 - 2586 |
| Turbo | 48 / 40 / 32 | 56,67 % | 2547 | 2500 - 2595 |
| Int8 | 39 / 48 / 33 | 52,50 % | 2517 | 2465 - 2570 |

Los intervalos se solapan, por lo que estas pruebas no demuestran que la optimización mejore la fuerza de juego.

Evaluación local en Ryzen 7 5700X con ONNX Runtime CPU, batch uno y excluyendo la preparación de la entrada:

| Archivo | Mediana CPU, 1 hilo | Mismos movimientos que el original |
|---|---:|---:|
| D3.onnx (D3 original) | 43,08 ms | referencia |
| D3Turbo.onnx | 29,60 ms | 133/133 |
| D3Int8.onnx | 23,99 ms | 121/133 |

En un enfrentamiento emparejado de 400 partidas contra Chessy D1, D3 obtuvo un 66,75 % con 199 victorias, 136 tablas y 65 derrotas, empleando los jugadores originales. Esta comparación mide el efecto de una búsqueda más profunda con los mismos pesos.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; el autor no documenta requisitos de GPU.
- Cabe en cualquier CPU moderna: con 880.538 parámetros y exportaciones ONNX de tamaño reducido, funciona en procesadores de escritorio y portátiles convencionales.
- Opciones de despliegue: ONNX Runtime para CPU con las dependencias numpy, python-chess y onnxruntime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 29,60 ms de mediana para la variante Turbo y 23,99 ms para INT8 en un Ryzen 7 5700X con un hilo y batch uno.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerza estimada | Licencia | Formato |
|---|---|---|---|---|---|
| Chessy D3 (Turbo) | 880.538 | No disponible | 2547 Elo aprox. frente a Stockfish 19 limitado a 2500 | MIT | ONNX |
| Chessy D1 | No disponible | No disponible | Inferior a D3 (D3 obtuvo 66,75 % en 400 partidas) | No disponible | No disponible |
| TinyPawn David v1 | 880.538 (mismos pesos) | No disponible | Base de la comparativa Original | Ver LICENSE del proyecto | No disponible |
| Pawn (d3xvn/pawn) | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos disponibles no permiten comparar de forma cuantitativa con motores de ajedrez de propósito general como Stockfish, ya que la evaluación se realizó contra una configuración de fuerza limitada.

## Limitaciones y advertencias

- El modelo no se ha entrenado de nuevo: toda la fuerza proviene de los pesos de TinyPawn David v1 y de la búsqueda de tres plies añadida.
- Solo acepta posiciones estándar no terminales; no gestiona posiciones finales ni variantes del ajedrez.
- Las subpromociones están enmascaradas y no se generan.
- La gestión de repeticiones depende de que la aplicación anfitriona mantenga el historial del tablero.
- La cuantización INT8 puede alterar decisiones: en la prueba de acuerdo solo coincidió en 121 de 133 movimientos respecto al original.
- La estimación de Elo es relativa a una configuración concreta de Stockfish y no debe interpretarse como rating FIDE ni en línea.
- Los intervalos de confianza de las tres exportaciones se solapan, por lo que no hay evidencia de mejora por la optimización.
- La muestra de acuerdo entre movimientos es pequeña y no permite extrapolar a todas las posiciones.
- La model card solo declara inglés como idioma; no hay soporte multilingüe documentado.
- El repositorio no incluye métricas de sesgo ni análisis de alucinación, conceptos que además no aplican directamente a un motor de ajedrez.
- Las piezas de la demostración usan el conjunto Cburnett bajo CC BY-SA 3.0, licencia distinta de la MIT del modelo, por lo que hay que respetarla si se reutiliza el material gráfico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wm9kkk/Chessy-D3
- TinyPawn David v1 (origen de los pesos): https://github.com/Xtardy/tinypawn/releases/tag/v1
- Modelo Pawn de d3xvn: https://huggingface.co/d3xvn/pawn
- Piezas Cburnett en lichess: https://github.com/lichess-org/lila/tree/master/public/piece/cburnett
- Licencia CC BY-SA 3.0 de las piezas: https://creativecommons.org/licenses/by-sa/3.0/
