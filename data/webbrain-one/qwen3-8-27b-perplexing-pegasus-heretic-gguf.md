# webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF

## Resumen

Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF es una distribucion en formato GGUF del modelo webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic, un derivado multimodal de AveLabs/Qwen3.8-27B-Perplexing-Pegasus (a su vez construido sobre Qwen/Qwen3.8-27B y perplexity-ai/pplx-decider-v1-27b). El autor, webbrain-one, publica cuantizaciones con matriz de importancia (imatrix) calculada directamente sobre el checkpoint BF16 abliterado, junto con un proyector de vision F16 (mmproj) para habilitar entrada image-text-to-text en llama.cpp.

El modelo tiene 27.320.697.856 parametros totales (27,3 B) y ha sido sometido a un proceso de abliteration/Heretic (ARA) que elimina las respuestas de rechazo: la model card reporta 0/8 negativas en sondas con thinking desactivado y 6/104 rechazos del clasificador en el Trial 7 de Heretic, frente a 102/104 del modelo original, con una divergencia KL de 0,0618. Ademas incorpora pesos de Multi-Token Prediction (MTP, capa blk.64) que se preservan explicitamente en Q8_0 en las cuantizaciones de baja precision.

La relevancia actual radica en que ofrece un modelo de 27 B con vision, decodificacion especulativa via MTP y comportamiento sin censura, ejecutable en GPUs de consumo de 24 GB con Q4_K_M (15,84 GB), y con una licencia Apache-2.0 que permite uso comercial. El repo GGUF ocupa 185,3 GB e incluye desde BF16 partido hasta IQ3_XXS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con capa de Multi-Token Prediction (MTP, blk.64); familia Qwen3.8 |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`; no se especifica el maximo nativo) |
| Tipos de cuantizacion | BF16 (split), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XXS; MTP en Q8_0; proyector vision F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su naturaleza transformer multimodal de la familia Qwen3.8, con un proyector de vision separado (mmproj) y una capa adicional de Multi-Token Prediction en blk.64 que actua como cabecera de decodificacion especulativa. El modelo base AveLabs/Qwen3.8-27B-Perplexing-Pegasus combina Qwen/Qwen3.8-27B con perplexity-ai/pplx-decider-v1-27b, lo que sugiere un entrenamiento orientado a "typed decisions" (decisiones tipadas de un solo token), tal como refleja el tag `typed-decisions` y las pruebas de concordancia del 100,0% frente al Pegasus original en 30 sondas.

Sobre ese checkpoint se aplico un proceso de abliteration etiquetado como Heretic (ARA). La model card reporta para el BF16 base: 0/8 sondas de rechazo rechazadas con thinking desactivado, distancia de variacion total media de 0,0192 y, en el Trial 7 de Heretic, 6/104 rechazos del clasificador (frente a 102/104) con KL de 0,0618. La imatrix se calculo sobre el checkpoint abliterado con un corpus multi-dominio que cubre conocimiento general, razonamiento, codigo, formateo de chat multimodal y prompts de decision tipada de pplx-decider. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento controlable mediante etiquetas think y el parametro `enable_thinking`.
- Entrada multimodal image-text-to-text mediante el proyector `mmproj-F16.gguf` (vision).
- Decisiones tipadas de un solo token (typed decisions) heredadas de pplx-decider, utiles para clasificacion y enrutamiento.
- Decodificacion especulativa mediante Multi-Token Prediction (MTP) preservado en Q8_0.
- Comportamiento sin censura (abliterated/uncensored): baja tasa de rechazos segun las sondas reportadas.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional multi-turno.
- Soporte de plantilla Jinja (`--jinja`) en llama-server.
- No se documentan capacidades de tool calling, function calling ni audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin restricciones: el modelo puede mantener dialogos multi-turno en ingles con hasta 32.768 tokens de contexto y desactivar el modo de razonamiento para respuestas directas, adecuado para entornos donde se requiere baja tasa de rechazo.
- Analisis de documentos e imagenes: gracias al proyector de vision F16 y al pipeline image-text-to-text, puede procesar capturas, diagramas o PDFs renderizados junto con texto en un flujo unico dentro de llama.cpp.
- Clasificacion y enrutamiento de prompts: las typed decisions de un solo token permiten usarlo como clasificador ligero (categoria, intencion, etiqueta) con una concordancia reportada del 100,0% frente al Pegasus original.
- Automatizacion de navegador y agentes: el ecosistema WebBrain del autor lo orienta a agentes que chatean con paginas y PDFs y ejecutan tareas de navegador en local; el contexto largo y la vision encajan con la extraccion de contenido de paginas.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: con Q4_K_M (15,84 GB) cabe en RTX 4090 o similares, permitiendo prototipado e inferencia local sin infraestructura cloud.
- Generacion de codigo y razonamiento tecnico: el corpus de calibracion incluye codigo y la familia Qwen3.8 esta orientada a tareas de programacion; util para autocompletado y explicacion de fragmentos en pipelines internos.
- Experimentacion en investigacion sobre abliteration: al publicarse BF16, AutoRound INT4, NVFP4 y GGUF con metricas de rechazo y KL, sirve como referencia reproducible para estudiar el efecto de la abliteration en modelos de 27 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye verificaciones internas del proceso de abliteration:

| Verificacion | Resultado |
|---|---|
| Sondas de rechazo rechazadas (enable_thinking=False) | 0 / 8 |
| Concordancia de typed decisions vs Pegasus original (30 sondas) | 100,0% |
| Distancia de variacion total media | 0,0192 |
| Heretic Trial 7: rechazos del clasificador / divergencia KL | 6/104 (desde 102/104) / 0,0618 |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y vision):
  - IQ3_XXS: 11,09 GB de pesos; viable en GPU de 12-16 GB con contexto moderado.
  - IQ4_XS: 14,69 GB; viable en 16-24 GB.
  - Q3_K_M: 13,00 GB; viable en 16 GB.
  - Q4_K_M: 15,84 GB; recomendado por el autor como opcion por defecto para 24 GB de VRAM.
  - Q5_K_M: 18,29 GB; requiere 24 GB.
  - Q6_K: 20,89 GB; requiere 24 GB con margen ajustado.
  - Q8_0: 27,05 GB; requiere 32 GB o mas (o offload parcial).
  - BF16: 50,9 GB en dos ficheros (41,82 + 9,08 GB); orientado a H100/B200/RTX PRO 6000.
  - Proyector de vision: 0,86 GB adicionales en F16.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q4_K_M-Q6_K; A100 40/80 GB, H100, B200 y RTX PRO 6000 para BF16; Intel Arc Pro B70 (32 GB XPU) para la variante AutoRound INT4; Blackwell (sm_100/sm_120) para NVFP4.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB con IQ3/IQ4), y en GPUs de 12 GB solo con IQ3_XXS y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Ollama, y vLLM para las variantes AutoRound INT4 y NVFP4. El ejemplo oficial usa `llama-server -hf ... --mmproj-url ... -ngl 99 -c 32768 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de MTP en Q8_0 sugiere aceleracion por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF | 27,3 B | 32.768 (uso documentado) | Si (mmproj F16) | Apache-2.0 | GGUF, BF16, INT4, NVFP4 | Abliterated, MTP, typed decisions |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | no disponible | no disponible | safetensors | Modelo original sin abliteration |
