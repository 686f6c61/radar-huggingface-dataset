# PARADOXAIlabs/atlas-earth-10m-h

## Resumen

Atlas-Earth-10M-H es un modelo híbrido de predicción del sistema terrestre desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh). Con 9,94 millones de parámetros, integra en un único modelo la predicción meteorológica, la calidad del aire, el estado del océano y la hidrología, compitiendo directamente contra sistemas de predicción numérica del tiempo (NWP) operativos como IFS, GFS, AIFS, GFS-Wave y CAMS.

Se trata de la versión v2 de Atlas-Earth-10M (v1), que añade "guidance": el modelo lee predicciones ya emitidas por sistemas NWP en estaciones meteorológicas, boyas y sitios USCRN, e introduce esa información mediante una capa de rango 32 inicializada a cero (52.512 parámetros), de modo que en el paso 0 el modelo es exactamente v1. El entrenamiento y la evaluación siguieron un protocolo preregistrado con un test de 2026 puntuado una sola vez.

Su relevancia radica en el enfoque de evaluación rigurosa (Diebold-Mariano con corrección de Holm y bootstrap por bloques de sitio) y en que, pese a su tamaño reducido, gana en 160 de 200 comparaciones frente a sistemas operativos en familias como viento en superficie a día 1, periodo de ola, radiación solar, humedad del suelo y contaminantes en India. No obstante, pierde claramente en temperatura, punto de rocío, presión a nivel del mar y dirección del viento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo híbrido de sistema terrestre; capa de guidance de rango 32) |
| Parametros totales | 9,94 M (9.940.000 aprox.) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales geoespaciales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`earth10mH_best.pt`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone (no se especifica si es transformer, SSM u otra). Lo que sí se documenta es que Atlas-Earth-10M-H parte de un warm start desde v1 (SHA-256 `4eab8ad2ea8d444fbe5ceb8ac34e03021c0de4ee6c4edb18d32145fb9161839b`) y añade una capa de guidance de rango 32 con 52.512 parámetros inicializada a cero, que inyecta predicciones de IFS, GFS y AIFS en estaciones meteorológicas, GFS-Wave en boyas y radiación y suelo de GFS en sitios USCRN. El checkpoint final es el paso 40.000, seleccionado sobre la validación de septiembre-diciembre de 2025.

El protocolo de entrenamiento y evaluación se preregistró en `atlas/PREREG_EARTH_V2.md` antes de descargar ningún dato de v2: datos, particiones, oponentes, estadísticas y nueve predicciones con probabilidades. El test de 2026 (1 de enero a 30 de noviembre) se puntuó una única vez. La ventana de entrenamiento cubre desde marzo de 2024 hasta agosto de 2025. No se dispone de información sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de series temporales).

## Capacidades

- Predicción meteorológica a día 1 de temperatura, punto de rocío, presión a nivel del mar, viento (velocidad y dirección) y radiación solar.
- Predicción de estado del océano: altura y periodo de ola.
- Predicción de hidrología y humedad del suelo.
- Predicción de calidad del aire: PM2,5, NO₂ y O₃ (con especial rendimiento en India).
- Integración de guidance de sistemas NWP operativos (IFS, GFS, AIFS, GFS-Wave, CAMS) como entrada.
- Evaluación estadística rigurosa con intervalos de confianza y corrección por comparaciones múltiples.
- Capacidad de desactivar el guidance para recuperar el comportamiento de v1.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de viento en superficie a día 1: el modelo supera a IFS, GFS y AIFS en bruto y con corrección de sesgo, tanto en India como en el resto del mundo, lo que lo hace adecuado para planificación de parques eólicos y operaciones de aviación.
- Predicción de periodo de ola: vence a GFS-Wave y ECMWF WAM, útil para navegación marítima, operaciones portuarias y planificación de rutas.
- Predicción de radiación solar: supera a GFS DSWRF, aplicable a la gestión de plantas fotovoltaicas y a la previsión de demanda eléctrica.
- Predicción de humedad del suelo: supera a GFS soil, relevante para agricultura de precisión y gestión de recursos hídricos.
- Monitorización de calidad del aire en India: vence a CAMS en PM2,5, NO₂ y O₃, útil para sistemas de alerta sanitaria y políticas de contaminación atmosférica.
- Investigación en modelos híbridos NWP-IA: el modelo sirve como referencia reproducible con preregistro y evaluación estadística rigurosa para estudiar la fusión de predicciones operativas con modelos ligeros.
- Sistemas de alerta temprana de bajo coste: con 9,94 M de parámetros, puede desplegarse en entornos con recursos limitados para predicciones locales complementarias a los sistemas NWP.

## Benchmarks y rendimiento

Resultados del test de 2026 (1 de enero a 30 de noviembre), 200 comparaciones:

| Métrica | Resultado |
|---|---|
| Victorias / Empates / Derrotas (v2) | 160 / 16 / 24 |
| Victorias / Empates / Derrotas (v1 congelado) | 138 / 21 / 41 |
| v2 frente a v1 en las mismas horas-sitio | 41 / 0 / 3 |
| Familias ganadas contra todos los sistemas | 33 de 46 |
| Brier score de las predicciones | 0,261 |

