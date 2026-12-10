# syssec-utd/pylingual-shared-mlm-v3

## Resumen

pylingual-shared-mlm-v3 es un modelo de lenguaje enmascarado (MLM) de tipo RoBERTa desarrollado por el grupo syssec-utd, vinculado a un estudio academico sobre arquitecturas de backbone compartido con adaptadores LoRA por version. El modelo actua como backbone universal para PyLingual, una herramienta de descompilacion de bytecode de Python, y ha sido entrenado sobre codigo fuente de Python 3.6 a 3.15, lo que le permite operar como base comun para todas las versiones del lenguaje sin necesidad de un modelo independiente por version.

La relevancia del modelo es fundamentalmente metodologica: sirve como pieza central de un experimento que evalua si un unico backbone puede cubrir multiples versiones de un lenguaje mediante adaptadores de bajo rango, en lugar de entrenar un modelo separado para cada version. Con 109.506.864 parametros, se trata de un modelo de escala media, adecuado para tareas de representacion de codigo y clasificacion de tokens sobre bytecode y codigo fuente.

La informacion publica disponible es limitada: la model card describe el proceso de entrenamiento y la procedencia de los datos, pero no detalla la arquitectura interna mas alla de la etiqueta roberta, ni ofrece resultados de evaluacion, idiomas soportados o condiciones de licencia mas alla de "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, MLM) |
| Parametros totales | 109.506.864 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RoBERTa, un encoder transformer entrenado con objetivo de modelado de lenguaje enmascarado (MLM). Se inicializa desde cero (Initialization: None en la model card), es decir, no parte de un checkpoint preentrenado previo, y se entrena durante 2 epocas con batch global de 28 (28 x 1 acumulacion x 1 GPU), learning rate 5e-05, weight decay 0, precision FP32 y semilla 20261020.

Los datos de entrenamiento provienen del dataset syssec-utd/pylingual-shared-encoded-v3, en su particion universal/segmentation, revision 11616fd4db16c5c567c189210702da68b0deb7cb. El corpus contiene 150.000 ficheros fuente y 4.660.343 filas codificadas, con un tokenizer cuyo fichero tokenizer.json tiene sha256 61c4f9cd711448c6f71db41e93b6cbbe9fc3d0c994f3d427b0faecfd02e954df. El entrenamiento cubre codigo fuente de Python 3.6 a 3.15. El repositorio incluye un directorio last-checkpoint/ con el checkpoint reanudable mas reciente del Trainer, mientras que la raiz del repo contiene el modelo final. El fichero run/provenance.json registra todos los argumentos de entrenamiento y el manifiesto completo de datos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con un modelo MLM de representacion.

## Capacidades

- Modelado de lenguaje enmascarado (MLM) sobre codigo fuente de Python y representaciones de bytecode.
- Generacion de representaciones contextuales de tokens, util para clasificacion, etiquetado y tareas de descompilacion asistida.
- Cobertura transversal de versiones de Python 3.6 a 3.15 como backbone universal.
- Base para adaptadores LoRA especificos por version dentro del estudio shared-backbone.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en Python.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Descompilacion de bytecode Python: el modelo actua como backbone de representacion para PyLingual, permitiendo mapear instrucciones de bytecode a construcciones de codigo fuente en versiones de Python 3.6 a 3.15 con un unico modelo base.
- Investigacion en adaptadores por version: sirve como sustrato comun sobre el que entrenar y comparar adaptadores LoRA especificos de cada version de Python, reduciendo el coste frente a mantener un modelo completo por version.
- Analisis estatico de codigo: las representaciones contextuales del modelo pueden alimentar clasificadores de patrones, deteccion de construcciones obsoletas o etiquetado de fragmentos de codigo.
- Extraccion de caracteristicas para pipelines de seguridad: al proceder del grupo syssec-utd y estar orientado a analisis de bytecode, puede integrarse en herramientas de analisis de malware o auditoria de codigo Python.
- Clasificacion de tokens y secuencias: tareas de etiquetado a nivel de token sobre codigo fuente, como identificacion de tipos, variables o limites de funciones.
- Reproducibilidad de experimentos academicos: el repositorio incluye provenance.json y un checkpoint reanudable, lo que facilita replicar el entrenamiento y auditar la procedencia de los datos en entornos de investigacion.
- Base para fine-tuning downstream: punto de partida para tareas especificas sobre codigo Python que requieran un encoder preentrenado en el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 109,5 millones de parametros en FP32, el modelo ocupa aproximadamente 438 MB de pesos; en FP16 unos 219 MB. La VRAM total dependera del tamano de batch y de la longitud de secuencia, no disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP32 con batches pequenos; GPU de datacenter (A100, H100) solo serian necesarias para entrenamiento o fine-tuning a gran escala.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo RoBERTa en safetensors, es compatible con Hugging Face Transformers, Text Embeddings Inference (TEI) y ONNX Runtime; no se documenta soporte explicito en vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pylingual-shared-mlm-v3 | 109,5 M | no disponible | MLM sobre codigo Python | other | Hugging Face |
| CodeBERT (base) | 125 M | 512 tokens | MLM sobre codigo multilingue | MIT | Hugging Face |
| GraphCodeBERT (base) | 125 M | 512 tokens | MLM con flujo de datos | MIT | Hugging Face |
| RoBERTa-base | 125 M | 512 tokens | MLM sobre texto general | MIT | Hugging Face |

La comparacion con CodeBERT, GraphCodeBERT y RoBERTa-base es orientativa por escala y arquitectura, ya que no se dispone de resultados de evaluacion del modelo de syssec-utd que permitan una comparacion cuantitativa. La diferencia principal es el dominio: pylingual-shared-mlm-v3 se entrena especificamente sobre codigo Python de multiples versiones y se inicializa desde cero, mientras que los alternativas parten de checkpoints preentrenados y cubren codigo multilingue o texto general.

## Limitaciones y advertencias

- La licencia es "other", sin terminos detallados en la informacion disponible; es necesario consultar el repositorio o contactar con el autor antes de cualquier uso comercial.
- El modelo se inicializa desde cero y se entrena solo 2 epocas sobre 150.000 ficheros; su calidad como encoder general de codigo no esta validada con benchmarks publicos.
- El dominio esta restringido a Python 3.6-3.15 y a la tarea de descompilacion; el rendimiento fuera de ese ambito es desconocido.
- No se documentan idiomas naturales soportados; el entrenamiento se centra en codigo, no en texto en lenguaje natural.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de robustez.
- La longitud de contexto no esta documentada, lo que impide planificar el troceado de entradas largas con precision.
- El repositorio incluye un checkpoint intermedio (last-checkpoint/) que podria confundirse con el modelo final; debe usarse la raiz del repo para inferencia.
- El modelo es un encoder MLM, no un generador de texto; no debe emplearse para tareas de generacion autoregresiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syssec-utd/pylingual-shared-mlm-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/syssec-utd/pylingual-shared-encoded-v3
- Codigo fuente (rama feat-shared-backbone-lora): https://github.com/quinntyx/pylingual/tree/feat-shared-backbone-lora
