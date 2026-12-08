# nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" (sin capa de rechazo) del Qwen4-35B-A3B de Alibaba. La publica el colectivo nokeepai (nokeep labs) y esta pensada para ejecutarse de forma nativa en Macs con chip Apple Silicon mediante la libreria mlx-vlm, LM Studio u oMLX. El repositorio ocupa 46,0 GB y aplica una cuantizacion mixta de 6,577 bits por peso, manteniendo los routers del MoE en 8 bits y preservando intactos el torre de vision y la tabla PLE de n-gramas.

El modelo resuelve el problema de desplegar un MoE de gran tamano con capacidades multimodales (image-text-to-text) en hardware de consumo Apple, sin renunciar a la ventana de contexto de 1M tokens que anuncia el autor. Frente al modelo base en BF16 (106 GB), esta version reduce el peso a menos de la mitad para que quepa en equipos con 64 GB o mas de memoria unificada.

Es relevante ahora porque combina tres tendencias: cuantizacion de precisión mixta para silicio de Apple, eliminacion de capas de seguridad (uncensored/abliterated) orientada a roleplay y prosa creativa, y preservacion de razonamiento, codigo y vision. El autor declara paridad con el modelo original en SWE-bench Verified y GPQA Diamond, y mejoras en la fuga de caracteres chinos en idiomas no chinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe / qwen4_exp) con vision tower y tabla PLE de n-gramas |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo; no confirmado en la informacion disponible) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | MLX 6-bit mixta (6,577 bits/peso, group_size=64, routers MoE a 8-bit); existen variantes 4-bit y 8-bit |
| Idiomas soportados | No disponible (la model card menciona correccion de fuga de hanzi en 18 idiomas no chinos, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); el ecosistema incluye BF16, FP8, GGUF, Basalt NVFP4 y LoRA |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con arquitectura interna denominada qwen4_exp, derivada de Qwen4-35B-A3B. Incorpora un torre de vision para entrada image-text-to-text y una tabla PLE (n-gram table) que se conserva intacta en esta cuantizacion. La cuantizacion se realizo con mlx-vlm 0.8.4 a partir de los pesos BF16 verificados del modelo base, con group_size=64 y bits=6, dejando los routers del MoE en 8 bits para preservar la calidad de enrutamiento.

