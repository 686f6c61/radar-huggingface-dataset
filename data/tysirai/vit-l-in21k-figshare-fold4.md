# tysirai/ViT-L-IN21k-Figshare-fold4

## Resumen

ViT-L-IN21k-Figshare-fold4 es un clasificador multiclase de imagenes medicas publicado por TysirAI bajo el identificador `tysirai/ViT-L-IN21k-Figshare-fold4`. La pieza central es un encoder Vision Transformer Large (ViT-L/16, parche de 16x16 y resolucion de 224x224) preentrenado en ImageNet-21k y afinado en ImageNet-1k, sobre el que se ha ajustado una cabeza lineal de regresion logistica para distinguir tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario. El encoder permanece congelado y solo se entrena la cabeza.

El modelo se distribuye como un paquete de inferencia "hosted" de la libreria `tysirai`, no como pesos completos: el repositorio contiene unicamente la cabeza lineal y el grafo carga los pesos del encoder desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en un commit fijado, verificando su SHA-256. Es uno de los cinco pliegues de una validacion cruzada sobre el dataset Figshare de tumores cerebrales (`tysirai/Figshare-Brain-Tumor-Cls@v1`), entrenado sin el pliegue 4 y evaluado en el.

Su relevancia es acotada pero util: demuestra un flujo reproducible de transferencia desde un ViT preentrenado a una tarea medica de tres clases, con metricas reportadas en el pliegue de test (balanced accuracy 0.926, accuracy 0.939, macro F1 0.925) y una interfaz de salida estandarizada (logits, probabilidades y etiqueta). El autor indica explicitamente que es para uso de investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) con cabeza lineal de regresion logistica |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; el encoder se carga externamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagenes segun el encoder ViT-L/16 a 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder cargado desde `timm` en commit fijado) |

## Arquitectura y entrenamiento

El encoder es un ViT-L/16 preentrenado en ImageNet-21k y afinado en ImageNet-1k, siguiendo el regimen de augreg descrito en Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers" (TMLR 2022), con codigo de `google-research/vision_transformer` y pesos de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`. El encoder se mantiene congelado durante el ajuste a la tarea medica.

Sobre las caracteristicas extraidas se entrena una cabeza de regresion logistica de scikit-learn con estandarizacion integrada en la cabeza y C = 0.001, hiperparametro seleccionado por balanced accuracy sobre 244 filas (10 % de los pacientes de los pliegues 1, 2, 3 y 5, semilla 0), y ajustada finalmente sobre las 2436 filas de esos cuatro pliegues. El pliegue 4 se reserva para evaluacion dentro del protocolo `brain/figshare-fold4@v1`. No se reporta uso de RLHF/DPO ni de tecnicas de decodificacion, por tratarse de un clasificador.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias de tumor cerebral: meningioma, glioma y tumor pituitario.
- Salida estructurada con logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Procesamiento por lotes: las salidas se declaran con dimension de batch B y C clases.
- Inferencia mediante la API de la libreria `tysirai`: `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold4@v1")` y llamada con `images=images`.
- Verificacion de integridad de los pesos externos mediante SHA-256 en el grafo de carga.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni procesamiento de audio.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: como linea base reproducible para comparar metodos de transferencia desde ViT preentrenados sobre el dataset Figshare, dado que las metricas del pliegue 4 y la receta de entrenamiento estan documentadas.
- Validacion de pipelines de inferencia medicos: integrar el modelo en un flujo de prueba para verificar que la carga de pesos externos, la verificacion SHA-256 y las salidas (logits, probabilidades, etiqueta) cumplen las tolerancias declaradas en el conjunto de fidelidad.
- Estudio de calibracion y umbrales: usar `cls:probs` para analizar el comportamiento probabilistico de una cabeza lineal sobre caracteristicas ViT congeladas en una tarea de tres clases.
- Prototipado de sistemas de triaje en investigacion: clasificar imagenes de RM en las tres categorias como paso exploratorio en estudios retrospectivos, siempre con revision humana y sin uso diagnostico.
- Comparacion de pliegues y robustez: al ser parte de una validacion cruzada de cinco pliegues (con `tysirai/ViT-L-IN21k-Figshare` como pliegue 1), permite analizar la varianza entre particiones de pacientes.
- Educacion y demostraciones tecnicas: ejemplo didactico de como empaquetar un encoder de `timm` y una cabeza de scikit-learn en un grafo de inferencia con contrato de entrada/salida bien definido.
- Auditoria de licencias y procedencia: servir como caso de estudio de trazabilidad de datos (ImageNet-21k/1k y Figshare CC-BY-4.0) y pesos (Apache-2.0) en modelos medicos publicados.

