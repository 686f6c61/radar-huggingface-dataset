# SamuelNahas/SVHN-classification-v1

## Resumen

SVHN-classification-v1 es un modelo de clasificación de imágenes desarrollado por SamuelNahas (junto con Wilker y Bernardo) como trabajo académico para la asignatura correspondiente. Resuelve la tarea de reconocimiento de dígitos en imágenes de números de portal (Street View House Numbers, SVHN), un problema clásico de visión por computador con aplicación directa en lectura automática de matrículas y direcciones. El modelo es un ensemble de tres redes Wide ResNet-28-2 entrenadas con semillas distintas.

La relevancia de este modelo es limitada: se trata de un artefacto académico con restricciones explícitas de entrenamiento (sin usar el split `extra` de 531.000 imágenes, sin preentrenamiento y sin datos externos), por lo que sus cifras no son comparables con el estado del arte publicado en SVHN. Aun así, alcanza un 98,20% de precisión en el conjunto de test y un 97,57% en validación, lo que demuestra que la receta de entrenamiento (RandAugment, cutout y test-time augmentation) es sólida incluso con un presupuesto computacional reducido.

El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta. La licencia es MIT, lo que permite reutilización comercial, aunque las limitaciones técnicas del modelo aconsejan precaución en entornos de producción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 × Wide ResNet-28-2 (WRN-28-2) |
| Parametros totales | no disponible (WRN-28-2 tiene aproximadamente 1,5 M de parámetros por red; el total del ensemble no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch nativo, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; los dígitos son arábigos 0-9) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch con `config`, `epoca` y `state_dict`) |

## Arquitectura y entrenamiento

Cada miembro del ensemble es una Wide ResNet-28-2, una variante de ResNet con 28 capas convolucionales y factor de anchura 2. El entrenamiento emplea RandAugment con N=3 y M=9, cutout de 16×16 píxeles, un scheduler de learning rate coseno durante 200 épocas y tres semillas distintas (42, 47 y 48) para diversificar los errores de los miembros. En inferencia se aplica test-time augmentation (TTA) con desplazamiento shift12: se generan 8 copias desplazadas ±1 y ±2 píxeles de la imagen original y se promedia el softmax de las 9 predicciones.

El entrenamiento se restringió a los splits `train` y `test` del dataset SVHN, excluyendo el split `extra` de 531.000 imágenes. El split `train` se dividió en 90% entrenamiento y 10% validación con semilla 42; la selección de hiperparámetros se hizo únicamente sobre validación y el test solo se usó para reportar la precisión final. No hubo preentrenamiento ni datos externos. El cómputo se repartió entre Google Colab y dos DGX Spark, sujeto al presupuesto y plazo de la asignatura.

## Capacidades

- Clasificación de imágenes de dígitos arábigos (0-9) en escenas naturales, típicamente números de portal capturados por Street View.
- Ensemble de tres modelos con TTA para mejorar la robustez frente a variaciones de escala y posición.
- Salida de probabilidades por clase (softmax promediado), útil para umbrales de confianza y rechazo de muestras dudosas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Lectura automática de números de portal: el modelo clasifica el dígito dominante de un recorte de fachada; su entrenamiento específico en SVHN lo hace adecuado para este dominio concreto, aunque requiere un detector previo que localice cada dígito.
- Digitalización de direcciones en cartografía: integrado en un pipeline de geocodificación, permite extraer números de portal de imágenes de Street View para enriquecer bases de datos de direcciones postales.
- Preprocesado en sistemas OCR de matrículas: como clasificador de dígitos aislados, puede actuar como etapa de verificación o desambiguación dentro de un OCR más amplio, aprovechando su alta precisión en test (98,20%).
- Filtrado de calidad en datasets de imágenes: el modelo puede puntuar recortes de dígitos y descartar los que presentan baja confianza, ayudando a limpiar corpus de entrenamiento para otros sistemas.
- Docencia y referencia académica: sirve como ejemplo reproducible de una receta completa (RandAugment, cutout, cosine schedule, TTA, ensemble) para cursos de deep learning, con código y release versionados en GitHub.
- Prototipado rápido de clasificadores de dígitos: al ser un checkpoint PyTorch autocontenido con licencia MIT, se puede cargar y evaluar en minutos en un entorno de investigación sin dependencias propietarias.
- Benchmark interno de robustez: el ensemble con TTA permite medir la degradación ante perturbaciones controladas (desplazamientos, ruido) y comparar con otras arquitecturas en el mismo dominio.

