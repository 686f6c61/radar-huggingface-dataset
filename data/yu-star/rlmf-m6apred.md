# Yu-star/RLMF-m6APred

## Resumen

RLMF-m6APred es un modelo de clasificación de secuencias de RNA especializado en la predicción de sitios de metilación m6A (N6-metiladenosina), una de las modificaciones epigenéticas más abundantes en el transcriptoma de mamíferos. Lo desarrolla el usuario Yu-star y combina un backbone de lenguaje de RNA adaptado al dominio con representaciones de secuencia artesanales (handcrafted), fusionadas mediante una modulación residual guiada bioquímicamente. El resultado es un predictor de sitio m6A que opera sobre ventanas centradas de 41 nucleótidos.

El modelo se distribuye como pesos de PyTorch (state dictionaries) organizados en 55 checkpoints downstream (11 conjuntos de datos por 5 folds), correspondientes a tejidos de humano (cerebro, riñón, hígado), ratón (cerebro, corazón, riñón, hígado, testículo) y rata (cerebro, riñón, hígado). No es un modelo generativo de propósito general, sino una herramienta bioinformática de clasificación binaria de secuencias, orientada a la priorización de sitios candidatos y a la validación experimental posterior.

La relevancia actual reside en la creciente demanda de predictores específicos de tejido y especie para estudios de epitranscriptómica, donde los métodos genéricos suelen perder precisión al no incorporar contexto biológico. La ficha se elabora a partir de la model card y los metadatos públicos del repositorio; los detalles de arquitectura interna y de entrenamiento no se especifican en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje de RNA adaptado al dominio con fusión de representaciones artesanales mediante modulación residual (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 41 nucleótidos (ventana centrada de entrada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en precisión nativa de PyTorch) |
| Idiomas soportados | no aplica; secuencias de RNA (acepta U y la normaliza a T) |
| Licencia | no disponible (se mantienen las licencias de los componentes preentrenados upstream) |
| Formato de pesos | PyTorch state dictionaries (`.pt`), más backbone en `pretrained/rna_language_model/` |
| Tamano del repositorio | 0,7 GB |
| Tarea | Clasificación de secuencias (predicción de sitio m6A) |
| Conjuntos de datos | 11 (humano: cerebro, riñón, hígado; ratón: cerebro, corazón, riñón, hígado, testículo; rata: cerebro, riñón, hígado) |
| Checkpoints | 55 (11 conjuntos × 5 folds) |

## Arquitectura y entrenamiento

La model card describe el modelo como un integrador de un modelo de lenguaje de RNA adaptado al dominio (backbone multi-especie) y de representaciones de secuencia artesanales, combinados mediante "modulación residual guiada bioquímicamente" y una etapa de fusión. No se especifican el número de capas, la dimensión oculta, el número de parámetros ni la naturaleza exacta del backbone (por ejemplo, si deriva de un transformer tipo BERT o de otra familia); estos datos figuran como no disponibles.

Tampoco se detallan el volumen de tokens de entrenamiento, la composición del corpus, la estrategia de adaptación de dominio ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. Lo que sí se documenta es el protocolo de inferencia: cada conjunto de datos dispone de cinco folds cuyas probabilidades se promedian (ensemble de cinco pliegues) para la evaluación en test independiente. La integridad de los 55 checkpoints puede verificarse mediante `manifests/weights_sha256.csv`, que incluye tamaños de archivo y sumas SHA-256.

## Capacidades

- Predicción de sitios de metilación m6A en secuencias de RNA de 41 nucleótidos centradas.
- Clasificación específica por especie y tejido, con modelos separados para 11 combinaciones (humano, ratón y rata).
- Ensemble de cinco folds por conjunto de datos, promediando probabilidades para mayor robustez.
- Normalización automática de uracilo (U) a timina (T) en la entrada.
- Adaptación al dominio del lenguaje de RNA mediante un backbone multi-especie incluido en el paquete.
- Verificación de integridad de pesos mediante checksums SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio); es un clasificador de secuencias.
- No dispone de modo de razonamiento explícito ni de generación de texto libre.

