# tianle233/ENCORE

## Resumen

ENCORE es un conjunto de checkpoints multimodales publicado por el usuario tianle233 que acompaña al articulo *Compress at Input, Recover at Depth: Improving the Performance–Efficiency Trade-off for MLLMs*. El proyecto propone una tecnica para mejorar el compromiso entre rendimiento y eficiencia computacional en modelos de lenguaje multimodal (MLLM), comprimiendo la representacion visual en la entrada y recuperando informacion en capas profundas de la red.

El repositorio no contiene un modelo unico, sino varios paquetes diferenciados: tres modelos completos de vision-lenguaje construidos sobre backbones Qwen2.5-0.5B, StableLM 2 Zephyr 1.6B y Phi-2 (todos con encoder visual SigLIP so400m-patch14-384), un paquete de proteinas sobre Llama 3.1 8B Instruct con ESM-2 650M, y un paquete de moleculas sobre Vicuna 7B v1.5 con un encoder de grafos GIN. El repo ocupa 14,4 GB y los pesos estan en formato safetensors.

Su relevancia radica en que explora dominios cientificos especializados (proteinas y moleculas) junto con vision general, aplicando tecnicas de eficiencia de tokens visuales. No obstante, se trata de un artefacto de investigacion con cero descargas, licencia "other" y restricciones explicitas de uso solo para investigacion, por lo que no es apto para produccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LLM + encoder SigLIP para vision; Llama 3.1 8B + ESM-2 650M para proteinas; Vicuna 7B + GIN para moleculas) |
| Parametros totales | Variable por paquete: 0.5B (Qwen2.5-0.5B), 1.6B (StableLM 2 Zephyr), ~2.7B (Phi-2), 8B (Llama 3.1 8B + adaptadores LoRA), 7B (Vicuna 7B + LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (restricciones especificas por paquete: Apache 2.0 para Qwen2.5-0.5B, Stability AI non-commercial research only para StableLM 2 Zephyr, MIT para Phi-2, Llama 3.1 y Llama 2 community licenses para proteinas y moleculas; uso solo para investigacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ENCORE se estructura como un conjunto de modelos multimodales de tipo image-text-to-text, donde un backbone de lenguaje se combina con un encoder especifico de dominio. En el caso de vision, los tres paquetes (sobre Qwen2.5-0.5B, StableLM 2 Zephyr 1.6B y Phi-2) incluyen un encoder visual SigLIP so400m-patch14-384 bajo Apache 2.0, y se cargan mediante loaders proporcionados por el autor que reconstruyen el modelo completo. En el caso de proteinas, el paquete `protein/Llama-3.1-8B-ENCORE` contiene un conector y dos adaptadores LoRA sobre Llama 3.1 8B Instruct, usando ESM-2 650M como encoder de secuencias proteicas. El paquete `molecule/vicuna-7b` incluye actualizaciones de un encoder de grafos GIN, conector y LoRA sobre Vicuna 7B v1.5.

La innovacion tecnica central, segun el titulo del articulo, es una estrategia de compresion en la entrada combinada con recuperacion en profundidad para reducir el coste computacional de los tokens visuales sin degradar el rendimiento. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la model card no los especifica.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en los tres paquetes de vision.
- Razonamiento multimodal sobre imagenes mediante el encoder SigLIP.
- Comprension de secuencias de proteinas y generacion de descripciones asociadas (paquete de proteinas con ESM-2).
- Comprension de moleculas representadas como grafos y generacion de texto asociado (paquete de moleculas con GIN).
- Capacidad de adaptacion mediante LoRA en los paquetes de proteinas y moleculas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible (solo vision en los paquetes correspondientes).

## Casos de uso

- Investigacion academica en eficiencia de MLLM: el modelo sirve para reproducir los experimentos del articulo sobre compresion de tokens visuales en la entrada y recuperacion en profundidad, comparando el compromiso rendimiento-eficiencia frente a baselines.
- Analisis de imagenes cientificas en laboratorio: los paquetes de vision pueden generar descripciones textuales de imagenes experimentales (microscopia, placas, etc.) en entornos de investigacion, aprovechando el encoder SigLIP y backbones ligeros como Qwen2.5-0.5B para ejecucion en recursos modestos.
- Anotacion asistida de secuencias proteicas: el paquete `protein/Llama-3.1-8B-ENCORE` puede generar descripciones textuales de proteinas a partir de sus secuencias codificadas por ESM-2, util en pipelines de curacion de datos biologicos.
- Descripcion de moleculas para quimioinformatica: el paquete `molecule/vicuna-7b` permite generar texto descriptivo a partir de grafos moleculares procesados por GIN, como apoyo a la documentacion de compuestos en bases de datos internas.
- Evaluacion comparativa de backbones: al ofrecer tres backbones de distinto tamano (0.5B, 1.6B, 2.7B) con el mismo encoder SigLIP, permite estudiar como escala el rendimiento multimodal con el tamano del modelo.
- Prototipado de modelos de dominio especifico con LoRA: los adaptadores incluidos sirven como punto de partida para ajustar el modelo a nuevas tareas de proteinas o moleculas sin reentrenar el backbone completo.
- Docencia y formacion: el codigo y los checkpoints permiten ilustrar tecnicas de compresion de tokens y recuperacion en profundidad en cursos de aprendizaje profundo multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano de backbone: los paquetes de 0.5B-2.7B pueden ejecutarse en GPUs consumer de 8-16 GB en precision reducida; el paquete de proteinas (8B + ESM-2 650M) requiere del orden de 16-24 GB en fp16/bf16; el paquete de moleculas (7B + GIN) requiere un rango similar.
- GPU recomendadas: no especificadas por el autor. Por tamano, A100/H100 para los paquetes de 7B-8B, y RTX 4090 o inferiores para los paquetes de vision de 0.5B-2.7B.
- Cabe en consumer GPU: probablemente si para los paquetes de vision (Qwen2.5-0.5B, StableLM 2 Zephyr 1.6B, Phi-2); los paquetes de 7B-8B necesitan GPUs de mayor VRAM o cuantizacion.
- Opciones de despliegue: el autor proporciona loaders propios y un repositorio de codigo con scripts `prepare.py` y `run.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ENCORE (vision, Qwen2.5-0.5B) | 0.5B + SigLIP | no disponible | no disponible | Apache 2.0 (base) | HF, 0 descargas |
| ENCORE (proteinas) | 8B + ESM-2 650M | no disponible | no disponible | Llama 3.1 community | HF, 0 descargas |
| Qwen2.5-VL | 3B-72B | hasta 128K (segun variante) | publicados por Qwen | Apache 2.0 | HF, ampliamente usado |
| LLaVA-OneVision | 0.5B-72B | hasta 32K | publicados | Apache 2.0 / Llama | HF, ampliamente usado |

La comparativa directa no esta disponible en la informacion proporcionada; los modelos alternativos citados son referencias generales de la categoria multimodal y no se han contrastado con datos de ENCORE.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Use for research only".
- Licencias heterogeneas y restrictivas por paquete: StableLM 2 Zephyr es solo para investigacion no comercial; los paquetes de proteinas y moleculas heredan las licencias comunitarias de Llama 3.1 y Llama 2 con sus politicas de uso aceptable.
- Los paquetes de proteinas y moleculas requieren acceso separado a los pesos base (Llama 3.1 8B Instruct, ESM-2 650M, Vicuna 7B v1.5, GIN), lo que anade dependencias de acceso.
- Riesgo de alucinacion: la propia model card advierte que las descripciones generadas pueden ser inexactas ("Generated descriptions may be inaccurate").
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.
- No hay benchmarks publicados, por lo que no se puede verificar el rendimiento real frente a alternativas.
- El repositorio de 14,4 GB combina varios paquetes; es necesario descargar solo el directorio relevante y usar los loaders del autor para reconstruir el modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/tianle233/ENCORE
- Repositorio de codigo y evaluacion: https://github.com/ztlmememe/ENCORE
- Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- StableLM 2 Zephyr 1.6B: https://huggingface.co/stabilityai/stablelm-2-zephyr-1_6b
- Phi-2: https://huggingface.co/microsoft/phi-2
- Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- ESM-2 650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Vicuna 7B v1.5: https://huggingface.co/lmsys/vicuna-7b-v1.5
- SigLIP so400m-patch14-384: https://huggingface.co/google/siglip-so400m-patch14-384
