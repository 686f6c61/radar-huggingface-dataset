# xv0y5ncu/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-4bpw

## Resumen

Este repositorio contiene una cuantizacion GLQ (4,0 bits por peso) del modelo NVIDIA-Nemotron-3.5-Super-VL-120B-A12B en su variante BF16, publicada por el usuario xv0y5ncu. Se trata de un checkpoint de tipo image-text-to-text de la familia Nemotron 3.5 de NVIDIA, con arquitectura `nemotron_h_omni` y un total de 34.976.977.416 parametros en los pesos almacenados, pensado para servirse con vLLM.

La cuantizacion emplea trellis-coded quantization (QTIP TCQ, variante `3inst`) combinada con transformada de Hadamard aleatorizada (RHT) y LDLQ, con un SQNR medio de pesos de 21,24 dB sobre 41.232 capas cuantizadas, calibrada con 128 muestras de 2.048 tokens de WikiText-2. El checkpoint ocupa 70,0 GB en el Hub y mantiene los pesos comprimidos en memoria, decodificandolos al vuelo mediante un kernel CUDA fusionado.

Su relevancia radica en que permite ejecutar un modelo de la clase 120B-A12B (MoE, con 12B activos segun la nomenclatura) en un regimen de 4 bits por peso sin apilar residuos, lo que reduce de forma sustancial los requisitos de memoria frente al BF16 original. No obstante, la propia model card advierte de que esta build de 4 bpw aun no se ha servido de extremo a extremo, y que las cifras medidas corresponden a la build de 3 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h_omni (familia Nemotron 3.5, tipo MoE segun nomenclatura 120B-A12B) |
| Parametros totales | 34.976.977.416 (pesos almacenados en el Hub); 120B-A12B segun nombre del modelo base |
| Parametros activos | 12B (deducido de la nomenclatura A12B) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=65536`) |
| Tipos de cuantizacion | GLQ 4,0 bpw (trellis-coded QTIP TCQ `3inst` + RHT + LDLQ); torre de vision y proyector en bf16 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`, un modelo multimodal de la familia Nemotron 3.5 con arquitectura `nemotron_h_omni`. La nomenclatura 120B-A12B indica un diseno MoE con aproximadamente 120.000 millones de parametros totales y 12.000 millones activos por token, aunque la model card no detalla la configuracion de expertos ni el numero de capas. El checkpoint cuantizado declara 34.976.977.416 parametros en los pesos almacenados, coherente con la compresion a 4 bits por peso.

