# salgr/SalgrAI_v3.1_Ultra_1205

## Resumen
SalgrAI v3.1 Ultra (snapshot `1205`) es un modelo de lenguaje de tipo decoder-only derivado de Qwen2.5-Coder-1.5B-Instruct, desarrollado por el autor independiente Salgr. Se trata de una version comprimida y ajustada del modelo base, orientada principalmente al ruso, con preservacion del ingles para codigo y conversacion. El modelo reduce los parametros de 1.543.714.304 a 964.310.528 mediante poda de vocabulario y poda estructural del MLP (SwiGLU), aplicando despues preentrenamiento continuado en ruso, fusion WiSE-FT y un LoRA unificado anclado con divergencia KL.

La propuesta del modelo es ofrecer una alternativa compacta (menos de 1.000 millones de parametros) con buena fluidez en ruso y conocimiento enciclopedico mejorado respecto a su predecesor de 1,54B, manteniendo una licencia Apache-2.0 y formatos tanto para `transformers` como para `llama.cpp`. El contexto declarado es de 32.768 tokens y la arquitectura conserva 28 capas con atencion GQA (12 cabezas de atencion, 2 cabezas KV).

Es relevante ahora por su enfoque de compresion agresiva (62,5% del tamano original) combinada con ajuste fino de bajo rango, un patron que interesa a quienes despliegan modelos en hardware limitado. No obstante, el propio autor advierte de limitaciones claras en precision algoritmica y en generacion creativa larga en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 podado), 28 capas, hidden 1.536, 12 cabezas de atencion (2 KV, GQA), FFN 5.376 |
| Parametros totales | 964.310.528 (693.633.024 MLP + 270.677.504 atencion/normas/embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), F16 GGUF, Q8_0 GGUF, Q4_K_M GGUF |
| Idiomas soportados | Ruso (principal), ingles (codigo y chat) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only derivado de Qwen2, con poda de vocabulario (75.776 tokens: 75.754 BPE + 22 especiales) y poda estructural del MLP, reduciendo el FFN de 8.960 a 5.376. Mantiene atencion con query grouping (GQA) con 12 cabezas de atencion y 2 cabezas KV, embeddings atados y contexto de 32.768 tokens. El modelo base es Qwen2.5-Coder-1.5B-Instruct, y el esquema de compresion sigue el blueprint de SalgrAI_v2.1_Pro.

El entrenamiento combina preentrenamiento continuado en ruso (9,22M tokens), fusion WiSE-FT (receta `soup25`) y un LoRA unificado anclado con divergencia KL sobre Q&A enciclopedico, chat fluido en ruso, repeticion de codigo y los limites de `salgrai-dialogts-2.txt`. Los embeddings se mantuvieron congelados durante el LoRA. El resultado reportado es una perplejidad en prosa rusa retenida de 9,95 (frente a 11,94 del modelo de 1,54B) y una mejora en el benchmark propio SBKCB V1.0 de 97/150 a 114/150 en bf16.

## Capacidades
- Generacion de texto conversacional en ruso con fluidez mejorada respecto al predecesor.
- Generacion y repeticion de codigo, principalmente en Python, con precision algoritmica limitada (16/25 en la evaluacion del autor).
- Respuesta a preguntas enciclopedicas y de conocimiento general (63/90 en bf16, 65/90 en F16 GGUF).
- Conversacion multi-turno con historial de dialogo (seguimiento de rol y contexto: 24/24 en la evaluacion del autor).
- Soporte bilingue ruso-ingles, con ingles preservado para codigo y chat.
- Plantilla ChatML con system prompt por defecto integrado.
- No se declara soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Asistente conversacional en ruso para atencion al cliente: el modelo mantiene historial multi-turno y sigue roles, adecuado para dialogos cotidianos con contexto de hasta 32.768 tokens.
- Generacion de respuestas enciclopedicas en ruso: util para bases de conocimiento o FAQs donde se necesita recuperar y reformular informacion factual comun.
- Autocompletado y repeticion de codigo en Python: puede integrarse en editores o pipelines como asistente de codigo para tareas sencillas, dado su origen en Qwen2.5-Coder.
- Despliegue local en hardware modesto: las versiones Q8_0 (1,03 GB) y Q4_K_M (607 MB) permiten ejecucion en CPU o GPU de gama baja mediante `llama.cpp` u Ollama.
- Prototipado rapido de chatbots bilingues ruso-ingles: su licencia Apache-2.0 y su formato ChatML facilitan la integracion en aplicaciones experimentales.
- Traduccion y reformulacion de textos breves entre ruso e ingles: el modelo conserva capacidades en ambos idiomas, aunque sin garantias de calidad en textos largos.
- Educacion y practica de conversacion en ruso: puede servir como interlocutor para estudiantes, con moderacion externa recomendada.

