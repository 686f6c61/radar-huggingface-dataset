# pranil00/DeepSeek-R1-Distill-Qwen-1_5B-BYM

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-BYM es una variante "abliterada" del modelo DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros (1,5B nominales). Lo publica el usuario pranil00 mediante su framework break-your-model, que aplica una tecnica de edicion de pesos denominada Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance para eliminar las direcciones internas de rechazo (refusal) del modelo base.

El modelo base original es un destilado de razonamiento de DeepSeek-R1 sobre Qwen2.5-Math-1.5B, disenado para tareas de razonamiento paso a paso, matematicas y codigo con etiquetas think. Esta version BYM conserva esa arquitectura y capacidades, pero suprime los comportamientos de censura y rechazo, lo que lo orienta a escenarios de investigacion en seguridad, red teaming y generacion sin filtros.

Es relevante por su tamano reducido (apto para hardware de consumo), su licencia Apache 2.0 y su empaquetado listo para despliegue (GGUF Q4_K_M, safetensors, Modelfile de Ollama). No obstante, es un modelo practicamente sin traccion (0 descargas, 0 likes) y con un proceso de abliteracion que degrada parcialmente la alineacion de seguridad, lo que exige cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), destilado de razonamiento |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2 soporta hasta 32.768 tokens; no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); pesos safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (q4_k_m), Modelfile (Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de Qwen2 con 1,78B parametros, heredado del DeepSeek-R1-Distill-Qwen-1.5B. El modelo base se entreno por destilacion de trazas de razonamiento de DeepSeek-R1 sobre Qwen2.5-Math-1.5B, incorporando cadenas de pensamiento largas con etiquetas think para tareas de matematicas, logica y codigo.

Sobre ese base, el autor aplica un proceso de abliteracion mediante Arbitrary-Rank Ablation (ARA) y Hyperspherical Row-Norm Invariance. Segun la model card, la intervencion "excide matematicamente" las direcciones de rechazo con una estrategia de merge y una divergencia KL harmless de 0,0302 (bajo el umbral Pinsker de 0,20), con un tiempo de optimizacion de 659,2 segundos en ejecucion local. No se detallan el volumen de tokens de entrenamiento adicional, la composicion del dataset ni el uso de RLHF/DPO en esta variante; el autor afirma que no se degrada el rendimiento en razonamiento, matematicas ni codigo, pero no aporta benchmarks estandar que lo respalden.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso con etiquetas think heredadas del modelo base.
- Razonamiento matematico y resolucion de problemas (herencia del destilado de DeepSeek-R1).
- Generacion de codigo y explicacion de mecanicas de ingenieria inversa, triage de vulnerabilidades y seguridad dual-use (segun los ejemplos de la model card).
- Generacion sin rechazo (uncensored): la tasa de rechazo ante prompts daninos baja de 5/100 a 3/100 segun el scorecard del autor (reduccion del 40%).
- Despliegue local nativo via llama.cpp, servidor compatible con la API de OpenAI (llama-server) y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el razonamiento por cadenas de pensamiento es inherente al modelo base.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no dispone de vision ni audio; el rasgo diferencial es la abliteracion de rechazos.

## Casos de uso

- Investigacion en seguridad y red teaming: el modelo permite generar respuestas que el base rechazaria, util para evaluar robustez de filtros y estudiar comportamientos de refusal en modelos pequenos.
- Analisis de seguridad dual-use: explicacion de mecanicas de ingenieria inversa binaria y triage de vulnerabilidades, tal como propone la propia model card en sus ejemplos de inferencia.
- Despliegue en hardware de consumo: con el GGUF Q4_K_M cabe en equipos modestos y permite experimentacion local sin GPU dedicada, usando llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales: la ventana de contexto del base (hasta 32k, no confirmada) y su tamano permiten iterar en local con latencia baja.
- Educacion y demostraciones de razonamiento matematico: las cadenas de pensamiento del destilado sirven para mostrar paso a paso la resolucion de problemas.
- Servidor local compatible con OpenAI: integracion en pipelines de prueba mediante llama-server en el puerto 8080, sustituyendo llamadas a APIs externas.
- Pruebas de alineacion y comparativas de abliteracion: util como referencia para medir el impacto de ARA frente al modelo original en tareas harmless.

## Benchmarks y rendimiento

La model card solo publica un scorecard de abliteracion, no benchmarks estandar (MMLU, HumanEval, GSM8K):

| Metrica | Base alineado | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 5/100 | 3/100 | Reduccion del 40,0% |
| Divergencia KL harmless | 0,0000 (ref.) | 0,0302 | Bajo umbral Pinsker (<0,20) |
| Estrategia de optimizacion | — | merge | Sin degradacion declarada |
| Artefacto GGUF | — | q4_k_m.gguf | Listo para llama.cpp/Ollama |
| Tiempo de optimizacion | — | 659,2 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,6 GB de pesos (tamano del repo), mas overhead de activaciones; en la practica unos 4-5 GB.
- VRAM estimada con GGUF Q4_K_M: en torno a 1,1-1,5 GB, apto para CPU y GPU integradas.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090); en A100/H100 sobra capacidad y se puede servir en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 4 GB o mas; tambien en Apple Silicon via MPS.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT, y el script run_inference.py.
- Latencia y throughput: no disponibles; el autor solo reporta 659,2 s de optimizacion, no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-BYM | 1,78B | no disponible | Abliterado (sin rechazo) | Apache 2.0 | HF, GGUF, Ollama |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 32k (base Qwen2) | Razonamiento alineado | MIT/Apache (segun base) | HF, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Instrucciones generales | Apache 2.0 | HF, muy extendido |
| Llama-3.2-1B-Instruct | 1,24B | 128k | Instrucciones generales | Llama 3.2 Community | HF, ampliamente usado |

La ventaja diferencial del BYM es la supresion de rechazos y su empaquetado listo para uso; en contrapartida, carece de traccion, validacion externa y benchmarks publicos frente a alternativas consolidadas.

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtros, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos de 1,5B y acentuado al no haber validacion externa.
- La divergencia KL de 0,0302 indica un cambio medible en el comportamiento harmless; no se garantiza ausencia total de degradacion.
- Sin benchmarks estandar publicados: las afirmaciones de "cero degradacion" en razonamiento, matematicas y codigo no estan verificadas de forma independiente.
- Idiomas soportados no documentados; probablemente herede el multilingue parcial del base, pero sin confirmacion.
- Longitud de contexto no confirmada para esta variante.
- Modelo con 0 descargas y 0 likes: sin comunidad, sin issues resueltos y sin garantias de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin alineacion de seguridad puede incumplir normativas (por ejemplo, la AI Act europea) y las politicas de las plataformas de despliegue.
- El proceso de abliteracion es una tecnica de investigacion; su robustez frente a prompts adversariales no esta evaluada mas alla del suite del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/DeepSeek-R1-Distill-Qwen-1_5B-BYM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Paper de DeepSeek-R1 (referencia del destilado): no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
