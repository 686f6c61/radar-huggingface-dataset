# tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research NPU Q4_0 es una compilación experimental de cuantización publicada por el usuario tablinum, derivada del adaptador de investigación `tablinum/Moon-Beam-2-8B-A1B-Research`. Se trata de un modelo de lenguaje de arquitectura MoE de aproximadamente 7.893 millones de parámetros totales, de los cuales alrededor de 1.000 millones están activos por token, con una ventana de contexto de 131.072 tokens. El archivo GGUF ocupa 4,48 GB y emplea mayoritariamente `Q4_0`, un formato que el autor describe como legible por NPUs.

El propósito del experimento era comprobar si Moon-Beam 1 podía ejecutar sus capas intermedias dos veces ("loop") mediante un adaptador pequeño (0,29 % de los parámetros) entrenado con 14 millones de tokens. Los resultados mostraron que el bucle apenas modificaba las métricas, por lo que esta compilación ejecuta las capas intermedias una sola vez. El autor recomienda explícitamente no usar este archivo en producción cotidiana: para conversaciones largas apunta al GGUF completo de Moon-Beam 2 y, para NPU Hexagon de Snapdragon, a Moon-Beam 1.

La relevancia de esta ficha es documental e investigadora: preserva la reproducibilidad de un experimento temprano de cuantización `Q4_0` orientada a NPU y sirve como referencia para medir la divergencia de la cuantización frente a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (basada en Moon-Beam 1, transformer con capas intermedias repetibles) |
| Parametros totales | 7.893.392.800 (≈8B) |
| Parametros activos | ≈1B (denominacion 8B-A1B) |
| Longitud de contexto | 131.072 tokens (ventana maxima del modelo base); 32.768 tokens recomendados en el ejemplo de ejecucion |
| Tipos de cuantizacion | `Q4_0` (306 tensores), `Q4_1` (5 tensores), F32 (215 tensores); embeddings y capa de salida en `Q4_0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Moon-Beam-2-8B-A1B-RP-Q4_0.gguf`, 4,48 GB; repositorio 4,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Moon-Beam 1 con un total de 7.893.392.800 parámetros y aproximadamente 1.000 millones activos por token (nomenclatura 8B-A1B). Sobre esa base se entrenó un adaptador pequeño que representa el 0,29 % de los parámetros del modelo original, con 14 millones de tokens de entrenamiento y contexto de 131.072 tokens, para que las capas intermedias se ejecutaran dos veces. La tabla de resultados publicada por el autor compara Moon-Beam 1, el adaptador con una pasada y el adaptador con dos pasadas: ARC-Challenge (90,7 %, 90,7 %, 91,3 %), MMLU (66,6 %, 67,8 %, 66,6 %) y GSM8K (89,0 %, 87,0 %, 87,0 %). Al no observarse mejora apreciable, la versión final ejecuta las capas intermedias una sola vez.

La cuantización de este archivo se comparó con los pesos de investigación en BF16: la coincidencia del siguiente token fue del 94,63 % en texto de chat, código y matemáticas (KL 0,0260) y del 88,92 % en WikiText (KL 0,0590). El autor señala que el archivo incluye decodificacion con "thinking" activado, pero no documenta detalles de RLHF, DPO, composición completa del dataset ni innovaciones de atención más allá del propio bucle de capas intermedias.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de turnos multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y margen recomendado de al menos 32.000 tokens de salida para problemas dificiles.
- Codigo y matematicas basicas a nivel de modelo de 8B, segun la comparacion con la familia Moon-Beam.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones extensas, aunque el ejemplo de despliegue usa 32.768.
- Compatibilidad con `endpoints_compatible` y ejecución en `llama.cpp` (`llama-server`), lo que habilita su uso en servidores estilo OpenAI.
- Capacidades de vision y audio: no disponibles (modelo solo de texto).
- Tool calling y orquestacion de agentes: no documentados en la informacion disponible.

## Casos de uso