## Casos de uso

- Priorización de sitios candidatos m6A en estudios de epitranscriptómica: dado un conjunto de ventanas de 41 nt extraídas de regiones de interés, el modelo puntúa cada secuencia y permite ordenar candidatos para validación por MeRIP-seq o miCLIP.
- Análisis tejido-específico en humano: usar los checkpoints de cerebro, riñón o hígado para filtrar predicciones según el tejido de origen de la muestra, reduciendo falsos positivos respecto a predictores genéricos.
- Estudios comparativos entre especies: aplicar los modelos de ratón y rata a ortólogos de sitios humanos para evaluar conservación de la señal m6A a nivel de secuencia.
- Selección de dianas para experimentos de edición o silenciamiento: identificar sitios m6A de alta probabilidad en transcritos de interés antes de diseñar mutantes de adenosina.
- Enriquecimiento de pipelines de anotación: integrar las puntuaciones del modelo como característica adicional en flujos de anotación funcional de transcriptomas.
- Control de calidad en datasets de secuenciación: contrastar las predicciones con llamadas experimentales para detectar regiones con comportamiento anómalo o sesgos de protocolo.
- Docencia y formación en bioinformática: emplear el servidor web y los pesos liberados para ilustrar flujos completos de predicción y evaluación con validación cruzada de cinco folds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (AUC, AUPRC, MCC, accuracy) ni comparaciones numéricas con otros predictores de m6A, y el repositorio de Hugging Face no aporta cifras adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,7 GB, por lo que la inferencia cabe holgadamente en GPU de consumo con 4-8 GB de VRAM, dependiendo del tamaño real del backbone.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 o superior para lotes grandes); para evaluación de los 55 checkpoints en paralelo, se recomienda A100 o H100 por throughput, aunque no es imprescindible.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo mediante el repositorio GitHub companion; servidor web alojado en Hugging Face Spaces; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de este tipo).
- Latencia y throughput: no disponibles; al tratarse de secuencias de 41 nt, se espera una latencia muy baja por muestra, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Especificidad por tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLMF-m6APred | Clasificador de secuencias con backbone de RNA adaptado | 41 nt | Sí (11 conjuntos humano/ratón/rata) | no disponible | Pesos en Hugging Face + GitHub |
| SRAMP | Predictor de m6A basado en motivos y características | Ventana variable | No | no disponible en la información | Herramienta web |
| DeepM6A / iM6A | Redes neuronales para predicción de m6A | Ventana variable | Limitada | no disponible en la información | Repositorios académicos |
| m6A-EL | Ensemble de modelos de aprendizaje automático | Ventana variable | Parcial | no disponible en la información | Publicación académica |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada; los modelos citados se incluyen por categoría funcional y no por datos de rendimiento verificados en esta ficha.

## Limitaciones y advertencias

- Solo procesa ventanas de 41 nucleótidos centradas; no captura contexto de secuencia más allá de esa longitud.
- El rendimiento está acotado a las 11 combinaciones especie-tejido liberadas; no se garantiza su generalización a otros tejidos, especies o condiciones experimentales.
- No se documentan sesgos específicos, pero al entrenarse sobre datos biológicos puede heredar desequilibrios de clase y sesgos de composición de los datasets originales.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en la clasificación; las predicciones deben validarse experimentalmente.
- La licencia no está especificada y quedan sujetas las condiciones de los componentes preentrenados upstream, lo que introduce incertidumbre para uso comercial.
- El modelo está declarado para uso exclusivamente de investigación.
- No se especifican métricas de calibración ni umbrales recomendados, lo que obliga a definir el punto de corte según el caso de uso.
- La fecha de creación del repositorio (2026) y la ausencia de descargas y likes indican un modelo reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yu-star/RLMF-m6APred
- Servidor web (Hugging Face Space): https://huggingface.co/spaces/Yu-star/RLMF-m6APred-Web
- Repositorio GitHub companion: https://github.com/bioinfolabdev/RLMF-m6APred
