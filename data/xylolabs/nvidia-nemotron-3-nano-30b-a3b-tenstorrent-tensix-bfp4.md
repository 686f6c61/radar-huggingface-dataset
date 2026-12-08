# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, desarrollada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un mixto de expertos híbrido Mamba-Transformer creado por NVIDIA para razonamiento agéntico, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la nomenclatura A3B del nombre). Esta versión redistribuye los pesos en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: bfloat4_b para las proyecciones de entrada de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos, y bfloat8_b para atención y la salida de Mamba-2.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B en hardware de aceleración no-GPU con un empaquetado de 18,985 GB, manteniendo una divergencia media de KL de 0,0543 respecto al BF16 original medida sobre 8.188 posiciones de texto en inglés y coreano. Esto abre la puerta al despliegue de modelos MoE de gran tamano en plataformas Tenstorrent, un ecosistema alternativo a CUDA.

El checkpoint conserva el codigo de modelo de NVIDIA y requiere `trust_remote_code=True`, ademas de CUDA, Transformers 4.57.6 (no la version 5) y mamba-ssm 2.3.2.post1 para el arranque rapido en GPU. El modelo habla ingles, castellano, frances, aleman, japones e italiano, y se distribuye bajo la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba-2 + Transformer (atención) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b y bfloat8_b por bloques); el resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (pipeline transformers), empaquetado Tensix ttnn |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina capas Mamba-2 (modelos de espacio de estados) con capas de atención Transformer, organizadas como una mezcla de expertos (MoE). La nomenclatura A3B indica que, de los aproximadamente 31.600 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional en inferencia. Segun el informe tecnico citado (arXiv:2512.20848), el modelo esta disenado especificamente para razonamiento agéntico.

Esta version concreta no aporta datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), que corresponde al modelo base de NVIDIA. La contribucion de Xylolabs es la cuantizacion: aplica block floating point (bfloat4_b y bfloat8_b) a las matrices seleccionadas, con un esquema documentado en `quant4.json` y herramientas de empaquetado (`pack_tensix.py`, `verify_grid.py`) del repositorio tensix-bfp-gptq v0.1.0. La verificacion incluida comprueba el round-trip exacto de los tensores empaquetados en la NPU.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con enfasis en razonamiento agéntico segun el diseno del modelo base.
- Soporte multilingue en ingles, castellano, frances, aleman, japones e italiano.
- Capacidad de ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) ademas de GPU CUDA.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think); deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPU Tensix, por lo que permite servir generacion de texto en Wormhole o Blackhole sin depender de GPUs NVIDIA.
- Inferencia en entornos con restricciones de memoria: el empaquetado BFP4 ocupa 18,985 GB, lo que facilita cargar un modelo de 30B en aceleradores con DRAM limitada.
- Razonamiento agéntico multi-paso: al estar disenado para razonamiento agéntico, encaja en pipelines de agentes que requieren cadenas de decisiones, siempre que se valide el comportamiento real.
- Generacion de texto multilingue: cubre seis idiomas (en, es, fr, de, ja, it) para tareas de redaccion, resumen o traduccion asistida.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de block floating point (bfloat4_b/bfloat8_b) frente a BF16, con la metrica de KL documentada.
- Evaluacion de ecosistemas alternativos: util para equipos que comparan el rendimiento de Tenstorrent frente a CUDA en cargas MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 18,985 GB |
| KL media frente a BF16 | 0,0543 |
| Cobertura de la medicion KL | 8.188 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Limite de KL media | 1,5 veces la referencia Q4_K_M |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Requisitos de hardware

- VRAM/DRAM: el empaquetado BFP4 ocupa 18,985 GB; en GPU el checkpoint completo en bf16 requiere aproximadamente 63 GB (tamano del repo).
- GPU: el quickstart exige CUDA; no se especifican modelos concretos de GPU recomendados.
- NPU: Tenstorrent Wormhole y Blackhole (Tensix), con ttnn y tt-metal.
- Consumer GPU: no se confirma que quepa en GPUs de consumo; el peso en bf16 (unos 63 GB) excede la VRAM tipica de tarjetas consumer.
- Despliegue: Transformers 4.57.6 (no Transformers 5), mamba-ssm 2.3.2.post1, ttnn/tt-forge para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B (BF16, NVIDIA) | 31,6B totales / ~3B activos | no disponible | NVIDIA Open Model | Hugging Face |
| Esta version (Xylolabs, BFP4 Tensix) | 31,6B totales / ~3B activos | no disponible | NVIDIA Open Model | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia respecto a BF16 (KL media 0,0543); puede degradar la calidad en tareas sensibles.
- El checkpoint incluye codigo de modelo de NVIDIA: hay que revisarlo antes de activar `trust_remote_code=True`.
- Requiere versiones concretas de software (Transformers 4.57.6, mamba-ssm 2.3.2.post1), lo que limita la portabilidad.
- La licencia NVIDIA Nemotron Open Model puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE.
- No se documentan sesgos, riesgo de alucinacion ni longitud de contexto en la informacion disponible.
- El empaquetado esta optimizado para Tensix; su uso en GPU es posible pero no es el objetivo principal de esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Informe tecnico (arXiv): https://arxiv.org/abs/2512.20848
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
