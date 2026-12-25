# RahmatullohToirov/gatecheck-booking-risk

## Resumen

Gatecheck Booking Risk es un clasificador tabular de siete parámetros desarrollado por RahmatullohToirov que estima la probabilidad de que una reserva haya fallado (por ejemplo, una doble reserva) a partir del registro de eventos de una herramienta de reserva. No es un modelo de lenguaje: carece de codificador de texto y trabaja sobre trazas estructuradas JSON validadas contra un esquema de servicio concreto.

El modelo usa las reglas del contrato de servicio (escrituras que pueden ocurrir antes o después de un timeout, claves protegidas, lecturas potencialmente obsoletas) para reconstruir el conjunto de estados contables posibles y, sobre cada uno, aplica una regresión logística de un intercepto más seis indicadores. Está pensado para evaluación de fiabilidad de agentes que usan herramientas, un nicho en el que los registros de ejecución son ambiguos y las etiquetas finales escasas.

Su relevancia es metodológica más que de escala: el propio autor documenta que las reglas exactas puntuaron ligeramente mejor que el modelo aprendido, y que este último gana a un clasificador entrenado solo con indicadores visibles de eventos. Sirve como referencia reproducible (licencia MIT, datos sintéticos) para validar pipelines de riesgo en agentes antes de desplegar modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular (regresion logistica) sobre caracteristicas derivadas de trazas de eventos; sin codificador de lenguaje |
| Parametros totales | 7 pesos en float64 (un intercepto y seis indicadores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; acepta trazas de hasta 64 eventos y hasta 8 timeouts sin marca temporal (o un timeout con marca en el tick 0) |
| Tipos de cuantizacion | no disponible; pesos almacenados en float64 |
| Idiomas soportados | no disponible (entrada estructurada JSON, no texto libre) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El puntuador reconstruye, a partir de la traza de ejecución, todas las secuencias de escritura compatibles con el contrato del servicio y asigna el mismo peso a priori a cada una. Una lectura exacta elimina los caminos inconsistentes; una lectura obsoleta de un valor vacío deja ambos caminos posibles; una clave protegida impide una segunda escritura hasta que la clave caduca. Sobre cada estado contable posible se evalúa una regresión logística con un intercepto y seis indicadores: ausencia de escrituras, escrituras múltiples, discrepancia de ruta, discrepancia de fecha, discrepancia de asiento y total por encima del presupuesto. Los parámetros se optimizaron minimizando entropía cruzada binaria tras promediar las probabilidades de los caminos, empleando solo las etiquetas finales de fallo.

El entrenamiento se hizo desde cero sobre la partición de entrenamiento del split piloto de Gatecheck (MIT): 640 peticiones y 12.800 ejecuciones para ajustar los pesos y las líneas base, con 128 peticiones y 2.560 ejecuciones de desarrollo para comprobación agrupada sin reajuste. El conjunto de entrenamiento colapsa a únicamente 10 conjuntos distintos de características de camino, por lo que varios pesos aprendidos son iguales al presentar los errores de forma simétrica. La evaluación congelada cubrió 512 peticiones y 24.576 ejecuciones en seis familias de flujos nuevos (revisiones tras un rechazo, dos escrituras seguidas de una lectura, reintentos tras un OK y cambios de carga útil), con identificadores de terminal sintéticos disjuntos. No se usaron pesos preentrenados, registros de pasajeros, ensayos externos de agentes ni filas públicas de test durante la optimización; los códigos de aeropuerto provienen del conjunto de dominio público OurAirports.

## Capacidades

- Estimación de riesgo de fallo de reserva (valor `risk`) como media de la probabilidad de fallo sobre todos los caminos de escritura posibles.
- Decisión tripartita: `pass` en 0,2 o menos, `fail` en 0,8 o más y `review` en el intervalo intermedio, con umbrales fijados antes de la evaluación.
- Enumeración de caminos: devuelve la lista `paths` con las características activas y la puntuación del modelo para cada secuencia de escrituras posible; los caminos con las mismas características conservan su peso individual.
- Validación de entrada: rechaza campos de referencia extra, lecturas inconsistentes, cargas útiles modificadas sobre una clave protegida reutilizada, relojes inválidos y operaciones no soportadas.
- Procesamiento de flujos con uno o dos timeouts, además de reservas ordinarias.
- Evaluación de uso de herramientas y fiabilidad de agentes en el marco del proyecto Gatecheck (replay de registros en el Space `gatecheck-lab`).
- No dispone de generación de texto, razonamiento lingüístico, visión, audio, multilingüismo ni soporte de llamada a funciones.

## Casos de uso

- Encolado para revisión humana: ordenar registros de agentes de reserva por probabilidad de fallo, de modo que las trazas con puntuación entre 0,2 y 0,8 queden en un orden de revisión y solo las de 0,8 o más se escalen como fallo confirmado.
- Auditoría post-mortem de dobles reservas: dado un registro con dos timeouts y una lectura posterior, enumerar los caminos de escritura compatibles (solo la primera, solo la segunda, ambas) y cuantificar la probabilidad de duplicado sin acceder al estado real del sistema contable.
- Monitorización de agentes con herramientas en producción: ejecutar el puntuador sobre cada traza completada y emitir alertas si la puntuación de riesgo supera un umbral, con un coste de inferencia nulo al ser 7 pesos en CPU.
- Generación de líneas base para investigación: actuar como referencia reproducible (MIT, pesos safetensors, reporte de entrenamiento con digests de partición) frente a la cual medir otros estimadores de riesgo.
- Validación de contratos de servicio: el validador rechaza trazas incoherentes (claves protegidas reutilizadas con carga útil distinta, relojes inválidos), lo que permite detectar defectos en el instrumentado de un agente antes de analizar resultados.
- educación y formación en evaluación de agentes: el Space de replay y el ejemplo público (`risk` 0,3477, decisión `review`, 3 caminos) permiten ilustrar cómo la ambigüedad de un timeout se traduce en una probabilidad de fallo de 1/3 frente a una puntuación aprendida.
- Detección de desviaciones en flujos sintéticos: la etiqueta de discrepancias de ruta, fecha, asiento y sobrepresupuesto, coherente con el esquema de reserva, sirve para evaluar si un generador o simulador produce trazas anómalas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con cifras comparativas frente a modelos externos. La model card únicamente reporta, de forma cualitativa, que en una nueva simulación de dos timeouts el modelo aprendido ordenó los fallos mejor que un clasificador entrenado con indicadores visibles de eventos, y que las reglas exactas de reserva puntuaron ligeramente mejor que el modelo aprendido.

| Partición | Peticiones | Ejecuciones | Uso |
|---|---:|---:|---|
| Subconjunto de entrenamiento piloto | 640 | 12.800 | Ajuste de pesos y líneas base |
| Subconjunto de desarrollo piloto | 128 | 2.560 | Comprobación agrupada, sin reajuste |
| Test público piloto | 256 | 5.120 | Réplica |
| Test público de timing | 512 | 98.304 | Réplica bajo reglas de reloj |
| Flujos sintéticos nuevos | 512 | 24.576 | Evaluación congelada |

## Requisitos de hardware

- VRAM estimada: no disponible en términos convencionales; el checkpoint almacena un vector de siete pesos float64 en safetensors, por lo que el consumo es de bytes, no de gigabytes.
- GPU recomendadas: ninguna. El ejemplo de la model card se ejecuta en CPU con Python 3.11.
- Cabe en cualquier GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: ejecución directa con `python booking_risk.py example.json` tras instalar `requirements.txt`; interfaz Python `predict(trace, params)` y `weights()` desde el directorio descargado; descarga mediante la CLI de Hugging Face (`hf download`).
- Latencia y throughput: no disponibles. El coste dominante es el coste de validación y enumeración de caminos sobre trazas de hasta 64 eventos, más el cálculo de siete pesos.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. La referencia interna más cercana es el clasificador de línea base entrenado solo con indicadores visibles de eventos (peor ordenación de fallos según la model card) y las reglas exactas de reserva (ligeramente mejores que el modelo aprendido).

| Criterio | Gatecheck Booking Risk | Reglas exactas | Clasificador de indicadores visibles |
|---|---|---|---|
| Parámetros | 7 pesos | no disponible (lógica determinista) | no disponible |
| Contexto de entrada | trazas de hasta 64 eventos | mismas trazas | mismas trazas |
| Ordenación de fallos | mejor que el clasificador visible, peor que las reglas exactas | la mejor | la peor |
| Licencia | MIT | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que las reglas exactas de reserva puntuaron ligeramente mejor que el modelo aprendido; si se conocen las reglas completas y el proceso de fallos, conviene usarlas directamente.
- El modelo no puede identificar qué escritura ocurrió realmente: con tres caminos equiprobables solo devuelve la media, 0,3477 frente al valor analítico 1/3.
- Solo se evaluaron flujos con uno y dos timeouts junto a reservas ordinarias; los registros originales contienen como máximo un timeout.
- Entrada restringida a un objeto `visible_json` decodificado con exactamente `request` y `events`, incluido el informe terminal, y conforme al esquema de reserva; se rechazan campos de referencia extra, lecturas inconsistentes, cargas modificadas sobre claves protegidas, relojes inválidos y operaciones no soportadas.
- Límites duros de la entrada: 64 eventos y ocho timeouts sin marca temporal, o un timeout con marca en el tick 0.
- Los datos de entrenamiento y de evaluación son íntegramente sintéticos; no hay evidencia de rendimiento en tráfico real de reservas.
- El conjunto de entrenamiento se reduce a 10 conjuntos distintos de características de camino, lo que limita la capacidad expresiva y produce pesos iguales por simetría de los scripts de entrenamiento.
- No hay codificador lingüístico ni capacidades multilingües; no es aplicable a tareas de texto libre.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo depende de que la traza cumpla el esquema específico de Gatecheck.
- No se han ejecutado ensayos externos de agentes ni se han usado registros reales de pasajeros; los códigos de aeropuerto proceden de OurAirports (dominio público).
- El repositorio tenía 0 descargas, 0 likes y tamaño 0,0 GB en el momento de la consulta; no existe validación comunitaria independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk
- Space de replay de registros: https://huggingface.co/spaces/RahmatullohToirov/gatecheck-lab
- Dataset de fiabilidad de agentes: https://huggingface.co/datasets/RahmatullohToirov/gatecheck-agent-reliability
- Esquema de reserva: https://huggingface.co/datasets/RahmatullohToirov/gatecheck-agent-reliability/blob/main/SCHEMA.md
- Split de entrenamiento piloto: https://huggingface.co/datasets/RahmatullohToirov/gatecheck-agent-reliability/tree/4295177a75c8035005084283dcc6ae2c239d9189
- Plan de evaluación (PROTOCOL.md): https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk/blob/main/PROTOCOL.md
- Resultados (results.json): https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk/blob/main/results.json
- Informe de entrenamiento (training.json): https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk/blob/main/training.json
- Código del puntuador (booking_risk.py): https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk/blob/main/booking_risk.py
- Generador de evaluación (challenge.py): https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk/blob/main/challenge.py
- Ejemplo de entrada (example.json): https://huggingface.co/RahmatullohToirov/gatecheck-booking-risk/blob/main/example.json
- Simulador original en GitHub: https://github.com/RahmatullohToirov/gatecheck-agent-reliability/tree/d85ca5691e8240fc9f8f58646b340576214db5e1
- Datos de aeropuertos OurAirports: https://ourairports.com/data/
