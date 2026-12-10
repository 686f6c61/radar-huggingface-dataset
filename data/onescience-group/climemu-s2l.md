# OneScience-Group/ClimEmu-S2L

## Resumen

ClimEmu-S2L es un modelo de regresión para ciencia de la Tierra desarrollado por OneScience-Group que predice patrones espaciales de cambio climático a largo plazo a partir de los primeros 10 años de respuesta de temperatura global en superficie. El modelo reproduce el método propuesto originalmente por equipos del Imperial College London, University of Reading, University of East Anglia, University of Warwick y la Technical University of Crete, publicado en *npj Climate and Atmospheric Science* (DOI 10.1038/s41612-020-00148-5). El objetivo es reducir el coste computacional de las simulaciones climáticas multi-escenario a largo plazo, sustituyendo décadas de simulación por una inferencia estadística sobre la fase temprana del forzamiento.

A diferencia de los grandes modelos de lenguaje, ClimEmu-S2L no es una red neuronal generativa: es un pipeline de regresión que combina regresión Ridge (con validación cruzada interna para seleccionar la regularización) y regresión por procesos gaussianos (GPR) con kernel compartido no-ARD. Trabaja sobre una rejilla completa de 145×192 celdas con anomalías de temperatura en grados Celsius, usando 21 escenarios de forzamiento climático derivados de proyectos como PDRMIP, ECLIPSE y Kasoar sobre el modelo HadGEM3.