## Benchmarks y rendimiento

| Conjunto | Métrica | Resultado |
|---|---|---|
| Validación (10% de `train`) | Accuracy | 97,57% (7147/7325) |
| Test | Accuracy | 98,20% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es lingüístico. El autor advierte explícitamente que la cifra de test no es comparable con resultados publicados que emplean el split `extra` de SVHN.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un WRN-28-2 ocupa del orden de decenas de MB en FP32, y el ensemble completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna pueden ejecutar el ensemble.
- Cabe en GPU consumer: sí, sin restricciones prácticas; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (scripts `predict.py` del repositorio), exportación a TorchScript u ONNX no documentada pero viable; no hay versiones publicadas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el TTA con 9 pasadas por imagen multiplica el coste de inferencia por 9 respecto a una pasada única.

## Comparativa con modelos similares

| Modelo | Arquitectura | Precisión en SVHN test | Uso del split `extra` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SVHN-classification-v1 | Ensemble 3 × WRN-28-2 + TTA | 98,20% | No | MIT | Hugging Face (repo propio) |
| WRN-28-10 (referencia académica típica) | Wide ResNet-28-10 | ~98,5% con `extra` | Sí | Variable según implementación | Repositorios académicos |
| Modelos publicados en papers de SVHN | Diversas CNN | >99% con `extra` | Sí | Variable | Papers y repos académicos |

La comparación directa no es equitativa: los resultados publicados que superan el 99% suelen emplear el split `extra` y, en muchos casos, preentrenamiento o datos adicionales, condiciones que este modelo excluye por diseño. No se dispone de datos verificados de alternativas comparables bajo las mismas restricciones.

## Limitaciones y advertencias

- El modelo se entrenó sin el split `extra` (531.000 imágenes), sin preentrenamiento y sin datos externos, por lo que su precisión no es comparable con el estado del arte publicado en SVHN.
- El número de test (98,20%) no debe citarse como resultado competitivo sin aclarar las restricciones de entrenamiento.
- Dominio muy estrecho: solo clasifica dígitos arábigos en el estilo visual de SVHN; no generaliza a otros alfabetos, matrículas europeas ni texto manuscrito.
- No se documentan análisis de sesgos, robustez adversarial ni calibración de probabilidades.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de clasificación errónea en imágenes degradadas, con la correspondiente confianza mal calibrada.
- El TTA multiplica por 9 el coste de inferencia; en producción con alto volumen puede ser prohibitivo.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio no registra descargas ni validación externa.
- El tamaño del repositorio se reporta como 0,0 GB, lo que sugiere que los checkpoints pueden no estar efectivamente alojados o que el peso es mínimo; conviene verificar la disponibilidad de los ficheros `s42.pt`, `s47.pt` y `s48.pt` antes de integrar.
- No hay versiones cuantizadas ni formatos alternativos (ONNX, GGUF) publicados, lo que limita el despliegue en entornos no PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamuelNahas/SVHN-classification-v1
- Repositorio GitHub: https://github.com/SamuelNahas/svhn-classificacao
- Release v1.0: https://github.com/SamuelNahas/svhn-classificacao/releases/tag/v1.0
- Dataset SVHN (UFLDL Stanford): https://huggingface.co/datasets/ufldl-stanford/svhn