## Benchmarks y rendimiento
Los datos provienen de la evaluacion propia del autor (SBKCB V1.0, `eval_coding`, `dialogts2_roles`), no de benchmarks estandar como MMLU o HumanEval.

| Metrica | bf16 | F16 GGUF | Q8_0 GGUF | Q4_K_M GGUF |
|---|---|---|---|---|
| SBKCB V1.0 (global) | 114/150 (76,0%) | 118/150 | 111/150 | 107/150 |
| Conocimiento (SBKCB) | 63/90 | 65/90 | 63/90 | 62/90 |
| Python (`eval_coding`) | 16/25 | no disponible | no disponible | no disponible |
| Rol + contexto | 24/24 | no disponible | no disponible | no disponible |
| Perplejidad prosa rusa | 9,95 | no disponible | no disponible | no disponible |

Comparado con el predecesor SalgrAI v3 Ultra Full (1,54B): SBKCB global 97/150, conocimiento 44/90, Python 24/25 y perplejidad 11,94. El modelo de 0,96B mejora conocimiento y perplejidad, pero empeora en precision de Python (16/25 frente a 24/25).

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 2 GB de pesos mas overhead de activaciones y cache KV; en la practica, 3-4 GB para contexto moderado.
- VRAM estimada en Q8_0: alrededor de 1,1-1,5 GB; en Q4_K_M: alrededor de 0,7-1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, GTX 1660) para cuantizaciones; A100 o H100 no son necesarias por el tamano reducido.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 4 GB o mas, y en CPU mediante `llama.cpp`.
- Opciones de despliegue: `transformers` (safetensors), `llama.cpp` / `llama-server` (GGUF), Ollama, text-generation-inference (segun tags), endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SalgrAI v3.1 Ultra 1205 | 964M | 32.768 | Apache-2.0 | Ruso principal, podado y ajustado con LoRA; benchmarks propios |
| Qwen2.5-Coder-1.5B-Instruct | 1.540M | 32.768 | Apache-2.0 | Modelo base; mayor precision en codigo, sin especializacion en ruso |
| SalgrAI v3 Ultra Full | 1.544M | no disponible | Apache-2.0 | Predecesor; mejor Python (24/25), peor conocimiento y perplejidad en ruso |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 | Apache-2.0 | Alternativa generalista multilingue de referencia, sin poda |

## Limitaciones y advertencias
- Precision algoritmica en Python limitada: 16/25 frente a 24/25 del predecesor de 1,54B, reflejo del techo de preentrenamiento de Qwen2.5-Coder a este tamano.
- Generacion de historias creativas largas en ruso por debajo de lo deseable, segun el propio autor.
- Alucinaciones factuales en trivia poco comun; se recomienda moderacion externa para despliegues publicos.
- El modelo esta orientado principalmente al ruso; el rendimiento en otros idiomas distintos del ingles no esta garantizado.
- Los benchmarks son propios del autor (SBKCB, `eval_coding`, `dialogts2_roles`) y no comparables directamente con MMLU, HumanEval o GSM8K.
- Aunque la licencia es Apache-2.0, conviene revisar `LICENSE` y `NOTICE` por las obligaciones de atribucion derivadas del modelo base.
- No se declara soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.1_Ultra_1205
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Predecesor: https://huggingface.co/salgr/SalgrAI_v3_Ultra_Full
- Blueprint de compresion: https://huggingface.co/salgr/SalgrAI_v2.1_Pro
- Version en ruso del README: README_RU.md (en el repositorio)
