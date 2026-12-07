# weathernext-community/weathernext2-model3

## Resumen

WeatherNext 2 es un modelo global de predicción meteorológica a medio plazo desarrollado por Google DeepMind y Google Research. Cada pasada hacia delante avanza el estado de la atmósfera 6 horas sobre una rejilla latitud/longitud de 0,25°, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitación, vientos a 100 m y un conjunto de diagnósticos de ciclones tropicales. Este repositorio concreto (`model3`) corresponde a la tercera ejecución de entrenamiento independiente del sistema, con pesos entrenados con datos hasta 2024 y ajustados finos para inicialización desde análisis operativos ECMWF HRES.

La innovación principal es su naturaleza de *Functional Generative Network* (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de **todas** las capas de normalización. Una extracción produce una predicción autoconsistente, y un ensemble es simplemente varias extracciones, lo que en la práctica se reduce a la dimensión de batch. Esto simplifica enormemente la generación de ensembles frente a alternativas de difusión.

Con 215,4 millones de parámetros, el modelo es notablemente compacto para la tarea que resuelve, lo que facilita su despliegue en infraestructura moderada. Es relevante ahora porque democratiza la predicción meteorológica global de alta resolución con una licencia permisiva (CC-BY-4.0) y una integración nativa en la librería Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (Functional Generative Network, FGN) sobre malla icosaédrica |
| Parametros totales | 215.424.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de 2 marcos temporales de 6 h para inicialización) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numérico de campos físicos, no lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal de grafos que opera sobre una malla de 40.962 nodos que representa la atmósfera terrestre. Cada paso temporal avanza el estado atmosférico 6 horas sobre una rejilla de 0,25° (721×1440 puntos). La arquitectura FGN sustituye el muestreo de difusión por una modulación global: un vector de ruido latente de 32 dimensiones condiciona la escala y el desplazamiento de cada capa de normalización, de modo que cada muestra de ruido genera una trayectoria de predicción completa y autoconsistente.

Los pesos corresponden a la ejecución de entrenamiento 3 (`2025_model3`), entrenada con datos hasta 2024 y ajustada fina para inicialización desde análisis operativos ECMWF HRES. El modelo requiere dos marcos cronológicos de análisis HRES separados 6 horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos. La inicialización también exige entradas de viento a 100 m, ausentes en los conjuntos de datos de muestra publicados. El procesador `WeatherNext2FeatureExtractor` gestiona la normalización, los forzamientos de reloj y la conversión a unidades físicas; el ruido lo muestrea el procesador, no el forward del modelo.

## Capacidades

- Predicción meteorológica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25°.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y vientos a 100 m.
- Diagnósticos de ciclones tropicales.
- Generación de ensembles mediante extracción de ruido independiente por miembro (dimensión de batch).
- Despliegue autorregresivo multi-paso mediante `generate()` con muestreo de ruido fresco en cada paso de 6 horas.
- Combinación con otros checkpoints (model1, model2, model4) para ensembles multi-modelo.
- No soporta tool calling, agentes, ni capacidades multilingües: es un modelo numérico de campos físicos.

## Casos de uso

- Predicción operativa a medio plazo: el modelo genera predicciones deterministas y ensembles de hasta varios días mediante `generate(num_steps=20)` (5 días), adecuado para servicios meteorológicos que necesitan cobertura global con resolución de 0,25°.
- Generación de ensembles probabilísticos: con `num_members=8` se obtienen 8 trayectorias autoconsistentes por condición inicial a bajo coste computacional, útil para estimar incertidumbre en predicciones de temperatura y precipitación.
- Investigación climática y validación de modelos: la licencia CC-BY-4.0 y la integración en Transformers permiten reproducir experimentos y comparar con modelos físicos tradicionales como ECMWF HRES.
- Predicción de vientos para energía eólica: los campos de viento a 100 m permiten estimar producción eólica a escala global con antelación de días.
- Alerta temprana de ciclones tropicales: los diagnósticos de ciclones incluidos permiten monitorizar trayectorias e intensidad en escenarios de ensembles.
- Docencia y prototipado: con 215 M de parámetros y pesos safetensors de 2,2 GB, cabe en hardware de consumo para experimentación y demos educativas.
- Predicción de precipitación para gestión de recursos hídricos: los campos de precipitación a resolución 0,25° sirven para planificación hidrológica a medio plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (215 M de parámetros), más memoria para activaciones y campos de la malla; el repo ocupa 2,2 GB.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia con ensembles moderados; A100 o H100 para ensembles grandes y despliegues operativos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB), especialmente para predicciones individuales o ensembles pequeños.
- Opciones de despliegue: Transformers 5.26.0 o superior con PyTorch y Accelerate (`device_map="auto"`); no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext2 model3 | 215,4 M | 0,25° (721×1440) | 2 marcos de 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNext2 (model1) | 183,8 M | 0,25° (721×1440) | 2 marcos de 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1440) | 2 marcos de 6 h | CC-BY-4.0 | Hugging Face |

Los tres checkpoints comparten arquitectura y licencia; model3 se distingue por ser una ejecución de entrenamiento independiente pensada para ensembles multi-modelo. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Requiere Transformers 5.26.0 o superior; versiones anteriores no son compatibles.
- La inicialización exige entradas de viento a 100 m que no están presentes en los conjuntos de datos de muestra publicados, lo que complica la reproducción directa del ejemplo de la model card.
- Requiere dos marcos cronológicos de análisis HRES separados 6 horas con latitud ascendente y los niveles de presión exactos del checkpoint; un preprocesado incorrecto produce predicciones inválidas.
- El ruido lo muestrea el procesador, no el forward; pasar un segundo argumento `noise` o repetir la máscara de atención por miembro provoca errores.
- No es un modelo lingüístico: no soporta tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación en sentido meteorológico: al ser un modelo generativo, puede producir campos físicamente inconsistentes en situaciones extremas o fuera de la distribución de entrenamiento (datos hasta 2024).
- Sesgos potenciales derivados de la distribución de los datos de entrenamiento y del ajuste fino sobre análisis ECMWF HRES.
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar los términos exactos para despliegues operativos.
- No se documentan cuantizaciones oficiales ni latencias de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weathernext-community/weathernext2-model3
- Modelo base (model1): https://huggingface.co/weathernext-community/weathernext2
- Modelo model2: https://huggingface.co/weathernext-community/weathernext2-model2
- Modelo model4: https://huggingface.co/weathernext-community/weathernext2-model4
- WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentación en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv): https://arxiv.org/abs/2506.10772
