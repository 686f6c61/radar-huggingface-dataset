# rigel08/secondsite-xray-ensemble

## Resumen

SecondSite es un ensemble profundo de cinco redes ResNet18 para la clasificación de neumonía en radiografías de tórax pediátricas, empaquetado junto con la capa de seguridad con la que fue auditado: estimación de incertidumbre por entropía, un detector de cambio de dominio basado en distancia de Mahalanobis sobre las características de imagen y una regla de derivación a revisión humana. Lo desarrolla el autor independiente rigel08 y se distribuye en formato ONNX cuantizado a 8 bits, con los pesos completos en PyTorch como archivos separados.

El interés del artefacto no reside en la precisión bruta en su dominio de origen (AUC 0,991 en el hospital pediátrico de Guangzhou del dataset de Kermany et al.), sino en el estudio de auditoría que lo acompaña: al evaluar sobre radiografías del NIH (mayoritariamente de adultos), el AUC cae a 0,682 y el error de calibración sube de 0,046 a 0,267, mientras que la capacidad del detector de incertidumbre para identificar errores se degrada de AUROC 0,824 a 0,561. El conjunto se publica como modelo de investigación, no como dispositivo médico, y sirve como caso de estudio reproducible sobre qué ocurre con las salvaguardas de un modelo sanitario cuando cambia la distribución de los datos.

La relevancia actual es metodológica: cuantifica el fallo de los mecanismos de seguridad bajo cambio de dominio y muestra que un control trivial basado solo en brillo casi iguala al detector de cambio (0,936 frente a 0,944), lo que sugiere que el detector responde sobre todo a imágenes de aspecto distinto y no a patrones clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble profundo de 5 ResNet18 (clasificación de imágenes), con capa de seguridad: entropía del ensemble, detector de cambio Mahalanobis y regla de derivación |
| Parametros totales | No disponible (5 × ResNet18; el grafo ONNX int8 ocupa 56 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 3 × 128 × 128) |
| Tipos de cuantizacion | ONNX int8 (8 bits) para el ensemble completo; pesos PyTorch en precisión completa (float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`ensemble5_int8.onnx`), PyTorch (`member_0..4.pt`), matrices float32 (`shift.f32`), configuración JSON |

## Arquitectura y entrenamiento

El modelo es un ensemble de cinco ResNet18 independientes que comparten entrada (imágenes de 128 × 128 píxeles, 3 canales) y producen cada uno logits de dos clases. El grafo ONNX consolidado expone tres salidas: `member_logits` con forma (batch, 5, 2), `features` con forma (batch, 512) y `fmaps` para mapas de activación. La incertidumbre se calcula como entropía sobre las predicciones del ensemble, y el detector de cambio utiliza las medias de clase (vectores de 512 dimensiones) y una matriz de precisión compartida de 512 × 512 almacenada en `shift.f32`. El archivo `config.json` contiene el umbral de decisión en log-odds, la temperatura de calibración, el punto de corte de entropía para derivación, el umbral de cambio y los pesos de Grad-CAM.

El entrenamiento se realizó sobre el dataset público de radiografías de tórax pediátricas de Kermany et al. (2018), con licencia CC BY 4.0, a resolución 128 × 128 y con cinco semillas fijadas de antemano. No se detalla en la información disponible el número de tokens ni de imágenes, la composición exacta del split, ni si hubo ajuste fino con RLHF o DPO (no aplicable en un clasificador de imágenes). La innovación destacable es el empaquetado conjunto del clasificador con su capa de auditoría y la verificación de paridad: la compresión a 8 bits desplaza las probabilidades hasta 0,022, pero todas las banderas y derivaciones coincidieron con las de precisión completa en la prueba de paridad.

## Capacidades

