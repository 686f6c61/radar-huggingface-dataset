# qualcomm/OpenAI-Clip

## Resumen

OpenAI-Clip es una exportación optimizada para dispositivos Qualcomm del modelo CLIP (Contrastive Language-Image Pre-Training) de OpenAI, en su variante ViT-B/16. CLIP combina un codificador de imágenes basado en transformer tipo ViT con un codificador de texto de tipo causal language model para producir representaciones alineadas de imagen y texto en un espacio compartido, lo que habilita tareas de aprendizaje zero-shot como clasificación de imágenes, búsqueda multimodal y recuperación imagen-texto.

El repositorio, publicado por Qualcomm, no contiene los pesos originales en formato de entrenamiento, sino artefactos preexportados y compilados (ONNX, QNN_DLC y TFLITE) listos para ejecutarse en NPU de chipsets Snapdragon y Dragonwing, junto con la librería Qualcomm AI Hub Models para exportar configuraciones personalizadas. El modelo tiene 150 millones de parámetros, entrada de imagen de 224x224 y una longitud de contexto de texto de 77 tokens.

Su relevancia actual radica en que permite desplegar CLIP en el borde (móvil, automoción, IoT) con latencias de decenas de milisegundos en NPU, algo difícil de conseguir con los checkpoints originales de PyTorch. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder: ViT-B/16 para imagen y transformer causal para texto (CLIP) |
| Parametros totales | 150 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (contexto de texto) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos preexportados); checkpoint original ViT-B/16 en PyTorch |
| Resolucion de entrada de imagen | 224x224 |
| Tamano del modelo (float) | 571 MB |
| Tamano del repositorio | 49,9 GB |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo principal | NPU (Qualcomm Hexagon) |

## Arquitectura y entrenamiento

CLIP es un modelo de dos torres: un codificador visual ViT-B/16 que procesa imágenes de 224x224 píxeles y un codificador de texto autorregresivo con contexto máximo de 77 tokens. Ambos proyectan sus salidas a un espacio latente común y se entrenan con un objetivo contrastivo que maximiza la similitud coseno de pares imagen-texto correctos y la minimiza para pares incorrectos. Esta formulación permite clasificación zero-shot: se generan embeddings de texto para las etiquetas candidatas y se compara con el embedding de la imagen.

Los detalles del dataset de entrenamiento (número de pares imagen-texto, composición, si hubo ajuste con RLHF o DPO) no están disponibles en la información proporcionada. La model card se limita a indicar que se basa en la implementación de OpenAI-Clip y que el checkpoint es ViT-B/16. La innovación destacable de este repositorio concreto no es arquitectónica, sino de despliegue: exportación y compilación para NPU de Qualcomm mediante Qualcomm AI Hub Workbench, con variantes en precisión float y w8a16.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas textuales arbitrarias, sin reentrenamiento.
- Generación de embeddings de imagen y de texto en un espacio compartido para búsqueda y recuperación multimodal.
- Similitud imagen-texto y ranking de candidatos textuales para una imagen dada.
- Aprendizaje zero-shot y few-shot sobre nuevas categorías definidas por prompt.
- Procesamiento de texto con contexto de hasta 77 tokens.
- Ejecución en NPU de dispositivos Qualcomm con latencias de decenas de milisegundos.
- Soporte de cuantización w8a16 para reducir huella de memoria con pérdida mínima de latencia.
- No dispone de tool calling, function calling, modo agente, modo de razonamiento extendido ni capacidades de audio según la información disponible.

## Casos de uso

