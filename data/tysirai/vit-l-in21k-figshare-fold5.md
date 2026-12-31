# tysirai/ViT-L-IN21k-Figshare-fold5

## Resumen

ViT-L-IN21k-Figshare-fold5 es un modelo de clasificacion de imagenes medicas multiclase publicado por TysirAI en Hugging Face. Concretamente, clasifica imagenes de resonancia magnetica cerebral en tres tipos de tumor: meningioma, glioma y tumor hipofisario. Se trata de una sonda lineal (linear probe) entrenada sobre el encoder congelado ViT-Large/16 preentrenado en ImageNet-21k y ajustado en ImageNet-1k, de modo que el modelo no entrena el backbone de vision sino una regresion logistica sobre las caracteristicas extraidas.

El modelo se presenta como un paquete "hosted" de TysirAI: el repositorio no alojado los pesos completos, sino el cabezal lineal, mientras que el encoder se carga en tiempo de ejecucion desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` con un commit fijado y verificacion SHA-256. Forma parte de una validacion cruzada de cinco particiones sobre el dataset Figshare Brain Tumor Classification; esta ficha corresponde al fold 5, con balanced accuracy de 0,867 y accuracy de 0,880.

Su relevancia es acotada pero util: sirve como referencia reproducible de un clasificador medico con protocolo de validacion claro y licencia Apache-2.0, aunque el propio autor indica que es solo para investigacion y no para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-Large/16 (encoder congelado) + cabezal de regresion logistica lineal |
| Parametros totales | No disponible (el repositorio no aloja los pesos del encoder; no se infiere el tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 224x224 segun patch16_224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El encoder es el ViT-Large con parches de 16x16 y resolucion 224x224 (`vit_large_patch16_224.augreg_in21k_ft_in1k`), preentrenado en ImageNet-21k y ajustado en ImageNet-1k segun el trabajo de Steiner et al. ("How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022). Durante el ajuste a la tarea medica el encoder permanece completamente congelado y actua como extractor de caracteristicas (`enc:features`).

El cabezal se ajusto mediante sonda lineal: regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se pliega en el cabezal). El hiperparametro C se selecciono de entre 1e-05, 0.0001, 0.001, 0.01, 0.1, 1 y 10, eligiendo C = 0.01 por balanced accuracy sobre 256 filas (el 10% de los pacientes de fold1 a fold4, semilla 0, balanced accuracy 0.9546 en esa particion de seleccion). Despues se reajusto sobre las 2421 filas de los cuatro folds. El entrenamiento se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, siguiendo la receta `probe/1` del archivo `vitl-in21k-figshare-v1.yaml`, sin registro de un commit que contenga el codigo del ajuste.

## Capacidades

- Clasificacion multiclase de imagenes médicas cerebrales en tres categorias: meningioma, glioma y tumor hipofisario.
- Extraccion de caracteristicas coherente con el backbone ViT-L/16 original (las caracteristicas usadas como entrada del cabezal se exponen como `enc:features`).
- Salidas de logits (`cls:logits`), probabilidades opcionales (`cls:probs`) e indice de etiqueta opcional (`cls:label`).
- Inferencia por lotes (entrada `images` con forma B x 3 x H x W).
- Verificacion de integridad del encoder externo mediante SHA-256 y commit fijado.
- No soporta tool calling, agentes, razonamiento multi-paso ni texto generativo.
- No se documentan capacidades multilingues ni de audio.

## Casos de uso

- Clasificacion de referencia en investigacion medica: como baseline reproducible para comparar nuevos modelos de clasificacion de tumores cerebrales, aprovechando su protocolo de validacion cruzada en cinco folds y su licencia Apache-2.0.
- Generacion de caracteristicas para modelos de segunda etapa: el encoder congelado expone `enc:features`, que pueden usarse para entrenar otros clasificadores o modelos de segmentacion sobre el mismo dataset.
- Validacion de pipelines de datos medicos: comprobar que un pipeline de carga, preprocesado y normalizacion de imagenes de resonancia produce resultados coherentes con los numeros publicados (balanced accuracy 0,867 en fold 5).
- Prototipado de herramientas docentes: demostrar en un entorno de formacion como se construye una sonda lineal sobre un ViT preentrenado para clasificacion medica.
- Auditoria de importancia de particiones: al venir acompanado de sus folds hermanos (el fold 1 es `tysirai/ViT-L-IN21k-Figshare`), permite estudiar la varianza entre particiones y detectar sesgos de validacion.
- Integracion en frameworks de modelos "hosted" de TysirAI: sirve como ejemplo de carga remota con verificacion de pesos y tolerancias de fidelidad definidas (atol 0,0001 en probabilidades, 0,001 en logits, 0 en etiquetas).
- No debe usarse, segun el propio autor, como sistema de apoyo al diagnostico clinico real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento que aparecen en la model card son los del fold 5 sobre el protocolo `brain/figshare-fold5@v1`:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,867 (intervalo 95%: 0,840 a 0,894, remuestreando cortes; un board que remuestrea pacientes enteros tendria un intervalo mas amplio) |
| Accuracy | 0,880 |
| Macro F1 | 0,865 |

No hay tabla comparativa con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no aloja los pesos del encoder y no se infiere tamano a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible. El ajuste de la sonda se realizo en una NVIDIA L4, pero no se documentan requisitos de despliegue.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga con la libreria `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold5@v1")`), que descarga el encoder desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en un commit fijado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 0,0 GB (solo contiene el cabezal lineal).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare-fold5 | Sonda lineal sobre ViT-L/16 congelado | No disponible | No aplica (imagen 224x224) | Balanced accuracy 0,867 en fold 5 | Apache-2.0 | Hugging Face, requiere encoder externo de timm |
| tysirai/ViT-L-IN21k-Figshare (fold 1) | Sonda lineal sobre ViT-L/16 congelado | No disponible | No aplica | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-L/16 preentrenado en ImageNet-21k y ajustado en ImageNet-1k | No disponible | No aplica | No disponible en esta ficha | Apache-2.0 | Hugging Face, timm |

