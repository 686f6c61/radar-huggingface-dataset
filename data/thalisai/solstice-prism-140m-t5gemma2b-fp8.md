# ThalisAI/solstice-prism-140m-t5gemma2b-fp8

## Resumen

Solstice Prism 140M fp8 es la version cuantizada a 8 bits en coma flotante (weight-only fp8) del codificador de texto Solstice Prism 140M de ThalisAI, un modelo de extraccion de caracteristicas disenado para actuar como text encoder del generador de pixel art Solstice 62M. Se trata de un derivado destilado del encoder T5Gemma-2b de Google: 140 millones de parametros que sustituyen al encoder original de 2.000 millones para reducir coste de inferencia en un pipeline de difusion.

La version fp8 ocupa 162 MB en disco (frente a 638 MB en fp32) y requiere 0,15 GB de VRAM frente a 0,60 GB, aproximadamente una cuarta parte. Segun las mediciones del autor sobre una RTX A6000 con 16 captions y dos bloques de semilla, la salida mantiene un solapamiento de silueta del 97,5 % respecto al encoder fp32, con una diferencia de color media de 7,3 sobre 255.

La revision actual (25 de diciembre de 2026) se cuantiza sobre la version 3 del modelo base, que amplia el vocabulario a 85.895 filas (antes 57.785), mejora el tratamiento de mayusculas y erratas e incorpora 32 tokens reservados `<unusedN>`. Su relevancia practica es acotada pero clara: permite ejecutar el pipeline Solstice en GPUs de consumo o en CPU con una penalizacion visual pequena, sin paso de conversion y con carga directa mediante transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado destilado de T5Gemma-2b; clases `SolsticePrismModel` / `configuration_solstice_prism.py`) |
| Parametros totales | 140 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only fp8 (`float8_e4m3fn`) con una escala bf16 por fila de salida; formato `solstice-fp8-rows` |
| Idiomas soportados | No disponible (tokenizer de Gemma sin modificar; hereda la cobertura del upstream, no declarada en la ficha) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma); sujeto a Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 162 MB) |

## Arquitectura y entrenamiento

El modelo es un codificador de texto de tipo transformer basado en T5Gemma, destilado en el proyecto Solstice Prism para reemplazar al encoder T5Gemma-2b. Las capas lineales y de embedding almacenan `<module>.weight` en `float8_e4m3fn` y `<module>.weight_scale` en bf16, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (normalizaciones, sesgos y la tabla de remapeo de tokens) conserva su dtype original. Las claves son los nombres estandar del state dict y los metadatos del fichero declaran el formato `solstice-fp8-rows`.

La cuantizacion es exclusivamente de pesos: las activaciones se calculan en bf16 (CUDA) o fp32 (CPU), por lo que no hay ganancia de velocidad, solo de memoria y tamano de descarga. El tokenizer es el de Gemma sin modificar. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La version 3 del modelo base amplia la tabla de vocabulario a 85.895 entradas e incorpora 32 tokens de activacion `<unusedN>`.

## Capacidades

