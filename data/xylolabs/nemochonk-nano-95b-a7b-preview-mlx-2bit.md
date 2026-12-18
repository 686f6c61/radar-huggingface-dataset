# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo Mistral 5 Nano Preview (NemoChonk 95B), publicado por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parametros totales con 6,7B activos por token, desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. Esta variante cuantizada reduce el peso del repositorio a 32,5 GB para que quepa en 36 GB de memoria unificada de Apple Silicon.

El modelo base esta disenado para cargas de produccion de alto volumen con un pie de hardware pequeno (una H100 o H200 en FP8) y una ventana de contexto de 1M tokens, con entrada multimodal de texto e imagen. La cuantizacion de Xylolabs aplica 2 bits a los expertos enrutados, 4 bits a atencion y FFN compartida, 8 bits a embeddings y proyecciones latentes, y mantiene los pesos de vision en BF16.

Su relevancia actual radica en que permite ejecutar un modelo fronterizo de ~95B en un Mac con memoria unificada, algo inviable con los pesos originales en MXFP4, a costa de una degradacion medible en perplejidad (KL medio de 0,232 frente a la referencia MXFP4 + BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia mistral_large5 |
| Parametros totales | 95,2B (modelo base); la cuantizacion no altera el numero de parametros |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit affine (group_size=128) en expertos enrutados; 4-bit affine (group_size=64) en atencion y FFN compartida; 8-bit affine (group_size=64) en embeddings, head y proyecciones latentes; BF16 en vision |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), tokenizador tekken.json |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parametros totales y 6,7B activos, lo que reduce el coste de inferencia por token a pesar del tamano del modelo. La model card del modelo base indica que fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262.000 tokens. La precision nativa del modelo base es MXFP4, y esta variante aplica una cuantizacion mixta por capas sobre esa referencia.

La cuantizacion de Xylolabs utiliza un esquema diferenciado por tipo de peso: los expertos enrutados (la mayor parte de los parametros) se cuantizan a 2 bits con group_size=128; atencion y FFN compartida a 4 bits con group_size=64; embeddings, head y proyecciones latentes a 8 bits con group_size=64; y los pesos de vision permanecen en BF16. El resultado son 2,59 bits por peso (bpw) de media y un repositorio de 32,48 GB. El repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` aun estaba pendiente en el momento de publicacion.

## Capacidades

- Generacion de texto, razonamiento y codigo en un modelo MoE de 95,2B con 6,7B activos.
- Entrada multimodal: texto e imagen como entrada, texto como salida (`image-text-to-text`).
- Razonamiento configurable por peticion con tres niveles de esfuerzo: low, high (por defecto) y max.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Capacidad de flujos agenticos y descomposicion de tareas en pasos explicitos con llamada a herramientas (segun las guias de prompting de la model card).
- Muestreo recomendado: temperature=1.0, top_p=1.0, min_p=0.005.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Copilotos de chat de alto volumen: el modelo activa solo 6,7B parametros por token, lo que mantiene bajo el coste de inferencia en produccion y permite servir conversaciones multi-turno con la ventana de 1M tokens.
- Generacion de codigo en pipelines de CI/CD: el modelo base esta orientado a generacion de codigo; en esta variante cuantizada se usaria en un Mac con memoria unificada para tareas de revision o generacion asistida en local.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas en una sola pasada, con el nivel de esfuerzo de razonamiento ajustado por peticion.
- Flujos agenticos de varios pasos: la model card recomienda descomponer la tarea en pasos explicitos y definir las herramientas disponibles; el nivel de esfuerzo max se reserva para razonamiento complejo.
- Procesamiento multimodal de imagenes y texto: al conservar los pesos de vision en BF16, la variante mantiene la entrada de imagen del modelo base para tareas como extraccion de informacion de capturas o documentos escaneados.
- Traduccion y resumen multilingue: el modelo base cubre aproximadamente 50 idiomas, adecuado para resumen y traduccion en entornos con varios idiomas.
- Investigacion y ajuste fino local: el modelo base se presenta como apto para que investigadores lo ejecuten y ajusten en local; esta cuantizacion facilita la ejecucion en Apple Silicon.

## Benchmarks y rendimiento

La model card de esta variante cuantizada publica una comparacion frente a la referencia nativa MXFP4 + BF16 en WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens):

| Variante | Tamano | bpw | KL medio | KL WikiText | KL chat | KL retenido | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 2,59 | 0,23215 | 0,23274 | 0,17620 | 0,28753 | 81,47% | 7/7 |

La model card del modelo base incluye una tabla del Artificial Analysis Intelligence Index v5.0.2 que compara Mistral 5 Nano Preview (Max) con Inkling 2 Small (594B totales, 17B activos) y Qwen4 35B A3B (xhigh), pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Memoria unificada: la model card indica que la cuantizacion cabe en 36 GB de memoria unificada de Apple Silicon; el repositorio ocupa 32,48 GB.
- GPU recomendadas para el modelo base: 1x H100 o 1x H200 en FP8.
- Esta variante esta pensada para Apple Silicon con MLX y Metal; no se documentan requisitos para GPU NVIDIA en la informacion disponible.
- Despliegue: `mlx` y `mlx-lm` (con el cargador incluido `mlx_mistral_large5.py`), `mistral-common` para el tokenizador y `huggingface-hub` para la descarga.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit (esta variante) | 95,2B / 6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX 2-bit, 32,48 GB |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, MXFP4 |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | no disponible | no disponible |

Las dos alternativas aparecen en la tabla del Artificial Analysis Intelligence Index v5.0.2 de la model card del modelo base, pero no se dispone de sus resultados numericos ni de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion medible: KL medio de 0,23215 frente a la referencia MXFP4 + BF16, con un Top-1 del 81,47% y KL retenido de 0,28753.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no es una licencia abierta estandar; es necesario revisar `LICENSE.md` antes de uso comercial.
- El soporte upstream de `mistral_large5` en `mlx-lm` estaba pendiente en el momento de publicacion, por lo que se depende del cargador incluido en el repositorio.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun su model card.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de tamano provienen de la model card del modelo base y de la propia cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
