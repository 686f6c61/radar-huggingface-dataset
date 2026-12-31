# tysirai/DINOv2-ViT-L-Figshare-fold5

## Resumen

DINOv2-ViT-L-Figshare-fold5 es una sonda lineal (linear probe) de clasificacion multiclase de imagenes medicas de resonancia magnetica cerebral, publicada por TysirAI sobre el encoder congelado DINOv2 ViT-L/14 (vit_large_patch14_dinov2.lvd142m de timm). El modelo clasifica cada corte en tres clases de tumor: meningioma, glioma y tumor pituitario.

Tecnicamente no es un modelo entrenado de extremo a extremo: el encoder DINOv2 (ViT-Large, patch 14, preentrenado sobre LVD-142M) permanece congelado y no se aloja en este repositorio, mientras que la carpeta del modelo contiene unicamente la cabeza lineal (regresion logistica de scikit-learn con estandarizacion integrada). Esta sonda corresponde al pliegue 5 de una validacion cruzada de cinco pliegues y se entreno con las divisiones fold1 a fold4 del dataset tysirai/Figshare-Brain-Tumor-Cls@v1 (2.421 filas).

Su relevancia es acotada pero clara: sirve como referencia reproducible de evaluacion de caracteristicas visuales autosupervisadas en tareas de clasificacion medica, con metricas publicadas en el pliegue de test (balanced accuracy 0,871, accuracy 0,883, macro F1 0,870) y con un aviso explicito del autor de uso exclusivamente en investigacion, no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large/14 (DINOv2, encoder congelado) + cabeza lineal de regresion logistica (scikit-learn) multiclase de 3 clases |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el repo pesa 0,0 GB porque las weights del encoder no se alojan aqui) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; no se especifica resolucion en la informacion disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: tarea de clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo y weights); datos de entrenamiento: no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (solo la cabeza lineal; encoder cargado en tiempo de ejecucion desde timm/vit_large_patch14_dinov2.lvd142m en un commit fijado) |

## Arquitectura y entrenamiento

La arquitectura es un backbone ViT-Large de DINOv2 (Oquab et al., TMLR 2024) con patch de 14 pixeles, usado como extractor de caracteristicas congeladas (slot de salida enc:features). Sobre esas caracteristicas se ajusta una regresion logistica de scikit-learn con estandarizacion integrada en la cabeza (la estandarizacion se pliega dentro de los pesos de la cabeza). Es un enfoque de linear probing puro, sin fine-tuning del encoder.

Datos de entrenamiento: 2.421 filas procedentes de las divisiones fold1, fold2, fold3 y fold4 del dataset tysirai/Figshare-Brain-Tumor-Cls@v1 (datos originales en Figshare con licencia CC-BY-4.0). El preentrenamiento del encoder proviene de LVD-142M (imagenes naturales). La seleccion del hiperparametro C se hizo con balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (256 filas; balanced accuracy 0,9631), eligiendo C = 0,01 de la rejilla {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10}, semilla 0 y max_iter = 1000. El ajuste se ejecuto bajo la receta probe/1 con hardware NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se empleo RLHF ni DPO (no aplica en clasificacion supervisada). Las weights del encoder se verifican por SHA-256 contra el commit fijado de timm.

## Capacidades

- Clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres clases: meningioma, glioma y tumor pituitario.
- Salida de logits (cls:logits), probabilidades opcionales (cls:probs) e indice de etiqueta opcional (cls:label).
- Inferencia por lotes (tensor de entrada B x 3 x H x W en RGB).
- Reutilizacion de las caracteristicas del encoder DINOv2 (enc:features) para otras sondas lineales o tareas de recuperacion y analisis.
- Soporte de tool calling / function calling: no aplicable (modelo de vision, no de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Capacidades multilingues: no aplicable.
- Salida con niveles de fidelidad numerica declarados frente a un conjunto de fidelidad (atol/rtol para probs, logits y label).

## Casos de uso

- Investigacion de learning con sondas lineales: evaluar la calidad de las caracteristicas autosupervisadas de DINOv2 ViT-L en una tarea medica concreta usando este pliegue como un punto de la validacion cruzada.
- Reproduccion de resultados de figshare-brain-tumor: este modelo reproduce la metrica del pliegue 5 (balanced accuracy 0,871) cuando se evalua sobre los datos exactos de ese pliegue.
- Comprension de pipelines de vision medica: sirve como plantilla de un flujo encoder congelado + cabeza lineal, con receta y configuracion publicadas para inspeccionar y adaptar.
- Extraccion de features para analisis posteriores: el slot enc:features permite obtener embeddings de cortes de TC/RMN para clustering, estudio de representaciones o entrenamiento de clasificadores auxiliares.
- Validacion de protocolos de evaluacion con particiones por paciente: el diseno agrupa por paciente en la seleccion de hiperparametros, lo que lo convierte en ejemplo de como evitar fuga de pacientes en datos clinicos.
- Prototipado docente o de benchmark: ejemplo minimo de carga e inferencia mediante la libreria tysirai y verificacion de fidelidad numerica en despliegues propios.
- Pruebas de integracion de despliegue: por su tamano minimo de carpeta (solo cabeza lineal) y la carga externa fijada del encoder, es util para probar la canalizacion de pesos externos verificados por SHA-256.

## Benchmarks y rendimiento

Metricas publicadas por el autor en el pliegue de test (fold 5, protocolo brain/figshare-fold5@v1):

| Metrica | Valor | Intervalo / notas |
|---|---|---|
| Balanced accuracy | 0,871 | IC 95 %: 0,844 - 0,897 (remuestreo por cortes; con remuestreo por pacientes el intervalo seria mas ancho) |
| Accuracy | 0,883 | no disponible intervalo |
| Macro F1 | 0,870 | no disponible intervalo |
| Balanced accuracy del holdout interno (seleccion de C) | 0,9631 | 256 filas, 10 % de los datos de entrenamiento |

No se han publicado resultados de benchmarks externos (por ejemplo, comparaciones con otros modelos de la misma categoria) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El encoder ViT-L/14 se carga desde timm y no se aloja en el repo; las estimaciones dependerian del tamano del encoder y del tamano de lote, que no se especifican.
- GPU recomendadas: el ajuste de la sonda se realizo en NVIDIA L4; el repositorio no indica recomendaciones de inferencia.
- Cabeza lineal: al ser una regresion logistica de 3 clases sobre caracteristicas, el coste adicional es minimo y puede ejecutarse en CPU.
- Opciones de despliegue: via la libreria tysirai (model = tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold5@v1")), con carga encadenada de pesos externos desde huggingface.co/timm/vit_large_patch14_dinov2.lvd142m en un commit fijado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2-ViT-L-Figshare-fold5 (este) | no disponible (cabeza lineal; encoder ViT-L/14 externo) | imagen (ViT-L/14) | BA 0,871 en fold 5 | Apache-2.0 (codigo y weights); datos CC-BY-4.0 no publicos | Hugging Face y libreria tysirai |
| tysirai/DINOv2-ViT-L-Figshare (fold 1) | idem | idem | no disponible en esta informacion | Apache-2.0 | Hugging Face |
| timm/vit_large_patch14_dinov2.lvd142m | no disponible en esta informacion | patch 14, preentrenado en LVD-142M | no aplica (encoder sin cabeza) | Apache-2.0 | Hugging Face (timm) |
| Otras sondas lineales sobre DINOv2 | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos con modelos medicos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: el autor indica explicitamente que no es apto para diagnostico; el ejemplo de la model card es software y no un diagnostico.
- Partida de validacion criticada: este modelo se entreno con fold1, fold2, fold3 y fold4; no debe evaluarse en otro pliegue distinto del 5, porque se ha entrenado sobre ellos.
- Intervalo de confianza optimista: el IC 95 % de 0,844 a 0,897 se calculo remuestreando cortes; remuestrear pacientes completos produce intervalos mas anchos.
- Clasificacion unicamente de tres clases (meningioma, glioma, tumor pituitario); no cubre otras patologias ni decisiones terapeuticas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no aplica como tal (es un clasificador), pero si existe riesgo de falsos positivos y negativos en grados que el autor no reporta.
- La carpeta del modelo contiene solo la cabeza lineal; la carga del encoder depende de timm en un commit y SHA-256 concretos, por lo que sin acceso a timm o a esa revision el modelo no funciona.
- Dependencia de la libreria tysirai para el formato de grafo y entrada/salida; la integracion con otros ecosistemas (por ejemplo, transformers) no se documenta.
- El fit no registro un commit que contenga el codigo exacto con el que se ejecuto, segun la propia model card.
- Licencias de datos: los datos de entrenamiento no son publicos y proceden de Figshare con CC-BY-4.0; verificacion de terminos para derivados recomendada para uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold5
- Paper de DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Pesos originales del encoder (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Commit del encoder: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml
- Ejemplo de inferencia (imagen de muestra): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Licencias del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
