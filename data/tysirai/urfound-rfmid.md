# tysirai/UrFound-RFMiD

## Resumen

UrFound-RFMiD es un modelo de clasificación multilabel de imágenes retinianas para cribado de patologías oculares, desarrollado por TysirAI y publicado en Hugging Face bajo el identificador tysirai/UrFound-RFMiD. Recibe una imagen RGB de fondo de ojo y devuelve logits y probabilidades independientes para cada una de las patologías incluidas en el conjunto RFMiD (retinopatía diabética, degeneración macular asociada a la edad, oclusión venosa de rama, etc.).

Es relevante porque ofrece una línea base de una sola inferencia para 29 etiquetas clínicas sobre el benchmark RFMiD, con un AUROC medio declarado de 91,89 en el split de test. La licencia MIT permite uso comercial tanto de código como de pesos. El modelo se distribuye en formato safetensors mediante la librería propia tysirai y se ejecuta como modelo alojado, por lo que no se han publicado detalles de arquitectura ni de número de parámetros.

Se trata de un componente especializado en visión médica, no de un modelo de propósito general: no contempla generación de texto, tool calling ni agentes, y los idiomas no aplican en un clasificador de imagen. Su valor práctico se concentra en prototipos de triaje oftalmológico y en investigación reproducible sobre RFMiD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de imagen, librería tysirai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (entrada de imagen; resolución no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; tarea de clasificación de imagen) |
| Licencia | MIT (código y pesos); datos de entrenamiento: varios datasets públicos del paper FLAIR y RFMiD CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification (multilabel médico) |
| Pipeline | image-classification |
| Autor | tysirai |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-29 |
| Descargas | 335 |
| Likes | 0 |
| Tamano del repositorio | 0.0 GB (recuento de parametros sin verificar) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, el número de parámetros, la resolución de entrada, el esquema de aumento de datos ni el procedimiento de optimización. La model card únicamente indica que el modelo se ejecuta a través de la librería tysirai con la instrucción tysirai.load("hf://tysirai/UrFound-RFMiD@v1") y que consume tensores de imagen con forma (1, 3, H, W), devolviendo las claves multilabel:logits y multilabel:probs.

Sobre los datos de entrenamiento, la model card menciona que se emplearon «varios datasets públicos del paper FLAIR» y RFMiD bajo licencia CC-BY-4.0. No consta si hubo fine-tuning desde un backbone preentrenado, ni qué estrategia de muestreo se usó para las clases minoritarias, ni si se aplicó alguna técnica de calibración de probabilidades. Los resultados de benchmark están referenciados a una ejecución concreta del tablero de TysirAI (run b81df6c93fc2e7ec, revisión 2026.1) y marcados como no verificados.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo sobre las patologías del conjunto RFMiD.
- Salida simultánea de logits y probabilidades por etiqueta (clicnicamente, auroc por patología).
- Inferencia en una sola pasada sobre una imagen RGB en formato tensor.
- Detección de retinopatía diabética (DR), degeneración macular asociada a la edad (ARMD), oclusión de rama venosa, oclusión central venosa, miopía patológica, edema macular, etc.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No incorpora capacidades de visión general fuera del dominio retiniano descrito.
- No tiene modo thinking ni etiquetas think.
- No se declaran capacidades multilingües (no aplica).

## Casos de uso

- Triaje preliminar de fondo de ojo en consultas de atención primaria: el modelo devuelve probabilidades por patología en una sola inferencia, lo que permite priorizar las imágenes con mayor probabilidad de retinopatía diabética o degeneración macular antes de la revisión oftalmológica.
- Investigación reproducible sobre RFMiD: al publicarse los AUROC por etiqueta vinculados a una revisión concreta del tablero, el modelo sirve como punto de partida para comparar arquitecturas o estrategias de entrenamiento sobre el mismo split de test.
- Evaluación de pipelines de cribado a escala: el formato safetensors y la API de carga permiten integrar la inferencia en un servicio batch que procese lotes de retinografías y genere informes de probabilidad por patología.
- Sistemas de alerta temprana para pacientes diabéticos: la probabilidad de DR (AUROC 97,99 declarado) puede alimentar un semáforo de riesgo que derive a los casos con mayor puntuación a exploración especializada.
- Control de calidad de conjuntos de datos de imagen médica: usar las predicciones del modelo para detectar anotaciones incoherentes o imágenes atípicas dentro de un dataset de retina.
- Selección de casos para ensayos clínicos: filtrar imágenes que cumplan umbrales de probabilidad para ciertas patologías (por ejemplo, miopía patológica o edema macular) antes de la revisión por un especialista.
- Comparación de modalidades y preprocesados: medir la sensibilidad del modelo a cambios de resolución, contraste o recorte para decidir el preprocesado óptimo en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index, no verificados) sobre el split de test de tysirai/RFMiD-Cls v1, revisión 2026.1, run b81df6c93fc2e7ec.

