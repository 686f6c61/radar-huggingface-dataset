# sx58/anekdot-gpt

## Resumen

anekdot-gpt es un modelo de lenguaje de tipo GPT entrenado desde cero (sin preentrenamiento sobre corpus generales) por el usuario sx58, siguiendo el estilo nanoGPT de Andrej Karpathy. Su unico proposito es generar chistes rusos cortos (anekdoty) imitando el estilo del archivo publico anekdot.ru. Con 15,9 millones de parametros y una ventana de contexto de 256 tokens, es un experimento educativo y de investigacion, no un modelo de produccion.

El modelo destaca por su enfoque minimalista: tokenizador BPE byte-level propio de 4353 entradas, arquitectura transformer decoder-only de 8 capas y 6 cabezas de atencion, y un entrenamiento sobre aproximadamente 109 000 chistes filtrados por calidad (al menos 30 votos y 75 % de aprobacion). Alcanza una perdida de validacion de 3,308 (perplejidad aproximada de 27) en el paso 38 750 de 40 000.

Es relevante como referencia pedagogica para quienes quieren entender el ciclo completo de entrenamiento de un GPT desde cero: construccion de corpus, tokenizador, configuracion de arquitectura, entrenamiento y evaluacion. No es util para tareas generales de generacion de texto ni para uso comercial en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo nanoGPT / "Let's build GPT"), 8 capas, 6 cabezas, embedding 384, GELU, bias-free, weight tying, flash SDPA |
| Parametros totales | 15,9 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en fp32; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | ruso |
| Licencia | Apache 2.0 (aplicada al codigo; los datos provienen del archivo publico anekdot.ru) |
| Formato de pesos | PyTorch (.pt, checkpoint con `model_config` y `model_state`; `optimizer_state` eliminado, 191 a 64 MB); tambien se menciona ONNX en los tags |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con 8 capas, 6 cabezas de atencion, dimension de embedding 384, dropout de 0,2 y ventana de 256 tokens. Usa activacion GELU, atencion con flash SDPA, sin sesgos en las proyecciones y weight tying entre el embedding de entrada y la capa de salida. La inicializacion sigue el esquema de nanoGPT. El tokenizador es un BPE byte-level propio con vocabulario de 4353 entradas, donde el token especial `<|anek|>` ocupa el indice 256 y actua como separador y token de parada.

El entrenamiento parte de cero, sin preentrenamiento, sobre un volcado de anekdot.ru filtrado: chistes con al menos 30 votos, al menos 75 % de aprobacion, longitud entre 20 y 1500 caracteres, con normalizacion y deduplicacion. El split es 90/10 por chiste completo. El corpus resultante ronda los 6 millones de tokens unicos. Se entrenaron 40 000 pasos; el mejor checkpoint se obtuvo en el paso 38 750 con una perdida de entropia cruzada de 3,308. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto corto en ruso con estructura de chiste (planteamiento y desenlace) a nivel local.
- Continuacion de prompts tipo dialogo ("— Доктор, я жить буду?").
- Generacion condicionada por temperatura y top-k; el autor recomienda temperatura igual o inferior a 0,8 y top-k de 40.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio.
- Multilingue: solo ruso; no se ha entrenado con otros idiomas.
- No es compatible con la libreria `transformers` de forma directa; requiere la clase `GPTLanguageModelV2` y el `Tokenizer` del repositorio.

## Casos de uso

- Docencia y talleres sobre entrenamiento de LLM: sirve como ejemplo completo y reproducible de un GPT desde cero, con configuracion, tokenizador y checkpoint incluidos, para explicar cada etapa del pipeline.
- Investigacion sobre generacion de humor en ruso: permite estudiar como un modelo pequeno captura estructura narrativa de chistes y donde falla la coherencia global.
- Experimentos de tokenizacion: el BPE propio de 4353 entradas y el token separador `<|anek|>` permiten analizar el efecto del vocabulario en corpus pequenos y especializados.
- Pruebas de infraestructura de inferencia: al caber en CPU y en cualquier GPU consumer, sirve para validar pipelines de carga de checkpoints PyTorch personalizados sin depender de `transformers`.
- Generacion de borradores de chistes para curación humana: el modelo produce material plausible a nivel local que un editor puede filtrar y reescribir, sin pretender calidad final.
- Reproduccion de experimentos de scaling: comparar la perdida y la perplejidad obtenidas con otras configuraciones de capas, cabezas o contexto sobre el mismo corpus para estudiar leyes de escala en dominios muy acotados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (CE next-token) | 3,308 (paso 38 750 de 40 000) |
| Perplejidad | aproximadamente 27 |
| Tamano del vocabulario | 4353 |
| Tokens unicos de entrenamiento | aproximadamente 6 millones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (checkpoint de 64 MB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU sin problemas.
- Cabe en GPU consumer: si, en cualquier modelo desde una GTX 1050 en adelante; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: carga directa con PyTorch mediante la clase `GPTLanguageModelV2`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. Los tags mencionan ONNX, pero no se detalla el procedimiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la generacion de 250 tokens deberia completarse en menos de un segundo en GPU moderna, pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| anekdot-gpt (sx58) | 15,9 M | 256 | ruso | Apache 2.0 | GPT desde cero sobre chistes rusos |
| nanoGPT (Karpathy) | configurable (tipicamente 10-124 M) | configurable | ingles (Shakespeare) | MIT | Referencia pedagogica de GPT desde cero |
| russian-hokku (mismo autor, referenciado) | no disponible | no disponible | ruso | no disponible | Otro modelo del mismo autor con clase y tokenizador compartidos |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Coherencia limitada: el autor lo describe como "localmente coherente, globalmente balbuceante"; el texto es plausible a nivel de frase pero pierde el hilo a nivel de chiste completo.
- El muestreo greedy se queda en bucle; es necesario usar temperatura y top-k.
- Temperaturas superiores a 0,8 degradan notablemente la calidad.
- Puede generar contenido grosero o absurdo, ya que el corpus de origen lo contiene.
- Solo ruso; no funciona en castellano ni en otros idiomas.
- Contexto muy corto (256 tokens), insuficiente para dialogos multi-turno o documentos largos.
- No es compatible con `transformers`, vLLM ni ecosistemas estandar; requiere codigo propio del repositorio.
- La licencia Apache 2.0 se aplica al codigo; los datos provienen del archivo publico anekdot.ru y su reutilizacion comercial debe evaluarse por separado.
- No apto para produccion: es un modelo educativo con 0 descargas y 0 likes en el momento de la consulta.
- Riesgo alto de alucinacion en cualquier tarea fuera de la generacion de chistes.

## Enlaces

- Hugging Face: https://huggingface.co/sx58/anekdot-gpt
- Corpus de origen: https://www.anekdot.ru/
- Referencia de arquitectura (nanoGPT, Karpathy): https://github.com/karpathy/nanoGPT
- Referencia pedagogica ("Let's build GPT"): https://www.youtube.com/watch?v=kCc8FmEb1nY
- Repositorio del autor con clase y tokenizador (russian-hokku): no disponible como enlace directo en la informacion proporcionada.
