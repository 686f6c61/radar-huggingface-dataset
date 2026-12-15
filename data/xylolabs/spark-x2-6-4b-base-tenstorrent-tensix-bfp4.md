# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion en bloque de punto flotante (block floating point, BFP) del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs y orientada especificamente al hardware Tensix de Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura y el comportamiento del base original, pero almacena las matrices de MLP y atencion en formato `bfloat4_b` (BFP4), dejando el resto de pesos en bf16, lo que reduce el tamano empaquetado a 2,798 GB.

El objetivo es doble: por un lado, ofrecer una representacion compatible con el stack `tt-metal`/`ttnn` de Tenstorrent, que requiere formatos de bloque especificos para sus unidades de calculo; por otro lado, minimizar la degradacion numerica frente al modelo en BF16. Segun la model card, la divergencia media KL respecto a BF16 es de 0,03158 sobre 8.188 posiciones de texto en ingles y coreano. Se trata de un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.

Es relevante ahora porque el ecosistema de aceleradores Tensix esta creciendo y la disponibilidad de pesos pre-cuantizados especificos para esa arquitectura sigue siendo escasa. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificacion de rejilla (`verify_grid.py`) para reproducir el formato en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Spark; codigo `configuration_spark.py` y `modeling_spark.py` del base XHToken/Spark-X2.6-4B-Base) |
| Parametros totales | No disponible verificado; el nombre del base indica 4B (el recuento de parametros de la ficha de Hugging Face no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona mascaras causales y de ventana deslizante, pero sin cifra de contexto) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLP y atencion con resto en bf16; BFP8 (`bfloat8_b`) en MLP y atencion con resto en bf16; tambien existe una variante GGUF Q4_K_M en otro repositorio |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en rejilla Tensix (carpetas `bfp4/` y `bfp8/`); scripts `pack_tensix.py` y `verify_grid.py` incluidos |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base XHToken/Spark-X2.6-4B-Base, que es un transformer de tipo decoder-only para generacion de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el base paso por fases de RLHF o DPO. La innovacion tecnica principal de esta publicacion no es el entrenamiento, sino el formato de cuantizacion: block floating point con bloques `bfloat4_b` y `bfloat8_b`, que comparten un exponente por bloque y mantienen la mantisa en precision reducida, un formato que las unidades Tensix consumen de forma nativa.

Un detalle tecnico relevante: las 36 matrices fusionadas `q_k_v_proj` se almacenan en el orden de filas del modelo base, pero solo caen sobre la rejilla BFP4 en el orden de filas del dispositivo. Por eso el repositorio incluye `verify_grid.py`, que comprueba que la rejilla es correcta antes de ejecutar. La model card tambien advierte de que el codigo del modelo carga con `trust_remote_code=True` y esta pensado para transformers 4.57.1; en transformers 5.x requiere dos cambios (`_tied_weights_keys` como mapa y pasar `inputs_embeds` en lugar de `input_embeds` a `create_causal_mask` y `create_sliding_window_causal_mask`).

## Capacidades

- Generacion de texto autoregresiva en ingles y chino; es un modelo base preentrenado, por lo que continua texto y no sigue instrucciones de forma fiable.
- Razonamiento y codigo: no hay evidencia publicada en la informacion disponible sobre capacidades especificas de razonamiento, matematicas o programacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del repositorio.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Compatibilidad nativa con el stack `tt-metal`/`ttnn` de Tenstorrent para ejecucion en Wormhole y Blackhole.
- Incluye plantilla de chat heredada del repositorio base, aunque al ser un modelo base no esta ajustado para conversacion.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Wormhole y Blackhole: el formato BFP4 esta disenado para cargarse directamente en las unidades Tensix mediante `ttnn`, evitando conversion en tiempo de ejecucion y aprovechando el ahorro de memoria de 2,798 GB empaquetados frente a los 4,685 GB de la variante BFP8.
- Prototipado de pipelines de generacion de texto en ingles y chino sobre hardware no-GPU: util en entornos de investigacion que ya disponen de tarjetas Tenstorrent y quieren evaluar modelos de ~4B sin depender de CUDA.
- Fine-tuning posterior sobre el modelo cuantizado o sobre el base: al ser un modelo base con licencia Apache 2.0, se puede usar como punto de partida para ajuste supervisado en tareas de dominio (resumen, clasificacion, generacion tecnica) antes de volver a cuantizar.
- Investigacion en cuantizacion de bloque: el par BFP4/BFP8 con metricas KL publicadas (0,03158 y 0,00029 sobre 8.188 posiciones) sirve como referencia reproducible para estudiar el impacto de la precision reducida en modelos de 4B.
- Evaluacion comparativa de formatos: el repositorio enlaza una variante GGUF Q4_K_M (2,600 GB, KL 0,02702) que permite comparar BFP4 frente a cuantizacion de llama.cpp en el mismo modelo base.
- Generacion de texto en continuacion para tareas de completado de codigo o documentos en ingles y chino, siempre que se acepte que no hay ajuste de instrucciones y que la calidad depende del prompt.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 reduce el peso empaquetado por debajo de 3 GB, lo que facilita su carga en dispositivos con memoria limitada del acelerador.