| Metrica | Valor |
|---|---|
| auroc_mean | 91.89 |
| auroc_rp | 100.00 |
| auroc_rs | 99.87 |
| auroc_mya | 99.81 |
| auroc_rt | 99.75 |
| auroc_edn | 99.17 |
| auroc_csr | 98.45 |
| auroc_armd | 98.27 |
| auroc_crs | 98.18 |
| auroc_ah | 98.17 |
| auroc_dr | 97.99 |
| auroc_mh | 97.93 |
| auroc_pt | 97.64 |
| auroc_crvo | 96.90 |
| auroc_ode | 96.87 |
| auroc_ls | 96.09 |
| auroc_tsln | 95.79 |
| auroc_brvo | 93.88 |
| auroc_ms | 91.31 |
| auroc_erm | 91.15 |
| auroc_dn | 90.73 |
| auroc_aion | 90.53 |
| auroc_odp | 88.85 |
| auroc_rpec | 88.29 |
| auroc_odc | 83.54 |
| auroc_tv | 80.56 |
| auroc_other | 76.51 |
| auroc_mhl | 75.41 |
| auroc_st | 51.33 |

No se han publicado resultados de benchmarks adicionales (matriz de confusión, F1, precisión/exhaustividad por clase) en la información disponible. No se aportan cifras de comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0.0 GB y el recuento de parámetros está sin verificar, por lo que no puede derivarse una cifra fiable.
- GPU recomendadas: no disponibles.
- Cabe en consumer GPU: no disponible; con un modelo de tamaño inferior a 1 GB sería plausible en GPU de consumo, pero no se confirma con datos publicados.
- Opciones de despliegue: la vía documentada es la librería tysirai (tysirai.load con URI hf://tysirai/UrFound-RFMiD@v1). No consta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El modelo es de tipo hosted y no se describe su runtime de inferencia subyacente.

## Comparativa con modelos similares

No disponible. En la información proporcionada solo se referencia el tablero TysirAI retina-rfmid board 2026.1 y el paper FLAIR como origen de datos públicos de entrenamiento, sin cifras de otros modelos competidores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UrFound-RFMiD | no disponible | no disponible | AUROC medio 91,89 (RFMiD test) | MIT | Hugging Face, hosted |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas no verificadas: todos los AUROC del model-index figuran con verified: false y proceden de una ejecución concreta del tablero del autor.
- Clases problemáticas: st (51,33), mhl (75,41), other (76,51) y tv (80,56) muestran un rendimiento notablemente inferior al resto, por lo que las predicciones sobre esas etiquetas deben tratarse con cautela.
- Sin información de arquitectura ni de calibración: no se puede asumir que las probabilidades estén bien calibradas para umbrales clínicos; habrá que recalibrar antes de usar umbrales fijos.
- Dominio estrecho: el modelo está entrenado específicamente sobre RFMiD y datos del paper FLAIR; no hay evidencia de generalización a otras cámaras, poblaciones o modalidades oftalmológicas.
- Riesgo de sesgo desconocido: no se documenta la composición demográfica de los datos de entrenamiento, lo que impide evaluar disparidades por edad, sexo o grupo étnico.
- Licencia MIT en código y pesos, pero los datos de entrenamiento incluyen RFMiD bajo CC-BY-4.0 y diversos datasets públicos del paper FLAIR; conviene revisar los términos de cada dataset antes de un despliegue comercial estricto.
- No es un dispositivo médico: no se ha validado con arreglo a normativas clínicas (por ejemplo, MDR) y no debe emplearse como diagnóstico autónomo sin validación prospectiva y supervisión profesional.
- Ausencia de soporte documentado de cuantización: no hay información sobre cuantizaciones ni overheads de memoria.
- Modelo alojado y con 335 descargas y 0 likes: el soporte de la comunidad es limitado y conviene planificar un plan B si la librería tysirai cambiará de API.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tysirai/UrFound-RFMiD
- Dataset de resultados del tablero: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1
- Dataset de clasificación asociado: https://huggingface.co/datasets/tysirai/RFMiD-Cls (referenciado en el model-index)
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Referencia citada: paper FLAIR (licencias de los datasets de entrenamiento); enlace directo no disponible.
