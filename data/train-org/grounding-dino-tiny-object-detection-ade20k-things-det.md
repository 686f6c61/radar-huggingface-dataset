# train-org/grounding-dino-tiny-object-detection-ade20k-things-det

## Resumen

`grounding-dino-tiny-object-detection-ade20k-things-det` es un ajuste fino (fine-tuning) de `IDEA-Research/grounding-dino-tiny`, un detector de objetos de codigo abierto basado en la arquitectura Grounding DINO, orientado a deteccion de objetos zero-shot con prompts de texto. Lo publica el usuario `train-org` en Hugging Face y esta pensado para la tarea `zero-shot-object-detection` dentro de la libreria `transformers`.

El modelo parte del checkpoint tiny de Grounding DINO (172.250.626 parametros en pesos completos, repo de 0,7 GB) y se ha entrenado con Hugging Face Jobs sobre hardware `a10g-small` durante 1200 pasos, con un learning rate de 1e-4, batch de 4 y scheduler coseno. El nombre sugiere un ajuste sobre datos derivados de ADE20K y THINGS, aunque la model card no detalla la composicion del dataset ("unknown dataset").

Su relevancia practica es limitada pero concreta: es un ejemplo reproducible de fine-tuning ligero de un detector zero-shot para dominios o taxonomias especificas, con metricas de evaluacion publicadas (mAP50-95 de 0,4448 y mAP50 de 0,5866 en el conjunto de validacion). No es un modelo de proposito general ni un LLM: es un detector de imagenes con condicionamiento textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grounding DINO (detector abierto basado en transformer con fusion texto-imagen) |
| Parametros totales | 172.250.626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica ventana de texto como en LLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Grounding DINO en su variante tiny: un backbone de extraccion de caracteristicas visuales combinado con un codificador de texto y un decoder transformer que predice cajas delimitadoras y etiquetas condicionadas por un prompt textual. Esta diseno permite deteccion zero-shot: el usuario pasa una frase con las categorias deseadas y el modelo localiza las instancias correspondientes sin reentrenamiento por clase.

El ajuste fino se realizo con Hugging Face Jobs en hardware `a10g-small`, con los siguientes hiperparametros: learning rate 0,0001, `train_batch_size` 4, `eval_batch_size` 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 0,1 de warmup y 1200 pasos de entrenamiento. El dataset de entrenamiento no se especifica en la model card ("unknown dataset"). El nombre del modelo apunta a datos de ADE20K y THINGS, pero no hay confirmacion en la documentacion. Las versiones de framework empleadas fueron Transformers 5.27.1, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Deteccion de objetos zero-shot condicionada por prompts de texto (pipeline `zero-shot-object-detection`).
- Localizacion de instancias con cajas delimitadoras y puntuaciones de confianza por categoria.
- Adaptacion a taxonomias personalizadas mediante el prompt textual, sin reentrenamiento por clase.
- Integracion nativa con la libreria `transformers` y compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad multilingue: no disponible (no se documenta comportamiento con prompts en distintos idiomas).
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (es un modelo de vision, no un LLM).
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Anotacion automatica de imagenes en pipelines de etiquetado: el modelo puede generar cajas y etiquetas preliminares para un conjunto de imagenes a partir de una lista de categorias en texto, reduciendo el trabajo manual de revision posterior.
- Deteccion de categorias especificas en dominios acotados: al estar ajustado sobre un dataset concreto (posiblemente ADE20K/THINGS), es adecuado para escenas y taxonomias cercanas a ese dominio, donde el modelo base generico rinde peor.
- Prototipado rapido de sistemas de vision: permite validar en horas si un enfoque zero-shot con prompts textuales cubre las necesidades de un producto antes de invertir en un detector supervisado a medida.
- Filtrado y moderacion de imagenes: con prompts adecuados puede localizar objetos o elementos concretos en imagenes subidas por usuarios para aplicar reglas de contenido.
- Analisis de inventario o escenas interiores: util en aplicaciones de retail o domotica donde las clases relevantes coinciden con las de datasets como ADE20K.
- Investigacion en deteccion abierta: sirve como punto de partida reproducible (hiperparametros y metricas publicados) para comparar estrategias de fine-tuning de Grounding DINO tiny.
- Generacion de datasets sinteticos etiquetados: combinado con pipelines de aumento de datos, puede preetiquetar grandes volumenes de imagenes antes de un entrenamiento supervisado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 9,7834 |
| mAP50-95 | 0,4448 |
| mAP50 | 0,5866 |
| mAP75 | 0,4963 |

