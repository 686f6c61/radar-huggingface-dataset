# shivh2004/chestxray14-resnet18-label-efficiency

## Resumen

Este repositorio contiene un clasificador multilabel basado en ResNet18 para las 14 patologias del conjunto NIH ChestX-ray14, entrenado sobre un subconjunto de 14.999 imagenes. No es un modelo de lenguaje ni un modelo generativo: se trata de un artefacto de investigacion que acompania un estudio sobre eficiencia de etiquetas, comparando tres estrategias de inicializacion (entrenamiento desde cero, inicializacion con ImageNet y preentrenamiento auto-supervisado con SimCLR) cuando las anotaciones son escasas.

El checkpoint publicado corresponde a la variante inicializada con ImageNet y afinada sobre el 100% de las etiquetas de entrenamiento del subconjunto, con 10 epocas y semilla 0, seleccionando la mejor epoca por AUC de validacion. El modelo final alcanza un AUC macro de 0,770 en el conjunto de test (2.714 imagenes), un valor muy por debajo de lo exigible a una herramienta clinica.

Es relevante ahora como referencia metodologica reproducible para quien investigue aprendizaje con pocas etiquetas en imagen medica, no como componente listo para produccion. El autor advierte explicitamente que no es un dispositivo medico y que no debe usarse en contexto clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN residual, torchvision) con capa final lineal de 14 salidas |
| Parametros totales | 11.193.294 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 3x224x224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + config.json |
| Entrada | Imagen RGB 3x224x224, normalizacion media/desviacion de ImageNet |
| Salida | Logits por patologia; sigmoid para probabilidad independiente por clase |
| Tarea | Clasificacion multilabel (14 hallazgos toracicos) |

## Arquitectura y entrenamiento

ResNet18 estandar de torchvision, sin modificaciones en el tronco, con la capa fully connected sustituida por una lineal de 512 a 14 salidas. La funcion de perdida es BCE-with-logits, optimizador Adam con tasa de aprendizaje 1e-4, entrada a 224x224 y aumento de datos limitado a volteo horizontal y rotacion ligera. El entrenamiento se hizo con precision mixta en una GPU Colab T4.

Los datos provienen del NIH ChestX-ray14 (Wang et al., CVPR 2017), usando dos archivos de imagen (unos 15.000 ejemplos) y una particion a nivel de paciente 70/10/20 (entrenamiento/validacion/test), de modo que ningun paciente aparece en mas de un split. El preentrenamiento SimCLR se hizo durante 20 epocas con batch 128 sobre las 10.887 imagenes del split de entrenamiento, ignorando etiquetas. El afinamiento comparativo uso un presupuesto fijo de 8 epocas, mientras que el checkpoint publicado se entreno 10 epocas. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, por no tratarse de un modelo generativo.

## Capacidades

- Clasificacion multilabel de 14 hallazgos toracicos en radiografias de torax frontales.
- Salida de probabilidad independiente por patologia mediante sigmoid sobre los logits.
- Transferencia desde pesos de ImageNet, lo que acelera la convergencia con pocas etiquetas.
- Preentrenamiento auto-supervisado SimCLR disponible como linea base del estudio (no incluido como checkpoint separado en la informacion proporcionada).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre eficiencia de etiquetas: sirve como punto de partida reproducible para comparar inicializaciones (scratch, ImageNet, SimCLR) con distintos porcentajes de etiquetas, ya que el autor publica la tabla de AUC por fraccion (10%, 25%, 50%).
- Docencia y tutoriales de vision medica: el modelo y el script de carga permiten montar un ejemplo completo de clasificacion multilabel con safetensors y torchvision en pocas lineas.
- Prototipado de pipelines de preprocesado: util para validar etapas de normalizacion, redimensionado a 224x224 y carga de pesos antes de invertir en modelos mayores.
- Benchmark interno de infraestructura: con 11,2 millones de parametros es un candidato ligero para medir latencia y throughput en GPUs de consumo o en CPU.
- Generacion de etiquetas preliminares en un conjunto no anotado: aunque con AUC bajo, puede emplearse para priorizar revision manual en estudios exploratorios, nunca en decision clinica.
- Comparacion de estrategias de aumento de datos: el autor documenta volteo horizontal y rotacion ligera, de modo que el checkpoint sirve como referencia para evaluar cambios en el pipeline de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (AUC macro en test, media ± desviacion estandar sobre 2 semillas):