## Benchmarks y rendimiento

La model card solo publica metricas de divergencia KL respecto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP y atencion `bfloat4_b`; resto bf16 | 2,798 | 0,03158 |
| Xylolabs BFP8 | MLP y atencion `bfloat8_b`; resto bf16 | 4,685 | 0,00029 |
| Xylolabs Q4_K_M (llama.cpp) | GGUF Q4_K_M | 2,600 | 0,02702 |

La KL se calcula sobre 8.188 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma verificada. El recuento de parametros de la ficha de Hugging Face no esta verificado y la model card no infiere VRAM a partir del tamano de pesos. Como referencia, el repositorio empaquetado ocupa 16,4 GB en total y la carpeta `bfp4/` pesa 2,798 GB empaquetados.
- GPU recomendadas: no aplica directamente; el modelo esta orientado a aceleradores Tenstorrent Wormhole y Blackhole con el stack `tt-metal`/`ttnn`. No se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; no se documenta ejecucion en CUDA.
- Opciones de despliegue: `ttnn`/`tt-metal` sobre Wormhole y Blackhole para las variantes BFP4 y BFP8; para llama.cpp existe una variante GGUF Q4_K_M en un repositorio separado (Xylolabs/Spark-X2.6-4B-Base-GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de ejecucion: es necesario ejecutar `pack_tensix.py` y `verify_grid.py` sobre la carpeta `bfp4/` antes de cargar los pesos en dispositivo, y usar `trust_remote_code=True` con transformers 4.57.1 (o aplicar los dos cambios indicados para transformers 5.x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 | ~4B (segun nombre del base; no verificado) | No disponible | BFP4 (`bfloat4_b`) para Tensix | Apache 2.0 | Hugging Face, 44 descargas |
| Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP8 | ~4B (segun nombre del base; no verificado) | No disponible | BFP8 (`bfloat8_b`) para Tensix | Apache 2.0 | Hugging Face (mismo repositorio, carpeta `bfp8/`) |
| Spark-X2.6-4B-Base-GGUF (Q4_K_M) | ~4B (segun nombre del base; no verificado) | No disponible | GGUF Q4_K_M para llama.cpp | Apache 2.0 | Hugging Face (repositorio separado) |
| XHToken/Spark-X2.6-4B-Base | ~4B (segun nombre) | No disponible | BF16 original | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la unica metrica comparable es la KL frente a BF16 recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones de forma fiable y la plantilla de chat heredada no implica ajuste conversacional.
- La cuantizacion BFP4 introduce una divergencia media KL de 0,03158 frente a BF16, notablemente mayor que la de BFP8 (0,00029); para tareas sensibles a precision conviene evaluar BFP8 o el base en BF16.
- Las 36 matrices `q_k_v_proj` solo caen en la rejilla BFP4 en el orden de filas del dispositivo; cargarlas sin ejecutar `pack_tensix.py` y `verify_grid.py` puede producir resultados incorrectos.
- Compatibilidad de version: el codigo del modelo esta pensado para transformers 4.57.1 y requiere dos cambios para transformers 5.x.
- Idiomas limitados a ingles y chino; no hay soporte documentado para castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo base sin ajuste, la generacion puede derivar en contenido incoherente con prompts ambiguos.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente y no cuenta con respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
