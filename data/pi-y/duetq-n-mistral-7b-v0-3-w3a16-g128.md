# Pi-y/DuetQ-N-Mistral-7B-v0.3-W3A16-G128

## Resumen

DuetQ-N Mistral-7B-v0.3 W3A16 G128 es una cuantizacion del modelo base Mistral-7B-v0.3 (de Mistral AI) publicada por el autor Pi-y. Aplica pesos de 3 bits agrupados en bloques de 128 (G128) con activaciones en FP16 sobre las 224 proyecciones de atencion y MLP, mientras que los embeddings, los parametros de normalizacion y la cabeza de modelado del lenguaje se mantienen en FP16. El resultado es un repositorio de 4,0 GB (3,750 GiB de pesos) que comprime el modelo original en un factor de 3,60x con una perdida minima de calidad.

La relevancia tecnica reside en la metodologia: DuetQ-N combina rotaciones aprendidas de SpinQuant ya plegadas en los pesos con codebooks no uniformes optimizados de forma independiente para cada grupo de 128 pesos de entrada en cada fila de salida, y aplica una transformada de Hadamard adicional antes de cada proyeccion down del MLP. El autor publica resultados comparativos frente a GPTQ, ResComp, ADMM-Q, SignRound, DuetQ-A y GuidedQuant + LNQ bajo el mismo protocolo de calibracion.

La ficha corresponde a un artefacto de investigacion con 0 descargas y 0 likes en el momento de su publicacion (28 de diciembre de 2026), orientado a completado de texto y evaluado con el arnes de EleutherAI LM Evaluation Harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-v0.3) con cuantizacion W3A16 G128 |
| Parametros totales | 7B (modelo base Mistral-7B-v0.3); pesos cuantizados a 3 bits en 224 proyecciones de atencion y MLP |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | W3A16 con grupos de 128 pesos, codebooks no uniformes por grupo, rotaciones SpinQuant plegadas y transformada de Hadamard en proyecciones down del MLP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`duetq.safetensors`, 4.027.125.560 bytes); exportacion opcional a 4 shards densos FP16 |

Datos adicionales: tamano del repositorio 4,0 GB; pipeline `text-generation`; modelo base `mistralai/Mistral-7B-v0.3`; ecosistema indicado por el autor: PyTorch 2.5.1 (CUDA 12.4), transformers 4.57.6, tokenizers 0.22.2, safetensors 0.4.5, sentencepiece, protobuf, huggingface_hub >=0.34,<1.

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer denso de 7.000 millones de parametros, y no se reentrena: se cuantiza mediante DuetQ-N. Las 224 proyecciones de atencion y MLP se almacenan con indices de 3 bits empaquetados; cada fila de la matriz de indices guarda ocho etiquetas de 3 bits. A cada grupo de 128 pesos de entrada consecutivos dentro de una fila de salida se le asigna un codebook no uniforme propio. Los codebooks y los pesos retenidos (embeddings, normalizacion y cabeza de modelado del lenguaje) permanecen en FP16. Las rotaciones aprendidas con SpinQuant estan ya plegadas en los pesos y no deben volver a aplicarse; el loader incluido (`unpack.load_model`) aplica la transformada de Hadamard restante antes de cada proyeccion down del MLP, paso que un loader estandar de Transformers omitiria.

La calibracion se realizo con 128 secuencias de C4 de 2.048 tokens, el mismo protocolo para todos los metodos comparados. DuetQ-N optimiza los niveles de cada codebook de forma independiente, a diferencia de DuetQ-A, que usa niveles equiespaciados. El autor no documenta en la informacion disponible si hubo fases de RLHF, DPO o ajuste fino posteriores; el artefacto se presenta como version cuantizada del modelo base para completado de texto. En inferencia, el loader usa la extension CUDA `fast-hadamard-transform` (Dao-AILab) cuando esta disponible y recurre a PyTorch en caso contrario.

## Capacidades