## Benchmarks y rendimiento

Metricas reportadas por el autor en el pliegue 4 (protocolo `brain/figshare-fold4@v1`):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0.926 (IC 95 %: 0.902 a 0.950, remuestreando cortes; con remuestreo por paciente el intervalo seria mas ancho) |
| Accuracy | 0.939 |
| Macro F1 | 0.925 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta verificado y el autor advierte de no inferir el tamano de los pesos a partir de el; los pesos del encoder se cargan desde `timm` en tiempo de ejecucion.
- GPU recomendadas: no disponibles. Al tratarse de un ViT-L/16 a 224x224, la inferencia por lotes pequenos es viable en GPU de gama consumer, pero no hay cifras confirmadas en la informacion proporcionada.
- Opciones de despliegue: libreria `tysirai` (`tysirai.load` con URI `hf://` y version `@v1`), con carga del encoder desde Hugging Face en un commit fijado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare-fold4 | Clasificacion de tumores cerebrales (3 clases) | no disponible (encoder ViT-L/16 externo) | Imagen 224x224 | Balanced accuracy 0.926 en pliegue 4 | Apache-2.0 | Hugging Face, via libreria `tysirai` |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | Clasificacion de imagenes naturales (ImageNet-1k) | no disponible | Imagen 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face (`timm`) |
| tysirai/ViT-L-IN21k-Figshare (fold 1) | Clasificacion de tumores cerebrales (3 clases) | no disponible | Imagen 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: el autor indica explicitamente que el modelo no es para diagnostico clinico.
- Fuga entre pliegues: es uno de los cinco pliegues de una validacion cruzada y fue entrenado con los pliegues 1, 2, 3 y 5; no debe evaluarse en otro pliegue distinto del 4.
- Intervalo de confianza optimista si se remuestrean cortes en lugar de pacientes: el propio autor advierte que un remuestreo por paciente daria un intervalo mas ancho.
- Dependencia de pesos externos: el encoder no se aloja en el repositorio y se carga desde `timm` en un commit fijado; cualquier cambio de disponibilidad o de ese repositorio afecta a la reproducibilidad, aunque se verifica el SHA-256.
- Recuento de parametros no verificado: no debe utilizarse para estimar requisitos de memoria o despliegue.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, con las consecuencias propias del ambito medico.
- Sesgos conocidos: no disponibles; dependen del dataset Figshare y de los datos de preentrenamiento (ImageNet), que no representan necesariamente la distribucion clinica objetivo.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0; los datos de entrenamiento estan sujetos a los terminos de acceso de ImageNet y a CC-BY-4.0 (Figshare), lo que puede condicionar la redistribucion de derivados.
- Idiomas: no aplica; el modelo no procesa texto.
- Sin pipeline declarado en Hugging Face ni resultados de benchmarks comparativos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold4
- Encoder externo: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Codigo original: https://github.com/google-research/vision_transformer
- Paper: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card; sin URL directa en la informacion disponible)
- Modelo del pliegue 1: tysirai/ViT-L-IN21k-Figshare (referenciado en la model card; sin URL directa en la informacion disponible)
