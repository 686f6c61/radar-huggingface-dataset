# OrceAI/Orce-Sketch-0.1-Pro

## Resumen

Orce Sketch 0.1 Pro es un modelo generativo de dibujos vectoriales desarrollado por OrceAI. No pinta píxeles: mueve un bolígrafo. En cada paso predice el siguiente desplazamiento del trazo (dx, dy) y si el bolígrafo sigue bajado, se levanta o el dibujo ha terminado, siguiendo el formato de trazos de Sketch-RNN (Ha y Eck, 2017). A partir de una sola palabra, genera un dibujo trazo a trazo.

El modelo conoce las 345 categorías del conjunto de datos Quick, Draw! (gato, casa, bicicleta, la Torre Eiffel, etc.). Se trata de un modelo pequeño y de propósito único, con 4.894.331 parámetros, que continúa el entrenamiento de Orce Sketch 0.1 en una segunda etapa con tasa de aprendizaje decreciente. Mantiene el mismo tamano y el mismo código que su predecesor; solo cambian los pesos.

Es relevante por su enfoque especializado y eficiente: un transformer causal de 6 capas y 256 de anchura que unifica las 345 categorías en un único modelo (Sketch-RNN entrenaba un modelo por categoría), con un coste de entrenamiento de poco más de hora y media en una sola GPU. Su licencia Apache 2.0 y su reducido tamano lo hacen util para experimentación, prototipado y aplicaciones educativas o creativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (6 capas, anchura 256, 8 cabezas, feed-forward 1024) |
| Parametros totales | 4.894.331 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 130 puntos por dibujo (entrada: categoría + puntos dibujados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la categoría se especifica por nombre en `config.json`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 6 capas, anchura 256, 8 cabezas de atencion y feed-forward de 1024. La entrada es la categoría como embedding aprendido en la posición 0, seguida de los puntos dibujados hasta el momento (hasta 130). La salida por punto es una mezcla de 20 gaussianas bidimensionales para el movimiento del bolígrafo y 3 estados de bolígrafo. La loss combina la log-verosimilitud negativa del movimiento (mezcla gaussiana) con la entropía cruzada del estado del bolígrafo. El optimizador es AdamW con tasa de aprendizaje 1e-3 tras 500 pasos de warmup y tamano de lote de 256 bocetos.

Los datos de entrenamiento proceden de la versión Sketch-RNN del conjunto Quick, Draw! (Google Creative Lab, CC BY 4.0): 345 categorías, hasta 30.000 bocetos de entrenamiento por categoría, con 10.156.261 bocetos tras eliminar los que tenían menos de 2 o más de 130 puntos. El entrenamiento se dividió en dos etapas: la primera, de 34.581 pasos en 48,8 minutos en una GPU; la segunda, de 26.916 pasos en 41,6 minutos, con decaimiento lineal de la tasa de aprendizaje hasta 1e-4 en el último 40 % de su tiempo. En total, 61.497 pasos y 15.743.232 bocetos vistos. Una innovación destacable es la unificación de todas las categorías en un único modelo, frente al esquema de un modelo por categoría de Sketch-RNN.

## Capacidades

- Generación de dibujos vectoriales trazo a trazo a partir de una palabra de las 345 categorías de Quick, Draw!.
- Predicción de movimiento del bolígrafo (dx, dy) mediante mezcla de 20 gaussianas bidimensionales.
- Predicción del estado del bolígrafo (bajado, levantado, fin del dibujo).
- Control de estilo mediante temperatura: 0,1 a 0,3 produce dibujos limpios y típicos; 0,6 a 1,0 produce dibujos más variados y salvajes.
- Generación determinista mediante semilla (`seed`).
- Exportación a PNG mediante la utilidad `to_png`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo de propósito único.

## Casos de uso

- Generación de doodles para interfaces: el modelo produce dibujos vectoriales ligeros a partir de una palabra, adecuados como iconos o ilustraciones rápidas en aplicaciones web y móviles.
- Prototipado creativo: con temperatura entre 0,6 y 1,0 se obtienen variaciones estilísticas que sirven para explorar ideas de ilustración antes de un trabajo manual.
- Educación y demostraciones de IA generativa: su tamano reducido (4,9 M de parámetros) y su entrenamiento en una sola GPU lo hacen idóneo para explicar modelos generativos en clase.
- Investigación en modelos de trazos: sirve como linea base reproducible para comparar arquitecturas sobre el conjunto Quick, Draw!, dado que el autor documenta pasos, tiempos y pérdidas de validación.
- Generación de datos sintéticos de bocetos: puede producir muestras vectoriales por categoría para aumentar conjuntos de datos de reconocimiento de dibujos.
- Aplicaciones de dibujo asistido: integrado en un editor, puede sugerir el siguiente trazo o completar un dibujo a partir de una categoría y los puntos ya trazados.
- Juguetes y experiencias interactivas: generación de dibujos bajo demanda en demos, bots o instalaciones artísticas con requisitos de cómputo mínimos.

## Benchmarks y rendimiento

El autor publica pérdida de validación sobre 4.096 bocetos reservados de la división oficial de validación (todas las categorías; menor es mejor). El término de movimiento es una log-verosimilitud continua y puede ser negativo.

| Metrica | Total | Movimiento | Estado del boligrafo |
|---|---|---|---|
| Tras el paso 34.581 | 0,2401 | -0,0036 | 0,2437 |
| Tras el paso 61.497 | 0,0118 | -0,2241 | 0,2360 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni pruebas de valoración humana o de tasa de reconocimiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 4,9 M de parámetros en precisión completa, los pesos ocupan aproximadamente 20 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en una sola GPU sin especificar modelo.
- Cabe en cualquier GPU de consumo e incluso puede ejecutarse en CPU.
- Opciones de despliegue: PyTorch con la libreria `orce_sketch` del propio repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a modelos de lenguaje, no aplicables a este formato de salida).
- Latencia y throughput: no disponibles; el coste por dibujo es muy bajo dado el tamano del modelo y el limite de 130 puntos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orce Sketch 0.1 Pro | 4,9 M | 130 puntos | Transformer causal único para 345 categorías | Apache 2.0 | Hugging Face |
| Orce Sketch 0.1 | mismo tamano | 130 puntos | Primera etapa del mismo modelo | no disponible | Hugging Face |
| Sketch-RNN (Ha y Eck, 2017) | no disponible | no disponible | RNN con un modelo por categoría | no disponible | Referencia académica |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo entiende las 345 categorías de Quick, Draw!; otras palabras no se reconocen.
- Los dibujos parecen garabatos rápidos del juego, no arte; algunas muestras son desordenadas (bucles enredados, partes ausentes). Temperaturas más bajas reducen este problema.
- Los dibujos reflejan cómo los jugadores de Quick, Draw! dibujan los objetos, con los sesgos culturales y de estilo de esa comunidad.
- Riesgo de alucinación en el sentido de trazos incoherentes o dibujos incompletos, especialmente a temperaturas altas.
- No hay pruebas de valoración humana ni de tasa de reconocimiento; la calidad debe juzgarse a partir de las muestras o generando dibujos propios.
- La categoría debe ser exactamente uno de los nombres de `config.json` (`classes`).
- Licencia Apache 2.0 para pesos y código, lo que permite uso comercial; los datos de entrenamiento (Quick, Draw!) están bajo CC BY 4.0 y requieren atribución a Google Creative Lab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrceAI/Orce-Sketch-0.1-Pro
- Modelo predecesor: https://huggingface.co/OrceAI/Orce-Sketch-0.1
- Conjunto de datos Quick, Draw!: https://github.com/googlecreativelab/quickdraw-dataset
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de referencia Sketch-RNN (Ha y Eck, 2017): no disponible en la información proporcionada.
