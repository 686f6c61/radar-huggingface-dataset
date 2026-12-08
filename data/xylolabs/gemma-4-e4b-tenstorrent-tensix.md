# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E4B-Tenstorrent-Tensix es una cuantizacion del modelo google/gemma-4-E4B, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un Gemma 4 de la variante E4B, y esta version reempaqueta los pesos en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) compatibles con la libreria tt-metal/ttnn de Tenstorrent.

El repositorio combina dos carpetas de cuantizacion: una en BFP4 (9.365 GB empaquetados, con una divergencia media de KL de 0.05101 frente a BF16) y otra en BFP8 (11.337 GB, con KL media de 0.00186). Ambos formatos mantienen el resto de tensores en bf16. La evaluacion de KL se realizo sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

La relevancia de esta ficha radica en que es un ejemplo de despliegue de un modelo grande en hardware de aceleracion no-GPU (NPU de Tenstorrent), con una licencia Apache 2.0 heredada del modelo base y un pipeline declarado any-to-any. El modelo es la version preentrenada, sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E4B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en attention y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL uso ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer de la familia Gemma 4, segun la referencia al Gemma 4 Technical Report (arXiv:2607.02770). No se dispone en la informacion proporcionada de detalles sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es el reempaquetado de pesos para las NPU Tensix mediante formatos de bloque de coma flotante (block floating point). Las capas de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo, y metadatos en `quant4.json` que indican el formato por capa. La evaluacion de calidad se realiza mediante divergencia KL frente a BF16 sobre texto plano en ingles y coreano.

## Capacidades

- Generacion de texto y continuacion de texto (el modelo es la version preentrenada, sin plantilla de chat).
- Capacidades multimodales declaradas por el pipeline any-to-any del modelo base; el detalle concreto no se especifica en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Capacidad especial: pesos optimizados para ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn, lo que permite inferencia en aceleradores no-GPU con los formatos BFP4 y BFP8.
- Investigacion en cuantizacion de bloque: los formatos bfloat4_b y bfloat8_b con KL medido frente a BF16 permiten estudiar el impacto de la cuantizacion en la calidad del modelo sobre texto en ingles y coreano.
- Continuacion de texto en pipelines de generacion: al ser un modelo preentrenado, puede usarse para tareas de completado de texto sin plantilla de chat.
- Evaluacion de hardware alternativo: util para comparar el rendimiento y la calidad de la inferencia en NPU Tensix frente a despliegues en GPU.
- Prototipado de cuantizacion en produccion: la carpeta BFP8, con KL media de 0.00186, es la opcion de mayor fidelidad para escenarios donde se prioriza la calidad sobre el tamano.
- Escenarios con restricciones de memoria: la carpeta BFP4 (9.365 GB empaquetados) reduce el espacio frente a BFP8 (11.337 GB), adecuada cuando el presupuesto de memoria del dispositivo es limitado.

## Benchmarks y rendimiento

La model card reporta unicamente divergencia KL frente a BF16 sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Attention y MLP en bfloat4_b; resto bf16 | 9.365 | 0.05101 |
| Xylolabs BFP8 | Attention y MLP en bfloat8_b; resto bf16 | 11.337 | 0.00186 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria del dispositivo: la carpeta BFP4 ocupa 9.365 GB empaquetados y la BFP8 11.337 GB; el requisito real de memoria en el dispositivo depende del runtime y de los tensores en bf16 no cuantizados.
- GPU: no aplica de forma nativa; el modelo esta orientado a NPU Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: tt-metal/ttnn en hardware Tenstorrent; los scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) se ejecutan sobre el dispositivo. El ejemplo de la model card usa transformers con `AutoModelForCausalLM` y `dtype="bfloat16"`, pero el destino principal es Tensix.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tenstorrent-Tensix | no disponible | no disponible | BFP4 / BFP8 para Tenstorrent Tensix | Apache 2.0 |
| google/gemma-4-E4B | no disponible | no disponible | safetensors (base) | Apache 2.0 |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Cuantizacion Q4_K_M | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es la version preentrenada: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no es adecuado directamente para dialogos conversacionales sin adaptacion.
- La evaluacion de calidad se limita a divergencia KL sobre texto en ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- La cuantizacion BFP4 introduce una divergencia mayor (KL media 0.05101) que BFP8 (0.00186); debe evaluarse el impacto en la tarea concreta antes de usar BFP4 en produccion.
- El modelo esta optimizado para hardware Tenstorrent Tensix; su uso en GPU u otros aceleradores no esta garantizado por esta publicacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, heredada del modelo base; debe revisarse el archivo NOTICE para los cambios realizados por Xylolabs.
- El repositorio incluye dos carpetas de cuantizacion en un mismo repo desde 2026-11-27, anteriormente separadas; verificar rutas al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/LICENSE
