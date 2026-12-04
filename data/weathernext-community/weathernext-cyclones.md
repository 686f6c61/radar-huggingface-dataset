# weathernext-community/weathernext-cyclones

## Resumen

WeatherNext Cyclones es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. El modelo estuvo operativo en vivo durante la temporada de huracanes del Atlántico de 2025 (referido públicamente como FNV3; la versión postprocesada del NHC fue GDMI). Se distribuye a través de la organizacion weathernext-community en Hugging Face bajo licencia CC-BY-4.0.

Se trata de una red neuronal generativa funcional (Functional Generative Network, FGN) con arquitectura de grafo (graph-neural-network) que en un solo pase forward avanza el estado de la atmósfera 6 horas sobre una rejilla latitud/longitud de 0,25 grados. Predice 13 niveles de presión de temperatura, geopotencial, viento y humedad, campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales.

El modelo tiene 215.419.937 parámetros y un repositorio de 95,4 GB. Su relevancia radica en que sustituye el muestreo por difusión por una modulación de ruido de 32 dimensiones en cada capa de normalización, lo que permite generar conjuntos (ensembles) de forma trivial tratando los miembros como dimensión de batch. La arquitectura es idéntica a WeatherNext 2; solo difieren en el entrenamiento y en que WeatherNext 2 predice además vientos a 100 m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (Functional Generative Network, FGN) |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; estado atmosférico de 2 marcos horarios de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de predicción meteorológica, no lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Resolucion de rejilla | 0,25° latitud/longitud (721 x 1440) |
| Paso temporal | 6 horas por pase forward |
| Niveles de presion | 13 |
| Diagnósticos de ciclon | 17 |
| Dimension del vector de ruido | 32 |
| Libreria | transformers (>= 5.26.0) |

## Arquitectura y entrenamiento

WeatherNext Cyclones es una Functional Generative Network: en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de **todas** las capas de normalización. Un muestreo produce un pronóstico autoconsistente, y un ensemble es simplemente varios muestreos, que aquí se corresponden con la dimensión de batch. La arquitectura es idéntica a la de WeatherNext 2, con la diferencia de que WeatherNext 2 predice además vientos a 100 m.

El modelo se entrena sobre análisis HRES y avanza el estado atmosférico en pasos de 6 horas. El repositorio ofrece tres revisiones entrenadas hasta distintos cortes temporales para permitir evaluacion en años no vistos: `main` (entrenado hasta 2024, operativo en la temporada 2025), `<2024` (hasta 2023, reproduce los resultados del paper para 2024) y `<2023` (hasta 2022, reproduce los resultados para 2023). El repositorio sirve por defecto el checkpoint de la run de entrenamiento 1 (`model1`). No se detalla en la informacion disponible el numero total de tokens ni la composicion exacta del dataset de entrenamiento, ni si se empleo RLHF o DPO (no aplica en un modelo fisico).

## Capacidades

- Prediccion meteorologica determinista y por ensembles a 6 horas por paso sobre rejilla global de 0,25°.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie y precipitacion.
- Prediccion de 17 diagnosticos de ciclones tropicales: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento maximo y presion central.
- Generacion de ensembles mediante muestreo de ruido (cada miembro recibe ruido independiente con pesos compartidos).
- Rollout autorregresivo multipaso mediante `generate()` (por ejemplo, 20 pasos = 5 dias), con muestreo de ruido nuevo en cada paso de 6 horas.
- Ensembles multimodelo combinando los cuatro checkpoints entrenados de forma independiente.
- No soporta tool calling, agentes, razonamiento multi-step linguistico ni capacidades multilingues: es un modelo numerico de prediccion fisica.

## Casos de uso

- Prediccion operativa de trayectoria e intensidad de ciclones tropicales: el modelo predice directamente existencia, presion central y radios de vientos por cuadrante, lo que permite alimentar sistemas de alerta temprana con pronosticos a varios dias mediante rollout autorregresivo.
- Generacion de ensembles probabilisticos de ciclones: al tratar los miembros como dimension de batch, se pueden producir rapidamente decenas de escenarios de trayectoria e intensidad para estimar incertidumbre en la prediccion.
- Evaluacion retrospectiva y benchmark cientifico: las revisiones `<2024` y `<2023` permiten evaluar el modelo en años no vistos y reproducir los resultados del paper de forma controlada.
- Investigacion climatica y atmosferica: la salida de 13 niveles de presion y campos de superficie sirve para estudiar procesos fisicos y validar modelos climaticos.
- Prediccion de precipitacion y vientos extremos: los campos de superficie y precipitacion permiten estimar impactos en infraestructura y poblacion durante eventos ciclonicos.
- Integracion en pipelines meteorologicos: a traves de `transformers` y `WeatherNext2FeatureExtractor`, el modelo se puede encadenar con sistemas existentes de asimilacion y visualizacion de datos HRES.
- Analisis de riesgo de vientos por cuadrante: los radios de 34/50/64 nudos permiten generar poligonos de aviso y evaluar exposicion de zonas costeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 215,4 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,86 GB en pesos, aunque el coste dominante es el estado atmosferico de la rejilla 721 x 1440 con 13 niveles, que puede requerir varios GB adicionales.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano de pesos, cualquier GPU con suficiente memoria para el estado de rejilla (por ejemplo, A100, H100, RTX 4090) deberia poder ejecutarlo.
- Cabe en GPU de consumo: probablemente si, dado el reducido numero de parametros, aunque la memoria del estado de rejilla y los ensembles pueden elevar los requisitos; no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (>= 5.26.0) con `torch` y `accelerate`, usando `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones | 215,4 M | 0,25°, paso 6 h | FGN, GNN, ciclones | CC-BY-4.0 | Hugging Face |
| WeatherNext 2 | no disponible | 0,25°, paso 6 h | FGN, GNN | no disponible | Hugging Face (weathernext-community) |
| Otros modelos de prediccion (p. ej. GraphCast, Pangu-Weather) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas como GraphCast o Pangu-Weather no puede completarse con los datos proporcionados; solo se dispone de la comparacion directa con WeatherNext 2, del que difiere en entrenamiento y en la prediccion adicional de vientos a 100 m.

## Limitaciones y advertencias

- Las salidas de ciclon son diagnosticos en rejilla, no trayectorias; la extraccion de trayectorias sigue siendo un paso separado en el repositorio original.
- El modelo predice campos normalizados; es imprescindible usar `WeatherNext2FeatureExtractor` para normalizacion, forzamientos de reloj y conversion a unidades fisicas.
- Requiere Transformers 5.26.0 o superior y datos de entrada HRES con dos marcos cronologicos separados 6 horas, latitud ascendente, niveles de presion del checkpoint y todos los campos configurados, incluidos los estaticos.
- El ruido lo muestrea el procesador, no el forward del modelo; no se debe pasar un segundo argumento `noise` ni repetir la mascara sobre los miembros del ensemble.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de pronosticos fisicamente inconsistentes fuera del dominio de entrenamiento o en condiciones extremas no vistas.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la distribucion del dataset de entrenamiento (HRES) y de la cobertura temporal de cada revision.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; conviene verificar los terminos exactos antes de un despliegue en produccion.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje natural.
- Para produccion, es necesario validar el rendimiento en el año objetivo usando la revision adecuada (`<2024` o `<2023`) para evitar fuga de informacion temporal.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext-cyclones
- WeatherNext 2 en Hugging Face: https://huggingface.co/weathernext-community/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
