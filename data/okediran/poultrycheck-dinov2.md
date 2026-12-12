# okediran/poultrycheck-dinov2

## Resumen

PoultryCheck es un clasificador de imagenes binario experimental construido sobre DINOv2 Small y orientado a la deteccion de indicios de salud en fotografias de excrementos de aves de corral. Lo desarrolla Tope Emmanuel Okediran como proyecto de investigacion aplicada en el ambito agritech, con enfasis en contextos donde el acceso a veterinarios es limitado. El modelo distingue entre imagenes etiquetadas como "Healthy" (sanas) y "Unhealthy" (no sanas), devolviendo una puntuacion continua `p_unhealthy` y una etiqueta de decision con tres estados posibles: Healthy, Unhealthy o Uncertain.

Tecnicamente se trata de un ajuste fino del backbone `facebook/dinov2-small` (ViT-S/14, aproximadamente 21 millones de parametros) para clasificacion de imagenes, exportado a ONNX (opset 17) para inferencia en CPU. El repositorio ocupa unos 0,1 GB y el modelo exportado pesa aproximadamente 86,6 MB. La relevancia del proyecto reside en su diseno metodologico: el autor documenta controles de fuga de datos (agrupacion por bloques de numeros de foto), evaluacion en rangos de fotos completamente separados y una comparativa de cinco arquitecturas, lo que lo convierte en un caso de estudio sobre evaluacion honesta en vision por computador aplicada.

