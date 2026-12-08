# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 4-bit es una cuantizacion en 4 bits, en formato MLX, del modelo instructivo Aion 1.0 Instruct 2.3B desarrollado por Microsoft. La publica el usuario Xylolabs, que ha convertido los pesos originales a MLX y ha anadido un puerto propio del codigo del modelo (`aion_instruct.py`) para que pueda cargarse con la libreria mlx-lm. El modelo resuelve el problema de ejecutar un LLM instructivo de ~2.290 millones de parametros en hardware Apple Silicon con un consumo de memoria muy reducido: el fichero de pesos ocupa 1,64 GB.

La relevancia de esta ficha esta en que es una cuantizacion especifica para el ecosistema MLX (Apple), no un GGUF generico, y viene acompanada de una evaluacion de divergencia KL y acuerdo top-1 frente a los pesos BF16. Es, por tanto, una opcion practica para desarrollo local en Mac con una perdida de calidad medida y documentada, no estimada.

El modelo base es instructivo y multilingue (ocho idiomas), con licencia MIT, lo que facilita su uso comercial. Esta pensado para generacion de texto conversacional y tareas de chat, no para vision ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Aion 1.0 Instruct; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.288.831.488 (~2,29 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit (esta version); existe tambien una version MLX 8-bit del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx; requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo base es `microsoft/Aion-1.0-Instruct-2.3B`, un transformer decoder-only de ~2,29 mil millones de parametros afinado para instrucciones. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base de Microsoft y no se incluyen aqui.

La aportacion de Xylolabs es la cuantizacion a 4 bits en formato MLX y un puerto del codigo del modelo (`aion_instruct.py`) para mlx-lm. La model card reporta la fidelidad de la cuantizacion frente a los pesos BF16 evaluados en float32 sobre un conjunto held-out de chat y WikiText-2: divergencia KL media de 0,01738 y acuerdo top-1 del 94,17 % para la version 4-bit, frente a 0,00047 y 98,96 % para la version 8-bit. No se documentan innovaciones de atencion ni decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo.
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Uso como modelo de chat con plantilla instructiva (tag `aion_instruct`).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con `mlx_lm.generate` para probar prompts y plantillas sin depender de la nube, gracias a los 1,64 GB de pesos y los 32K de contexto.
- Asistentes conversacionales de escritorio: integrar el modelo en una app macOS nativa usando mlx-lm como backend, con consumo de memoria contenido incluso en equipos de 36 GB unificados.
- Generacion de texto en espanol y otros idiomas europeos: al cubrir es, de, fr, it y pt, sirve para tareas de redaccion y resumen en estos idiomas sin cambiar de modelo.
- Clasificacion y extraccion de informacion en lotes: procesar documentos de hasta 32K tokens con un modelo pequeno que cabe en memoria junto al resto del pipeline.
- Educacion y experimentacion: modelo de ~2,3 B con licencia MIT y cuantizacion medida, util para ensenar cuantizacion y evaluar el impacto de 4 bits frente a 8 bits con las metricas KL y top-1 publicadas.
- Chat de soporte de baja latencia en local: al ser un modelo pequeno y cuantizado, es adecuado para respuestas rapidas en entornos sin GPU dedicada, siempre que se validen sus respuestas.
- Base para fine-tuning ligero: al ser MIT y de tamano reducido, puede servir de punto de partida para adaptaciones con LoRA en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de fidelidad de la cuantizacion frente a BF16, evaluadas en float32 sobre chat held-out y WikiText-2:

| Version | Tamano | KL media (texto mixto) | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,64 GB | 0,01738 | 94,17 % |
| Xylolabs MLX 8-bit | 2,432078712 GB | 0,00047 | 98,96 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos 4-bit ocupan 1,64 GB; con contexto de 32K y overhead de mlx-lm, el consumo real es mayor, pero la model card lo valida en equipos desde 36 GB unificados.
- Hardware validado en la model card: Mac Studio M5 Max y M5 Ultra, MacBook Pro 14 pulgadas con M5 Max (32 y 40 nucleos de GPU), con configuraciones de 36, 48, 64, 96, 128, 256 y 512 GB de memoria unificada.
- GPU NVIDIA: no aplica directamente; el formato MLX es especifico de Apple Silicon. Para CUDA habria que usar el modelo base en otro formato.
- Cabe en GPU de consumo: si, en Apple Silicon de gama M-series; no esta pensado para GPUs NVIDIA consumer en este formato.
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate`; requiere `--trust-remote-code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Aion 1.0 Instruct 2.3B MLX 4-bit (este) | ~2,29 B | 32K | MLX 4-bit | MIT | KL 0,01738, top-1 94,17 % |
| Aion 1.0 Instruct 2.3B MLX 8-bit (mismo autor) | ~2,29 B | 32K | MLX 8-bit | MIT | KL 0,00047, top-1 98,96 %; 2,43 GB |
| microsoft/Aion-1.0-Instruct-2.3B (base) | ~2,29 B | no disponible | safetensors BF16 | MIT | Referencia de calidad completa |

No se dispone de datos de otros modelos de ~2 B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad medible: acuerdo top-1 del 94,17 % frente a BF16, inferior al 98,96 % de la version 8-bit. Para tareas sensibles a la precision conviene evaluar la 8-bit.
- Es una cuantizacion de un modelo de ~2,3 B: la capacidad de razonamiento y conocimiento esta acotada por el tamano; no debe compararse con modelos de decenas de miles de millones de parametros.
- Riesgo de alucinacion inherente a los LLM pequenos; no se documentan medidas especificas de mitigacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Requiere `--trust-remote-code` para cargar `aion_instruct.py`; conviene revisar ese codigo antes de ejecutarlo en produccion.
- Formato MLX exclusivo de Apple Silicon; no es portable a CUDA sin reconvertir.
- Licencia MIT permite uso comercial, pero se heredan las condiciones y avisos del modelo base de Microsoft; revisar la licencia del modelo base.
- No se documentan capacidades de tool calling, agentes ni vision; no asumirlas en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/LICENSE
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
