# SlayerLab/Slayer1B-1.10-Instruct-08.12

## Resumen

Slayer1B-1.10-Instruct-08.12 es un modelo de lenguaje de 1.073.912.851 parametros (1,07B) afinado para seguir instrucciones y ejecutar llamadas a herramientas, desarrollado por SlayerLab. Se construye sobre el modelo base SlayerLab/Slayer1B-1.10-Base-08.12 y esta disenado especificamente para sesiones agenticas locales de multiples turnos (ejecucion de Python, consultas a APIs en vivo, busqueda web) y conversacion cotidiana bilingue polaco/ingles en GPU de consumo.

La arquitectura es un transformer denso con 20 capas, dimension de embedding de 2048, 16 cabezas de atencion, SwiGLU, RMSNorm, QK-Norm y Value Residual, con atencion multi-cabeza (MHA) nativa y una ventana de contexto de 16.384 tokens gracias a RoPE con theta = 2.000.000. El modelo emplea el formato de chat ChatML junto con el esquema de llamadas a herramientas Hermes `<tool_call>` en JSON.

Su relevancia actual radica en que ofrece capacidades agenticas y de tool calling en un modelo de poco mas de mil millones de parametros que cabe en aproximadamente 2,2 GB de VRAM en bf16, lo que lo hace desplegable en GPU de consumo. La licencia Apache-2.0 facilita su adopcion en entornos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (20 capas, n_embd=2048, n_head=16, SwiGLU, RMSNorm, QK-Norm, Value Residual, MHA, RoPE theta=2.000.000) |
| Parametros totales | 1.073.912.851 (1,07B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; bf16 mencionado en la model card) |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con dimension de embedding de 2048 y 16 cabezas de atencion. Incorpora SwiGLU en las capas feed-forward, normalizacion RMSNorm, QK-Norm y Value Residual. La atencion es multi-cabeza (MHA) nativa, y el contexto de 16.384 tokens se logra mediante RoPE con theta = 2.000.000. El modelo base fue entrenado en una fase intermedia ("mid-training") desde la version 1.10 hasta el contexto nativo de 16k (variante `variants/s_m12_0.75`), pensado para soportar bucles agenticos de multiples turnos sin agotar el contexto bajo MHA.

El ajuste fino supervisado (SFT) se realizo con actualizacion de todos los parametros durante 1 epoca (lr = 5e-5, esquema WSD, mb_tokens = 65536, accum = 4), alcanzando el paso 734. El conjunto de datos de SFT contiene 120.368 ejemplos de entrenamiento (de los cuales 38.314 son ejemplos de herramientas) y 184,6M de tokens, con 1.500 ejemplos de validacion. La composicion del dataset incluye `slayer-agentic-qwen4-pl` (episodios multiturno con herramientas reales verificadas, 4.754 episodios unicos, 12.710 turnos, 11.158 llamadas reales a herramientas en 7 regimenes, sobremuestreado x4, ~19.016 muestras), `polskie-sprawy-v3` (conocimiento, razonamiento y seguimiento de instrucciones en polaco, 30.000 muestras), `slayer-general-talk-pl-en` (conversacion general bilingue PL/EN, 45.000 muestras) y `slayer-agentic-foundation-en` (base agentica y tool calling en ingles, 35.000 muestras). Las etiquetas think se omitieron intencionadamente para dedicar toda la capacidad del modelo de 1B a la ejecucion directa de herramientas y respuestas concisas. La perdida de validacion descendio de forma monotona desde el paso 0 (val_tool = 1,178, val_chat = 1,734) hasta el paso 734 (val_tool = 0,891, val_chat = 1,440).

## Capacidades

- Generacion de texto y conversacion multi-turno en polaco e ingles.
- Seguimiento de instrucciones y razonamiento conciso (sin etiquetas think, por decision de diseno).
- Tool calling / function calling mediante el esquema ChatML + Hermes `<tool_call>` en JSON.
- Soporte de agentes y razonamiento multi-paso con herramientas reales: `run_python` (ejecucion de Python 3 en subproceso con timeout de 3 s), `get_exchange_rate` (tipo de cambio medio en vivo de NBP Tabla A a PLN para codigos ISO de 3 letras) y `web_search` (busqueda web con Brave Search si hay `BRAVE_API_KEY`, o fallback automatico a DuckDuckGo sin clave).
- Compatibilidad con esquemas JSON personalizados de herramientas y con modo chat puro (`tools = []`, compatible con LM Studio).
- Capacidades bilingues polaco/ingles, con polaco como idioma principal.
- Generacion de codigo Python orientada a la ejecucion en sandbox.