| Inicializacion | 10% etiquetas | 25% etiquetas | 50% etiquetas |
|---|---|---|---|
| Scratch | 0,608 ± 0,017 | 0,656 ± 0,005 | 0,670 ± 0,010 |
| ImageNet init | 0,659 ± 0,004 | 0,716 ± 0,012 | 0,742 ± 0,005 |
| SimCLR | 0,655 ± 0,007 | 0,707 ± 0,001 | 0,731 ± 0,005 |

Checkpoint final (ImageNet init, 100% de etiquetas del subconjunto): AUC macro de test 0,770 sobre 2.714 imagenes. Los AUC por clase estan en `final_per_class_auc.csv`; las clases raras tienen pocos positivos en test y sus valores son ruidosos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB con pesos en fp32; unos 0,5 GB en fp16. El modelo ocupa 11,2 millones de parametros (aproximadamente 45 MB en fp32).
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una Nvidia T4 de Colab. Para lotes grandes, A100 o H100 aportan margen, aunque el modelo es pequeno.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con latencias aceptables por imagen.
- Opciones de despliegue: PyTorch nativo con torchvision y safetensors (metodo documentado por el autor); exportacion a TorchScript u ONNX no documentada pero viable; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AUC macro test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (ResNet18, ImageNet init) | 11,2 M | 224x224 | 0,770 | MIT | Hugging Face |
| ResNet18 scratch (mismo estudio) | 11,2 M | 224x224 | 0,670 (50% etiquetas) | MIT | No publicado como checkpoint |
| ResNet18 + SimCLR (mismo estudio) | 11,2 M | 224x224 | 0,731 (50% etiquetas) | MIT | No publicado como checkpoint |
| Alternativas tipo DenseNet121 o CheXNet | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con arquitecturas mas profundas habituales en ChestX-ray14 (DenseNet121, CheXNet) no esta documentada en la informacion proporcionada; no se aportan cifras.

## Limitaciones y advertencias

- No es un dispositivo medico y no debe usarse en decision clinica; el propio autor lo declara como artefacto de investigacion.
- Subconjunto pequeno (14.999 imagenes) y entrenamiento corto (10 epocas en el checkpoint final, 8 en la comparativa); los AUC estan muy por debajo de lo que requeriria una herramienta clinica.
- Las etiquetas de NIH ChestX-ray14 se extraen por mineria de texto de informes radiologicos y son ruidosas.
- Un unico conjunto de datos y sin validacion externa; no hay analisis de calibracion.
- Las ejecuciones de SimCLR seguian mejorando en la epoca 8, por lo que sus cifras pueden ser ligeramente pesimistas.
- Diferencias de aproximadamente 0,01 AUC entre metodos caen dentro del ruido entre semillas; deben interpretarse con las barras de error.
- Clases raras con pocos positivos en test: los AUC por clase son inestables.
- Licencia MIT permite uso comercial, pero la naturaleza del modelo y sus limitaciones desaconsejan cualquier aplicacion clinica.
- No hay soporte de texto, agentes ni herramientas; cualquier expectativa en ese sentido es erronea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivh2004/chestxray14-resnet18-label-efficiency
- Demo en Spaces: https://huggingface.co/spaces/shivh2004/chestxray14-label-efficiency-demo
- Paper del dataset (Wang et al., CVPR 2017): no disponible como enlace en la informacion proporcionada
- Repositorio de codigo: no disponible
- Paper del estudio: no disponible
