# Shree-007/mosquito-pipeline

## Resumen

mosquito-pipeline es un conjunto de pesos ajustados (fine-tuned) publicado por el usuario Shree-007 en Hugging Face, orientado a la deteccion y clasificacion de especies de mosquito en fotografias. No se trata de un modelo de lenguaje, sino de un pipeline de vision por computador compuesto por dos detectores YOLO de una sola clase y un ensamblado de clasificadores de imagen basados en BioCLIP 2 y ConvNeXt-B. El autor lo desarrollo para una competicion Kaggle de un curso universitario y lo publica para que su cuaderno de inferencia pueda cargar los pesos.

El sistema resuelve un problema de dos etapas: primero localiza el mosquito en la imagen con un detector de objetos y despues clasifica el recorte en una de seis especies (aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus). La innovacion practica esta en el ensamblado: cinco pliegues de validacion cruzada por cada familia de clasificador, voto ponderado 60/40 entre BioCLIP 2 y ConvNeXt-B y cuatro vistas de test-time augmentation.

Es relevante como ejemplo de pipeline de biodiversidad de bajo coste y como referencia de reutilizacion de modelos fundacionales de vision (BioCLIP 2) mediante ajuste parcial de capas. El repositorio ocupa 1,5 GB y la licencia es AGPL-3.0, heredada del uso de Ultralytics YOLO. No hay informacion sobre idiomas ni sobre contexto, al no ser un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLO de una clase (yolo26m) + ensamblado de clasificadores BioCLIP 2 y ConvNeXt-B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | Pesos de clasificador guardados en media precision (fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch): det_best.pt, detB_best.pt, bioclip2_fold{0-4}_weights.pt, convnextb_fold{0-4}_weights.pt |

## Arquitectura y entrenamiento

La etapa de deteccion emplea dos modelos YOLO de una sola clase (mosquito), entrenados a 800 px durante 20-25 epocas con aumentos de mosaico, volteo y rotacion. Se ejecutan dos detectores sobre la imagen original y sobre una copia volteada, y sus cajas se fusionan. La etapa de clasificacion recorta un cuadrado alrededor de la caja con un 25 por ciento de contexto adicional y lo pasa por un ensamblado de cinco BioCLIP 2 y cinco ConvNeXt-B, con voto 60/40 y cuatro vistas de test-time augmentation (original, dos volteos y una rotacion). La confianza final de una caja es el producto de la confianza del detector por la probabilidad de la especie elegida.

El entrenamiento uso aproximadamente 7.500 fotos etiquetadas de la competicion, con una caja y una especie por foto y un fuerte desbalance de clases (albopictus 3334, culex 3312, culiseta 460, japonicus/koreicus 300, anopheles 59, aegypti 35). Se aplico validacion cruzada de cinco pliegues estratificada por especie y tamano de caja (semilla 42). La receta de los clasificadores incluye AdamW, schedule coseno con warmup, label smoothing 0,05, EMA de pesos, muestreador balanceado por raiz cuadrada, ajuste de logits y aumentos de rotacion, volteo y color. BioCLIP 2 se entreno a 224 px con learning rate 2e-5 durante 5 epocas, ajustando solo los ultimos cuatro bloques transformer, la normalizacion final, la proyeccion y una nueva cabeza de 6 clases; ConvNeXt-B se entreno a 384 px con learning rate 1e-4 durante 6 epocas, con todas las capas ajustadas.

## Capacidades

