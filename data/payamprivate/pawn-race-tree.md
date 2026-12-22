# payamprivate/pawn-race-tree

## Resumen

`payamprivate/pawn-race-tree` es un modelo de clasificacion tabular exportado a ONNX que predice si una posicion de final de peon (dos piezas blancas —rey y peon— frente a un rey negro) es tablas o victoria para las blancas bajo juego perfecto. Lo desarrolla el autor payamprivate dentro del proyecto Poyesh Software, y su proposito es didactico: ilustrar un problema de evaluacion sutil (la oposicion en finales de peon) con etiquetas calculadas por un solver exacto.

Tecnicamente no es una red neuronal ni un transformer, sino un arbol de decision de scikit-learn con profundidad maxima 14, tamano minimo de hoja 15 y semilla 37, exportado a ONNX opset 17 para inferencia en CPU con entrada float32 de forma N x 13. El conjunto de datos sintetico contiene 331.352 posiciones legales (222.564 victorias y 108.788 tablas) descritas por 13 columnas posicionales derivadas de coordenadas de peon y reyes.

Su relevancia es metodologica: sirve como caso de estudio de un clasificador que alcanza un 97,94 % de exactitud en el conjunto de prueba y, aun asi, acierta justo al contrario en un ejemplo de manual sobre la oposicion. Es util para ensenar clasificacion binaria, validacion de particiones con simetrias y verificacion de exportaciones ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision (scikit-learn), profundidad maxima 14, hoja minima 15, semilla 37 |
| Parametros totales | no disponible (arbol de decision, no red neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (clasificacion tabular de 13 columnas) |
| Tipos de cuantizacion | no disponible (inferencia float32 en CPU) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un arbol de decision clasico entrenado con scikit-learn y serializado a ONNX. La entrada es una matriz de forma N x 13 con columnas posicionales en orden fijo: `pawn_file`, `pawn_rank`, `white_file`, `white_rank`, `black_file`, `black_rank`, `black_moves`, `kings_distance`, `white_to_pawn`, `black_to_pawn`, `white_to_goal`, `black_to_goal` y `rook_pawn`. Las coordenadas usan archivos a=0 a h=7 y rangos 1=0 a 8=7; los peones ocupan rangos 2 a 7. Las distancias son de Chebyshev (maxima diferencia absoluta de coordenadas) e ignoran obstrucciones.

La salida tiene dos componentes: la primera da la clase predicha (0 o 1) y la segunda devuelve N x 2 fracciones en orden tablas/victoria. El entrenamiento no usa redes neuronales ni RLHF: las etiquetas provienen de un solver de juego perfecto sobre 331.352 posiciones legales generadas sinteticamente (222.564 victorias, 108.788 tablas). La particion mantiene juntas las parejas reflejadas horizontalmente y los dos turnos de cada posicion: se reservan los archivos c y f para prueba (82.716 posiciones, sin peones de torre), dejando 248.636 para entrenamiento. El limite de 50 movimientos, los controles de tiempo y la historia de repeticiones quedan fuera del alcance; los ciclos sin victoria forzada cuentan como tablas. El script de entrenamiento verifica cada prediccion ONNX contra scikit-learn con una diferencia maxima de probabilidad inferior a 0,000001.

## Capacidades

- Clasificacion binaria tabular: predice si una posicion de rey, peon y rey es victoria de las blancas o tablas.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU ni de registro en servicios alojados.
- Evaluacion de posiciones para cualquiera de los dos turnos, indicado por la columna `black_moves`.
- Distincion de peones de torre mediante la columna `rook_pawn` (archivos a u h).
- Generacion de probabilidades por clase (fracciones en orden tablas/victoria), no solo etiqueta dura.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un clasificador tabular de dominio muy acotado.

## Casos de uso

- Docencia de clasificacion binaria: el modelo sirve para mostrar que un 97,94 % de exactitud puede convivir con errores conceptuales graves, usando el ejemplo de la oposicion como caso de discusion en clase o taller.
- Validacion de particiones con simetrias: el esquema de hold-out por archivos c y f (manteniendo juntas las parejas reflejadas) es un ejemplo practico para ensenar a disenar splits que eviten fugas de datos en problemas con simetrias.
- Verificacion de exportaciones ONNX: el script de control que compara predicciones ONNX frente a scikit-learn con tolerancia de 1e-6 sirve como plantilla para pipelines de CI que validan modelos exportados.
- Motor de reglas para entrenadores de ajedrez: dado un tablero con solo rey, peon y rey, se pueden extraer las 13 columnas y consultar el modelo para obtener una evaluacion rapida en CPU, util como primera aproximacion antes de abrir un solver exacto.
- Generacion de ejercicios de finales: combinando el dataset de 331.352 posiciones con el modelo se pueden filtrar posiciones donde el arbol acierta o falla, y construir problemas de practica etiquetados.
- Prototipado de evaluadores tabulares en ajedrez: como linea base para comparar contra heuristicas (por ejemplo, predecir siempre victoria, que acierta el 67,05 %) antes de invertir en modelos mas complejos.
- Integracion en aplicaciones de escritorio o web ligeras: al ser un ONNX de arbol de decision ejecutable en CPU con ONNX Runtime, cabe en entornos sin GPU y sin dependencias pesadas, por ejemplo en un widget de analisis de finales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba retenido (82.716 posiciones, archivos c y f excluidos):

| Medida en hold-out | Resultado |
|---|---:|
| Predecir siempre victoria | 67,05 % |
| Exactitud del arbol de decision | 97,94 % |
| Exactitud balanceada | 97,59 % |
| Brier score | 0,01358 |
| Tablas etiquetadas como victoria | 931 |
| Victorias etiquetadas como tablas | 775 |

El ejemplo de la model card muestra una posicion para la que el modelo devuelve `[1, 0]` cuando la respuesta correcta es `[0, 1]`: ambos errores son intencionados como ejemplos didacticos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador tabular de dominio cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU con ONNX Runtime (`CPUExecutionProvider`). El tamano del repositorio es de 0,0 GB, por lo que el arbol ocupa unos pocos kilobytes.
- GPU recomendadas: no aplica; no requiere GPU. Puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer: si, aunque no es necesario; el coste computacional es despreciable.
- Opciones de despliegue: ONNX Runtime (CPU), integracion directa en Python con `huggingface_hub`, `numpy` y `onnxruntime`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo (arbol de profundidad 14 sobre 13 columnas) la inferencia por lote es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. La linea base mas cercana documentada en la propia model card es la heuristica de predecir siempre victoria, con un 67,05 % de exactitud frente al 97,94 % del arbol. Tampoco se documentan alternativas de clasificacion tabular para finales de peon con etiquetas de juego perfecto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pawn-race-tree | no disponible (arbol) | no aplica | 97,94 % exactitud (hold-out) | MIT | ONNX en Hugging Face |
| Heuristica "siempre victoria" | no aplica | no aplica | 67,05 % exactitud | no aplica | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo posiciones legales con rey y peon blancos frente a rey negro. No extrapolar a otro material ni a partidas reales.
- El conjunto de prueba excluye peones de torre (archivos a y h); la puntuacion de 97,94 % no debe extrapolarse a esos casos. La model card sugiere reservar a y h como experimento adicional mas exigente.
- Las posiciones vecinas estan correlacionadas, por lo que la exactitud en hold-out puede ser optimista respecto a posiciones realmente novedosas.
- Las distancias ignoran obstrucciones y la legalidad es local: no se reconstruye la historia de la partida. El limite de 50 movimientos, los controles de tiempo y la repeticion quedan fuera del alcance; los ciclos sin victoria forzada cuentan como tablas.
- Posiciones con igual peso pueden sobrerrepresentar configuraciones practicas raras.
- Riesgo de error conceptual: el modelo puede acertar en el 97,94 % de los casos y fallar exactamente en ejemplos de manual sobre la oposicion, como demuestra el propio ejemplo de la model card.
- No hay sesgos linguisticos ni de contenido porque no genera texto; el unico sesgo relevante es el de la distribucion sintetica de posiciones.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- No se documentan limitaciones de contexto o idioma porque no aplican a un clasificador tabular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/payamprivate/pawn-race-tree
- Dataset: https://huggingface.co/datasets/payamprivate/pawn-race-states
- Solver interactivo (Chess -> Opposition): https://huggingface.co/spaces/payamprivate/tempo-tables
- Repositorio fuente (benchmark y ejemplo de inferencia): https://github.com/poyeshsoftware/tempo-tables
- Script de inferencia completo: https://github.com/poyeshsoftware/tempo-tables/blob/main/examples/model.py
- Metricas sin procesar: https://github.com/poyeshsoftware/tempo-tables/blob/main/benchmark/metrics.json
- Guia del proyecto: https://github.com/poyeshsoftware/tempo-tables
- Tablero de ajedrez (Chess Moment): https://boardgammon.com/chess/
- Ejercicio de backgammon: https://boardgammon.com/