- Clasificación de imágenes en el dispositivo: etiquetar fotos en un móvil o cámara sin enviar datos a la nube, usando prompts textuales para definir las categorías y aprovechando la inferencia en NPU con latencias de 14 a 34 ms según chipset.
- Búsqueda visual en galerías locales: indexar los embeddings de imagen de una biblioteca fotográfica y recuperar imágenes mediante consultas en lenguaje natural, gracias al espacio latente compartido entre texto e imagen.
- Moderación de contenido en el borde: filtrar imágenes en un dispositivo antes de subirlas, comparando su embedding con prompts de categorías sensibles; la licencia MIT permite uso comercial.
- Automoción y sistemas empotrados: integrar CLIP en plataformas SA8650P o SA8255P para tareas de percepción o etiquetado asistido, con variantes QNN_DLC compiladas para NPU.
- Etiquetado automático de datasets: generar descripciones o categorías preliminares para grandes volúmenes de imágenes antes de un entrenamiento supervisado, reduciendo el coste de anotación manual.
- Clasificación zero-shot en IoT industrial: desplegar en Dragonwing Q-8750 o IQ-X7181 para inspección visual de piezas con categorías definidas por texto, sin necesidad de recolectar ejemplos por clase.
- Prototipado de recuperación multimodal: construir demos de búsqueda imagen-texto en Android usando los artefactos TFLITE u ONNX preexportados y la librería Qualcomm AI Hub Models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (ImageNet zero-shot, MMLU, etc.) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia por dispositivo. Se muestran a continuación las más representativas:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 18,48 | 1 - 713 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 Mobile | 16,901 | 0 - 699 | NPU |
| ONNX | float | Dragonwing Q-8750 | 14,082 | 0 - 757 | NPU |
| ONNX | w8a16 | Dragonwing Q-8750 | 13,874 | 0 - 590 | NPU |
| QNN_DLC | float | Snapdragon 8 Gen 3 Mobile | 21,362 | 0 - 690 | NPU |
| QNN_DLC | w8a16 | Dragonwing Q-8750 | 15,065 | 0 - 561 | NPU |
| TFLITE | float | Snapdragon 8 Gen 3 Mobile | 21,145 | 0 - 689 | NPU |
| TFLITE | float | SA8650P | 520,632 | 11 - 35 | CPU |
| image_encoder (ONNX) | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5,524 | 0 - 304 | NPU |

## Requisitos de hardware

- Huella de memoria: el checkpoint en float ocupa 571 MB; en w8a16 la memoria pico observada en NPU baja hasta aproximadamente 561-590 MB en los chipsets medidos.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm (Hexagon). En entornos con GPU convencional puede ejecutarse el checkpoint original de PyTorch, pero no hay métricas publicadas en esta ficha.
- Dispositivos objetivo medidos: Snapdragon 8 Gen 3 Mobile, Snapdragon 8 Elite y 8 Elite Gen 5 For Galaxy, QCS8450, SA8650P, SA8255P, Dragonwing IQ-X7181, Q-8750 y Q-7790.
- Cabe en hardware de consumo: sí, en móviles y plataformas Qualcomm de gama alta; en PC con Snapdragon X2 Elite se midió el image_encoder en 5,559 ms en NPU.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada con la librería Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: entre 13,9 y 41,1 ms por inferencia en NPU según chipset, runtime y precisión; en CPU (SA8650P con TFLITE float) sube a 520,6 ms. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenAI-Clip (Qualcomm, ViT-B/16) | 150 M | 77 tokens | MIT | ONNX, QNN_DLC, TFLITE optimizados para NPU Qualcomm | Exportación para borde |
| CLIP ViT-B/16 original (OpenAI) | 150 M | 77 tokens | MIT | PyTorch en repositorio de OpenAI | Referencia de entrenamiento, sin optimización para NPU |
| OpenCLIP ViT-B/16 | 150 M | 77 tokens | MIT (según variante) | PyTorch, checkpoints comunitarios | Reproducción abierta de CLIP con datos de entrenamiento públicos |
| SigLIP (variantes base) | no disponible en esta ficha | no disponible | no disponible | PyTorch | Alternativa contrastiva imagen-texto; datos no verificados aquí |

La comparativa se limita a lo verificable en la información proporcionada; no se dispone de resultados de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; CLIP original presenta sesgos de género, raza y cultura derivados de los datos de entrenamiento, pero no hay confirmación específica para esta exportación.
- Riesgo de alucinación: el modelo no genera texto libre; el riesgo se manifiesta como clasificaciones erróneas en zero-shot cuando las etiquetas textuales son ambiguas o el dominio de la imagen se aleja del entrenamiento.
- Limitación de contexto: el codificador de texto admite solo 77 tokens, lo que restringe prompts y descripciones largas.
- Idioma: no se especifican idiomas soportados; el rendimiento multilingüe del checkpoint original no está verificado en esta ficha.
- Licencia: MIT, lo que permite uso comercial, modificación y redistribución con atribución; conviene revisar las condiciones de los artefactos compilados y de QAIRT.
- Caveat de producción: los artefactos están compilados para chipsets y versiones de SDK concretos (QAIRT 2.51, ONNX Runtime 1.30.0); cambiar de dispositivo o de versión puede requerir reexportación.
- El repositorio pesa 49,9 GB por incluir múltiples variantes y runtimes; no es necesario descargarlo completo para usar un único artefacto.
- No hay métricas de precisión publicadas en esta ficha; antes de usar en producción conviene evaluar el modelo en el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/OpenAI-Clip
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/openai_clip
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/openai_clip
- Implementación original de OpenAI CLIP: https://github.com/openai/CLIP/
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de CLIP (arXiv:2103.00020): https://arxiv.org/abs/2103.00020
- Web de Qualcomm: https://www.qualcomm.com/