- Clasificación binaria de radiografías de tórax en 128 × 128 píxeles (neumonía frente a normal).
- Estimación de incertidumbre por entropía a partir de las cinco predicciones del ensemble.
- Detección de cambio de distribución (out-of-distribution y dataset shift) mediante distancia de Mahalanobis sobre características de 512 dimensiones.
- Regla de derivación a revisión humana basada en umbrales de entropía y de cambio, configurable en `config.json`.
- Generación de mapas de activación Grad-CAM a partir de la salida `fmaps` para inspección visual.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Auditoría de robustez ante cambio de dominio: replicar el experimento del autor evaluando el ensemble sobre un dataset distinto (por ejemplo, NIH) y medir la caída de AUC y la calibración, usando los scripts y experimentos preregistrados del repositorio.
- Estudio de mecanismos de seguridad en IA sanitaria: analizar cómo se degrada la detección de errores basada en incertidumbre (AUROC de 0,824 a 0,561) y comparar con controles triviales como el brillo de la imagen.
- Docencia e investigación en incertidumbre y ensembles: usar los cinco miembros en PyTorch para ilustrar entropía predictiva, calibración con temperatura y detección de OOD con Mahalanobis sobre un caso real.
- Prototipado de pipelines de derivación a humano: integrar la regla de refer-to-a-human en un flujo de demostración que marque casos dudosos para revisión, útil para diseñar interfaces de triaje asistido.
- Validación de pipelines de cuantización: emplear la prueba de paridad int8 frente a float32 (desviación máxima de 0,022 en probabilidad) como referencia para verificar que las banderas de seguridad se preservan tras comprimir.
- Demostración interactiva en navegador: el Space asociado permite ejecutar el pipeline completo sobre una radiografía de ejemplo sin infraestructura propia.
- Investigación sobre sesgos de dominio: documentar cómo un modelo pediátrico entrenado en una cohorte concreta se comporta sobre población adulta, como paso previo a cualquier estudio de generalización.

## Benchmarks y rendimiento

| Metrica | Hospital de origen (pediátrico, Guangzhou) | NIH (mayoritariamente adultos) |
|---|---|---|
| AUC | 0,991 | 0,682 |
| Error de calibración | 0,046 | 0,267 |
| AUROC de detección de errores por incertidumbre | 0,824 | 0,561 |
| Detector de cambio (AUROC) | No disponible | 0,944 |
| Control solo brillo (AUROC) | No disponible | 0,936 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser aplicables a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX int8 pesa 56 MB; la inferencia cabe holgadamente en CPU y en cualquier GPU consumer con más de 1 GB de memoria. Los cinco miembros en PyTorch float32 requieren más memoria, pero siguen siendo ligeros (no se especifica la cifra exacta).
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime o PyTorch; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada moderna son suficientes.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con `pip install onnxruntime huggingface_hub numpy pillow`), PyTorch para los miembros en precisión completa, y el Space de Hugging Face para pruebas en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecondSite (este modelo) | 5 × ResNet18 | Imagen 3 × 128 × 128 | AUC 0,991 en origen; 0,682 en NIH | CC BY 4.0 | ONNX y PyTorch en Hugging Face |
| ResNet18 estándar (torchvision) | ~11,7 M | Imagen 3 × 224 × 224 | No disponible para esta tarea | BSD-3-Clause | Pesos en torchvision |
| CheXNet (referencia de la literatura) | DenseNet-121 (~7 M) | Imagen 3 × 224 × 224 | No disponible en esta información | No disponible | Repositorios de investigación |
| Ensemble genérico de clasificadores de tórax | No disponible | Variable | No disponible | Variable | Variable |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; los modelos citados se incluyen solo como referencia de categoría y no se han verificado sus cifras en este contexto.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: no debe usarse para diagnóstico ni para decisiones de tratamiento, según advierte el propio autor.
- Entrenado y evaluado únicamente con datos retrospectivos públicos (Kermany et al. 2018), de una sola cohorte pediátrica.
- Degradación severa bajo cambio de dominio: el AUC cae de 0,991 a 0,682 y el error de calibración se multiplica por casi seis al pasar a radiografías del NIH.
- La detección de errores por incertidumbre pierde buena parte de su utilidad bajo cambio (AUROC de 0,824 a 0,561).
- El detector de cambio parece responder sobre todo a diferencias de apariencia: un control basado solo en brillo alcanza 0,936 frente a 0,944 del detector, por lo que no debe interpretarse como detección de patrones clínicos.
- La cuantización int8 desplaza las probabilidades hasta 0,022; para cifras exactas deben usarse los miembros en PyTorch.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de falsos negativos y falsos positivos con alta confianza mal calibrada fuera del dominio de origen.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la advertencia del autor sobre uso clínico prevalece como restricción ética y práctica.
- No se especifican sesgos demográficos, de sexo o de equipo de adquisición más allá del desplazamiento pediátrico-adulto documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rigel08/secondsite-xray-ensemble
- Demo en navegador (Space): https://huggingface.co/spaces/rigel08/secondsite-xray-audit
- Código, experimentos preregistrados y resultados: https://github.com/rigel08/xray-safety-audit
- Portfolio del autor: https://rigel08.github.io/portfolio-site/
- GitHub del autor: https://github.com/rigel08
- Todos los modelos y demos del autor: https://huggingface.co/rigel08
- Dataset de origen (Kermany et al. 2018): no disponible como enlace directo en la información proporcionada
