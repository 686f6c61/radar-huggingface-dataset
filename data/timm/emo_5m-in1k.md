# timm/emo_5m.in1k

## Resumen

EMO 5M (emo_5m.in1k) es un modelo de clasificacion de imagenes de pequeno tamano (5,13 millones de parametros) desarrollado por los autores del paper "Rethinking Mobile Block for Efficient Attention-based Models" (Zhang et al., ICCV 2023) y distribuido en formato compatible con la libreria `timm` de Ross Wightman. El modelo esta entrenado sobre ImageNet-1k y su objetivo es ofrecer un equilibrio eficiente entre precision y coste computacional para tareas de vision en dispositivos con recursos limitados.

La arquitectura EMO se basa en bloques iRMB (Inverted Residual Mobile Block), que combinan convolucion depthwise y atencion de ventana dentro de un mismo bloque residual invertido. Esta hibridacion permite capturar dependencias locales y globales con un coste muy reducido: 0,9 GMACs y 10,7 millones de activaciones para entradas de 224x224 pixeles.

El modelo es relevante para quienes necesitan un clasificador o extractor de caracteristicas ultraligero, con buen rendimiento dentro de su rango de parametros (78,42 % Top-1 en ImageNet-1k) y facilidad de integracion en pipelines existentes de `timm`. Su licencia no esta definida por el repositorio original, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMO con bloques iRMB (Inverted Residual Mobile Block: depthwise conv + window attention) |
| Parametros totales | 5.130.144 (5,13 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion INT8/FP16 posible via herramientas externas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | unknown (el repositorio upstream no declara licencia) |
| Formato de pesos | safetensors |
| GMACs | 0,9 |
| Activaciones | 10,7 M |
| Tamano de imagen de entrada | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |
| Numero de clases | 1000 (ImageNet-1k) |
| Features de salida (embedding) | 288 |

## Arquitectura y entrenamiento

EMO es una red neuronal convolucional hibrida con atencion. Cada bloque iRMB sigue el esquema de un residual invertido: expansion de canales, convolucion depthwise y atencion de ventana, todo ello integrado en una unica unidad. Esta combinacion reduce el coste frente a transformers de vision puros y mejora la capacidad de modelado respecto a CNN moviles clasicas. El modelo produce mapas de caracteristicas multiescala con formas 48x56x56, 72x28x28, 160x14x14 y 288x7x7 para entradas de 224x224.

El entrenamiento se realizo sobre ImageNet-1k por los autores del paper original. El checkpoint oficial fue convertido al formato de state-dict de `timm` por el equipo de PyTorch Image Models. No se dispone de informacion detallada en la model card sobre numero de tokens, composicion del dataset mas alla de ImageNet-1k, ni sobre tecnicas de ajuste fino adicionales (RLHF, DPO u otras no aplican en clasificacion de imagenes).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Extraccion de embeddings de imagen (vector de 288 dimensiones tras pooling).
- Extraccion de mapas de caracteristicas multiescala con `features_only=True` (util para deteccion, segmentacion o tareas densas).
- Inferencia en modo evaluacion con transformaciones estandar resueltas por `timm.data`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): con 5,13 M de parametros y 0,9 GMACs, el modelo puede ejecutarse en Raspberry Pi, moviles o microcontroladores con aceleracion NPU para tareas de etiquetado en tiempo real.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes subidas por usuarios para descartar categorias no permitidas antes de un analisis mas profundo con modelos mayores.
- Extraccion de caracteristicas para busqueda por similitud: usar el embedding de 288 dimensiones para indexar imagenes en un motor vectorial (FAISS, Milvus) y habilitar busqueda visual en catalogos.
- Preentrenamiento y fine-tuning en dominios especificos: servir como backbone ligero para clasificacion medica, industrial o agricola con datasets propios, ajustando solo la cabeza de clasificacion.
- Backbone en pipelines de deteccion o segmentacion: emplear los mapas multiescala (56x56 a 7x7) en arquitecturas tipo FPN para tareas densas con presupuesto computacional ajustado.
- Prototipado rapido en investigacion: integrar en cuadernos de `timm` para comparativas de eficiencia sin necesidad de GPU dedicada, gracias a su baja huella de memoria.
- Clasificacion en dispositivos IoT con bateria: por su bajo consumo energetico derivado de la convolucion depthwise y la atencion de ventana, es adecuado para sensores con vision embebida.

## Benchmarks y rendimiento

Resultados de validacion en ImageNet-1k reportados en la model card (interpolacion bicubica, `crop_pct=0.875`):

| Modelo | Parametros (M) | Imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| **emo_5m.in1k** | **5,11** | **224** | **78,422** | **93,970** |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequenos; menos de 500 MB en FP16.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una NVIDIA T4, RTX 3060 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos 10 anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `timm` + PyTorch, exportacion a ONNX, TorchScript, TensorRT, OpenVINO y TFLite mediante conversion. No es compatible de forma nativa con vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por su tamano (0,9 GMACs) se espera latencia de milisegundos en GPU modernas para lotes pequenos, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| emo_5m.in1k | 5,13 | 224x224 | 78,422 | unknown | Hugging Face (timm) |
| emo_6m.in1k | 6,17 | 224x224 | 78,984 | unknown | Hugging Face (timm) |
| emo2_5m.in1k | 5,13 | 224x224 | 79,442 | unknown | Hugging Face (timm) |
| emo2_5m.dist_in1k | 5,13 | 224x224 | 80,852 | unknown | Hugging Face (timm) |
| emo_2m.in1k | 2,38 | 224x224 | 75,122 | unknown | Hugging Face (timm) |

Dentro de la propia familia EMO, la version emo2_5m mejora en aproximadamente 1 punto Top-1 respecto a emo_5m con el mismo numero de parametros, y la variante destilada (dist_in1k) anade otro punto adicional. La version a 512 px alcanza 82,92 % Top-1 a costa de mayor coste computacional.

## Limitaciones y advertencias

- Licencia no definida: el repositorio upstream no declara licencia, lo que impide asumir permisos de uso comercial. Es imprescindible contactar con los autores antes de desplegarlo en produccion.
- Entrenado exclusivamente en ImageNet-1k: puede presentar sesgos hacia las 1000 clases de ese dataset y degradarse en dominios alejados (imagenes medicas, satelitales, industriales).
- Riesgo de clasificacion erronea en clases visualmente similares o en imagenes con oclusion, baja resolucion o condiciones de iluminacion adversas.
- Entrada fija de 224x224 en la variante estandar: objetos muy pequenos pueden perderse; existe una variante a 512 px (emo2_5m_512.dist_in1k) para mitigarlo.
- Sin capacidades linguisticas ni multimodales: no procesa texto, audio ni video.
- Sin datos publicos de robustez frente a adversarial examples ni de calibracion de probabilidades.
- No se han publicado resultados de benchmarks fuera de ImageNet-1k en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/timm/emo_5m.in1k
- Repositorio original EMO: https://github.com/zhangzjn/EMO
- Paper: https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Modelos relacionados: https://huggingface.co/timm/emo_1m.in1k, https://huggingface.co/timm/emo_2m.in1k, https://huggingface.co/timm/emo_6m.in1k, https://huggingface.co/timm/emo2_5m.in1k, https://huggingface.co/timm/emo2_5m.dist_in1k, https://huggingface.co/timm/emo2_5m_512.dist_in1k
