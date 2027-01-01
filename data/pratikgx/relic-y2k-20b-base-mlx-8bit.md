# pratikgx/Relic-Y2K-20B-Base-MLX-8bit

## Resumen

Relic-Y2K-20B-Base-MLX-8bit es una conversion a MLX en cuantizacion de 8 bits del modelo base Relic-Y2K-20B-Base, desarrollado por General Reasoning. Se trata de un modelo denso de 20B parametros de tipo Qwen3 entrenado exclusivamente con texto escrito antes del 1 de enero de 2000, lo que le da una perspectiva de mundo anclada al siglo XX. La conversion, realizada por Pratik Gandhi (@pratikg), esta pensada para ejecutarse en Apple Silicon mediante mlx-lm.

El modelo resuelve un caso de uso muy concreto: generacion y continuacion de texto con estilo y conocimiento propios del anio 2000 o anteriores, sin contaminacion de datos posteriores. No es un modelo de instrucciones ni de chat, sino un modelo base que completa documentos a partir de un prefijo (titulares, datelines, primeras lineas). Su relevancia actual reside en que permite explorar tecnicas de estudio de modelos con recortes temporales de datos y requiere un parcheo especifico porque la arquitectura Qwen3 no estandar no reproduce correctamente el esquema de atencion local/global de Relic.

