# weathernext-community/weathernext2-model2

## Resumen

WeatherNext 2 (model2) es un modelo global de predicción meteorológica a medio plazo desarrollado por Google DeepMind y Google Research. Se trata de una red neuronal generativa funcional (FGN) que, en un único paso hacia delante, avanza el estado de la atmósfera 6 horas sobre una rejilla latitud/longitud de 0,25°, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitación, vientos a 100 m y un conjunto de diagnósticos de ciclones tropicales.

El modelo se distribuye en cuatro ejecuciones de entrenamiento independientes (model1 a model4); este repositorio contiene la ejecución `model2`, entrenada con datos hasta 2024 y afinada para inicialización a partir del análisis operativo ECMWF HRES. Con 215,4 millones de parámetros y un tamaño de repositorio de 2,2 GB, es un modelo compacto en comparación con los grandes modelos de lenguaje, pero altamente especializado.

Su relevancia actual radica en que sustituye el muestreo por difusión por una única tirada de ruido de 32 dimensiones que modula las capas de normalización, lo que permite generar un ensemble completo de forma trivial (cada miembro es simplemente una fila del batch), reduciendo el coste computacional de la predicción probabilística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre grafo; red neuronal de grafos (graph-neural-network) |
| Parametros totales | 215.424.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de 2 marcos HRES separados 6 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeatherNext 2 es una *Functional Generative Network* (FGN). En lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por cada miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de **todas** las capas de normalización. Una tirada de ruido produce una predicción autoconsistente, y un ensemble es simplemente varias tiradas, que en la práctica se corresponden con la dimensión de batch. La geometría se representa mediante una malla de 40.962 nodos sobre la rejilla de 0,25° (721×1440).

Los pesos corresponden a la variante `WeatherNext2_<2025_model2`, entrenada con datos hasta 2024 y afinada para inicialización a partir del análisis operativo ECMWF HRES. El modelo predice campos normalizados; el `WeatherNext2FeatureExtractor` se encarga de la normalización, los forzamientos de reloj y la conversión a unidades físicas. La inicialización requiere dos marcos cronológicos de análisis HRES separados 6 horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos. Este checkpoint requiere además entradas de viento a 100 m, ausentes en los conjuntos de datos de muestra publicados.

## Capacidades

- Predicción meteorológica global a medio plazo con paso de 6 horas por paso hacia delante.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y vientos a 100 m.
- Diagnósticos de ciclones tropicales.
- Generación de ensembles mediante ruido independiente por miembro (dimensión de batch).
- Despliegue autorregresivo multi-paso mediante `generate()` (por ejemplo, 20 pasos = 5 días), con muestreo de ruido nuevo en cada paso de 6 horas.
- Combinación con otras ejecuciones (model1, model3, model4) para ensembles multi-modelo.
- No soporta tool calling, agentes, ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Predicción operativa a medio plazo: el modelo avanza la atmósfera 6 horas por paso y permite generar pronósticos de hasta varios días mediante `generate()` con `num_steps`, adecuado para sustituir o complementar pipelines de predicción numérica tradicional.
- Predicción probabilística por ensemble: con `num_members=8` se obtiene un ensemble de 8 miembros en una sola llamada, útil para cuantificar incertidumbre en temperatura a 2 m o precipitación.
- Avisos de ciclones tropicales: los diagnósticos de ciclones incluidos permiten generar trayectorias e intensidades probables para alertas tempranas.
- Predicción de vientos a 100 m para energía eólica: el checkpoint predice vientos a 100 m, relevantes para estimación de producción en parques eólicos.
- Investigación climática y validación de modelos: al ser cc-by-4.0 y con pesos abiertos, sirve para reproducir experimentos y comparar con otros modelos de predicción.
- Ensembles multi-modelo: combinar las cuatro ejecuciones independientes (model1 a model4) permite agrupar ambos tipos de ensemble para reducir varianza en la predicción.
- Docencia y prototipado: el tamaño compacto (215 M de parámetros) y la integración con Transformers facilitan su uso en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 215,4 M de parámetros en safetensors y un repositorio de 2,2 GB, la inferencia en FP32 requeriría del orden de 1 GB de pesos, más memoria para activaciones de la malla de 40.962 nodos y el ensemble.
- GPU recomendadas: no disponible. El modelo usa `device_map="auto"`, por lo que puede ejecutarse en GPU con memoria suficiente; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero no confirmado en la información disponible.
- Opciones de despliegue: Transformers >= 5.26.0 con PyTorch y accelerate; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext2 (model2) | 215,4 M | 0,25° (721×1440) | 2 marcos HRES a 6 h | cc-by-4.0 | Hugging Face |
| WeatherNext2 (model1, default) | 183,8 M | 0,25° (721×1440) | 2 marcos HRES a 6 h | cc-by-4.0 | Hugging Face |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1440) | 2 marcos HRES a 6 h | cc-by-4.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar rendimiento predictivo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere Transformers 5.26.0 o superior; versiones anteriores no son compatibles.
- Necesita dos marcos cronológicos de análisis HRES separados 6 horas como inicialización, con latitud ascendente y los niveles de presión del checkpoint.
- Este checkpoint requiere entradas de viento a 100 m que no están presentes en los conjuntos de datos de muestra publicados, lo que complica la reproducción directa del ejemplo.
- El ruido lo muestrea el procesador, no el forward del modelo; no debe pasarse un segundo argumento `noise` ni repetir la máscara sobre los miembros del ensemble.
- En `generate()`, `seconds_since_epoch` es el tiempo válido del primer pronóstico, no el del último marco de condicionamiento.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües.
- No se han publicado resultados de benchmarks ni datos sobre sesgos o alucinaciones en la información disponible.
- Licencia cc-by-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de producción.
- El repositorio tiene solo 57 descargas y 0 likes, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext2-model2
- Modelo base (model1, default): https://huggingface.co/weathernext-community/weathernext2
- Variante de ciclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Ejecución model3: https://huggingface.co/weathernext-community/weathernext2-model3
- Ejecución model4: https://huggingface.co/weathernext-community/weathernext2-model4
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Paper (arXiv): https://arxiv.org/abs/2506.10772
