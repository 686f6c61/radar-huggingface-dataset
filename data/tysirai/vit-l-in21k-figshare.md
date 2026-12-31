# tysirai/ViT-L-IN21k-Figshare

## Resumen

tysirai/ViT-L-IN21k-Figshare es un clasificador de imagenes medicas publicado por TysirAI que combina un encoder Vision Transformer (ViT-Large, patch 16, resolucion 224) preentrenado en ImageNet-21k y ajustado en ImageNet-1k con una cabeza lineal de regresion logistica entrenada sobre el dataset Figshare Brain Tumor. El modelo resuelve una tarea de clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres categorias: meningioma, glioma y tumor hipofisario.

La relevancia tecnica del modelo radica en su enfoque: no se reentrena el encoder, sino que se congela y se ajusta unicamente una sonda lineal (linear probe) sobre las caracteristicas extraidas. Esto reduce el coste computacional de adaptacion a un dataset medico pequeno (2.522 imagenes de entrenamiento) y hace que el artefacto publicado sea ligero: el repositorio almacena solo la cabeza lineal, mientras que los pesos del encoder se cargan desde el repositorio timm/vit_large_patch16_224.augreg_in21k_ft_in1k en un commit fijado con verificacion SHA-256.

El modelo se distribuye bajo licencia Apache-2.0 y esta etiquetado como uso exclusivamente de investigacion, no apto para diagnostico clinico. La version v2 corrige unicamente una nota sobre el intervalo de confianza de la metrica; el modelo es identico a v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, 224x224) con cabeza lineal de regresion logistica |
| Parametros totales | no disponible (el encoder ViT-L tiene aproximadamente 307 M de parametros segun la arquitectura estandar de timm; la cabeza lineal es de tamano reducido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal); el encoder se carga desde timm en safetensors |

## Arquitectura y entrenamiento

El encoder es un ViT-Large con patch de 16x16 y resolucion de entrada 224x224, preentrenado en ImageNet-21k y posteriormente ajustado en ImageNet-1k (checkpoint timm/vit_large_patch16_224.augreg_in21k_ft_in1k, commit 0930ab3308b84cb2ae091a4a80703c459412a4c7). Sobre este encoder congelado se extraen las caracteristicas (slot enc:features) y se ajusta una regresion logistica multiclase de scikit-learn con estandarizacion de caracteristicas integrada en la cabeza.

El ajuste de la cabeza se realizo con el dataset tysirai/Figshare-Brain-Tumor-Cls@v1, usando los folds 2 a 5 (2.522 filas) para el entrenamiento final. El hiperparametro de regularizacion C se selecciono entre 1e-05, 0.0001, 0.001, 0.01, 0.1, 1 y 10, evaluando balanced accuracy sobre un 10% de las filas de entrenamiento agrupadas por paciente (269 filas, balanced accuracy 0.9283); el valor elegido fue C = 0.01. El ajuste se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, con semilla 0.

## Capacidades

- Clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres clases: meningioma, glioma y tumor hipofisario.
- Salida de logits (cls:logits, tensor B x C), probabilidades (cls:probs, opcional) y etiqueta predicha (cls:label, opcional).
- Extraccion de caracteristicas del encoder ViT-L (slot enc:features) reutilizable para otras tareas de vision.
- Entrada de imagen RGB redimensionada a 224x224.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o video.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: el modelo permite obtener una linea base reproducible sobre el dataset Figshare Brain Tumor para comparar tecnicas de adaptacion (linear probing, fine-tuning completo, metodos de dominio) en imagenes de RM.
- Prototipado de pipelines de analisis de imagen medica: al exponer logits y probabilidades por clase, puede integrarse en un pipeline de preprocesado y triaje para experimentar con umbrales de confianza y estrategias de derivacion.
- Evaluacion de tecnicas de linear probing: al ser un ejemplo documentado de sonda lineal sobre ViT-L congelado, sirve como referencia para estudiar el rendimiento de caracteristicas preentrenadas en dominios medicos con pocos datos.
- Extraccion de caracteristicas para clasificadores alternativos: el slot enc:features permite reutilizar el encoder congelado para entrenar otras cabezas (por ejemplo, regresion o clasificacion binaria) sobre el mismo dataset u otros conjuntos de RM.
- Docencia y formacion en vision por computador aplicada: el modelo ilustra el flujo completo de preentrenamiento en ImageNet, congelacion del encoder y ajuste de una cabeza lineal con seleccion de hiperparametros por validacion agrupada por paciente.
- Validacion de infraestructura de despliegue: al cargar los pesos del encoder desde un commit fijado con verificacion SHA-256, sirve para probar flujos de carga reproducible de modelos en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al fold 1 del protocolo brain/figshare@v1:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0.935 (intervalo del 95%: 0.912 a 0.955, remuestreando cortes; un board que remuestrea pacientes completos daria un intervalo mas amplio) |
| Accuracy | 0.935 |
| Macro F1 | 0.925 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia arquitectonica, un ViT-Large de aproximadamente 307 M de parametros en precision FP32 ocupa del orden de 1,2 GB solo en pesos, mas activaciones; en FP16/BF16 se reduce a la mitad. La cabeza lineal anade un consumo despreciable.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento de la cabeza se realizo en una NVIDIA L4.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del encoder ViT-L, es previsible que quepa en GPU de consumo con al menos 8-12 GB de VRAM en FP16, pero no hay datos verificados.
- Opciones de despliegue: la libreria tysirai (carga mediante tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare@v2")); el encoder subyacente es compatible con timm y PyTorch. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare | no disponible (encoder ViT-L, aprox. 307 M) | Imagen 224x224 | Balanced accuracy 0.935 en fold 1 de Figshare Brain Tumor | Apache-2.0 | Hugging Face (cabeza lineal) + encoder en timm |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | aprox. 307 M | Imagen 224x224 | Clasificacion ImageNet-1k (no especificado en la informacion) | Apache-2.0 | Hugging Face / timm |
| Otros clasificadores de tumores cerebrales sobre Figshare | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables especificos para clasificacion de tumores cerebrales en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el propio autor indica explicitamente que no es apto para diagnostico clinico.
- Sesgos conocidos: no documentados en la informacion disponible; el dataset Figshare puede tener sesgos de adquisicion, equipo o poblacion no caracterizados en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea con alta confianza; el modelo no calibra incertidumbre mas alla de las probabilidades de la regresion logistica.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la entrada debe ser una imagen RGB de 224x224.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0, pero los datos de entrenamiento estan sujetos a los terminos de acceso de ImageNet y a CC-BY-4.0 (Figshare); el uso comercial de los pesos derivados puede requerir revision de esas condiciones.
- Caveat importante para produccion: el intervalo de confianza de 0.912 a 0.955 se calculo remuestreando cortes, no pacientes completos; un board que remuestree pacientes daria un intervalo mas amplio, por lo que la metrica puede ser optimista.
- El repositorio no almacena los pesos del encoder: la carga depende de un commit fijado de timm con verificacion SHA-256, lo que introduce una dependencia externa en el despliegue.
- La seleccion de hiperparametros se realizo sobre un 10% del conjunto de entrenamiento agrupado por paciente; no se documenta una evaluacion en un conjunto de test independiente mas alla del fold 1 reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare
- Paper de referencia (Steiner et al., TMLR 2022): How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers
- Codigo original de ViT: https://github.com/google-research/vision_transformer
- Pesos del encoder en timm: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/b1effe72e024a8211349f61881dcacf72b76d93d/src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml
- Ejemplos de uso: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
