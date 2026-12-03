# ununununununununununununununununununun/gemma-4-e2b-it-phi-lattice-v2-cashback

## Resumen

gemma-4-e2b-it-phi-lattice-v2-cashback es una cuantizacion de 4 bits (con un flujo residual adicional de 3 bits) del modelo multimodal google/gemma-4-E2B-it, publicada por el usuario ununununununununununununununununununun. El modelo base es un transformer de Google capaz de procesar imagen, texto y audio (pipeline image-text-to-text), y esta version aplica una tecnica propietaria denominada "phi-lattice v2" con "cashback" que almacena cada peso lineal como dos flujos aditivos que se suman en tiempo de carga, recuperando gran parte de la precision perdida por la cuantizacion.

La innovacion principal es el esquema de dos flujos: el primero es una cuantizacion 4-bit publicada previamente (denominada "gecko"), y el segundo es un "snap" de 3 bits del residuo exacto entre los pesos BF16 y la reconstruccion del primer flujo. Esto eleva la relacion senal-ruido de cuantizacion (SQNR) de 19,13 dB a 32,86 dB en las 276 capas lineales del modelo de lenguaje, con un coste de 7,25 bits por peso. Los embeddings usan un esquema 4+4 ("cashback") y las torres de vision y audio, asi como las normas, se mantienen en BF16 sin cuantizar.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion poco convencional que logra recuperar casi por completo el rendimiento del modelo base en tareas de comprension (HellaSwag, MMLU) a costa de un mayor tamano en disco; por otro, sirve como ejemplo de publicacion de artefactos de cuantizacion con evaluacion reproducible y trazabilidad de resultados. El repositorio ocupa 14,1 GB, de los cuales 4,36 GiB son descarga directa y el resto corresponde al checkpoint base que el loader recupera de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio); modelo base google/gemma-4-E2B-it |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Lineales: 4-bit (flujo 1) + 3-bit (flujo 2, residuo) = 7,25 bits/peso; embeddings: 4+4 bits = 8,25 bits/peso; normas, torre de vision y torre de audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) empaquetado propietario, cargado mediante `phi_loader.py`; requiere el checkpoint base BF16 de Google |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google de la familia Gemma 4, con torres separadas para vision y audio, y un modelo de lenguaje con 276 capas lineales cuantizables. Esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento sobre el checkpoint BF16 de google/gemma-4-E2B-it. La construccion "phi-lattice v2" divide cada peso lineal `W_bf16` en dos flujos: el primero es la cuantizacion gecko de 4 bits ya publicada (951 MiB), y el segundo es un snap de 3 bits del residuo exacto `R = W_bf16 − unpack(stream1)` (727 MiB). Ambos se suman en tiempo de carga, de modo que la inferencia opera con pesos reconstruidos en BF16 o mediante kernels Triton especificos.

El esquema se valido previamente de extremo a extremo en gemma-3-270m-it y en Qwen3-4B-Instruct-2507, segun la model card. Los embeddings `embed_tokens` y `embed_tokens_per_layer` usan un esquema "cashback" 4+4 bits (SQNR de 39,11 y 39,18 dB respectivamente). La parte cuantizada ocupa 5374 MiB, el 55,0% del modelo BF16 de 9770 MiB; las torres de vision y audio (907 MiB) y las normas se mantienen en BF16 tomadas del checkpoint base. El repositorio incluye un loader independiente (`phi_loader.py`, `phi_loader_gemma_gecko.py`) sin codigo del cuantizador y kernels Triton (`phi_lut_gemm_2stream.py`) para el modo `low_vram_4bit`, con fallback a PyTorch. No se documentan datos de entrenamiento, RLHF ni DPO porque no hay entrenamiento: es una transformacion de pesos.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 4 E2B instruct.
- Procesamiento de imagen: pipeline image-text-to-text; la torre de vision se carga sin modificar en BF16.
- Procesamiento de audio: la torre de audio tambien se carga intacta en BF16.
- Instrucciones conversacionales: el sufijo `-it` indica ajuste para seguir instrucciones.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no detalla idiomas.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Carga con doble flujo aditivo: el loader suma los dos flujos y verifica la integridad con un "format gate" estricto.

## Casos de uso

- Despliegue de un modelo multimodal en GPU con VRAM limitada: el modo `low_vram_4bit` con kernels Triton permite cargar solo los flujos empaquetados (4-bit + 3-bit) en lugar de reconstruir todo en BF16, reduciendo el pico de memoria durante la inferencia.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan esquemas de cuantizacion post-entrenamiento pueden usar este repositorio como referencia reproducible, con JSON de resultados por capa y scripts de evaluacion incluidos.
- Reproduccion de benchmarks de comprension: el repositorio incluye los JSON de `lm-eval` para HellaSwag y MMLU con el mismo motor, lo que facilita replicar la comparacion frente a BF16 y frente a GGUF Q8_0.
- Prototipado de asistentes multimodales: al conservar las torres de vision y audio en BF16, el modelo puede usarse para experimentos de descripcion de imagenes o comprension de audio sin degradar esas modalidades.
- Investigacion sobre cuantizacion de embeddings: el esquema "cashback" 4+4 en `embed_tokens` y `embed_tokens_per_layer` sirve como caso de estudio para quienes trabajan con vocabularios grandes y quieren preservar precision en la capa de entrada.
- Base para pipelines de evaluacion semantica: la model card referencia un piloto semantico con GSM8K e IFEval (200 items cada uno, juez DeepSeek-V3.2) que puede reutilizarse para medir el impacto de la cuantizacion en tareas generativas.