Criterio de victoria: MAE menor, p de Holm < 0,01 (Diebold-Mariano, Newey-West) e intervalo bootstrap 95 % por bloques de sitio que excluye 0.

Donde pierde:

| Familia | Comparación | Resultado |
|---|---|---|
| Temperatura día 1 (resto del mundo) | AIFS con corrección de sesgo | 1,35 vs 1,13 °C (pierde) |
| Temperatura día 1 | IFS con corrección de sesgo | empate |
| Presión a nivel del mar | Todos los sistemas NWP | pierde claramente |
| Dirección del viento | IFS, GFS y AIFS en bruto | pierde |
| Meteorología en India | NWP con corrección de sesgo (T, Td, SLP) | pierde; +9 %, +16 %, +11 % MAE frente a v1 |
| Altura de ola día 1 | ECMWF WAM con corrección de sesgo | pierde |

Predicciones preregistradas: 4 de 8 evaluadas se cumplieron (H-5, H-6, H-8, H-9); H-1, H-2, H-3 y H-4 fallaron; H-7 no se probó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 9,94 M de parámetros, el modelo es extremadamente ligero y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, con amplio margen (el modelo completo ocupa del orden de decenas de MB en precisión completa).
- Opciones de despliegue: no se documentan servidores de inferencia específicos (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo); el repositorio proporciona el checkpoint PyTorch `earth10mH_best.pt` y el código en `github.com/paradoxailab/paradox-world-model` (`atlas/earth/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento frente a Atlas-Earth-10M-H | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Earth-10M (v1) | 9,94 M (aprox.) | no disponible | v2 gana 41, empata 0 y pierde 3 en 2026; v1 tiene más derrotas globales (41 vs 24) | Apache 2.0 | Hugging Face |
| IFS (ECMWF) | no disponible | no disponible | v2 gana en viento día 1; empata en temperatura con corrección de sesgo; pierde en SLP y dirección del viento | no disponible | operativo |
| GFS (NOAA) | no disponible | no disponible | v2 gana en viento día 1, radiación solar y suelo; pierde en SLP y dirección del viento | no disponible | operativo |
| AIFS (ECMWF) | no disponible | no disponible | AIFS con corrección de sesgo gana en temperatura día 1 (1,13 vs 1,35 °C); v2 gana en viento día 1 | no disponible | operativo |
| GFS-Wave | no disponible | no disponible | v2 gana en altura de ola día 1 en bruto; pierde frente a ECMWF WAM con corrección de sesgo | no disponible | operativo |
| CAMS | no disponible | no disponible | v2 gana en PM2,5, NO₂ y O₃ en India | no disponible | operativo |

No se probaron Atlas-WX Stage 2, FGN2 (WeatherNext 2), FourCastNet v2, Aurora 1.0, STOFS, National Water Model ni GloFAS. El autor no reclama ser "el mejor del mundo".

## Limitaciones y advertencias

- Regresión en meteorología de India: v2 es peor que v1 en temperatura, punto de rocío y presión a nivel del mar (+9 %, +16 %, +11 % MAE). El diagnóstico post-hoc atribuye la causa a un cambio de sesgo de AIFS tras la entrada en operación de AIFS Single v2 el 12 de mayo de 2026; con el guidance desactivado, v2 iguala a v1 (1,178 vs 1,176 °C).
- Temperatura y punto de rocío: AIFS con corrección de sesgo es mejor a día 1 (1,35 vs 1,13 °C en el resto del mundo).
- Presión a nivel del mar: todos los sistemas NWP son muy superiores.
- Dirección del viento: pierde frente a IFS, GFS y AIFS en bruto.
- Altura de ola día 1: ECMWF WAM con corrección de sesgo es mejor.
- Dependencia del guidance: el rendimiento está condicionado a la disponibilidad y estabilidad de las predicciones NWP de entrada; cambios en los sistemas operativos pueden degradar el modelo, como demuestra el caso de India.
- Índices climáticos lentos no evaluados (11 meses de datos son insuficientes).
- No se han probado varios modelos de referencia relevantes (Atlas-WX Stage 2, FGN2, FourCastNet v2, Aurora 1.0, STOFS, National Water Model, GloFAS).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo se distribuye "tal cual".
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones erróneas fuera de las familias y regiones evaluadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un modelo reciente con validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m-h
- Modelo v1: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m
- Repositorio de código: https://github.com/paradoxailab/paradox-world-model
- Preregistro v2: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH_V2.md
- Preregistro v3: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH_V3.md
- Web del laboratorio: https://paradoxailab.com
- Aplicación AtlasWeb: https://atlaswebapp.paradoxailab.com
- Substack: https://paradoxailab.substack.com
- YouTube: https://www.youtube.com/@paradoxailab
- Instagram: https://www.instagram.com/paradoxailab/
- X: https://x.com/paradoxailab
- LinkedIn del laboratorio: https://www.linkedin.com/company/paradoxai-lab/
- Todos los modelos: https://huggingface.co/PARADOXAIlabs
- Contacto: info@paradoxailab.com
