# StudioYebisu-ship-it/SANA-Video-2.5-FineQuant-ComfyUI

## Resumen

SANA-Video-2.5-FineQuant-ComfyUI es una suite de cuantizacion publicada por el usuario StudioYebisu-ship-it que empaqueta el modelo de generacion conjunta de audio y video `SANA_Video_2.5_fewstep` (16.900 millones de parametros, desarrollado originalmente por Efficient-Large-Model) junto con el codificador de texto `Qwen3-VL-4B-Instruct` de Qwen, en formatos optimizados para ComfyUI mediante el sistema `comfy_quant`. El repositorio no introduce un modelo nuevo, sino un conjunto de checkpoints cuantizados en varias precisiones (FP8, MXFP8, NVFP4, INT8, W4A8, GPTQ y la tecnica convrot) pensados para reducir los requisitos de memoria del modelo original sin salir del ecosistema ComfyUI.

El modelo base es un flow model conjunto de audio y video de 16.900 millones de parametros que genera video y pista de audio sincronizada a partir de una descripcion textual, con soporte de inferencia en pocos pasos (`fewstep`). La propuesta de esta ficha es relevante para desarrolladores que quieran ejecutar generacion texto-a-video con audio en GPUs de consumo o en entornos con VRAM limitada, aprovechando las distintas opciones de cuantizacion que ofrece el autor.

El repositorio se publico el 8 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones, y el propio autor indica que los checkpoints y las muestras comparativas se estan subiendo de forma incremental. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow model conjunto de audio y video (joint audio-video flow model), pocos pasos de inferencia |
| Parametros totales | 16,9 mil millones (16.9B) en el modelo base SANA-Video_2.5; el codificador de texto Qwen3-VL-4B-Instruct aporta 4B adicionales |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, MXFP8, NVFP4, INT8, W4A8, GPTQ y convrot (suite "all-fine quantization") |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0-and-minimax-h3-community (licencia compuesta; ver enlace LICENSE_MiniMax_H3) |
| Formato de pesos | checkpoints para ComfyUI con sistema `comfy_quant`; no se detallan extensiones de fichero |
| Tamano del modelo base | 16,9B parametros (SANA-Video_2.5) |
| Codificador de texto | Qwen/Qwen3-VL-4B-Instruct |
| Pipeline | text-to-video (con audio) |
| Libreria | comfyui |

## Arquitectura y entrenamiento

El modelo base `SANA_Video_2.5` es un flow model conjunto de audio y video de 16.900 millones de parametros, disenado para generar video y audio sincronizados a partir de texto. La variante empaquetada se denomina `SANA_Video_2.5_fewstep`, lo que indica que el modelo esta entrenado o destilado para requerir pocos pasos de muestreo en inferencia. El codificador de texto asociado es `Qwen3-VL-4B-Instruct`, un modelo vision-lenguaje de 4.000 millones de parametros, lo que sugiere que la codificacion de prompts puede aprovechar capacidades multimodales, aunque la model card no detalla como se integra.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla de la propia cuantizacion. El repositorio se limita a describir la suite de cuantizacion: checkpoints en FP8, MXFP8, NVFP4, INT8, W4A8, GPTQ y convrot, con verificacion comparativa en GPUs Colab en paralelo, cuyos resultados y muestras se estan subiendo de forma incremental. Tampoco se detalla el proceso de calibracion de las cuantizaciones ni las perdidas de calidad asociadas a cada formato.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion conjunta de audio y video sincronizados (text-to-audio-video).
- Inferencia en pocos pasos (`fewstep`), orientada a reducir el coste computacional del muestreo.
- Codificacion de prompts mediante un modelo vision-lenguaje (`Qwen3-VL-4B-Instruct`), con posible aprovechamiento de entrada multimodal, aunque no confirmado en la model card.
- Soporte multilingue limitado a ingles (en) y chino (zh).
- Integracion con ComfyUI mediante el sistema de cuantizacion `comfy_quant`.
- Multiples precisiones de cuantizacion para ajustar el equilibrio entre calidad y VRAM (FP8, MXFP8, NVFP4, INT8, W4A8, GPTQ, convrot).
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso, por tratarse de un modelo generativo de video y audio.