- Generacion y completado de texto en modo autoregresivo (pipeline `text-generation`).
- Razonamiento y conocimiento general evaluado en tareas zero-shot: ARC-Easy, ARC-Challenge, HellaSwag, PIQA, WinoGrande y BoolQ.
- Inferencia en precision mixta W3A16 sobre GPU con activaciones FP16.
- Ejecucion en una unica GPU de 24 GiB con los ejemplos incluidos por el autor.
- Exportacion opcional a FP16 denso (4 shards) para cargar con el loader incluido.
- Evaluacion reproducible mediante EleutherAI LM Evaluation Harness (scripts `evaluate_mistral.py` con suites `all` y `tasks`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Completado de texto con huella de memoria reducida: el modelo ocupa 3,750 GiB de pesos frente a 13,500 GiB del FP16 original, lo que permite desplegar un Mistral-7B en GPUs de 24 GiB o menos con margen para el contexto y el runtime.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio incluye el loader, el script de evaluacion y la lista de ventanas de validacion de C4 (`c4_windows.csv`), lo que permite reproducir PPL de WikiText-2 y C4 y la media de seis tareas bajo un protocolo fijo de 128 secuencias de 2.048 tokens.
- Investigacion sobre cuantizacion de 3 bits: sirve como referencia para estudiar el efecto de codebooks no uniformes por grupo de 128 frente a niveles equiespaciados (DuetQ-A) o metodos como GPTQ y SignRound, todos medidos sobre el mismo modelo base y calibracion.
- Prototipado en entornos con VRAM limitada: un unico GPU de 24 GiB ejecuta el ejemplo de generacion del autor, util para pruebas de concepto de generacion de texto sin infraestructura de centro de datos.
- Servido de inferencia en produccion con requisitos de almacenamiento ajustados: el archivo `duetq.safetensors` de 4.027.125.560 bytes reduce el espacio en disco y el ancho de banda de carga respecto al modelo original, a costa de requerir el loader personalizado `unpack.load_model`.
- Exportacion a FP16 denso para integracion en pipelines existentes: `unpack.py --input . --output ../mistral-w3-expanded` genera 4 shards densos que se pueden cargar con el mismo loader y evaluar con el arnes; requiere al menos 14 GiB de disco libre en CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor para el modelo y su comparativa interna de cuantizacion:

| Configuracion | Pesos (GiB) | Compresion | WikiText-2 PPL ↓ | C4 PPL ↓ | Media seis tareas (%) ↑ |
|---|---:|---:|---:|---:|---:|
| FP16 original | 13,500 | 1,00x | 5,352 | 7,962 | 74,87 |
| W2A16 por canal | 2,136 | 6,32x | 8,615 | 11,181 | 65,20 |
| W2A16 G128 | 2,532 | 5,33x | 8,043 | 10,624 | 65,86 |
| **W3A16 G128 (este modelo)** | **3,750** | **3,60x** | **5,583** | **8,233** | **73,57** |

Precision zero-shot por tarea (%):

| Configuracion | ARC-E | ARC-C | HellaSwag | PIQA | WinoGrande | BoolQ |
|---|---:|---:|---:|---:|---:|---:|
| FP16 original | 78,24 | 52,30 | 80,43 | 82,26 | 73,88 | 82,08 |
| W2A16 por canal | 64,73 | 37,88 | 67,05 | 76,28 | 68,03 | 77,25 |
| W2A16 G128 | 67,34 | 39,25 | 68,37 | 76,17 | 67,72 | 76,33 |
| W3A16 G128 | 77,65 | 50,85 | 78,68 | 81,34 | 71,11 | 81,77 |

Comparativa con metodos alternativos en W3A16 G128 (misma calibracion: 128 secuencias de C4 de 2.048 tokens):

| Metodo | WikiText-2 PPL ↓ | C4 PPL ↓ | Media seis tareas (%) ↑ |
|---|---:|---:|---:|
| GPTQ | 6,137 | 8,632 | 71,93 |
| ResComp | 5,790 | 8,424 | 73,31 |
| ADMM-Q | 5,832 | 8,447 | 73,24 |
| SignRound | 5,725 | 8,376 | 72,81 |
| DuetQ-A | 5,683 | 8,328 | 73,31 |
| GuidedQuant + LNQ | 5,625 | 8,298 | 73,25 |
| DuetQ-N | 5,583 | 8,233 | 73,57 |

Notas de medida: GPTQ y SignRound parten del modelo base original; el resto comparte las rotaciones SpinQuant aprendidas. La PPL se mide en WikiText-2 test y en 512 ventanas fijas de 2.048 tokens de validacion de C4. La media de seis tareas combina precision normalizada por longitud en ARC-Easy, ARC-Challenge, HellaSwag y PIQA con precision en WinoGrande y BoolQ, con igual peso por tarea. El autor advierte que las diferencias de hardware y backend pueden afectar a los ultimos digitos.

## Requisitos de hardware

- VRAM: los pesos ocupan 3,750 GiB (el archivo `duetq.safetensors` son 4.027.125.560 bytes); a eso hay que sumar la memoria de activaciones FP16, la caché KV y el runtime. El autor indica que una unica GPU de 24 GiB ejecuta los ejemplos incluidos.
- GPU recomendadas: cualquier GPU CUDA con al menos 24 GiB para ejecutar los ejemplos tal cual; no se documentan pruebas en GPU de menor capacidad ni en CPU para inferencia (la expansion a FP16 denso si se puede hacer en CPU).
- GPU de consumo: no se confirma compatibilidad con tarjetas de 16 GiB o menos; 24 GiB es el minimo documentado por el autor.
- Despliegue: el autor solo documenta inferencia con PyTorch y el loader `unpack.load_model` sobre Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no esta en formato GGUF y requiere el loader personalizado, por lo que un loader estandar de Transformers no reproduce los resultados.
- Aceleracion: usa `fast-hadamard-transform` en CUDA si esta disponible, con respaldo en PyTorch; esto afecta a la latencia y a los ultimos digitos de las metricas.
- Almacenamiento: 4,0 GB para el repositorio; la exportacion opcional a FP16 denso necesita al menos 14 GiB de disco libre y genera 4 shards.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Formato y bits | Contexto | Calidad publicada (WikiText-2 PPL / seis tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DuetQ-N Mistral-7B-v0.3 W3A16 G128 | 7B denso | 3 bits, grupos de 128, safetensors | no disponible | 5,583 / 73,57% | Apache 2.0 | Repositorio con 0 descargas; carga solo con `unpack.load_model` |
| DuetQ-A (W3A16 G128) | 7B denso | 3 bits, niveles equiespaciados | no disponible | 5,683 / 73,31% | no disponible | no disponible (resultado del mismo paper/comparativa del autor) |
| GuidedQuant + LNQ (W3A16 G128) | 7B denso | 3 bits, grupos de 128 | no disponible | 5,625 / 73,25% | no disponible | no disponible |
| GPTQ (W3A16 G128) | 7B denso | 3 bits | no disponible | 6,137 / 71,93% | no disponible | familia de repositorios GPTQ ampliamente disponible |
| DuetQ-N Mistral-7B-v0.3 W2A16 | 7B denso | 2 bits, por canal o G128 | no disponible | 8,615 (por canal) / 65,20%; 8,043 (G128) / 65,86% | no disponible | Repositorio enlazado en `Pi-y/DuetQ-N-Mistral-7B-v0.3-W2A16` |
| Mistral-7B-v0.3 FP16 | 7B denso | 16 bits, safetensors | no disponible | 5,352 / 74,87% | Apache 2.0 | `mistralai/Mistral-7B-v0.3` (commit caa1feb0e54d415e2df31207e5f4e273e33509b1) |

## Limitaciones y advertencias

- Carga no estandar: el modelo incluye pesos empaquetados que deben cargarse con `unpack.load_model`. Un loader de Transformers por defecto omitira la transformada de Hadamard previa a las proyecciones down del MLP y las rotaciones SpinQuant ya estan plegadas en los pesos, por lo que no deben rotarse de nuevo si se quiere reproducir la calidad reportada.
- Perdida de calidad frente al FP16: la PPL de WikiText-2 sube de 5,352 a 5,583 (+4,3%) y la media de seis tareas baja de 74,87% a 73,57% (ARC-Challenge 52,30 -> 50,85; HellaSwag 80,43 -> 78,68; WinoGrande 73,88 -> 71,11).
- La expansion opcional a FP16 no recupera los pesos originales: solo preserva los valores cuantizados ya expandidos.
- Sin datos de idiomas soportados ni de contexto en la informacion proporcionada; debe verificarse en el modelo base antes de uso en produccion.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Mistral-7B-v0.3 hereda los sesgos del modelo base, no evaluados por el autor.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de robustez en la informacion disponible.
- Licencia Apache 2.0 en el modelo y el tokenizer, con uso comercial permitido segun la licencia; el autor indica que el tokenizer y todos los pesos de inferencia estan incluidos bajo Apache 2.0.
- Estado del artefacto: 0 descargas, 0 likes, creado y actualizado el 28 de diciembre de 2026; es una publicacion de investigacion sin validacion de comunidad ni mantenimiento documentado.
- Entorno de ejecucion fijado: el autor especifica versiones exactas (torch 2.5.1 con CUDA 12.4, transformers 4.57.6, tokenizers 0.22.2, safetensors 0.4.5) y orienta las instrucciones a Linux y Python 3.11; las diferencias de hardware y backend pueden cambiar los ultimos digitos de las metricas.
- Rendimiento en produccion no caracterizado: no hay datos de latencia, throughput ni de soporte en motores de servido (vLLM, TGI, llama.cpp, Ollama).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Pi-y/DuetQ-N-Mistral-7B-v0.3-W3A16-G128
- Modelo base Mistral-7B-v0.3 (commit referenciado): https://huggingface.co/mistralai/Mistral-7B-v0.3/tree/caa1feb0e54d415e2df31207e5f4e273e33509b1
- Variante W2A16 per channel y G128 del mismo autor: https://huggingface.co/Pi-y/DuetQ-N-Mistral-7B-v0.3-W2A16
- SpinQuant (Facebook Research, rotaciones aprendidas): https://github.com/facebookresearch/SpinQuant
- fast-hadamard-transform (Dao-AILab): https://github.com/Dao-AILab/fast-hadamard-transform
- EleutherAI LM Evaluation Harness (commit fijado por el autor): https://github.com/EleutherAI/lm-evaluation-harness.git@d6de81643928d653435c431bae19945d41d32520
