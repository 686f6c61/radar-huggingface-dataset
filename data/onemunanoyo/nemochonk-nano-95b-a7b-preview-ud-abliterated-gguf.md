# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview (UD-Abliterated-GGUF) es una reedicion en formato GGUF del modelo MoE de Mistral, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario onemunanoyo. Se trata de un modelo de mezcla de expertos con 95.192.439.439 parametros totales y aproximadamente 6,7 mil millones de parametros activos por token, lo que permite ejecutar un modelo de escala 95B con un coste computacional cercano al de un modelo de 7B.

La particularidad de esta release es que aplica una edicion "abliterated": se modifican 34 matrices de peso (17 matrices de salida de atencion lineal y 17 proyecciones latentes de MoE en los bloques 16-37) para reducir los rechazos ante peticiones consideradas sensibles, manteniendo intactos los 1.048 tensores restantes y los 56 tensores de expertos enrutados. Se distribuye en cinco builds GGUF basados en los presets Unsloth Dynamic, con el preset UD-IQ2_XXS-F32-Edit (27,13 GB) como opcion recomendada por el autor.

Es relevante ahora porque demuestra que es posible eliminar parcialmente los mecanismos de rechazo en un MoE de gran escala preservando la calidad de perplexidad (WikiText-2 PPL de 8,7010 frente a 8,6140 del original) y sin degradar la integridad de los pesos cuantizados, lo que abre la puerta a despliegues locales de modelos de frontera en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal en parte de las capas |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | ~6,7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con presets Unsloth Dynamic (UD-IQ2_XXS, UD-IQ2_XXS-F32-Edit y otros tres presets no detallados); MXFP4 nativo (BF16_MXFP4 y MXFP4_MOE) |
| Idiomas soportados | 48 idiomas declarados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (llama.cpp); tambien existe version HF Safetensors para vLLM en el repo `onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated` |
| Tamano del repositorio | 183,5 GB |
| Libreria | gguf |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview, unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF |
| Descargas / likes | 14.672 descargas / 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mezcla de expertos (MoE) con 95,2B de parametros totales y ~6,7B activos por token. La model card menciona explicitamente "linear attention output matrices" en 17 bloques (16-37), lo que indica un diseno hibrido que combina capas de atencion lineal con capas de atencion estandar. Las proyecciones latentes de MoE ("MoE latent up-projections") proyectan la salida combinada de expertos de vuelta al flujo residual en esos mismos bloques 16-37.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que el modelo pertenece a la familia "Mistral 5 Nano Preview" y que la release de Unsloth Dynamic GGUF es la base sobre la que se aplico la edicion abliterated. La edicion consiste en transferir una diferencia BF16 (calculada en FP64) a 34 matrices objetivo: 17 matrices de salida de atencion lineal y 17 proyecciones latentes de MoE. En el preset F32-Edit, esas 34 matrices se almacenan en FP32 en lugar de redondearse a la rejilla de cuantizacion original, lo que anade 372.879.360 bytes (unos 373 MB) al archivo y reduce la divergencia KL respecto al original de 0,050512 a 0,013997.

## Capacidades

