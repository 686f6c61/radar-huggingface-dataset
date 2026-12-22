# rizamohamed/kinetic-temporal

## Resumen

Kinetic Temporal es un detector de fallos para ciclos de atornillado robótico desarrollado por el usuario rizamohamed. No es un modelo de lenguaje: es un clasificador temporal ligero (334 KiB, inferencia solo con NumPy sobre CPU) que recibe trazas de 14 canales de sensores —par de torsión, wrench y corriente— muestreadas a 100 Hz de un robot UR3e y predice cuatro clases: operación normal, tornillo dañado, pieza extra o tornillo ausente.

El modelo se distribuye como un artefacto experimental offline con licencia MIT, orientado a mantenimiento predictivo y detección de anomalías en cadenas de montaje. Su relevancia radica en el enfoque: combina un modelo autorregresivo de ciclos normales que predice cuatro canales sensoriales a 10, 50 y 170 ms, con un bosque de 180 árboles que fusiona errores de predicción con características de temporización y carga. El resultado es un detector extremadamente compacto y desplegable en entornos industriales sin GPU.

Los datos de entrenamiento provienen de la conversión AURSAD del dataset Forgis/FactoryNet. El autor advierte explícitamente de que se trata de un modelo experimental no apto para decisiones de seguridad ni aceptación automática de piezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo de predicción de sensores + bosque aleatorio de 180 árboles |
| Parametros totales | No disponible (artefacto de 334 KiB; no se reporta número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 1.000 muestras a 100 Hz (10 s) por ciclo |
| Tipos de cuantizacion | No aplica (pesos en formato NumPy `model.npz`) |
| Idiomas soportados | No aplica (modelo numérico de series temporales; documentación en inglés) |
| Licencia | MIT |
| Formato de pesos | NumPy (`.npz`) + `config.json` |

## Arquitectura y entrenamiento

El sistema tiene dos componentes. Primero, un modelo autorregresivo entrenado sobre ciclos normales que predice cuatro canales de sensores a horizontes de 10, 50 y 170 ms. Segundo, un bosque de 180 árboles que combina los errores de predicción de ese modelo con características de temporización y carga del ciclo para clasificar el estado. La entrada es un array numérico finito de forma `(samples, 14)` a 100 Hz en el orden y unidades exactos de la conversión AURSAD de FactoryNet; el runner selecciona una ventana de 1.000 muestras que comienza 50 muestras antes del primer cambio en el esfuerzo de la herramienta.

El entrenamiento usó 1.103 ciclos con cinco folds para la selección de umbrales. La evaluación se realizó sobre 376 ciclos, un benchmark reutilizado de una única configuración de robot; el rendimiento en otros robots es desconocido. El autor indica que las cuatro ventanas de sensores alineadas están adaptadas de AURSAD (Leporowski, Tola, Hansen e Iosifidis) bajo CC BY 4.0.

## Capacidades

- Clasificación de ciclos de atornillado en cuatro clases: normal, tornillo dañado, pieza extra y tornillo ausente.
- Detección de anomalías en series temporales multivariantes (14 canales, 100 Hz).
- Predicción autorregresiva de cuatro canales de sensores a 10, 50 y 170 ms.
- Inferencia exclusivamente en CPU con NumPy, sin dependencias de GPU ni frameworks de deep learning.
- Procesamiento de ventanas de 1.000 muestras con selección automática del inicio del esfuerzo de la herramienta.
- Salida de votos por clase (no calibrados) para las cuatro categorías.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador numérico).

## Casos de uso