- Deteccion de objetos de una sola clase: localiza un mosquito en una fotografia y devuelve una caja delimitadora.
- Clasificacion de imagen en seis especies de mosquito: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Fusion de detectores sobre imagen original y volteada para mejorar la robustez de las cajas.
- Ensamblado de clasificadores con voto ponderado 60/40 entre BioCLIP 2 y ConvNeXt-B.
- Test-time augmentation con cuatro vistas (original, dos volteos y una rotacion).
- Estimacion de confianza combinada (confianza del detector por probabilidad de especie).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Monitorizacion entomologica de campo: procesar lotes de fotografias de trampas de mosquitos para obtener cajas y especies, aprovechando el detector de una clase y el ensamblado para reducir falsos positivos en imagenes con un solo especimen.
- Investigacion en biodiversidad: clasificar muestras de las seis especies objetivo en estudios academicos, usando los cinco pliegues como estimacion de incertidumbre mediante la dispersion de predicciones entre clasificadores.
- Docencia y reproduccion de experimentos: servir como referencia de pipeline de dos etapas con BioCLIP 2 y ConvNeXt-B para cursos de vision por computador, dado que el autor documenta la receta completa.
- Preetiquetado de datasets: generar cajas y etiquetas preliminares sobre nuevas fotos para revision humana posterior, acelerando el etiquetado de colecciones entomologicas.
- Prototipos de aplicacion movil o web de identificacion: integrar los pesos .pt en un servicio de inferencia que reciba una foto y devuelva especie y confianza, con la advertencia de no usarlo para decisiones de salud publica.
- Comparacion de modelos fundacionales de vision: evaluar el ajuste parcial de BioCLIP 2 frente al ajuste completo de ConvNeXt-B en una tarea de clasificacion fina con clases desbalanceadas.
- Analisis de robustez ante aumentos: estudiar el efecto del test-time augmentation y del voto ponderado en tareas de clasificacion biologica con pocos datos por clase.

## Benchmarks y rendimiento

Resultados de validacion cruzada sobre fotos de entrenamiento retenidas, no sobre el conjunto de test de la competicion:

| Modelo | Accuracy | Macro recall |
|---|---|---|
| BioCLIP 2 (5 pliegues) | 0,962 | 0,872 |
| ConvNeXt-B (5 pliegues) | 0,956 | 0,811 |
| Voto 60/40 | 0,969 | 0,873 |

Detector sobre un pliegue retenido: aproximadamente el 95 por ciento de las cajas solapan con la caja real con IoU de al menos 0,5, y aproximadamente el 85 por ciento con IoU de al menos 0,75. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,5 GB y los clasificadores se guardan en fp16, por lo que el conjunto completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no documentadas por el autor; por el tamano de los modelos (YOLO medio, ConvNeXt-B y BioCLIP 2) es razonable esperar que funcione en RTX 3060, RTX 4090, A100 o H100, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: si, segun el tamano del repositorio y la precision fp16 de los clasificadores; no se especifica el minimo exacto.
- Opciones de despliegue: PyTorch nativo (los pesos son .pt); el detector usa Ultralytics YOLO. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-pipeline (Shree-007) | Detector YOLO + ensamblado BioCLIP 2/ConvNeXt-B | 6 especies de mosquito | no aplica | AGPL-3.0 | Hugging Face, 0 descargas |
| imageomics/bioclip-2 | Modelo fundacional de vision para biodiversidad | multiple (zero-shot) | no aplica | no disponible en la informacion | Hugging Face |
| timm/convnext_base.fb_in22k_ft_in1k | Clasificador de imagen generico | 1000 clases ImageNet | no aplica | no disponible en la informacion | Hugging Face / timm |

No se dispone de datos de rendimiento de los modelos base en esta tarea concreta, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- La especie mas rara es debil: aegypti contaba con solo 35 fotos de entrenamiento y aproximadamente la mitad se clasifican correctamente, confundida sobre todo con albopictus; anopheles tiene 59 fotos.
- El modelo solo conoce las seis clases indicadas y asume exactamente un mosquito por foto; no se entreno con otros insectos, otros estilos fotograficos ni otras regiones, por lo que no debe esperarse generalizacion.
- No debe usarse para decisiones de salud publica.
- Aproximadamente el 5 por ciento de las cajas no las detecta ningun detector probado, lo que apunta a etiquetas ambiguas en los datos.
- Los resultados son de validacion cruzada sobre fotos de entrenamiento retenidas, no del conjunto de test de la competicion.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO: impone obligaciones de copyleft para uso en red y debe revisarse antes de un uso comercial.
- Los clasificadores dependen de los modelos base imageomics/bioclip-2 y timm/convnext_base.fb_in22k_ft_in1k; deben respetarse sus licencias y citarse.
- Riesgo de alucinacion en sentido estricto no aplica, pero si riesgo de predicciones erroneas con alta confianza en especies poco representadas.
- No hay informacion sobre sesgos demograficos o geograficos mas alla de la ausencia de generalizacion a otras regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shree-007/mosquito-pipeline
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Modelo base ConvNeXt-B: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k
- Repositorio Ultralytics YOLO (dependencia del detector): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo o cuaderno de inferencia: no disponible en la informacion proporcionada