No es un modelo de lenguaje ni un sistema multimodal general: es un clasificador de imagenes de dominio muy especifico, con licencia CC BY 4.0 segun la model card, y explicitamente marcado como experimental y no validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 Small, ViT-S/14) con cabeza de clasificacion binaria |
| Parametros totales | no disponible (el backbone DINOv2 Small tiene aproximadamente 21 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes); la model card declara `en` para documentacion |
| Licencia | CC BY 4.0 (segun la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | ONNX (opset 17); modelo base en PyTorch/safetensors via `facebook/dinov2-small` |

## Arquitectura y entrenamiento

El modelo parte de DINOv2 Small, un Vision Transformer con parches de 14x14 preentrenado mediante aprendizaje autosupervisado (self-distillation con destilacion de caracteristicas) sobre un corpus de imagenes a gran escala. Sobre ese backbone se anade una cabeza de clasificacion y se ajusta de forma supervisada para la tarea binaria Healthy/Unhealthy sobre imagenes de excrementos de aves. La exportacion final se realiza a ONNX opset 17 con verificacion de paridad PyTorch-ONNX (diferencia absoluta maxima de 0,00002 en 64 imagenes, con 64/64 clases identicas).

El pipeline de datos documentado incluye decodificacion y comprobacion de imagenes, eliminacion de duplicados exactos por SHA-256, eliminacion de conflictos entre etiquetas, y un esquema de control de fuga basado en agrupar bloques de numeros de foto consecutivos y reservar rangos completos para test. Se compararon cinco arquitecturas candidatas y se realizo un estudio de aumento de datos (recetas estandar frente a agresivas, con tres semillas cada una). El conjunto de test agrupado contiene 1.983 imagenes. No se documentan en la informacion disponible el numero total de imagenes de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Clasificacion binaria de imagenes de excrementos de aves en Healthy / Unhealthy con puntuacion continua `p_unhealthy`.
- Salida con banda de incertidumbre: umbral equilibrado (0,50) y umbral sensible (0,30), mas una etiqueta Uncertain para casos ambiguos.
- Inferencia en CPU con latencia aproximada de 45 ms por imagen en entorno de notebook.
- Ejecucion via ONNX Runtime, con adaptador listo para backend.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de generacion de texto, codigo ni matematicas.
- No procesa audio ni video; solo imagenes estaticas del dominio especifico.

## Casos de uso

- Triaje de imagenes en campo: un tecnico agricola fotografia excrementos y el modelo devuelve una etiqueta con banda de incertidumbre, permitiendo priorizar que aves requieren inspeccion visual de un profesional.
- Aplicacion movil offline: al pesar 86,6 MB y ejecutarse en ONNX con unos 45 ms por imagen en CPU, puede integrarse en apps de campo sin GPU ni conexion estable.
- Monitorizacion de lotes en granjas: procesamiento por lotes de fotografias tomadas en rondas periodicas para generar senales de alerta temprana sobre la evolucion del estado del lote.
- Investigacion agritech: base reproducible para estudiar el efecto del diseno de particion train/test en la estimacion de rendimiento real, con dos protocolos documentados (agrupado y cross-session).
- Filtrado previo en pipelines de anotacion: el modelo puede preetiquetar imagenes antes de la revision humana, reduciendo el coste de anotacion en nuevos datasets del dominio.
- Educacion y formacion: herramienta de demostracion sobre como construir y evaluar clasificadores de vision aplicados a sanidad animal con controles de fuga de datos.
- Integracion en sistemas de alerta con umbral configurable: el umbral sensible (0,30) permite maximizar recall en escenarios donde un falso negativo es mas costoso que un falso positivo, derivando los casos dudosos a revision humana.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Test agrupado held-out (1.983 imagenes) | 98,59 % accuracy; AUC 0,9984; Macro-F1 0,9859 |
| Test cross-session (3 semillas, media ± SD) | 83,06 % ± 4,21 pp accuracy |
| Paridad ONNX (64 imagenes) | Diferencia absoluta maxima 0,00002; 64/64 clases identicas |
| Tamano del modelo | Aproximadamente 86,6 MB |
| Latencia en CPU (entorno notebook) | Aproximadamente 45 ms por imagen |

La diferencia entre ambas cifras de accuracy (98,59 % frente a 83,06 %) refleja disenos de particion distintos: la evaluacion cross-session, sobre rangos de numeros de foto completamente separados, es la estimacion mas conservadora y realista de rendimiento en produccion.

## Requisitos de hardware

- VRAM: no aplica en despliegue ONNX en CPU; en GPU, el modelo cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no necesarias; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria la inferencia, pero el diseno apunta a CPU.
- Cabe en GPU consumer: si, con enorme margen, dado su tamano de aproximadamente 86,6 MB.
- Opciones de despliegue: ONNX Runtime (principal), con conversion posible a otros runtimes ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 45 ms por imagen en CPU en el entorno de notebook documentado; el throughput por lotes no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoultryCheck (DINOv2 Small fine-tuned) | aprox. 21 M (backbone) | Clasificacion binaria de excrementos de aves | Imagen (ViT-S/14) | CC BY 4.0 | ONNX en Hugging Face |
| facebook/dinov2-small | aprox. 21 M | Embeddings visuales generales (autosupervisado) | Imagen (ViT-S/14) | Apache 2.0 | PyTorch en Hugging Face |
| facebook/dinov2-base | aprox. 86 M | Embeddings visuales generales | Imagen (ViT-B/14) | Apache 2.0 | PyTorch en Hugging Face |
| Clasificadores ImageNet genericos (por ejemplo, ResNet-50) | aprox. 25 M | Clasificacion de 1.000 clases | Imagen | Variable | Amplia |

La comparativa directa con otros clasificadores especificos de sanidad avicola no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Herramienta experimental de cribado, no un diagnostico veterinario: no ha sido validada clinicamente y no identifica enfermedades, patogenos ni tratamientos.
- La salida nunca debe sustituir la examinacion por un veterinario o profesional de sanidad animal.
- Brecha de rendimiento entre protocolos de evaluacion: la accuracy cae de 98,59 % a 83,06 % al pasar a rangos de fotos completamente separados, lo que indica sensibilidad al diseno de particion y riesgo de sobreestimar el rendimiento real.
- Dominio muy restringido: solo imagenes de excrementos de aves en las condiciones del dataset de origen (contexto documentado: Nigeria); la generalizacion a otras granjas, razas, dietas o condiciones de iluminacion no esta establecida.
- Riesgo de falsos negativos y falsos positivos en produccion; el umbral debe calibrarse por despliegue y los casos Uncertain requieren revision humana.
- Sesgos potenciales no documentados en la informacion disponible (composicion demografica, geografica o de equipos de captura del dataset).
- Licencia CC BY 4.0 segun la model card, que permite uso comercial con atribucion; sin embargo, el campo de licencia del repositorio figura como no disponible, por lo que conviene verificar antes de un uso comercial.
- Sin garantias de mantenimiento: el repositorio registra 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okediran/poultrycheck-dinov2
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Repositorio DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la informacion disponible enlaces a papers, blogs o demos adicionales.
