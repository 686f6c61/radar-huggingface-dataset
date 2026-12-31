# yusuf1789/gemma-4-E4B-tr-tool-v3-GGUF

## Resumen

Gemma 4 E4B TR-Tool v3 GGUF es la version cuantizada en formato GGUF del modelo yusuf1789/gemma-4-E4B-tr-tool-v3, un ajuste fino del modelo base google/gemma-4-E4B-it orientado a turco como idioma principal y especializado en tool calling e instruction following. Lo desarrolla el usuario yusuf1789 y se distribuye bajo licencia Gemma.

El modelo parte de los pesos fusionados en BF16 del ajuste original y ofrece cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en equipos de consumo con 8-12 GB de VRAM manteniendo una ventana de contexto nativa de 128K tokens (131.072). El ajuste emplea DPO con regularizacion KL y mezcla de pesos LoRA para mejorar el comportamiento en turco, el rechazo ante parametros faltantes y la defensa frente a prompt injection.

Su relevancia inmediata radica en que cubre un nicho poco atendido: modelos pequenos (4B) con soporte solido de function calling en turco, con mejoras medidas frente al modelo base de Google en Global-MMLU (tr), IFEval, BFCL v3 y HumanEval, y con una suite propia de tool calling en turco que pasa de 5/10 a 10/10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, no se detalla variante concreta) |
| Parametros totales | 7.463.013.674 segun metadatos del Hub; el autor lo etiqueta como 4B (E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (131.072 tokens) nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) y ingles (en) |
| Licencia | Gemma (gemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/gemma-4-E4B-it, por lo que hereda la arquitectura de la familia Gemma 4. El autor indica que el ajuste combina DPO con regularizacion KL y mezcla de pesos LoRA, partiendo de los pesos fusionados en BF16 que despues se convierten a GGUF con llama.cpp. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles adicionales de la arquitectura (atencion, capas, etc.).

La model card menciona que el modelo dispone de un canal de razonamiento (thinking channel) que en llama.cpp debe gestionarse con la opcion `--jinja` para mantener separados `reasoning_content` y `content`. Advierte explicitamente de no usar `--reasoning-budget 0`, ya que trunca ese canal y filtra texto crudo de razonamiento en el contenido.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Tool calling y function calling con llamadas en formato JSON (etiqueta tool_call).
- Instruction following reforzado, con mejora medida en IFEval.
- Razonamiento multi-paso y uso en agentes, con canal de razonamiento separado.
- Generacion y resolucion de codigo (evaluado con HumanEval y HumanEval+).
- Rechazo de llamadas a herramientas con parametros faltantes (capacidad destacada en la suite propia de tool calling).
- Defensa frente a prompt injection, segun la suite de evaluacion del autor.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto y puede invocar herramientas (consulta de pedidos, cambios de estado) mediante function calling en formato JSON.
- Asistentes de agentes en produccion: su rendimiento en BFCL v3 (84,33% de media) lo hace adecuado para pipelines de agentes que encadenan llamadas a APIs y deben distinguir entre llamadas relevantes e irrelevantes (91% en irrelevance).
- Generacion de codigo asistida: con 84,8% en HumanEval y 80,5% en HumanEval+, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests o revisiones basicas.
- Despliegue en edge o en equipos con 8 GB de VRAM: las cuantizaciones Q4_K_M (5,30 GB) y Q5_K_M (5,72 GB) permiten ejecutar el modelo en hardware de consumo, ideal para prototipos y aplicaciones locales.
- Chatbots de dominio con documentos largos: la ventana de 128K permite procesar documentos extensos en turco, con Q5_K_M/Q4_K_M para contextos de 64K-128K segun el autor.
- Evaluacion y filtrado de instrucciones en pipelines internos: su rendimiento en IFEval (78,74% strict prompts) lo hace util para tareas que requieren seguir formatos estrictos de salida.
- Sistemas con requisitos de seguridad ante prompt injection: el modelo fue evaluado especificamente en defensa frente a inyeccion de prompt, lo que lo hace candidato a aplicaciones donde se reciben entradas no confiables.

## Benchmarks y rendimiento

Evaluados con Q8_0 en llama.cpp sobre NVIDIA A100, temperatura 0,0, prompts y evaluadores oficiales identicos:

| Benchmark | Gemma 4 E4B TR-Tool v3 | Gemma 4 E4B-it (base) | Qwen3.5-4B (non-thinking) | NVIDIA-Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 75,33% | 72,67% | 55,33% | 44,67% |
| BFCL v3 live_simple (100) | 79,00% | 79,00% | 64,00% | N/A |
| BFCL v3 live_multiple (100) | 83,00% | 81,00% | 80,00% | N/A |
| BFCL v3 irrelevance (100) | 91,00% | 93,00% | 93,00% | N/A |
| BFCL v3 Avg (300) | 84,33% | 84,33% | 79,00% | N/A |
| IFEval Prompt Strict (541) | 78,74% | 77,63% | 80,59% | 72,09% |
| IFEval Inst Strict (834) | 84,29% | 83,57% | 86,09% | 71,82% |
| HumanEval (164) | 84,8% | 84,1% | 87,8% | 91,5% |
| HumanEval+ (164) | 80,5% | 82,3% | 84,1% | 86,6% |
| Suite propia tool calling en turco (10) | 10/10 | 5/10 | no evaluado | no evaluado |

NVIDIA-Nemotron-3-Nano-4B aparece como N/A en BFCL porque usa llamadas XML `<function=...>` en lugar de JSON, incompatible con el parser del benchmark.

## Requisitos de hardware

- Q8_0 (7,97 GB): requiere unos 12 GB de VRAM para contextos de 16K-32K; recomendado en RTX 3060 12 GB o superiores.
- Q6_K (6,17 GB): 8-12 GB de VRAM, calidad casi sin perdida con contexto mas largo.
- Q5_K_M (5,72 GB): 8 GB de VRAM, o 12 GB con contextos de 64K-128K.
- Q4_K_M (5,30 GB): 8 GB de VRAM, orientado a despliegue en edge y maxima velocidad.
- GPU recomendadas: NVIDIA A100 (entorno de evaluacion del autor), RTX 3060 12 GB, cualquier GPU con 8-12 GB; cabe en GPUs de consumo con 8 GB usando cuantizaciones Q4/Q5.
- Despliegue con llama.cpp (llama-server con `--jinja`, cache KV en q8_0, `--flash-attn on`); no se mencionan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 Avg | Global-MMLU (tr) | IFEval Prompt | HumanEval | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Gemma 4 E4B TR-Tool v3 | 4B (7.46B metadatos) | 128K | 84,33% | 75,33% | 78,74% | 84,8% | Gemma |
| Gemma 4 E4B-it | 4B | 128K | 84,33% | 72,67% | 77,63% | 84,1% | Gemma |
| Qwen3.5-4B (non-thinking) | 4B | no disponible | 79,00% | 55,33% | 80,59% | 87,8% | no disponible |
| NVIDIA-Nemotron-3-Nano-4B | 4B | no disponible | N/A | 44,67% | 72,09% | 91,5% | no disponible |

La mejora respecto al modelo base se concentra en turco (Global-MMLU +2,66), instrucciones (IFEval +1,11/+0,72) y tool calling en turco (10/10 frente a 5/10), mientras que en irrelevance BFCL retrocede 2 puntos y en HumanEval+ pierde 1,8 puntos.

## Limitaciones y advertencias

- El modelo esta ajustado para turco e ingles; no se garantiza un comportamiento adecuado en otros idiomas.
- Retrocesos medidos frente al base: BFCL irrelevance (91% frente a 93%), HumanEval+ (80,5% frente a 82,3%) y HumanEval apenas sube 0,7 puntos.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al ser un ajuste de un modelo de 4B, los errores factuales en tareas largas son esperables.
- El canal de razonamiento de Gemma 4 requiere configuracion correcta en llama.cpp (`--jinja`); usar `--reasoning-budget 0` provoca filtracion de texto crudo de razonamiento en la respuesta.
- Licencia Gemma: impone restricciones de uso comercial derivadas de sus terminos; es necesario revisarlos antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- En la informacion disponible no constan datos de latencia, throughput ni evaluaciones de seguridad adicionales.

## Enlaces

- Hugging Face GGUF: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-v3-GGUF
- Modelo base del ajuste: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-v3
- Modelo original de Google: google/gemma-4-E4B-it (referenciado en la model card, sin enlace directo en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