La conversion ocupa aproximadamente 21,63 GB en disco, usa cuantizacion afin de 8 bits con grupo de 64 (unos 8,5 bits por peso) y mantiene las normas en bf16. Su ventana de contexto es de 4.096 tokens y su licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion local/global (4 de cada 5 capas con ventana deslizante de 1.024 tokens y RoPE base 10.000; 1 de cada 5 con atencion global y RoPE base 1.000.000), etiquetado como `model_type: qwen3` |
| Parametros totales | 20B (segun nombre y descripcion del modelo base; el recuento del checkpoint no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Afin de 8 bits, grupo de 64, ~8,5 bits por peso, normas en bf16 (existe una version de 4 bits del mismo autor) |
| Idiomas soportados | No disponible (no se especifican en la model card; el vocabulario Qwen3 implica multilingue, pero no hay datos confirmados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (`model_type: qwen3`, libreria `mlx`); requiere `relic_mlx.py` incluido en el repo para ser funcional |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa con una peculiaridad clave: un patron de atencion local/global que no es el Qwen3 estandar. Cuatro de cada cinco capas atienden solo sobre una ventana deslizante local de 1.024 tokens con RoPE base 10.000, y cada quinta capa atiende de forma global con RoPE base 1.000.000. Esta mezcla exige un parche especifico sobre el codigo de carga, ya que mlx-lm estandar ignora el patron y produce texto incorrecto (solo acierta aproximadamente el 60% de los siguientes tokens en las pruebas del autor de la conversion y entra en bucles).

El entrenamiento del modelo base se realizo exclusivamente con texto escrito antes del 1 de enero de 2000, con un corte de conocimiento fijado el 31 de diciembre de 1999. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco hay informacion sobre innovaciones adicionales como decodificacion especulativa. El modelo se entreno sin token BOS, y el tokenizador no lo aniad. La conversion 8-bit de MLX mantiene fidelidad respecto al original en bf16: coincide en el 99,1% de los siguientes tokens sobre un prompt de 1.800 tokens y genera la misma continuacion codiciosa de 48 tokens.

## Capacidades

- Generacion y continuacion de texto en estilo y contexto temporal del siglo XX (pre-2000), ideal para documentos con datelines, titulares o primeras lineas.
- Modelo base: no sigue instrucciones ni mantiene conversacion estructurada; requiere un prefijo adecuado para funcionar bien.
- Capacidad de razonamiento y generacion de texto tecnico limitada al corte de conocimiento del 31 de diciembre de 1999.
- No se documentan capacidades de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no confirmadas por el autor; el tokenizador subyacente es Qwen3, pero no se han publicado metricas por idioma.
- No dispone de modo de razonamiento extendido ni etiquetas think en la model card.
- Su uso previsto es la investigacion sobre modelos con recorte temporal de datos y la generacion literaria estilizada, no tareas instructivas.

## Casos de uso

- Reconstruccion de estilo periodistico pre-2000: el modelo completa documentos con datelines y vocabulario propio de la epoca, util para simulacion historica, analisis de estilo o generacion de corpus sinteticos.
- Investigacion sobre recortes temporales de datos: permite estudiar como el conocimiento de un modelo esta acotado a una fecha, comparando respuestas frente a modelos contemporaneos.
- Generacion de texto para proyectos de ficcion o ambientacion retro: util para narrativa o dialogos ambientados en los anos 90 con conocimiento y referencias coherentes con la epoca.
- Evaluacion de tecnicas de cuantizacion: la comparativa 8-bit frente a bf16 (99,1% de coincidencia) lo convierte en una referencia practica para medir degradacion por cuantizacion en Apple Silicon.
- Prototipado en Mac con Apple Silicon: al ejecutarse en mlx-lm sobre chips M-series, permite desarrollo local sin GPU dedicada en entornos de investigacion.
- Benchmark reproducible de attention schedules: sirve para validar implementaciones de atencion local/global en frameworks distintos de transformers y mlx-lm.
- Generacion de texto condicionada para tareas de preentrenamiento continuo o ajuste fino de dominio: al ser modelo base, se puede ajustar con LoRA o SFT para tareas especificas manteniendo el estilo temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta datos de fidelidad respecto al modelo original y velocidades medidas en Apple Silicon.

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token frente a bf16 (transformers) | 99,1% (prompt de 1.800 tokens) |
| Coincidencia de siguiente token frente a bf16 (MLX bf16 con parche) | 99,2% |
| Continuacion codiciosa identica de 48 tokens | Si |
| Coincidencia con mlx-lm estandar sin parche | ~60% y bucles |

Velocidades medidas (temperatura 0, 256 tokens generados, mediana de 3 ejecuciones, prompts de 512 / 2K / 3,5K tokens):

| Equipo | Generacion (tok/s) | Lectura del prompt (tok/s) | Tiempo al primer token | Memoria MLX pico |
|---|---|---|---|---|
| Mac mini M5 Pro, 64 GB | 12,83 / 12,74 / 12,71 | 512 / 489 / 508 | 1,00 / 4,19 / 7,06 s | 22,26 / 22,77 / 22,85 GB |
| MacBook Pro M5 Max, 128 GB | 20,54 / 19,38 / 19,76 | 498 / 627 / 698 | 1,03 / 3,27 / 5,14 s | 22,26 / 22,77 / 22,85 GB |

## Requisitos de hardware

- VRAM (memoria unificada) estimada para inferencia: entre 22,26 y 22,85 GB pico segun longitud de prompt (datos medidos en M5 Pro y M5 Max), con un checkpoint de ~21,63 GB en disco.
- Recomendado: Apple Silicon con al menos 32 GB de memoria unificada para margen; 64 GB (Mac mini M5 Pro) o 128 GB (MacBook Pro M5 Max) son los configuracion usadas en las pruebas.
- No cabe en GPUs consumer con 16 GB o menos; el formato MLX solo esta optimizado para Apple Silicon, no para NVIDIA/AMD.
- Opciones de despliegue: mlx-lm 0.32.2 con MLX 0.32.4; es obligatorio cargar y ejecutar `relic_mlx.patch(model, config)` tras la carga. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en el repo.
- Latencia y throughput medidos: 12,8 tok/s de generacion y ~500 tok/s de lectura de prompt en Mac mini M5 Pro; 19-20 tok/s de generacion y ~500-700 tok/s de lectura de prompt en MacBook Pro M5 Max.
- Tiempo al primer token: entre 1,00 s y 7,06 s segun longitud del prompt en M5 Pro; entre 1,03 s y 5,14 s en M5 Max.
- Existe una version 4-bit del mismo autor que reduce requisitos de memoria a costa de probable degradacion de calidad (sin datos publicados en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pratikgx/Relic-Y2K-20B-Base-MLX-8bit | 20B denso | 4.096 | MLX, 8-bit afin (~8,5 bits/peso), safetensors | Apache 2.0 | Hugging Face, requiere parche `relic_mlx.py` |
| pratikgx/Relic-Y2K-20B-Base-MLX-4bit | 20B denso | 4.096 | MLX, 4-bit (probablemente grupo variable) | Apache 2.0 | Hugging Face, misma metodologia y advertencias |
| GeneralReasoning/Relic-Y2K-20B-Base | 20B denso | 4.096 | bf16 nativo, transformers (`modeling_relic.py`) | Apache 2.0 | Hugging Face, referencia con fidelidad del 100% |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20B denso | No disponible | No disponible en la info | Apache 2.0 | Variante de chat/instrucciones |
| GeneralReasoning/Relic-Y2K-20B-Pheno | No disponible | No disponible (destinado a contexto largo) | No disponible en la info | Apache 2.0 | Variante orientada a ventanas mas largas |

No se conocen modelos comparables de otros autores en el mismo nicho con recorte temporal de datos; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Conocimiento acotado al 31 de diciembre de 1999: cualquier pregunta sobre hechos posteriores producira una respuesta desactualizada o inventada.
- Es un modelo base, no un modelo de chat o instrucciones; no se debe usar como asistente sin fine-tuning previo.
- `mlx-lm` estandar carga el modelo sin errores pero produce texto incorrecto y bucles; es obligatorio aplicar el parche `relic_mlx.py` incluido en el repo.
- No aniad token BOS: hacerlo degrada la generacion porque el modelo se entreno sin ese token.
- Contexto corto de 4.096 tokens; prompts y salidas deben caber en ese limite. Para contexto largo existe la variante Pheno del autor original.
- Riesgo de alucinacion estructural al ser un modelo base de completado: puede generar texto plausible que no corresponda a hechos reales, especialmente en temas post-1999.
- Sesgos desconocidos: no se publican analisis de sesgos, y el entrenamiento solo con texto pre-2000 puede reproducir sesgos, estereotipos y terminologia de la epoca.
- Idiomas: no se documentan oficilamente; la cobertura multilingue del tokenizador Qwen3 no garantiza rendimiento uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el propio autor de la conversion indica que todos los creditos del modelo son de General Reasoning.
- Cualquier uso en produccion debe considerar el recorte temporal y verificar la fidelidad de la implementacion en el framework elegido: solo se ha validado la coincidencia del 99,1% en transformers bf16 y MLX 8-bit, no en otros runtimes.
- La cuantizacion de 8-bit introduce ligera deriva (0,9% de coincidencia perdida con bf16 en la prueba del autor); para tareas que exijan fidelidad maxima conviene usar la version bf16.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/pratikgx/Relic-Y2K-20B-Base-MLX-8bit
- Version 4-bit: https://huggingface.co/pratikgx/Relic-Y2K-20B-Base-MLX-4bit
- Modelo base original: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Base
- Variante de chat: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Variante Pheno: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Pheno
- Anuncio de General Reasoning: https://gr.inc/releases/relic
- Web de General Reasoning: https://gr.inc
- Dataset de benchmarks (MLX y bf16, ambos precisiones, Pheno, raw runs, Dow test): https://hf.co/datasets/pratikgx/relic-y2k-20b-mac-benchmarks
- Field note de la conversion y benchmarks: https://github.com/pratikgx/local-ai-field-notes/blob/main/notes/2026-12-31-relic-y2k-20b-m5-pro-m5-max.md
- Perfil del autor de la conversion: https://x.com/pratikg