## Casos de uso

- Generacion de clips de video con audio para prototipado creativo: el modelo permite obtener video y pista de audio sincronizada a partir de un prompt de texto, adecuado para equipos de diseno que necesitan iterar rapidamente sobre conceptos audiovisuales.
- Produccion de contenido para redes sociales: con la variante `fewstep` y las cuantizaciones FP8 o NVFP4 se pueden generar clips cortos en GPUs de consumo, reduciendo el coste frente al modelo sin cuantizar.
- Previsualizacion de storyboards audiovisuales: guionistas y directores pueden convertir descripciones textuales en bocetos de video con audio para validar escenas antes de la produccion.
- Generacion de material de marketing: creacion de videos promocionales cortos con locucion o ambiente sonoro generado, usando los checkpoints INT8 o W4A8 para desplegar en hardware mas modesto.
- Investigacion en generacion conjunta de audio y video: el repositorio ofrece multiples variantes cuantizadas del mismo modelo base, lo que facilita estudios comparativos de calidad frente a precision (FP8 vs NVFP4 vs INT8 vs W4A8).
- Integracion en flujos ComfyUI existentes: al usar el sistema `comfy_quant`, los checkpoints se pueden cargar en nodos de ComfyUI dentro de pipelines de generacion ya montados, sin reescribir la infraestructura.
- Educacion y demos: el modelo permite mostrar generacion texto-a-video con audio en entornos con recursos limitados, gracias a las variantes de baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la verificacion comparativa entre cuantizaciones en GPUs Colab esta en proceso de subida, pero no se aportan cifras de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 16,9B parametros en FP16 requeriria del orden de 34 GB solo para pesos, mas el codificador de texto de 4B; las variantes FP8, MXFP8, NVFP4, INT8 y W4A8 reducen esa cifra de forma proporcional a su precision, pero no se publican mediciones concretas.
- GPU recomendadas: no disponible. Por tamano, las variantes de baja precision podrian caber en GPUs de consumo de gama alta con 16-24 GB de VRAM, mientras que las variantes FP8 o sin cuantizar requeririan GPUs de datacenter (A100, H100) o multiples GPUs.
- Cabe en GPU de consumo: probablemente en las variantes mas agresivas (W4A8, NVFP4, INT8) en GPUs de 16-24 GB, aunque no se confirma en la model card.
- Opciones de despliegue: ComfyUI con el sistema `comfy_quant`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada. Como referencia estructural, el modelo base SANA-Video_2.5 (16,9B, generacion conjunta de audio y video) se situa en la categoria de modelos texto-a-video con audio, pero no se aportan cifras que permitan una comparacion rigurosa con otros modelos de la misma categoria.

| Modelo | Parametros | Contexto | Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video-2.5-FineQuant-ComfyUI | 16,9B (base) + 4B (encoder) | no disponible | Si | apache-2.0-and-minimax-h3-community | Hugging Face (ComfyUI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos generativos de video, el riesgo se traduce en contenido visual o sonoro incoherente con el prompt.
- Limitaciones de idioma: solo se soportan ingles (en) y chino (zh); no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Licencia compuesta `apache-2.0-and-minimax-h3-community`: es necesario revisar el fichero LICENSE_MiniMax_H3 antes de cualquier uso comercial, ya que la licencia de la comunidad MiniMax H3 puede imponer restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor indica que los checkpoints se estan subiendo de forma incremental; puede haber ficheros incompletos o ausentes.
- No se publican mediciones de perdida de calidad por cuantizacion, por lo que no se puede garantizar que las variantes mas agresivas (W4A8, NVFP4) mantengan la fidelidad del modelo original.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta la planificacion de despliegues en produccion.
- El repositorio es una recopilacion de cuantizaciones de terceros, no un modelo entrenado por el autor; la responsabilidad sobre el modelo base recae en Efficient-Large-Model.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/SANA-Video-2.5-FineQuant-ComfyUI
- Modelo base SANA-Video_2.5: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Codificador de texto Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia MiniMax H3: https://huggingface.co/StudioYebisu-ship-it/SANA-Video-2.5-FineQuant-ComfyUI/blob/main/LICENSE_MiniMax_H3