## Casos de uso

- Asistente agentico local con ejecucion de codigo: el modelo puede invocar `run_python` para resolver calculos, transformaciones de datos o validaciones, recibir `exit_code`, `stdout` y `stderr`, y continuar el razonamiento en el siguiente turno. Es adecuado por su entrenamiento especifico en episodios multiturno con herramientas reales.
- Consulta de tipos de cambio en tiempo real: mediante `get_exchange_rate` puede obtener el tipo de cambio medio de NBP para divisas como EUR, USD, GBP o CHF y responder al usuario con el dato actualizado, sin necesidad de conocimiento interno desactualizado.
- Busqueda web aumentada: con `web_search` (Brave o DuckDuckGo) puede responder preguntas que requieren informacion reciente, integrar los resultados y sintetizar una respuesta en polaco o ingles.
- Atencion al cliente automatizada en polaco: su ventana de 16.384 tokens permite gestionar conversaciones multi-turno con historial extenso, y su formato ChatML facilita la integracion en pipelines de chat existentes.
- Asistente de productividad en escritorio: al caber en aproximadamente 2,2 GB de VRAM en bf16, puede desplegarse localmente en GPU de consumo para tareas de redaccion, resumen y respuesta a preguntas en polaco e ingles sin depender de la nube.
- Prototipado de agentes y evaluacion de tool calling: sus scripts incluidos (`load_slayer.py`, `chatfmt.py`, `slayer_agent_env.py`) permiten reproducir el formato de entrenamiento 1:1 y validar rapidamente disenos de herramientas y bucles agenticos antes de escalar a modelos mayores.
- Educacion y tutoria bilingue: puede explicar conceptos y resolver ejercicios en polaco e ingles, apoyandose en `run_python` para verificar calculos o ejemplos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de validacion del SFT: val_tool = 0,891 y val_chat = 1,440 en el paso 734 (partiendo de 1,178 y 1,734 en el paso 0).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en bf16 (segun la model card). Las cuantizaciones de menor precision reducirian aun mas el requisito, aunque no se detallan tipos de cuantizacion en la informacion disponible.
- GPU recomendadas: el autor valido el modelo en una RTX 5060 Ti. Cualquier GPU de consumo con al menos 3-4 GB de VRAM libre deberia poder alojarlo en bf16.
- Cabe en GPU de consumo: si, incluidas RTX 5060 Ti y tarjetas de gama similar o superior.
- Opciones de despliegue: el repositorio incluye scripts propios (`load_slayer.py`, `chatfmt.py`, `train_gpt_ref_r23.py`, `slayer_agent_env.py`) para cargar el modelo en safetensors con PyTorch y ejecutar el bucle agentico. La model card menciona compatibilidad con LM Studio en modo chat puro. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (modelos pequenos bilingues con soporte de tool calling), indicando cuando un dato no esta disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tool calling |
|---|---|---|---|---|---|
| Slayer1B-1.10-Instruct-08.12 | 1,07B | 16.384 | PL, EN | Apache-2.0 | Si (ChatML + Hermes) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Multilingue | Apache-2.0 | Si (formato propio) |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 | Multilingue | Llama 3.2 Community | Si (formato propio) |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | EN (principal) | Apache-2.0 | Parcial |

Nota: los datos de los modelos comparados se ofrecen como referencia estructural; no se dispone de comparaciones de rendimiento medidas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos en polaco e ingles, puede reflejar sesgos presentes en esos corpus.
- Riesgo de alucinacion: como modelo de 1B, su precision factual es limitada; la model card recomienda temperature = 0,20 para mantener alta la precision factual y la validez de sintaxis JSON/Python.
- Limitaciones de contexto: la ventana es de 16.384 tokens; conversaciones o documentos mas largos requeriran truncado o estrategias de resumen.
- Limitaciones de idioma: el polaco es el idioma principal y el ingles el secundario; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets empleados.
- Caveats para produccion: evitar `repetition_penalty = 1.0` con temperature baja (puede provocar bucles de repeticion) y evitar valores superiores a 1,15 (puede degradar numeros y sintaxis de codigo). Se recomienda `repetition_penalty = 1.12`, `top_p = 0.90` y `max_new_tokens` entre 512 y 4096. El modelo no genera etiquetas think, por lo que no debe esperarse razonamiento explicito encadenado. La herramienta `run_python` se ejecuta en subproceso con timeout de 3 s, lo que limita tareas de computo prolongado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-08.12
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-Base-08.12
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
