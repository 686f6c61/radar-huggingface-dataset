# zhihuanglab/iSight-slide

## Resumen

iSight-slide es el modelo de nivel de imagen del sistema iSight, desarrollado por el laboratorio de Zhi Huang (zhihuanglab, Penn Medicine) para la evaluacion automatizada de imagenes de inmunohistoquimica (IHC) y patrones de tincion proteica. El modelo resuelve un problema concreto de patologia computacional: predecir simultaneamente localizacion, intensidad y cantidad de tincion a partir de una imagen completa de tejido, ademas de cabezas auxiliares de tipo de tejido y malignidad.

Tecnicamente se apoya en un codificador CLIP ViT-L/14-336 aplicado sobre todos los parches de tejido de 336 px de la imagen. La innovacion principal es un modulo de atencion con compuerta que puntua cada posicion de token y aplica softmax entre parches en esa posicion, de modo que el pooling es por token y no por parche; la representacion final es la media sobre tokens. Se anaden dos senales de condicionamiento: una rama de texto que codifica la consulta (tejido, diagnostico, gen) y un embedding de 39 tipos celulares.

El checkpoint (version `v3_all_tokens`) se distribuye junto con el codigo de entrenamiento e inferencia, tiene un tamano de repositorio de 6,9 GB y una licencia academica restringida a investigacion no comercial. Es relevante para investigadores que necesiten evaluar tinciones IHC a escala sobre el dataset HPA10M sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14-336 como codificador de parches, atencion con compuerta sobre todos los tokens (pooling por token), condicionamiento por texto y embedding de tipo celular, cabezas lineales multi-tarea |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen completa con parches de 336 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la rama de texto codifica consultas; no se especifican idiomas) |
| Licencia | PENN Academic Software License (uso exclusivo en investigacion no comercial) |
| Formato de pesos | `.pth` (state dict de PyTorch) |

## Arquitectura y entrenamiento

El modelo procesa todos los parches de tejido de 336 px de una imagen IHC mediante un codificador CLIP ViT-L/14-336. Cada parche aporta sus 576 tokens ViT; un modulo de atencion con compuerta puntua cada posicion de token y aplica softmax entre parches en esa misma posicion, lo que produce un pooling por token en lugar de por parche. La representacion agrupada es la media sobre tokens. Sobre ella se anaden dos senales de condicionamiento: una rama de texto que codifica la consulta (tejido, diagnostico o gen), aplicada con dropout durante el entrenamiento y desactivada en inferencia, y un embedding de 39 tipos celulares. Las cabezas lineales generan las salidas de las tareas.

El entrenamiento se realiza sobre el dataset HPA10M (nirschl-lab/hpa10m), con mascaras de tejido en formato RLE y una estrategia de multiple instance learning (MIL) a nivel de imagen. El codigo soporta entrenamiento distribuido (DDP) y reanudable. La configuracion liberada usa `batch_size = 1`. Ademas de las tres tareas de tincion, el checkpoint incluye dos cabezas auxiliares usadas como supervision adicional: tipo de tejido (58 clases) y malignidad (2 clases). No se especifican en la informacion disponible el numero de tokens de entrenamiento ni si se aplico RLHF/DPO.

## Capacidades

- Prediccion multi-tarea simultanea sobre imagenes IHC: localizacion de tincion (4 clases: none, cytoplasmic/membranous, nuclear, cytoplasmic/membranous+nuclear), intensidad (4 clases: negative, weak, moderate, strong) y cantidad (4 clases: none, <25%, 25%-75%, >75%).
- Clasificacion auxiliar de tipo de tejido (58 clases) y malignidad (2 clases), reportadas por `code/scripts/inference.py`.
- Condicionamiento por consulta textual (tejido, diagnostico, gen) mediante rama de texto, desactivada en inferencia.
- Condicionamiento por tipo celular mediante embedding de 39 vias.
- Procesamiento de imagen completa mediante MIL con mascaras de tejido.
- No soporta tool calling, function calling, agentes ni generacion de texto: es un modelo discriminativo de vision para patologia.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion a gran escala de tinciones IHC en cohortes de investigacion: el modelo predice localizacion, intensidad y cantidad de tincion por imagen, lo que permite procesar lotes de laminas del dataset HPA10M sin anotacion manual.
- Control de calidad de laboratorio: comparar la intensidad y cantidad de tincion predichas frente a las esperadas para detectar laminas mal procesadas o reactivos degradados.
- Seleccion de casos para revision patologica: usar la cabeza auxiliar de malignidad como filtro previo para priorizar imagenes que requieren inspeccion experta.
- Analisis de patrones subcelulares: la clasificacion de localizacion (citoplasmatica/membranosa frente a nuclear) permite agrupar imagenes por compartimento de tincion en estudios de expresion proteica.
- Investigacion en biologia del tejido: la cabeza de tipo de tejido (58 clases) facilita estratificar cohortes por origen histologico antes de analisis downstream.
- Integracion en pipelines de patologia computacional: el codigo de inferencia (`scripts/inference.py`) y el checkpoint permiten incorporar el modelo como etapa de evaluacion de imagen completa dentro de flujos de analisis existentes.
- Reproducibilidad de experimentos: al liberarse codigo de entrenamiento, configuracion y pesos, se puede reentrenar o ajustar el modelo sobre subconjuntos de HPA10M para validar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 6,9 GB, lo que incluye checkpoint y codigo; el checkpoint es un state dict de PyTorch sin cuantizacion publicada.
- GPU recomendadas: no especificadas por el autor. Por la arquitectura (ViT-L/14-336 sobre todos los parches de una imagen completa), se requiere una GPU con memoria suficiente para procesar muchos parches de 336 px y sus 576 tokens cada uno.
- Cabe en GPU de consumo: no disponible; depende del numero de parches por imagen y del lote, no documentado.
- Opciones de despliegue: ejecucion mediante el codigo del repositorio (`code/scripts/inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de evaluacion IHC a nivel de imagen ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia PENN Academic Software License: uso exclusivo en investigacion no comercial. Cualquier uso comercial requiere autorizacion expresa.
- Modelo discriminativo de vision: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- La rama de texto se desactiva en inferencia, por lo que el condicionamiento textual no influye en las predicciones finales.
- Entrenado sobre HPA10M; el rendimiento fuera de esa distribucion (otros tejidos, tinciones o escaneres) no esta documentado.
- Configuracion de entrenamiento con `batch_size = 1`, lo que puede afectar a la reproducibilidad y a la estabilidad del reentrenamiento.
- Riesgo de sesgo por desbalance de clases en las tareas de tincion y en la cabeza de tipo de tejido (58 clases); no se publican metricas por clase.
- No se documentan sesgos conocidos, tasas de alucinacion (no aplica en sentido generativo) ni limitaciones de idioma.
- Requiere variables de entorno y datos externos (HPA10M, mascaras RLE, metadatos) para entrenamiento e inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhihuanglab/iSight-slide
- Repositorio de codigo: https://github.com/zhihuanglab/iSight
- Dataset de entrenamiento: https://huggingface.co/datasets/nirschl-lab/hpa10m
- Modelo complementario (tincion por celula): https://huggingface.co/zhihuanglab/iSight-cell
- Modelo complementario (seleccion de celula diana): https://huggingface.co/zhihuanglab/iSight-target
- Licencia: https://huggingface.co/zhihuanglab/iSight-slide/blob/main/LICENSE
- Contacto: zhi.huang@pennmedicine.upenn.edu