Evolucion durante el entrenamiento (seleccion de pasos):

| Paso | Epoch | Validation Loss | mAP50-95 | mAP50 | mAP75 |
|---|---|---|---|---|---|
| 200 | 0,1548 | 11,1263 | 0,3864 | 0,5067 | 0,4319 |
| 400 | 0,3096 | 10,4338 | 0,4044 | 0,5349 | 0,4517 |
| 600 | 0,4644 | 10,2073 | 0,4320 | 0,5703 | 0,4809 |
| 800 | 0,6192 | 9,9523 | 0,4365 | 0,5770 | 0,4839 |
| 1000 | 0,7740 | 9,8225 | 0,4434 | 0,5847 | 0,4935 |
| 1200 | 0,9288 | 9,7834 | 0,4448 | 0,5866 | 0,4963 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa unos 0,7 GB en safetensors (172 millones de parametros en fp32 rondarian 0,69 GB), por lo que la inferencia en fp32 requiere aproximadamente 1,5-2 GB de VRAM incluyendo activaciones y buffers; en fp16/bf16 baja a alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es mas que suficiente; tambien cabe en GPUs de datacenter como A10G, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; incluso podria ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-object-detection`), endpoints de Hugging Face (`endpoints_compatible`), y exportacion a ONNX o TensorRT si se necesita optimizacion (no documentada en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se realizo en `a10g-small`, lo que sugiere que la inferencia en esa clase de GPU es comoda, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grounding-dino-tiny-object-detection-ade20k-things-det | 172,25 M | Imagen + prompt textual (longitud no especificada) | mAP50-95 0,4448; mAP50 0,5866 (validacion propia) | Apache 2.0 | Hugging Face (`train-org`) |
| IDEA-Research/grounding-dino-tiny (base) | ~172 M | Imagen + prompt textual | No disponible en esta ficha; referencia de partida del ajuste | Apache 2.0 | Hugging Face |
| IDEA-Research/grounding-dino-base | Mayor que tiny (no disponible en esta informacion) | Imagen + prompt textual | No disponible en esta informacion | Apache 2.0 | Hugging Face |
| OWL-ViT (familia) | No disponible en esta informacion | Imagen + prompt textual | No disponible en esta informacion | Apache 2.0 (segun version) | Hugging Face |

La comparativa se limita a la familia Grounding DINO porque no se han proporcionado datos de benchmarks de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "unknown dataset", por lo que no se puede garantizar el dominio de aplicacion ni la ausencia de sesgos de los datos.
- Riesgo de alucinacion en deteccion: como detector zero-shot, puede producir cajas con etiquetas incorrectas o falsos positivos cuando el prompt incluye categorias ausentes en la imagen; conviene aplicar umbrales de confianza y revision humana.
- Rendimiento modesto: mAP50-95 de 0,4448 indica margen de mejora; no es adecuado para aplicaciones de alta precision sin validacion en el dominio objetivo.
- Limitaciones de idioma: no se documenta el comportamiento con prompts en castellano u otros idiomas; el modelo base Grounding DINO se entrena principalmente con texto en ingles, por lo que los prompts en castellano pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia de `IDEA-Research/grounding-dino-tiny` y de los datasets empleados.
- Modelo de nicho con muy poca traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- Sin garantias de calibracion: no se publican curvas de precision-recall ni umbrales recomendados; el ajuste de umbrales queda a cargo del usuario.
- Sin soporte documentado de cuantizacion: no hay variantes GGUF, ONNX ni int8 publicadas, lo que limita el despliegue en entornos con restricciones de memoria muy estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/train-org/grounding-dino-tiny-object-detection-ade20k-things-det
- Modelo base: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Repositorio Grounding DINO (referencia del modelo base): no disponible en la informacion proporcionada
- Paper de Grounding DINO: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