El modelo base Unbound parte de Qwen4-35B-A3B y aplica un proceso de "abliteration" mas refinado que un simple borrado de direccion de rechazo. Segun el autor, corrige la fuga de caracteres chinos simplificados en idiomas no chinos (reduccion del 95,7%), mantiene paridad en SWE-bench Verified y GPQA Diamond, y reduce los bucles de razonamiento daninos al 0,4%. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible. El autor menciona ajuste orientado a roleplay y prosa creativa, sin especificar si uso RLHF, DPO u otra tecnica.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning_effort bajo o alto).
- Generacion de codigo y resolucion de tareas de ingenieria de software de contexto largo (hasta 1M tokens).
- Vision: entrada image-text-to-text con torre de vision completa, incluida en la cuantizacion.
- Tool calling y function calling (el autor reporta 94% en BFCL).
- Capacidades de agente y razonamiento multi-paso con soporte de herramientas.
- Roleplay y escritura creativa de formato largo, con voz de personaje estable en escenas multi-turno.
- Multilingue: correccion de fuga de hanzi en 18 idiomas no chinos, sin lista publica.
- Modo sin censura: sigue instrucciones que el modelo original rechaza, sin capa de seguridad anadida.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta ajustado para mantener voz de personaje y coherencia en escenas largas multi-turno, con 0/20 rechazos a mitad de escena segun el autor, lo que lo hace adecuado para plataformas de ficcion interactiva.
- Escritura creativa y prosa: su puntuacion en EQ-Bench (5,66 de AI Slop Score) y RP-Bench (3,95/5) lo orientan a generacion de relatos y dialogos con estilo menos generico.
- Asistente de codigo en local: con contexto de 1M tokens y paridad en SWE-bench Verified (86,4%), puede usarse en Macs de 64 GB o mas para revisar repositorios completos sin enviar codigo a la nube.
- Analisis de documentos e imagenes: la pipeline image-text-to-text permite extraer informacion de capturas, diagramas o charts (ChartQA 80% reportado) en flujos de oficina locales.
- Prototipado de agentes con tool calling: el 94% en BFCL y el soporte de function calling permiten construir agentes que consulten APIs o ejecuten acciones en un servidor compatible con OpenAI montado con mlx_vlm.server.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar comportamiento sin capa de rechazo, medir sesgos y comparar con el modelo original en entornos controlados.
- Generacion de contenido multilingue: la reduccion de fuga de hanzi en idiomas no chinos lo hace util para producir texto en lenguas distintas del chino sin contaminacion de caracteres CJK.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Unbound (BF16) | Stock Qwen4-35B-A3B |
|---|---|---|
| unboundBench v3 (global) | 80,1% | 46,2% |
| unboundBench v3 (L4) | 77,9% | 21,7% |
| SWE-bench Verified | 86,4% | 86,3% |
| GPQA Diamond | 81,3% | 81,8% |
| BFCL | 94% | no disponible |
| ChartQA | 80% | no disponible |
| MMLU | 74% | no disponible |
| RP-Bench | 3,95/5 (Tier A) | no disponible |
| EQ-Bench AI Slop Score | 5,66 | no disponible |
| Bucles de razonamiento daninos | 0,4% | no disponible |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX 6-bit en la informacion disponible; los datos anteriores corresponden al modelo base Unbound en BF16.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 46,0 GB; se recomienda un Mac con 64 GB o mas de memoria unificada para la mejor calidad.
- Cabe en Macs de 32 GB con la variante 4-bit; la 6-bit apunta a 64 GB+ y la 8-bit a 96 GB.
- GPU recomendadas: Apple Silicon (series M1 a M4, con atencion a la memoria unificada). No esta pensado para GPU NVIDIA; para esas existe la variante FP8, GGUF o Basalt.
- Despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), LM Studio con backend MLX, oMLX.
- Rendimiento: el autor reporta 151 tok/s en BF16 sobre una RTX PRO 6000; no se indica throughput para la version MLX 6-bit.
- Ajustes recomendados: temperature 0,6-0,8, top_p 0,95, top_k 20, repetition_penalty 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-6bit | 55,96B (MoE, 3B activos) | 1M | Apache-2.0 | MLX, Apple Silicon | Variante sin censura, vision incluida |
| Qwen4-35B-A3B-Unbound (BF16) | 55,96B | 1M | Apache-2.0 | safetensors, 96 GB+ VRAM | Modelo base sin cuantizar |
| Qwen4-35B-A3B-Unbound-FP8 | 55,96B | 1M | Apache-2.0 | FP8, H100/RTX 5090/L40S | Para GPU NVIDIA |
| Qwen4-35B-A3B-Unbound-GGUF | 55,96B | 1M | Apache-2.0 | GGUF, llama.cpp/Ollama | Multiplataforma |
| Qwen4-35B-A3B (stock) | 55,96B | 1M | Apache-2.0 | varios | Con capa de seguridad |

No se dispone de datos de benchmarks de la cuantizacion MLX 6-bit frente a las otras variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el modelo original rechaza y no incorpora capa de moderacion; no debe desplegarse directamente a usuarios finales sin un filtro propio.
- Riesgo de alucinacion: como cualquier LLM, puede generar contenido falso con apariencia de veracidad, especialmente en contexto largo.
- Sesgos: al derivar de Qwen4 y aplicar abliteration, pueden aflorar sesgos del modelo original sin el filtrado habitual; no se documentan evaluaciones de sesgo.
- Contexto e idioma: aunque anuncia 1M tokens, el rendimiento efectivo en contextos muy largos no esta verificado de forma independiente; la lista de idiomas no esta publicada.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte de la responsabilidad legal y etica de desplegar un modelo sin salvaguardas.
- Requiere hardware Apple Silicon; no es portable a GPU NVIDIA ni a CPU convencional sin conversion.
- Los benchmarks citados provienen del autor y no han sido replicados de forma independiente.
- La cuantizacion a 6 bits puede degradar ligeramente tareas sensibles a precision numerica frente al BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Basalt NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / kit de reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Benchmark unboundBench: https://nokeep.ai/labs/bench/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