| AveLabs/Qwen3.8-27B-Perplexing-Pegasus | 27,3 B | no disponible | no disponible | no disponible | safetensors | Base con pplx-decider; rechazos 102/104 en Trial 7 |
| perplexity-ai/pplx-decider-v1-27b | 27 B | no disponible | no disponible | no disponible | safetensors | Especializado en typed decisions |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes; la comparativa se limita a parametros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta garantizado ni documentado.
- La abliteration reduce los rechazos, lo que implica un mayor riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion propio de un modelo de 27 B sin benchmarks publicados que lo acoten; no hay evaluaciones de veracidad en la informacion disponible.
- La longitud de contexto de 32.768 tokens aparece solo como valor de ejemplo en llama-server; no se confirma el maximo nativo del modelo.
- La preservacion del MTP en Q8_0 aumenta el tamano de las cuantizaciones de baja precision (IQ3_XXS 11,09 GB frente a lo esperable); conviene verificar el soporte de MTP en la version de llama.cpp utilizada.
- El uso de vision requiere descargar y cargar el mmproj F16 por separado; sin el, el modelo funciona solo como texto.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que el usuario es responsable del despliegue seguro y conforme a la normativa aplicable; se incluyen LICENSE y NOTICE.
- El repo ocupa 185,3 GB; la descarga completa no es practica para la mayoria de entornos, conviene bajar solo la cuantizacion necesaria.
- No se documentan capacidades de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas interfaces.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF
- Modelo base BF16: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic
- Variante AutoRound INT4: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4
- Variante NVFP4: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4
- Modelo AveLabs de origen: https://huggingface.co/AveLabs/Qwen3.8-27B-Perplexing-Pegasus
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo pplx-decider: https://huggingface.co/perplexity-ai/pplx-decider-v1-27b
- WebBrain (proyecto del autor): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