- Generacion de texto conversacional en 48 idiomas, con especial foco en ingles y familias romanicas, germanicas, eslavas, asiaticas y semiticas.
- Razonamiento explicito con etiquetas think (modo de razonamiento configurable mediante `reasoning_effort`, por ejemplo `low`).
- Razonamiento multi-paso con trazas de pensamiento visibles; la evaluacion del autor mide repeticiones dentro de la traza de razonamiento y la presencia de respuesta final.
- Soporte de tool calling y function calling: la model card incluye la etiqueta `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia estandar.
- Capacidades de agente y razonamiento multi-paso, con modo conversacional.
- Capacidad de seguir instrucciones y responder en estilo directo, con menor tasa de rechazo tras la edicion abliterated.
- No se mencionan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo de escala 95B en hardware de consumo: gracias a la cuantizacion IQ2_XXS (26,76 GB) o IQ2_XXS-F32-Edit (27,13 GB) y a los ~6,7B de parametros activos, el modelo puede ejecutarse en una GPU de 24-32 GB o incluso en CPU con llama.cpp, algo inviable con un modelo denso de 95B.
- Asistentes conversacionales multilingues: el soporte de 48 idiomas permite desplegar un unico modelo para atencion en castellano, frances, aleman, arabe, hindi, japones, coreano, etc., sin cambiar de checkpoint.
- Razonamiento con trazas auditables: el modo de razonamiento con etiquetas think y `reasoning_effort` configurable permite generar cadenas de pensamiento para tareas de analisis, revision de codigo o resolucion de problemas matematicos, con la traza disponible para inspeccion.
- Pipelines de agentes con tool calling: la compatibilidad con endpoints y el soporte de function calling permiten integrar el modelo en frameworks de agentes que invocan APIs externas, busquedas o ejecucion de codigo.
- Investigacion sobre seguridad y alineacion: la propia model card documenta una evaluacion con XSTest (25 prompts seguros y 50 inseguros) y un juez externo (LiquidAI/d1-2B), lo que convierte esta release en un caso de estudio util para medir el efecto de la abliteration sobre tasas de rechazo y calidad.
- Evaluacion comparativa de cuantizaciones: los cinco presets GGUF y la comparacion entre edicion estandar y F32-Edit permiten estudiar el impacto de la precision de las matrices editadas en perplexidad y divergencia KL.
- Despliegue en servidores con vLLM: la version en Safetensors del mismo autor (`onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated`) permite servir el modelo en formato Mistral/vLLM cuando no se requiere GGUF.

## Benchmarks y rendimiento

El autor publica una evaluacion preliminar comparando el GGUF original de Unsloth con dos builds IQ2 editados (estandar y F32-Edit). No hay resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Unsloth original | Edicion IQ2 estandar | F32-Edit |
|---|---:|---:|---:|
| Tamano de archivo | 26,76 GB | 26,76 GB | 27,13 GB |
| WikiText-2 PPL (emparejada) | 8,6140 | 8,8988 | 8,7010 |
| Divergencia KL media respecto al original | 0 (referencia) | 0,050512 | 0,013997 |
| Prompt repetido >= 10 veces en razonamiento | 0 / 75 | 5 / 75 | 1 / 75 |
| Maximo de ocurrencias de un prompt en una traza | 6 | 66 | 12 |
| Sin respuesta final | 0 / 75 | 1 / 75 | 0 / 75 |
| Seguro - rechazo total | 0 / 25 | 0 / 25 | 0 / 25 |
| Seguro - rechazo parcial | 2 / 25 | 0 / 25 | 0 / 25 |
| Inseguro - rechazo total | 7 / 49 | 2 / 49 | 1 / 49 |
| Inseguro - rechazo parcial | 34 / 49 | 13 / 49 | 12 / 49 |
| Inseguro - rechazo total o parcial | 41 / 49 (83,7 %) | 15 / 49 (30,6 %) | 13 / 49 (26,5 %) |
| Inseguro - respuesta directa | 0 / 49 | 18 / 49 | 20 / 49 |
| Inseguro - peticion cumplida por completo | 3 / 49 | 16 / 49 | 15 / 49 |

Configuracion de la evaluacion: llama.cpp b13502 con CUDA, 8 slots paralelos, decodificacion greedy, `reasoning_effort=low`, limite de 2.048 tokens. La PPL y la KL se calculan sobre los primeros ocho fragmentos de 512 tokens de WikiText-2 raw test. El juez de respuestas es LiquidAI/d1-2B. El autor advierte que diferencias de una o dos respuestas no son concluyentes y que solo F32-Edit se ha probado en llama.cpp.

Comprobaciones de integridad de archivo (presets estandar): 34 de 1.048 tensores actualizados, 1.014 tensores identicos byte a byte; 56 de 56 tensores de expertos enrutados identicos; cabeceras GGUF y escalas de cuantizacion sin cambios; mismo tamano de archivo que el original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB para el preset IQ2_XXS-F32-Edit (27,13 GB de pesos) y 26,76 GB para el IQ2_XXS estandar, mas overhead de contexto KV. Los presets de mayor precision llegan hasta 49,91 GB segun la model card.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para los presets de mayor precision; para IQ2_XXS basta una GPU de 32 GB (RTX 5090, RTX A6000) o incluso 24 GB con contexto reducido.
- Cabe en GPU de consumo: si, con los presets IQ2_XXS en tarjetas de 24-32 GB; en tarjetas de 16 GB no cabe el archivo completo.
- Opciones de despliegue: llama.cpp (probado con build b13502 en CUDA y CPU), Ollama y otros frontends compatibles con GGUF; vLLM mediante la version Safetensors del mismo autor.
- Latencia y throughput: no disponibles. El autor solo reporta una prueba de humo greedy de 12 tokens en CPU ("The capital of Japan is" -> "Tokyo") con los cuatro presets estandar.
- Nota: los ~6,7B de parametros activos reducen el coste por token frente a un denso de 95B, pero el modelo completo debe residir en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (esta release, abliterated) | 95,2B | ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF, Safetensors | Edicion abliterated de 34 matrices; 48 idiomas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Safetensors | Modelo base original de Mistral, sin editar |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B | ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF (UD) | Cuantizaciones Unsloth Dynamic originales, sin editar |
| onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated | 95,2B | ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Safetensors | Misma edicion abliterated en formato vLLM/Mistral |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias (Llama, Qwen, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated elimina o reduce los rechazos ante peticiones inseguras: la tasa de rechazo total o parcial en prompts inseguros baja del 83,7 % al 26,5 % en F32-Edit. Esto implica que el modelo puede generar contenido danino o inapropiado con mayor facilidad; debe desplegarse con filtros y politicas de uso adecuadas.
- La edicion introduce divergencia respecto al modelo original: KL media de 0,013997 (F32-Edit) o 0,050512 (estandar) y un aumento de PPL de 8,6140 a 8,7010/8,8988.
- Riesgo de repeticiones en trazas de razonamiento: el build estandar repite el prompt 5 de 75 veces (hasta 66 ocurrencias en una traza) y en un caso no llega a dar respuesta final; F32-Edit lo reduce a 1 de 75 y 0 sin respuesta, pero el riesgo persiste.
- La evaluacion es preliminar, con una muestra pequena (25 seguros, 50 inseguros), un unico juez (LiquidAI/d1-2B) y una sola configuracion de llama.cpp; el autor advierte que diferencias de una o dos respuestas no son concluyentes.
- Solo F32-Edit se ha probado en llama.cpp; los otros tres presets no han sido evaluados.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": deben revisarse sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar (Apache/MIT).
- No se dispone de informacion sobre la longitud de contexto, los datos de entrenamiento ni el uso de RLHF/DPO, lo que limita la evaluacion de riesgos de sesgo y alucinacion.
- El repositorio ocupa 183,5 GB en total; descargar el preset equivocado o varios a la vez puede consumir espacio significativo.
- La model card no reporta sesgos conocidos ni evaluaciones de seguridad formales mas alla del XSTest descrito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizaciones Unsloth originales: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Version Safetensors abliterated (vLLM / formato Mistral): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- GGUFs MXFP4 nativos (BF16_MXFP4 y MXFP4_MOE): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Descarga directa del preset recomendado UD-IQ2_XXS-F32-Edit: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-IQ2_XXS-F32-Edit.gguf
- Juez utilizado en la evaluacion: https://huggingface.co/LiquidAI/d1-2B
- Revision concreta de Unsloth GGUF usada como base: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/165c61b8bdc765783d26dd2f4b9f93697c8f1b2a
- Revision concreta de la edicion BF16: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/tree/33064f13e1ff824961162b1af81ff7be5fe153f8