Es relevante ahora porque ejemplifica el patrón AI4S (IA para la ciencia) que OneScience está empaquetando como flujos reproducibles: entrenamiento leave-one-scenario-out (LOSO) sobre 21 pliegues, evaluación regional ponderada por área y entrenamiento multi-GPU con `torchrun`. Conviene señalar que el repositorio incluye únicamente datos sintéticos de validación de ingeniería y no pesos oficiales del artículo, por lo que su valor actual es metodológico y de infraestructura, no de producción climática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de regresión estadística: Ridge regression (con validación cruzada interna de 3 pliegues) y Gaussian Process Regression (GPR) con kernel compartido no-ARD |
| Parametros totales | No disponible (no es una red neuronal con parámetros entrenables en el sentido habitual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana temporal fija de 10 años de entrada y predicción de la media a largo plazo tras el año 70 |
| Tipos de cuantizacion | No disponible (no se publican pesos cuantizables; artefacto en `result/checkpoints/climemu_s2l.pt`) |
| Idiomas soportados | en (inglés; la salida es numérica, no textual) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch (`.pt`) generado por el propio entrenamiento; no se distribuyen pesos oficiales en el repositorio |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo generativo. Se trata de un pipeline de dos regresores sobre datos geoespaciales: por un lado, regresión Ridge con selección de regularización mediante validación cruzada interna de tres pliegues; por otro, regresión por procesos gaussianos con kernel compartido no-ARD y un número reducido de iteraciones de optimización del kernel en la configuración de validación. La entrada es la respuesta media de temperatura en superficie durante los primeros 10 años de cada escenario, sobre una rejilla completa de 145×192 celdas en grados Celsius; la salida es la media a largo plazo del mismo escenario tras el año 70.

El protocolo de entrenamiento es 21-fold leave-one-scenario-out (LOSO): en cada pliegue se entrena con 20 escenarios y se evalúa sobre el escenario excluido, lo que permite medir la capacidad de generalización a forzamientos no vistos. El repositorio incluye un script `scripts/fake_data.py` que genera datos sintéticos estructurados que preservan el número de escenarios, la rejilla espacial y las ventanas temporales, pero que reducen el coste de la GPR mediante kernel compartido no-ARD y menos iteraciones. El entrenamiento multi-GPU distribuye los 21 pliegues entre procesos con `torchrun`. No se documenta en la información disponible el número de tokens, la composición exacta del dataset HadGEM3 original ni si hubo RLHF/DPO, algo que no aplica a este tipo de modelo.

## Capacidades

- Predicción de patrones espaciales de cambio climático a largo plazo (media tras el año 70) a partir de los primeros 10 años de respuesta térmica.
- Regresión Ridge con regularización seleccionada por validación cruzada interna de tres pliegues.
- Regresión por procesos gaussianos con kernel compartido no-ARD sobre la rejilla completa de 145×192.
- Validación LOSO de 21 pliegues para estimar la generalización a escenarios de forzamiento no vistos.
- Evaluación regional: RMSE ponderado por área en la rejilla completa, error absoluto medio global y error absoluto medio regional por método, escenario y región.
- Visualización de mapas espaciales de objetivo y predicción, y diagramas de caja de error entre escenarios.
- Ejecución en entornos ModelScope y OneCode, con soporte para GPU y DCU (aceleradores con DTK 25.04.2 o superior).
- Entrenamiento distribuido multi-GPU mediante `torchrun` con 8 procesos por nodo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: la salida es numérica, no textual.

## Casos de uso

- Predicción de respuesta climática a largo plazo: dado el forzamiento de los primeros 10 años de un escenario, el modelo estima el patrón espacial medio tras el año 70, evitando ejecutar la simulación completa de décadas y reduciendo el coste computacional de estudios multi-escenario.
- Exploración rápida de escenarios de forzamiento: al permitir inferencia sobre 21 escenarios en un solo paso de evaluación, sirve para priorizar qué escenarios merecen simulaciones HadGEM3 completas antes de invertir horas de cómputo.
- Validación metodológica de regresores climáticos: el pipeline Ridge/GPR con validación cruzada interna y LOSO de 21 pliegues sirve como referencia reproducible para comparar nuevas arquitecturas de emulación climática sobre la misma rejilla y ventanas temporales.
- Análisis regional de respuesta térmica: la evaluación reporta error absoluto medio por región, lo que permite identificar áreas geográficas donde la emulación pierde fidelidad y orientar estudios de impacto locales.
- Docencia y formación en AI4S: los datos sintéticos incluidos y los scripts de entrenamiento, inferencia y visualización permiten reproducir el flujo completo en CPU para validación de conectividad o en GPU/DCU para el flujo completo.
- Integración en pipelines de investigación con aceleradores nacionales: el soporte de DCU con DTK y el entrenamiento multi-GPU con `torchrun` facilitan desplegar los 21 pliegues LOSO en clústeres con aceleradores no NVIDIA.
- Generación de figuras y material de publicación: los scripts de evaluación producen mapas espaciales y diagramas de caja de error listos para informes técnicos o artículos, con resultados estructurados en JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados obtenidos con los datos sintéticos del repositorio validan únicamente el flujo de ingeniería y no representan el rendimiento formal del artículo. Las métricas que el pipeline calcula (RMSE ponderado por área, MAE global y MAE regional) se generan localmente tras ejecutar `scripts/result.py`, pero no se acompañan de valores de referencia publicados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de regresión Ridge y GPR sobre una rejilla de 145×192 celdas y 21 escenarios, los requisitos son muy inferiores a los de un modelo neuronal de gran tamaño. La GPR sobre la rejilla completa es el componente más exigente en memoria.
- GPU recomendadas: el repositorio recomienda GPU o DCU; para el flujo completo con GPR sobre la rejilla completa conviene una GPU con memoria suficiente para la matriz de kernel, aunque no se especifica un mínimo. Para validación de conectividad, la CPU es suficiente con la configuración de muestra pequeña.
- Cabe en GPU de consumo: probablemente sí para la configuración sintética reducida; no se confirma para el flujo completo sobre datos HadGEM3, ya que no se documentan requisitos de memoria.
- Opciones de despliegue: no aplican servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI. El despliegue es mediante scripts Python (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) con el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`, en entornos ModelScope u OneCode.
- Latencia y throughput estimados: no disponibles. El entrenamiento multi-GPU usa `torchrun --nproc_per_node=8` para repartir los 21 pliegues LOSO entre procesos, pero no se publican tiempos por pliegue ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de emulación climática comparables con los que contrastar parámetros, contexto, rendimiento o licencia. El propio artículo de referencia (DOI 10.1038/s41612-020-00148-5) describe el método original que este repositorio reproduce, pero no se aportan datos de modelos alternativos.

## Limitaciones y advertencias

- El repositorio no incluye pesos oficiales bajo `weight/`; la model card indica que el artículo no proporciona un checkpoint oficial confirmado y que el checkpoint de ingeniería actual no contiene los parámetros formales del modelo del artículo.
- Los datos incluidos son sintéticos y preservan solo el número de escenarios, la rejilla y las ventanas temporales; no representan la distribución ni la escala de entrenamiento de los datos HadGEM3 originales.
- Los resultados obtenidos con los datos sintéticos validan únicamente el flujo de ingeniería y no deben presentarse como rendimiento del método publicado.
- El modelo está entrenado y validado sobre 21 escenarios concretos de HadGEM3; la extrapolación a otros modelos climáticos, forzamientos o rejillas no está documentada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües. Cualquier uso conversacional es inadecuado.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de error de generalización: la predicción de patrones tras el año 70 a partir de 10 años de respuesta puede desviarse en escenarios con dinámicas no representadas en el conjunto de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero al no haber pesos oficiales ni validación frente a datos reales, no es recomendable para producción climática sin una validación previa contra simulaciones HadGEM3 completas.
- El soporte de DCU requiere DTK 25.04.2 o superior; versiones anteriores pueden no funcionar.
- Solo se declara el idioma inglés, aunque la salida es numérica; la documentación y los scripts están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/ClimEmu-S2L
- Artículo de referencia: https://doi.org/10.1038/s41612-020-00148-5
- Entorno OneCode (ejecución AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