- Extraccion de caracteristicas y embeddings de texto (pipeline `feature-extraction`), sin cabeza generativa.
- Actua como text encoder condicionante para el modelo de difusion Solstice 62M de pixel art.
- Salida en forma de representaciones internas consumidas directamente por el pipeline de generacion de imagenes.
- Carga directa con transformers (requiere PyTorch 2.1 o superior y una version de safetensors que reconozca `F8_E4M3`).
- Ejecucion en CUDA (computo en bf16) y en CPU (computo en fp32).
- Integracion con ComfyUI mediante el nodo externo Pixel Art Nodes (`Solstice Prism 140M fp8`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es un encoder puro.

## Casos de uso

- Generacion de sprites de pixel art con Solstice 62M en GPUs de 8 GB o menos: sustituir el encoder fp32 por esta variante libera 0,45 GB de VRAM (0,15 GB frente a 0,60 GB) sin cambiar el codigo de carga, lo que permite ejecutar el pipeline completo en tarjetas de gama media.
- Despliegue en CPU: el modelo computa en fp32 sobre CPU y el fichero de 162 MB cabe en memoria sin GPU, apto para entornos sin acelerador donde se generen lotes pequenos de imagenes.
- Integracion en ComfyUI: el nodo Pixel Art Text Encoder Loader lista este modelo por nombre y puede descargarlo automaticamente con `allow_download`, util para flujos de trabajo de artistas que no quieren gestionar pesos a mano.
- Prototipado rapido de prompts de pixel art: el modelo acepta descripciones en lenguaje natural con mayusculas y erratas (mejora introducida en la version 3) y las convierte en condicionamiento para el generador.
- Distribucion y empaquetado de modelos: al reducir el repositorio a 0,3 GB totales, es adecuado para bundles de modelos en herramientas de escritorio o notebooks con cuotas de descarga.
- Control de calidad visual en experimentos: con un solapamiento de silueta del 97,5 % frente a fp32, sirve para iterar prompts y comparar resultados antes de fijar la configuracion final con el encoder de mayor precision.
- Uso como encoder de respaldo en pipelines de investigacion sobre difusion: los 32 tokens de activacion `<unusedN>` permiten anadir condicionamiento adicional sin reentrenar el tokenizer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente una comparacion de fidelidad de salida del pipeline Solstice 62M Regular, medida en una RTX A6000 con 30 pasos Heun y guidance 4, sobre 16 captions y dos bloques de semilla comparados con el sprite del encoder fp32 para el mismo ruido:

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 140M fp32 | 0,60 GB | 2,1 s | referencia | referencia |
| Este fichero (fp8) | 0,15 GB | 2,2 s | 97,5 % | 7,3 |

El tiempo de carga es practicamente identico (2,2 s frente a 2,1 s) y no hay ganancia de velocidad de inferencia porque las activaciones se computan en bf16 o fp32.

## Requisitos de hardware

- VRAM del encoder: 0,15 GB en fp8 (0,60 GB en fp32), segun medicion del autor.
- Tamano en disco: 162 MB para `model_fp8.safetensors`; 0,3 GB para el repositorio completo.
- GPU de referencia en las mediciones: NVIDIA RTX A6000.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o mas de VRAM, teniendo en cuenta que la VRAM restante debe cubrir el modelo de difusion Solstice 62M.
- Opciones de despliegue verificadas: script `generate.py` del proyecto Solstice 62M (`--text-encoder prism-140m-fp8`), carga local con `--text-encoder-dtype fp8`, y ComfyUI mediante Pixel Art Nodes.
- Tambien funciona en CPU (computo en fp32), aunque no se publican cifras de latencia ni throughput.
- Dependencias: PyTorch 2.1 o superior y safetensors con soporte de `F8_E4M3`; se requiere `trust_remote_code` por el codigo personalizado (`modeling_solstice_prism.py`).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria GPU | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-prism-140m-t5gemma2b-fp8 (este) | 140 M | weight-only fp8 | 0,15 GB | No disponible | Gemma Terms | Fidelidad 97,5 % de silueta frente a fp32 |
| ThalisAI/solstice-prism-140m-t5gemma2b (fp32) | 140 M | ninguna | 0,60 GB | No disponible | Gemma Terms | Referencia del proyecto, 638 MB |
| T5Gemma-2b (encoder original) | ~2.000 M | ninguna | No disponible | No disponible | Gemma Terms | Sustituido por el destilado de 140 M en Solstice |
| ThalisAI/solstice-62m-pixel-art | 62 M (modelo generador) | no disponible | No disponible | No disponible | No disponible | Modelo de difusion al que sirve este encoder, no comparable directamente |

## Limitaciones y advertencias

- La cuantizacion fp8 modifica algunos pixeles: segun el autor, cambia varios puntos porcentuales de la silueta y algunos tonos respecto a fp32. Para el resultado mas fiel a las condiciones de entrenamiento hay que usar el encoder fp32 o bf16.
- Sin ganancia de velocidad: solo se cuantizan los pesos, no las activaciones, asi que el modelo no acelera la inferencia.
- Es un encoder de texto sin cabeza generativa: no produce respuestas, codigo ni razonamiento, y no admite tool calling ni uso como agente.
- Longitud de contexto e idiomas soportados no declarados en la informacion disponible.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy aplicable; conviene revisar las restricciones antes de un uso comercial, y el fichero NOTICE documenta los cambios realizados sobre el modelo original.
- Requiere `trust_remote_code` por incluir codigo de modelado personalizado, lo que implica revisar `modeling_solstice_prism.py` antes de ejecutarlo en entornos productivos.
- Dependencia de versiones recientes de PyTorch y safetensors; con versiones anteriores la carga de `float8_e4m3fn` puede fallar.
- La revision `06c975ea03514f856bfeb9f40f6a174caaa77cd4` corresponde a la version 2 (vocabulario de 57.785 entradas); fijar esa revision cambia el comportamiento en mayusculas, erratas y tokenizacion.
- No hay datos de sesgos ni de evaluacion de alucinacion porque el modelo no genera texto libre; el riesgo se traslada al pipeline de generacion de imagenes que lo consume.
- El proyecto tiene adopcion baja (117 descargas, 0 likes en el momento de la consulta), sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b-fp8
- Modelo base (fp32): https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo generador Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