Los datos de entrenamiento provienen de `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, segun los metadatos del Hub. No se especifican en la informacion disponible el numero total de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La innovacion tecnica destacable de este checkpoint es la cuantizacion GLQ: trellis-coded quantization con codebook QTIP (variante `3inst`), transformada de Hadamard aleatorizada y LDLQ, con decodificacion en un unico pase nativo del trellis (sin apilado de residuos) mediante kernel CUDA fusionado. La calibracion se realizo con 128 muestras de 2.048 tokens de WikiText-2.

## Capacidades

- Generacion de texto conversacional en seis idiomas (en, es, fr, de, it, ja).
- Capacidad multimodal declarada en el pipeline (`image-text-to-text`), con torre de vision y proyector conservados en bf16.
- Modo de razonamiento activado por defecto: la plantilla de chat abre un bloque de etiquetas think; NVIDIA recomienda temperatura 1.0 y top_p 0.95.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.
- Entrada de imagen y video: la model card indica que no se ha validado; los ejemplos desactivan la entrada multimodal (`limit_mm_per_prompt` a cero).

## Casos de uso

- Servicio de chat multilingue en produccion: el modelo cubre seis idiomas y puede desplegarse con vLLM usando `quantization="glq"` y `dtype="bfloat16"`, lo que permite atender conversaciones en castellano, frances, aleman, italiano, japones e ingles desde un unico checkpoint.
- Razonamiento con modo think en tareas de analisis: al abrir la plantilla de chat un bloque de etiquetas think, el modelo es adecuado para tareas que se benefician de un razonamiento explicito previo a la respuesta, siempre que se ajusten temperatura y top_p a los valores recomendados.
- Evaluacion de cuantizacion en pipelines de investigacion: el checkpoint sirve para medir la degradacion de un modelo MoE de clase 120B-A12B a 4 bits por peso frente al BF16 original, con metricas de SQNR ya publicadas (21,24 dB).
- Despliegue con memoria reducida frente al BF16: al mantener los pesos comprimidos a 4,0 bpw y decodificarlos al vuelo, permite servir el modelo en infraestructura con menos memoria que la requerida por el checkpoint BF16 de referencia.
- Integracion en servidores vLLM existentes: al usar la libreria vLLM y el plugin de glq, se integra en despliegues que ya utilizan la API de `LLM` y `SamplingParams` de vLLM.
- Generacion de texto en modo solo texto: los ejemplos de la model card desactivan imagen, video y audio, por lo que el caso de uso validado actualmente es la generacion de texto pura.
- Prototipado de asistentes conversacionales con contexto largo: el ejemplo de vLLM configura `max_model_len=65536`, lo que permite probar conversaciones de hasta 65.536 tokens, aunque la longitud de contexto oficial no esta confirmada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es el SQNR medio de pesos de 21,24 dB sobre 41.232 capas cuantizadas, que mide fidelidad de cuantizacion y no rendimiento de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 70,0 GB en el Hub; a 4,0 bpw los pesos del modelo cuantizado rondan esa cifra, a la que hay que sumar la torre de vision y el proyector en bf16, la cache KV y el overhead de vLLM. No se proporciona una cifra oficial de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos (70 GB), no cabe en GPUs de consumo de 24 GB en una sola unidad.
- Cabe en consumer GPU: no disponible; con 70 GB de pesos no es viable en una RTX 4090 (24 GB) sin tecnicas adicionales no documentadas.
- Opciones de despliegue: vLLM con el plugin de glq (requiere `glq >= 0.8.33` y `transformers >= 5.18`, con 5.19.0 como version probada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que esta build de 4 bpw aun no se ha servido de extremo a extremo y que las cifras medidas corresponden a la build de 3 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ 4bpw (este) | 120B-A12B (34,98B en pesos almacenados) | no disponible (ejemplo con 65.536) | GLQ 4,0 bpw | openmdw-1.1 | Hugging Face, 181 descargas |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B-A12B | no disponible | BF16 | openmdw-1.1 | Hugging Face (modelo base) |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ 3bpw | 120B-A12B | no disponible | GLQ 3,0 bpw | openmdw-1.1 | Hugging Face (misma autoria) |
| SmolLM3-3B-trellis-3inst-4bpw-kernel | 3B | no disponible | GLQ 4,0 bpw | no disponible | Hugging Face (misma autoria) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Esta build de 4 bpw no se ha servido de extremo a extremo; las mediciones publicadas corresponden a la build de 3 bpw.
- La entrada multimodal (imagen y video) no esta validada; los ejemplos desactivan imagen, video y audio. El caso validado es solo texto.
- Requiere `glq >= 0.8.33`: versiones anteriores fallan al arrancar el motor con `AttributeError` por el campo `vit_hidden_size`.
- Requiere `transformers >= 5.18` (5.19.0 probado); con 5.17 la carga falla por codigo personalizado no reconocido.
- No usar `--trust-remote-code`: el repositorio no incluye codigo de modelado y el flag provoca error.
- Usar bf16 y no fp16: en fp16 el modelo cierra el bloque de etiquetas think de inmediato sin error ni NaN.
- El modo de razonamiento esta activado por defecto, lo que incrementa el consumo de tokens por respuesta.
- Licencia openmdw-1.1: es necesario revisar sus terminos para uso comercial, ya que el Hub la etiqueta como `other`.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- La cuantizacion a 4 bits introduce perdida de fidelidad respecto al BF16 (SQNR medio de 21,24 dB), con impacto no cuantificado en tareas.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Build de 3 bpw: https://huggingface.co/xv0y5ncu/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-GLQ-trellis-3inst-3bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Script de instalacion GLQ: https://raw.githubusercontent.com/cnygaard/glq/main/install.sh
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Articulo arXiv referenciado en los tags: https://arxiv.org/abs/2406.11235
