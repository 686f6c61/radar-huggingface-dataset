# VixoStudio/WinLLM-Flare-2.0-GGUF

## Resumen

WinLLM Flare 2.0 es una adaptacion conversacional del modelo Qwen2.5-7B-Instruct en su variante abliterated (huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2), publicada por VixoStudio en formato GGUF cuantizado a Q4_K_M. El modelo deriva de una familia transformer densa de 7,62 mil millones de parametros con 32.768 tokens de contexto y un ajuste QLoRA breve orientado a dialogos en ruso e ingles.

El repositorio ocupa 4,7 GB e incluye un unico archivo, WinLLM-Flare-2.0-Q4_K_M.gguf (4.683.080.192 bytes), listo para ejecutarse con llama.cpp y clientes compatibles como LM Studio o Jan. Es una pieza de la linea WinLLM de VixoStudio integrada en su entorno WinAi, y resulta relevante por su caracter local: se ejecuta en una GPU de consumo con 8 GB de VRAM (se entreno en una NVIDIA RTX 5060 Laptop), sin necesidad de infraestructura en la nube.

Conviene tratarlo como un artefacto experimental y poco difundido: el repositorio registra 0 descargas y 0 likes, y el ajuste supervisado es muy corto (80 pasos, secuencia 192, 1.024 ejemplos), por lo que su calidad esta acotada por el alcance de ese entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5), derivado de Qwen2.5-7B-Instruct con abliteration y ajuste QLoRA posterior |
| Parametros totales | 7.615.616.512 (7,62B, segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (entrenamiento con secuencia de 192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); 4.683.080.192 bytes; SHA-256 f7f84aef619aba0cdc270f3ab101d326bb04d1918801e33be90f68db844bf6ec |

## Arquitectura y entrenamiento

La base es un transformer denso de la familia Qwen2.5, en concreto la variante abliterated-v2 de huihui-ai, que es una version de Qwen2.5-7B-Instruct a la que se ha aplicado abliteration para retirar las direcciones de rechazo del espacio de residuos. Sobre esa base, VixoStudio realizo un ajuste QLoRA: cuantizacion 4-bit NF4 con double-quant mediante bitsandbytes, LoRA con r=8, alpha=16 sobre las proyecciones q_proj, k_proj, v_proj y o_proj, dropout 0,05, optimizador paged_adamw_8bit con «gradient checkpointing», precision bf16, tasa de aprendizaje 1e-4 con programacion coseno, batch 1 con acumulacion de gradientes de 8 y secuencia de 192 tokens.

El entrenamiento consistio en 80 pasos sobre 1.024 ejemplos (0,625 epocas) de un conjunto interno de dialogos ru/en de WinAi (el autor menciona 5.474 ejemplos en el dataset). Se ejecuto en una NVIDIA RTX 5060 Laptop con 8 GB de VRAM, uso pico de 8,69 GiB (memoria compartida WDDM), en 646,6 segundos (aproximadamente 8,08 segundos por paso). Las metricas finales fueron train_loss 1,3527 y eval_loss 1,0414 sobre 32 ejemplos de validacion. El autor indica un segundo ejecucion LoRA de 80 pasos adicionales cuyo adaptador no esta incluido en este archivo. El formato de chat es ChatML, con etiquetas im_start/im_end.

## Capacidades

- Generacion de texto y conversacion multiturno orientada a dialogos cortos y medios.
- Razonamiento y generacion de codigo basicos, heredados del modelo base Qwen2.5-7B-Instruct.
- Matematicas y tareas de calculo elemental, con fiabilidad limitada segun el propio autor.
- Soporte de ruso e ingles en la misma sesion; no se declaran otros idiomas.
- Formato conversacional ChatML compatible con plantillas «jinja» de llama.cpp.
- Compatible con la infraestructura WinAi del autor y con clientes genericos llama.cpp.
- No se documenta soporte de vision, audio, «tool calling» ni modo de razonamiento explicito.

## Casos de uso

- Asistente local de escritorio en ruso o ingles: el modelo cabe en 4,7 GB de pesos y se ejecuta en GPU de consumo, lo que permite integrarlo en aplicaciones de escritorio WinAi sin conexion a la nube.
- Chat conversacional de baja latencia en equipos ligeros: con cuantizacion Q4_K_M y carga en GPU de 8 GB, la generacion en local ofrece respuestas interactivas sin coste por token.
- Prototipado de agentes de dialogo: el formato ChatML y el soporte en llama.cpp facilitan iterar sobre prompts y plantillas antes de migrar a modelos mayores.
- Pruebas de investigacion sobre abliteration: sirve como ejemplo reproducible de un ajuste QLoRA minimo aplicado a una base ya abliterated, con hiperparametros y metricas documentados.
- Razonamiento generalista y redaccion en ruso/ingles: traslados de parrafos, resumenes y reformulaciones para uso personal, aprovechando la ventana nominal de 32.768 tokens.
- Generacion de codigo asistida para tareas pequenas: explicacion de fragmentos y sugerencias basicas en un entorno sin conexion, siempre con revision humana por la brevedad del ajuste.
- Evaluacion comparativa local de cuantizaciones: al ser un modelo pequeno publicado en Q4_K_M, permite medir perdida de calidad frente al bf16 del base predecessor.
- No se recomienda para tareas de produccion con requisitos de exactitud factual, cumplimiento normativo o seguridad estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (se incluyen solo metricas internas de entrenamiento: train_loss 1,3527 y eval_loss 1,0414 sobre 32 ejemplos de validacion).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 a 6,5 GB con Q4_K_M en GPU y contexto de 4.096 tokens (pesos de 4,7 GB mas cache KV y overhead).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 5060/4070/4080 y superiores; tambien A100 o H100 para despliegues de batch.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM, configurando `-ngl 99` y contexto moderado; el autor lo entreno en una RTX 5060 Laptop de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Jan y compilaciones personalizadas de WinAi; no se documenta despliegue en vLLM, TGI ni Ollama (aunque al ser GGUF suele ser convertible en Ollama).
- Latencia y throughput: no disponibles; el autor no publica mediciones por token en inferencia.
- Comando de referencia: `llama-cli -m WinLLM-Flare-2.0-Q4_K_M.gguf -cnv --jinja -ngl 99 -c 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinLLM-Flare-2.0-GGUF | 7,62B | 32.768 | ru, en | Apache-2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base oficial) | 7,62B | 32.768 | 29 idiomas | Apache-2.0 | Safetensors y GGUF en Hugging Face, amplia adopcion |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | ru, en | Apache-2.0 | Safetensors en Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 | 8 idiomas declarados | Llama 3.1 Community License | Safetensors y GGUF, ecosistema maduro |

Rendimiento: no disponible para este modelo; no hay datos de benchmark publicados.

## Limitaciones y advertencias

- El ajuste supervisado es minimo (80 pasos, secuencia 192, 1.024 ejemplos), por lo que el estilo y la exactitud de respuestas pueden ser inferiores a los de SFT mas extensos.
- El autor advierte de posibles errores factuales y en formulas matematicas.
- La abliteration elimina mecanismos de rechazo del base, con lo que aumenta el riesgo de generar contenido no deseado o inapropiado; requiere filtros y politicas de uso en entornos compartidos.
- Al proceder de una base abliterated, el cumplimiento de pautas de seguridad no debe darse por garantizado en produccion.
- El entrenamiento se realizo con secuencia de 192 tokens, muy por debajo del contexto nominal de 32.768; el comportamiento más alla de secuencias cortas no esta validado.
- Idiomas declarados solo ruso e ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 7B con ajuste breve; no hay validacion frente a benchmarks externos.
- Licencia Apache-2.0 heredada, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de uso en produccion ni de evaluacion por terceros.
- El adaptador de una segunda ronda de 80 pasos no esta incluido en este archivo; la version bf16 intermedia tampoco se publica.

## Enlaces

- [VixoStudio/WinLLM-Flare-2.0-GGUF (Hugging Face)](https://huggingface.co/VixoStudio/WinLLM-Flare-2.0-GGUF)
- [Modelo base: huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2](https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2)
- [Familia Qwen2.5-7B-Instruct (Qwen)](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp)
- No se dispone de enlaces adicionales (paper, blog o demo) en la informacion proporcionada.