- Reproduccion del experimento de bucle de capas intermedias: investigadores pueden ejecutar el archivo en `llama.cpp` y contrastar sus salidas con los pesos BF16 del adaptador para validar la perdida por cuantizacion (94,63 % de coincidencia en chat/codigo/matematicas).
- Evaluacion de cuantizacion `Q4_0` orientada a NPU: el archivo sirve como punto de partida para medir latencia, consumo y calidad en aceleradores NPU, aunque el autor aclara que no hay mediciones NPU de este archivo concreto.
- Prototipos de conversacion larga en GPU de gama media: con 4,48 GB y contexto de 131K tokens, se pueden cargar documentos extensos en un solo turno usando `llama-server -c 32768`.
- Investigacion sobre mitigacion de repeticiones en razonamiento: el autor documenta que temperaturas bajas o decodificacion voraz inducen bucles de repeticion, lo que convierte el archivo en un caso de estudio de muestreo (temp 1,0, top-p 0,95, top-k 20).
- Benchmarks internos de modelos MoE pequeños: permite comparar ARC-Challenge, MMLU y GSM8K con las cifras publicadas de Moon-Beam 1 (90,7 %, 66,6 % y 89,0 %).
- Docencia e investigacion academica sobre arquitecturas MoE con pocos parametros activos: el repositorio MIT y el tamaño reducido facilitan su uso en laboratorios sin infraestructura de gran escala.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks específica de este archivo cuantizado, sino de la familia Moon-Beam 1 y del adaptador de investigación, medidos sobre el adaptador y no sobre este GGUF:

| Metrica | Moon-Beam 1 | Adaptador, 1 pasada | Adaptador, 2 pasadas |
|---|---:|---:|---:|
| ARC-Challenge | 90,7 % | 90,7 % | 91,3 % |
| MMLU | 66,6 % | 67,8 % | 66,6 % |
| GSM8K | 89,0 % | 87,0 % | 87,0 % |

Fidelidad frente a los pesos BF16 de investigación:

| Texto | Coincidencia de siguiente token | Divergencia KL |
|---|---:|---:|
| Chat, codigo y matematicas | 94,63 % | 0,0260 |
| WikiText | 88,92 % | 0,0590 |

No se han publicado resultados de benchmarks adicionales sobre este archivo cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,48 GB de pesos en `Q4_0`, mas la cache KV; con contexto de 32.768 tokens y un MoE de 8B la cache puede anadir varios GB segun el backend, por lo que un presupuesto realista es de 6-8 GB.
- GPU recomendadas: tarjetas consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070/4080/4090) y aceleradoras de datacenter (A100, H100) innecesarias para este tamaño.
- Cabe en GPU consumer: si, en las de 8 GB o mas con contexto moderado; con 32K de contexto conviene 12-16 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`), y en principio cualquier runtime GGUF compatible; Ollama y vLLM son compatibles de forma general con GGUF, aunque no se documentan en la model card. El autor indica que no ha probado el archivo en NPU Snapdragon Hexagon, pese a la orientacion del formato.
- Latencia y throughput estimados: no disponibles; el autor señala expresamente que no hay mediciones NPU para este archivo y las cifras de Moon-Beam 1 no son aplicables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B · Research NPU Q4_0 (este) | 8B totales, ≈1B activos | 131K | MIT | GGUF 4,48 GB | Experimento temprano; no supera a Moon-Beam 1 |
| Moon-Beam 2 GGUF (release final) | 8B totales, ≈1B activos | 3,1M | MIT | GGUF, archivo minimo 2,08 GB | Recomendado para conversaciones largas |
| Moon-Beam 1 NPU / GGUF | 8B totales, ≈1B activos | 131K | MIT | GGUF, archivo minimo 2,14 GB; NPU Hexagon | Recomendado para hechos y uso en NPU Snapdragon |
| Adaptador Moon-Beam 2 Research (pesos BF16) | 8B totales | 131K | MIT | safetensors (pesos de investigacion) | Referencia sin cuantizar de este archivo |

## Limitaciones y advertencias

- El autor desaconseja su uso cotidiano: no supera a Moon-Beam 1 y el release final GGUF de Moon-Beam 2 tampoco tiene todavia compilacion NPU.
- No existen mediciones de rendimiento, latencia ni consumo en NPU para este archivo; la orientacion a NPU es experimental.
- Contexto limitado a 131.072 tokens frente a los 3,1 millones del release final.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de bucles de repeticion en razonamiento largo si se usa decodificacion voraz o temperatura baja; se recomienda temp 1,0, top-p 0,95, top-k 20.
- Perdida de fidelidad por cuantizacion: 88,92 % de coincidencia de siguiente token en WikiText, con divergencia KL de 0,0590.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Licencia MIT permisiva para uso comercial, sin restricciones adicionales documentadas, pero el estado "research preview" implica ausencia de garantias de soporte o mantenimiento.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview)
- [Modelo base: Moon-Beam-2-8B-A1B-Research](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research)
- [Release final: Moon-Beam-2-8B-A1B-GGUF](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF)
- [GGUF del adaptador de investigacion](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research)
- [Version NVFP4](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview)
- [Version MLX 4-bit](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview)
- [Version MLX 8-bit](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview)
- [Checkpoint 1 GGUF](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1)
- [Pesos completos Moon-Beam 2](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B)
- [Moon-Beam 1 para NPU Hexagon](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU)
- [Moon-Beam 1 GGUF](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF)