- Mantenimiento predictivo en líneas de atornillado: el modelo procesa cada ciclo del UR3e y emite una clase; permite marcar ciclos sospechosos para inspección humana sin detener la línea, dado su coste de cómputo despreciable en CPU.
- Detección de tornillos ausentes en ensamblaje: con 47/49 aciertos en la condición de tornillo ausente, es adecuado como primera barrera de filtrado que deriva los casos dudosos a verificación manual.
- Monitorización de piezas extra: con 13/23 aciertos, sirve como señal complementaria dentro de un sistema de control de calidad que combine varios detectores.
- Prototipado rápido en entornos industriales sin GPU: al requerir solo NumPy y un artefacto de 334 KiB, se puede desplegar en controladores industriales, Raspberry Pi o equipos de borde.
- Investigación en detección de anomalías en series temporales: el código de entrenamiento y exportación está publicado, lo que permite reproducir el pipeline autorregresivo + bosque sobre otros datasets.
- Comparación de detectores: el autor publica una comparativa frente a un baseline de kernel (88 fallos detectados con 9 falsas alarmas frente a 63 fallos y 7 falsas alarmas de este modelo), útil como referencia metodológica.
- Integración en pipelines de diagnóstico offline: el CSV con las 376 predicciones permite auditar el comportamiento del detector antes de decidir su adopción.

## Benchmarks y rendimiento

| Condición (held-out) | Correctos |
|---|---:|
| Tornillo ausente | 47/49 |
| Pieza extra | 13/23 |
| Tornillo dañado | 3/34 |
| Normal | 263/270 |

Resumen agregado: 63/106 fallos identificados correctamente y 7/270 falsas alarmas. El modelo falla en la mayoría de tornillos dañados (3/34). El baseline de kernel del autor detecta 88 fallos con 9 falsas alarmas sobre los mismos ciclos.

## Requisitos de hardware

- VRAM: 0 GB; inferencia solo en CPU con NumPy.
- GPU: no requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier equipo, incluidos dispositivos de borde y controladores industriales (artefacto de 334 KiB).
- Despliegue: script `run.py` con Python 3.12 y NumPy; descarga mediante `huggingface_hub` o kit offline en ZIP.
- Latencia y throughput: no disponibles en la información proporcionada; el coste es bajo por el tamaño del artefacto y la ventana de 1.000 muestras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/ventana | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Kinetic Temporal | Autorregresivo + bosque de 180 árboles | 334 KiB | 1.000 muestras a 100 Hz | 63/106 fallos, 7/270 falsas alarmas | MIT |
| Baseline de kernel (mismo autor) | Detector de kernel | No disponible | Mismos ciclos | 88 fallos, 9 falsas alarmas | MIT (código en GitHub) |
| Otros detectores de anomalías en AURSAD | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el modelo es experimental y no es apto para decisiones de seguridad ni para la aceptación automática de piezas.
- Rendimiento muy bajo en tornillos dañados (3/34): no debe usarse como único detector de esa condición.
- Evaluación sobre un benchmark reutilizado de una única configuración de robot; el comportamiento en otros robots es desconocido.
- Las proporciones de voto de salida no están calibradas.
- Requiere que la entrada respete exactamente el orden de canales y unidades de la conversión AURSAD de FactoryNet; desviaciones invalidan la predicción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (clasificador numérico), pero sí riesgo de clasificación errónea en condiciones no vistas.
- Licencia MIT para código y modelo; las ventanas de sensores adaptadas de AURSAD están bajo CC BY 4.0 y requieren atribución a Leporowski, Tola, Hansen e Iosifidis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-temporal
- Kit offline (ZIP): https://huggingface.co/rizamohamed/kinetic-temporal/resolve/main/kinetic-temporal.zip?download=true
- Comparativa de detectores: https://rizamohamed.com/kinetic/#physical-faults
- Predicciones CSV (376 ciclos): https://github.com/rizamohamedt/kinetic/blob/main/diagnosis/aursad/temporal.csv
- Código de entrenamiento y exportación: https://github.com/rizamohamedt/kinetic/tree/main/diagnosis/aursad
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Dataset Forgis/FactoryNet: https://huggingface.co/datasets/Forgis/FactoryNet
- Dataset AURSAD (DOI): https://doi.org/10.5281/zenodo.4559556
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