El resto de sondas de la validacion cruzada (folds 2, 3 y 4) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; el autor indica explicitamente que no es para diagnostico. El ejemplo de software de la model card tampoco constituye un diagnostico.
- No debe evaluarse este modelo en otro fold de la validacion cruzada: fue entrenado con los datos de fold1 a fold4, por lo que cualquier metrica fuera de fold 5 estaria contaminada.
- El intervalo de confianza publicado (0,840 a 0,894) remuestrea cortes individuales, no pacientes enteros; un board que agrupe por paciente daria un intervalo mas amplio.
- El encoder no se aloja en el repositorio: la carga depende de que el commit fijado de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` siga disponible y de que su SHA-256 coincida.
- El ajuste de la sonda no registro un commit que contenga su codigo, lo que limita la reproducibilidad exacta.
- Sesgos conocidos: no se documentan. Al trabajar sobre un dataset concreto (Figshare Brain Tumor Classification) y con imagenes de una unica modalidad, se espera una generalizacion limitada a otros centros, escaneres o protocolos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en clasificacion; el modelo devuelve probabilidades que deben interpretarse con cautela.
- Restricciones de licencia: pesos y codigo Apache-2.0, pero los datos de entrenamiento estan sujetos a los terminos de acceso de ImageNet y a CC-BY-4.0 para Figshare; el uso comercial del modelo debe verificar esas condiciones.
- No se documentan requisitos de cuantizacion, idioma ni latencia, lo que dificulta su evaluacion para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold5
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Codigo original de ViT (Google Research): https://github.com/google-research/vision_transformer
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml
- Ejemplo de imagen y licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
- Modelo hermano (fold 1): https://huggingface.co/tysirai/ViT-L-IN21k-Figshare
- Dataset: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
