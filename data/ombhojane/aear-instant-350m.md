# ombhojane/aear-instant-350M

## Resumen

aear instant 350M es un modelo de lenguaje de 350 millones de parametros desarrollado por Om Bhojane, obtenido mediante fine-tuning de LiquidAI/LFM2.5-350M. Su proposito es convertir comandos de voz en ingles en llamadas a funciones que un telefono Android pueda ejecutar directamente, como alarmas, temporizadores, recordatorios o el modo brief. El modelo esta disenado para ejecutarse en la CPU de un telefono de gama baja, con un archivo cuantizado en 4 bits de 219 MB y una latencia mediana de 0,57 segundos por comando.

La relevancia de este modelo radica en su enfoque: en lugar de describir la tarea en un prompt extenso, el autor entreno la tarea directamente en los pesos del modelo. Segun la model card, esto le permite superar a modelos mas grandes con prompts few-shot en la tarea de function calling para automatizacion telefonica, alcanzando un 92,2 % de exact match en un conjunto de 141 comandos de voz reservados. El modelo es una fina capa de ajuste sobre LFM2.5-350M, con arquitectura LFM2 y licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, segun tags del Hub) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Q4_0, GGUF); safetensors en el repo |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un modelo de 350 millones de parametros de la familia LFM2 de LiquidAI. La model card no detalla la arquitectura interna mas alla del tag `lfm2`, por lo que no se dispone de informacion sobre atencion, capas o mecanismos especificos. El fine-tuning se realizo sobre datos generados y etiquetados por un modelo profesor en la nube (gpt-6-luna), disenados para convertir peticiones en ingles al estilo de comandos telefonicos en llamadas a funciones. El autor indica que la tarea se entreno en los pesos en lugar de describirla en un prompt, y que el modelo se entreno con un unico prompt de sistema que debe usarse exactamente como se indica.

La evaluacion compara tres modelos base ajustados con los mismos datos y configuracion, ademas del modelo profesor. El modelo se distribuye con un archivo de gramatica GBNF (`instant.gbnf`) que restringe la salida a llamadas a funciones validas, y se recomienda decodificacion greedy con temperatura 0. La model card menciona que el modelo fue entrenado con ese prompt de sistema concreto y que la gramatica es parte del flujo de inferencia previsto.

## Capacidades

- Generacion de texto orientada a function calling: convierte comandos en ingles en llamadas a funciones con argumentos estructurados.
- Soporte de 29 funciones telefonicas, entre ellas timer, reminder, alarm, brief y reminders, segun la model card.
- Salida de hasta tres llamadas por linea, rellenando solo los argumentos proporcionados por el usuario.
- Ejecucion en dispositivo (on-device) en Android mediante llama.cpp sobre JNI, solo CPU.
- Compatibilidad con gramaticas GBNF para restringir la salida a llamadas validas.
- Capacidad multilingue limitada al ingles.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de alarmas y temporizadores en Android: el modelo convierte "wake me up at six thirty tomorrow" en `alarm(at="6:30", day="tomorrow")`, ejecutable directamente por la app con una latencia mediana de 0,57 s en un telefono de gama baja.
- Recordatorios por voz: el modelo extrae texto, hora y dia de peticiones como "remind me to call mum at five", rellenando solo los argumentos presentes y dejando el resto vacios.
- Modo brief diario: el modelo genera llamadas `brief(at, state)` para activar o desactivar un resumen hablado diario a una hora concreta.
- Asistente movil sin conexion: al ejecutarse en CPU con un archivo de 219 MB, el modelo puede integrarse en apps Android que necesitan funcionamiento offline sin depender de la nube.
- Pipeline de voz a funcion: combinado con un reconocedor como Parakeet TDT 0.6B v2, el modelo completa la cadena voz-texto-funcion; la model card reporta un 72,6 % de exact match sobre comandos hablados y un 93,9 % de acierto en la funcion.
- Integracion en servidores locales: mediante `llama-server` con la gramatica GBNF y el prompt de sistema indicado, el modelo puede servir como endpoint compatible con OpenAI para prototipos de automatizacion telefonica.
- Evaluacion comparativa de function calling en modelos pequenos: el conjunto de 141 comandos reservados y el conjunto de 240 comandos dificiles permiten medir exact match y precision de funcion en modelos de 270M a 2B.

## Benchmarks y rendimiento

La model card presenta resultados de exact match y precision de funcion sobre comandos en ingles, con modelos en 4-bit GGUF, llama.cpp, decodificacion greedy y la misma gramatica. Los datos son del autor y no de una evaluacion independiente.