## Benchmarks y rendimiento

Resultados de `lm-eval` 0.4.13 con HFLM, un solo motor para todas las columnas, una L4, batch 8, transformers 5.24.1 y `<bos>` explicito (id 2):

| Tarea | Metrica | BF16 base | gecko 4-bit + embed cashback | Este repo (lineal cashback 3-bit) | GGUF Q8_0 |
|---|---|---:|---:|---:|---:|
| HellaSwag (10.042) | acc_norm | 57,83% ± 0,49 | 55,39% ± 0,50 | 57,50% ± 0,49 | 57,79% ± 0,49 |
| HellaSwag (10.042) | acc | 45,13% ± 0,50 | 43,46% ± 0,49 | 44,73% ± 0,50 | 45,05% ± 0,50 |
| MMLU (14.042) | acc | 57,56% ± 0,40 | 54,45% ± 0,40 | 57,43% ± 0,40 | 57,74% ± 0,40 |

Frente a BF16, el tier por defecto pierde −0,33, −0,40 y −0,13 puntos, dentro de un error estandar en todas las metricas. El residuo de 3 bits recupera +2,11 puntos en HellaSwag acc_norm y +2,98 en MMLU respecto a las lineales solo gecko. No se midio una columna GGUF Q6_K o Q4_K_M de tamano comparable en este harness. GSM8K e IFEval se cubren en un piloto semantico separado (200 items cada uno) cuyos resultados estan en el dataset Semantic-results-gemma-phi-lattice, pero no se reproducen cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la parte cuantizada ocupa 5374 MiB; el modelo BF16 completo son 9770 MiB. En modo `unrolled_bf16` se reconstruyen ambos flujos en BF16, por lo que el pico de memoria se acerca al del modelo base. En modo `low_vram_4bit` se mantienen los flujos empaquetados y se usan kernels Triton.
- GPU recomendadas: los benchmarks se ejecutaron en una NVIDIA L4. Para el modo BF16 desplegado se recomienda una GPU con al menos 16 GB de VRAM; para `low_vram_4bit`, una GPU con 8-12 GB puede ser suficiente, aunque no se documenta una cifra oficial.
- Cabe en GPU de consumo: no confirmado por la model card; por tamano (5374 MiB cuantizados mas overhead) es plausible en GPUs de 12-16 GB, pero no hay validacion publicada.
- Opciones de despliegue: el repositorio solo proporciona `phi_loader.py` (carga con transformers) y kernels Triton `phi_lut_gemm_2stream.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico artefacto GGUF referenciado es el del modelo base, usado como baseline de comparacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-e2b-it-phi-lattice-v2-cashback | no disponible | no disponible | apache-2.0 | `.pt` + loader | Cuantizacion 7,25 bits/peso; 5374 MiB cuantizados; HellaSwag 57,50%, MMLU 57,43% |
| google/gemma-4-E2B-it (BF16) | no disponible | no disponible | apache-2.0 | safetensors | Referencia BF16; 9770 MiB; HellaSwag 57,83%, MMLU 57,56% |
| GGUF Q8_0 del mismo modelo base | no disponible | no disponible | apache-2.0 | GGUF | 4814,5 MiB (solo LM); HellaSwag 57,79%, MMLU 57,74% |
| gemma-3-270m-it-phi-lattice-v2-cashback | no disponible | no disponible | apache-2.0 | `.pt` + loader | Validacion previa de la misma tecnica en un modelo menor |

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantizacion del checkpoint google/gemma-4-E2B-it; hereda los sesgos y limitaciones del modelo base, que no se documentan en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; no hay datos especificos.
- Idiomas: no se detalla la cobertura linguistica; la model card no lista idiomas soportados.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- Licencia: apache-2.0 segun la model card, pero conviene verificar la licencia del checkpoint base de Google, que puede imponer condiciones adicionales de uso comercial.
- Dependencia del checkpoint base: el loader descarga 9,77 GiB adicionales del repositorio de Google; el repositorio por si solo no es autosuficiente.
- Formato propietario: requiere `phi_loader.py` y no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI; la integracion en produccion exige trabajo adicional.
- Cobertura de evaluacion parcial: las torres de vision y audio solo se probaron en el tier anterior, no en este; GSM8K e IFEval estan en un piloto semantico separado con juez externo, no en el harness principal.
- Sin columna GGUF Q6_K/Q4_K_M comparable: no se puede concluir que esta cuantizacion sea mejor que las alternativas GGUF de tamano similar.
- Repositorio de autor unico con 90 descargas y 0 likes: sin validacion comunitaria amplia; usar con cautela en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-4-e2b-it-phi-lattice-v2-cashback
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Validacion previa en gemma-3-270m-it: https://huggingface.co/ununununununununununununununununununun/gemma-3-270m-it-phi-lattice-v2-cashback
- Validacion previa en Qwen3-4B-Instruct-2507: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-cashback
- Dataset GSM8K-Semantic: https://huggingface.co/datasets/ununununununununununununununununununun/GSM8K-Semantic
- Dataset IFEval-Semantic: https://huggingface.co/datasets/ununununununununununununununununununun/IFEval-Semantic
- Resultados semanticos: https://huggingface.co/datasets/ununununununununununununununununununun/Semantic-results-gemma-phi-lattice
