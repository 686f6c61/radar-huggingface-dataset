# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una cuantizacion en formato MLX de 2 bits del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, publicada por Xylolabs. Se trata de una variante "uncensored" (abliterated) del modelo Mistral 5 Flash Preview de Mistral AI, un transformer de arquitectura mixture-of-experts (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones de parametros activos por token. El modelo base fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition y esta orientado a cargas de trabajo agenticas y de programacion.

La relevancia de esta ficha concreta reside en la cuantizacion: el repositorio empaqueta pesos MLX de 2 bits para los expertos enrutados (con `group_size=128`), 4 bits para atencion y FFN, y 8 bits para embeddings, cabeza de salida y latentes, con el objetivo de que el modelo quepa en 128 GB de memoria unificada de Apple Silicon (116,78 GiB). La vision se omite en esta variante, por lo que es un modelo solo de texto. El repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` aun estaba pendiente en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Mistral Large 5 / NemoChonk |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 2-bit (expertos enrutados, `group_size=128`), 4-bit (atencion y FFN), 8-bit (embeddings, cabeza, latentes) |
| Idiomas soportados | 40+ idiomas segun la model card del upstream (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (MLX), tokenizer `tekken.json` |
| Tamano del repositorio | 125,4 GB |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Solo texto en esta cuantizacion (la vision se omite) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura mixture-of-experts que combina 422,1B parametros totales con 24,1B activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso de tamano equivalente. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. La model card del upstream menciona fortalezas especificas en cargas agenticas y de programacion, incluyendo uso de herramientas multi-paso y tareas de horizonte largo, asi como una ventana de contexto de 1M tokens.

La variante "Uncensored" ha sido sometida a un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) antes de la cuantizacion. La cuantizacion MLX aplica 2 bits a los expertos enrutados con `group_size=128`, 4 bits a las capas de atencion y FFN, y 8 bits a embeddings, cabeza de salida y latentes. El repositorio no documenta el numero de tokens de entrenamiento ni la composicion del dataset, y no se especifica si hubo RLHF o DPO en el modelo base. La model card del upstream indica que el soporte de `mistral_large5` en `mlx-lm` estaba pendiente, por lo que el repositorio incluye un cargador Metal independiente.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles (low, high, max) por peticion.
- Programacion y tareas de codigo, con fortalezas declaradas en cargas agenticas.
- Uso de herramientas y function calling multi-paso.
- Razonamiento multi-paso y tareas de horizonte largo (agentes).
- Contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues en 40+ idiomas.
- Etiquetas think para modo de razonamiento (mencionadas en la model card del upstream).
- En esta cuantizacion concreta, solo texto: la entrada de imagen se omite respecto al modelo base.

## Casos de uso

- Copilotos de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD y editores mediante function calling y tool use, con la ventana de 1M tokens para mantener contexto de repositorios grandes.
- Agentes autonomos de multiple paso: la combinacion de esfuerzo de razonamiento configurable (low/high/max) y soporte de herramientas permite descomponer tareas largas y ajustar latencia frente a precision por peticion.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas sin troceado agresivo.
- Atencion al cliente automatizada multi-turno: el contexto largo y el soporte multilingue (40+ idiomas) permiten mantener conversaciones extensas con historial completo.
- Generacion de codigo en produccion: el modelo puede emitir llamadas a funciones y estructuras JSON validadas, integrándose en pipelines de despliegue automatizado.
- Investigacion sobre modelos abliterated: esta variante permite estudiar el efecto de la abliteration y de la cuantizacion agresiva (2 bits) sobre el comportamiento del modelo, con metricas KL publicadas frente al modelo nativo.
- Despliegue local en Apple Silicon: el formato MLX de 2 bits esta pensado para ejecutarse en equipos con 128 GB de memoria unificada, habilitando inferencia local de un modelo de 422B parametros.

## Benchmarks y rendimiento

La model card del repositorio publica metricas de calidad de la cuantizacion frente al modelo nativo `mistralai/NemoChonk-Flash-422B-A24B-Preview` (referencia sin modificar), medidas sobre WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens, incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 125,39 GB | 2,38 | 0,31756 | 0,44349 | 0,16039 | 0,34881 | 81,19% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 125,4 GB y la model card indica que cabe en 128 GB de memoria unificada de Apple Silicon (116,78 GiB).
- GPU recomendadas para el modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300, segun la model card del upstream.
- En consumer GPU: esta cuantizacion esta disenada para Apple Silicon de 128 GB; no se documenta soporte para GPUs consumer NVIDIA en esta variante MLX.
- Opciones de despliegue: MLX con el cargador incluido `mlx_mistral_large5.py` (soporte upstream de `mlx-lm` pendiente en el momento de la publicacion); el modelo base menciona vLLM en sus tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit (esta ficha) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX 2-bit, solo texto |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (base de esta cuantizacion) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pesos sin cuantizar, multimodal |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (referencia nativa) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, multimodal, precision no documentada |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La variante es "uncensored" (abliterated): se ha eliminado el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danoso y requiere filtros adicionales en produccion.
- La cuantizacion a 2 bits introduce degradacion medible: Mean KL de 0,31756 frente al modelo nativo, con Wiki KL de 0,44349 y Top-1 del 81,19%.
- La vision se omite en esta cuantizacion; el modelo solo procesa texto.
- El soporte de `mistral_large5` en `mlx-lm` estaba pendiente, por lo que se depende de un cargador Metal independiente incluido en el repositorio.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en produccion.
- La model card del upstream indica que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- No se documentan sesgos conocidos especificos ni el numero de tokens de entrenamiento del modelo base en la informacion disponible.
- El modelo es de gran tamano (125,4 GB en esta cuantizacion) y no cabe en GPUs consumer convencionales; su despliegue local requiere Apple Silicon de 128 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base (uncensored): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Referencia nativa: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de Xylolabs (cargador y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face (enlace relativo a la model card)