| Modelo | Ajuste | Parametros | Archivo | Exact match reservado % (n=141) | Precision de funcion reservado % | Exact match desarrollo % (n=230) |
|---|---|---|---|---|---|---|
| aear instant | fine-tuned | 350M | 219 MB | 92,2 | 93,6 | 96,5 |
| Qwen3.5 2B | few-shot | 2B | 1215 MB | 40,4 | 68,1 | 46,1 |
| Qwen3.5 0.8B | few-shot | 0.8B | 507 MB | 31,2 | 55,3 | 38,7 |
| LFM3 1.7B | few-shot | 1.7B | 1100 MB | 28,4 | 38,3 | 33,0 |
| LFM2.5-1.2B | few-shot | 1.2B | 696 MB | 27,7 | 45,4 | 32,2 |
| Llama 3.2 1B | few-shot | 1.2B | 773 MB | 25,5 | 47,5 | 28,7 |
| Qwen3 0.6B | few-shot | 0.6B | 382 MB | 24,8 | 44,7 | 27,0 |
| Gemma 3 1B | few-shot | 1B | 722 MB | 18,4 | 35,5 | 16,1 |
| LFM2.5-350M | few-shot | 350M | 219 MB | 14,9 | 25,5 | 19,6 |
| SmolLM2 360M | few-shot | 360M | 230 MB | 14,9 | 34,0 | 21,3 |
| Gemma 3 270M | few-shot | 270M | 242 MB | 6,4 | 22,0 | 11,3 |
| FunctionGemma 270M | few-shot | 270M | 242 MB | 1,4 | 3,5 | 2,2 |
| LFM2.5-350M | zero-shot | 350M | 219 MB | 6,4 | 12,1 | 6,5 |

Resultados adicionales reportados en la model card:

| Base model | Archivo | Few-shot reservado | Fine-tuned reservado | Fine-tuned desarrollo | Fine-tuned dificil |
|---|---|---|---|---|---|
| FunctionGemma 270M | 241 MB | 1,4 | 83,0 | 86,5 | 80,4 |
| LFM2.5-350M (este modelo) | 219 MB | 14,9 | 92,2 | 96,5 | 90,8 |
| Qwen3 0.6B | 382 MB | 24,8 | 91,5 | 97,8 | 92,9 |
| Profesor (gpt-6-luna, nube) | - | - | 99,3 | 99,6 | - |

Segun la model card, Qwen3 0.6B no es significativamente distinto de este modelo (prueba exacta de McNemar, p = 0,37 en los tres conjuntos, p = 1,00 en el reservado), mientras que FunctionGemma 270M es significativamente inferior. En el conjunto dificil de 240 comandos, aear instant obtiene un 90,8 %. La model card tambien reporta que, con entrada de voz transcrita por Parakeet TDT 0.6B v2, el modelo acierta la funcion en un 93,9 % y obtiene un 72,6 % de exact match.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para CPU. El archivo 4-bit Q4_0 ocupa 219 MB y la app con el modelo cargado consume 378 MB de memoria (PSS) en Android.
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU.
- Cabe en GPU consumer: si, por tamano (219 MB en 4-bit), aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (llama-server con `--grammar-file instant.gbnf`), formato GGUF; tambien disponible en safetensors para transformers.
- Latencia y throughput en un OPPO CPH2667 (MediaTek MT6835, Android 16, CPU, 2 hilos, Q4_0, 611 comandos): prefill de 210 tokens/s, decodificacion con gramatica de 24 tokens/s, latencia mediana de 0,57 s y percentil 90 de 1,47 s. Tokens de prompt por comando: mediana de 39 (24 con cache); tokens de salida: mediana de 11. La precision en el telefono es identica a la del portatil en los tres conjuntos de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match reservado % | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aear instant 350M | 350M | no disponible | 92,2 | lfm1.0 | Hugging Face, GGUF y safetensors |
| Qwen3 0.6B (fine-tuned, mismos datos) | 0.6B | no disponible | 91,5 | no disponible | no disponible |
| FunctionGemma 270M (fine-tuned, mismos datos) | 270M | no disponible | 83,0 | no disponible | no disponible |
| LFM2.5-350M (base, few-shot) | 350M | no disponible | 14,9 | lfm1.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en la model card. aear instant es el mas pequeno de los modelos ajustados que mejor rinden en la tarea, con un rendimiento estadisticamente equivalente a Qwen3 0.6B ajustado y superior a FunctionGemma 270M ajustado.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte de otros idiomas.
- La tarea esta restringida a 29 funciones telefonicas; fuera de ese conjunto de funciones el modelo no esta entrenado.
- Requiere usar el prompt de sistema exacto con el que fue entrenado, temperatura 0 y la gramatica GBNF; desviarse de esa configuracion puede degradar la salida.
- Los tests fueron escritos por el autor en estilo de ingles indio para peticiones telefonicas y no son grabaciones de usuarios reales; la generalizacion a otros acentos o estilos no esta validada.
- Con entrada de voz, el exact match baja al 72,6 % frente al 96,5 % con texto mecanografiado; 39 de los 57 fallos en voz se deben a argumentos que el reconocedor omitio o mal interpreto.
- La licencia lfm1.0 es "other"; no se detallan en la informacion disponible las restricciones para uso comercial.
- No se han documentado sesgos, tasas de alucinacion ni comportamiento fuera de dominio.
- La longitud de contexto no esta disponible, lo que limita la planificacion de despliegues con conversaciones largas.
- Los resultados son del autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ombhojane/aear-instant-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Paper: https://omisaur.app/aear
- Archivo de gramatica: https://huggingface.co/ombhojane/aear-instant-350M/blob/main/instant.gbnf
- Tests de evaluacion: https://huggingface.co/ombhojane/aear-instant-350M/tree/main/eval
