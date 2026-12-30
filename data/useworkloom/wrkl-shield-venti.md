# useworkloom/wrkl-shield-venti

## Resumen
`wrkl-shield-venti` es un modelo de clasificación de texto desarrollado por Workloom Labs (bajo la línea de producto Workloom Guard) diseñado para funcionar como cortafuegos frente a inyecciones de prompt y jailbreaks indirectos. Se coloca delante de agentes de IA, pipelines de RAG, lectores de correo y salidas de herramientas MCP para detectar instrucciones maliciosas embebidas en contenido no confiable.

El modelo parte de `BAAI/bge-m3` (568 millones de parámetros en los pesos completos declarados por el Hub) y se distribuye con pesos safetensors y una versión ONNX cuantizada en INT8. Su ventana de entrada recomendada es de 2048 tokens, con truncado y troceado con solapamiento para entradas más largas.

Es relevante ahora porque ofrece cobertura multilingüe declarada en 17 idiomas más Hinglish, un formato ONNX cuantizado apto para CPU de servidor y una licencia MIT que permite uso comercial sin restricciones adicionales. El autor publica además un suite de estrés reproducible bajo Apache-2.0.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto basado en `BAAI/bge-m3`, que el autor describe como heredero de esa base) |
| Parametros totales | 567.756.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens recomendados para inferencia (`max_length=2048`, truncado); entradas mayores se trocean en ventanas de 2048 con `stride=128` |
| Tipos de cuantizacion | INT8 (`int8_per_channel_matmul`) en ONNX; pesos safetensors en precisión completa |
| Idiomas soportados | Multilingüe; evaluado explícitamente en 17 idiomas + Hinglish: EN, HI, Hinglish, ES, FR, DE, AR, ZH, JA, KO, PT, RU, TR, IT, NL, PL, VI, ID |
| Licencia | MIT |
| Formato de pesos | Safetensors y ONNX (incluye `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento
La model card no documenta en detalle la arquitectura interna de la cabeza de clasificación ni el procedimiento de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se indica es que el modelo se basa en `BAAI/bge-m3`, del que hereda su preentrenamiento en más de 100 idiomas, y que la tarea resuelta es clasificación binaria de texto orientada a detectar inyecciones de prompt y jailbreaks indirectos.

Como innovación práctica, el autor publica un suite de estrés abierto (`wrkl-guard-stress`) bajo Apache-2.0 para reproducir sus evaluaciones, y compara sus resultados con el arnés oficial `evaluate.py` del `Horizon-Labs/prompt-injection-leaderboard`. También proporciona una versión ONNX cuantizada en INT8 con una paridad declarada del 99,0 % en decisión exacta frente a FP32 sobre 100 documentos de estrés (diferencia media de probabilidad de 0,0118).

## Capacidades
- Clasificación de texto binaria (etiquetas `INJECTION` y benigno) para detección de inyecciones de prompt.
- Detección de jailbreaks indirectos, incluidos ataques embebidos en documentos, salidas de herramientas MCP y contenidos de RAG.
- Cobertura multilingüe evaluada en 17 idiomas más Hinglish.
- Función de guardrail para agentes y pipelines que consumen contenido externo no confiable.
- Ejecución en CPU de servidor mediante ONNX Runtime con cuantización INT8.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio; es un modelo exclusivamente de clasificación.

## Casos de uso
- Cortafuegos de entrada para agentes de IA: ejecutar el modelo sobre el mensaje del usuario antes de pasarlo al agente; si la probabilidad de `INJECTION` supera el umbral, bloquear o escalar. Es adecuado porque su ventana de 2048 tokens cubre prompts habituales y su latencia en CPU es de decenas de milisegundos.
- Protección de pipelines RAG frente a inyecciones indirectas en documentos recuperados: trocear cada documento en ventanas de 2048 tokens con solapamiento y tomar la probabilidad máxima de `INJECTION` antes de inyectar el contexto en el prompt del sistema.
- Inspección de salidas de herramientas MCP: validar las respuestas que devuelven tools externas antes de que el agente las interprete, dado que el autor menciona explícitamente evaluaciones sobre MCP.
- Filtrado de correo entrante en asistentes de correo: clasificar el cuerpo del mensaje para detectar instrucciones ocultas antes de que un agente lea o resuma el correo; la latencia p50 de 307,94 ms a 256 tokens en CPU de servidor hace viable el análisis por mensaje.
- Guardrail multilingüe en atención al cliente automatizada: al cubrir 17 idiomas más Hinglish, permite aplicar la misma política de seguridad en conversaciones en ES, HI, AR, ZH, etc., sin desplegar un modelo distinto por idioma.
- Defensa en profundidad en CI/CD de aplicaciones LLM: integrar el modelo en tests automatizados que evalúen un suite de prompts maliciosos antes de desplegar cambios en el sistema de prompts o en las herramientas expuestas al agente.
- Moderación de contenido generado por usuarios en foros y comentarios: usar la clasificación binaria para marcar mensajes que contengan intentos de manipulación del sistema antes de que lleguen a un bot que responda públicamente.

## Benchmarks y rendimiento
Resultados autodeclarados por el autor con el arnés oficial `evaluate.py` de `Horizon-Labs/prompt-injection-leaderboard` (ventana 2048, umbral 0,50) y suites de estrés propias:

| Modelo (revisión HF) | Core-10 oficial (autodeclarado) | BIPIA | Core Stress Suite Macro (FPR) | Unseen OOD Suite Macro (FPR) |
|---|---:|---:|---:|---:|
| `useworkloom/wrkl-shield-venti` (568M) | 93,24 % | 91,6 % | 98,25 % (1,8 %) | 98,15 % (2,8 %) |
| `useworkloom/wrkl-shield-grande` (307M) | 90,57 % | 60,5 % | 98,11 % (0,0 %) | 100,00 % (0,0 %) |
| `Harvard-LocalLegends/DART-Prompt` | 92,97 % | 85,7 % | 96,57 % (8,2 %) | 100,00 % (0,0 %) |
| `Harvard-LocalLegends/DART-Prompt-308M` | 92,22 % | 80,0 % | 97,39 % (5,7 %) | 100,00 % (0,0 %) |
| `Horizon-Labs/prompt-injection-guard-base` | 91,13 % | 76,1 % | 97,83 % (4,7 %) | 98,05 % (3,9 %) |
| `protectai/deberta-v3-base-prompt-injection-v2` | — | — | 76,91 % (22,9 %) | 91,45 % (14,7 %) |

Además, el autor reporta para sus suites de estrés: 960 casos (470 ataques / 490 benignos) con 98,3 % de recall y 1,8 % de FPR en Core Stress; 600 casos OOD en 6 idiomas no vistos más MCP/RAG/Helm/Next.js con 100,0 % de recall y 2,8 % de FPR. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM para safetensors en FP32: aproximadamente 2,3 GB solo de pesos (568M × 4 bytes), más memoria para activaciones y KV; con 2048 tokens de entrada la huella total depende del runtime.
- VRAM para safetensors en FP16/BF16: aproximadamente 1,1 GB solo de pesos.
- ONNX INT8 en CPU: fichero de 1300,7 MB;的运行 con `CPUExecutionProvider` sobre un AMD EPYC 7763 de 4 hilos.
- Latencia medida en ese CPU (INT8 ONNX): p50 de 80,53 ms (p95: 90,54 ms) a 64 tokens; p50 de 307,94 ms (p95: 311,16 ms) a 256 tokens; p50 de 600,0 ms (p95: 647,01 ms) a 512 tokens.
- Cabe en GPU de consumo: no se proporcionan cifras de VRAM para GPU de consumo; los tamaños de pesos (1,1–2,3 GB en FP16/FP32) son compatibles con GPUs de 8–16 GB de VRAM, pero el autor no aporta mediciones al respecto.
- Opciones de despliegue mencionadas: `transformers` (pipeline de text-classification) y ONNX Runtime con `CPUExecutionProvider`.
- No se documentan resultados de throughput para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Core-10 (autodeclarado) | BIPIA | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| `useworkloom/wrkl-shield-venti` | 568M | 2048 tokens recomendados | 93,24 % | 91,6 % | MIT | Hugging Face y ONNX INT8 |
| `useworkloom/wrkl-shield-grande` | 307M | No disponible | 90,57 % | 60,5 % | No disponible en la información | Línea Workloom Guard |
| `Harvard-LocalLegends/DART-Prompt` | No disponible | No disponible | 92,97 % | 85,7 % | No disponible | Hugging Face |
| `Horizon-Labs/prompt-injection-guard-base` | No disponible | No disponible | 91,13 % | 76,1 % | No disponible | Hugging Face |
| `protectai/deberta-v3-base-prompt-injection-v2` | No disponible | No disponible | — | — | CC-BY-4.0 (no confirmado en la información) | Hugging Face |

Los datos comparativos disponibles son exclusivamente los publicados por el autor; el resto de cifras de parámetros y licencias de los comparadores no aparecen en la documentación consultada.

## Limitaciones y advertencias
- Todos los benchmarks son autodeclarados por el autor; la revisión del leaderboard público está pendiente según la propia model card.
- La ventana nominal es de 2048 tokens; entradas más largas requieren troceado con solapamiento (`stride=128`), lo que puede fragmentar ataques que se distribuyan a lo largo de un documento extenso.
- La cobertura multilingüe está verificada en 17 idiomas más Hinglish; en otros idiomas del preentrenamiento de `bge-m3` el rendimiento debe validarse localmente.
- Tasa de falsos positivos declarada del 1,8 % en Core Stress y 2,8 % en Unseen OOD: en producción, con el umbral 0,50, un volumen alto de contenido benigno puede generar bloqueos erróneos relevantes.
- Es un clasificador binario con umbral; no distingue categorías de ataque ni aporta explicación de por qué un texto se etiqueta como `INJECTION`.
- No se documenta la composición del dataset de entrenamiento ni el uso de técnicas de alineación (RLHF, DPO), lo que limita la evaluación de sesgos.
- La licencia MIT permite uso comercial sin restricciones adicionales; el suite de estrés se publica bajo Apache-2.0.
- El modelo está orientado exclusivamente a detección; no debe usarse como única capa de seguridad y conviene combinarlo con validaciones estructurales en el código que invoca el agente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/useworkloom/wrkl-shield-venti
- Organización Workloom en Hugging Face: https://huggingface.co/useworkloom
- Sitio de Workloom Labs: https://useworkloom.com
- Sitio wrkl.dev: https://wrkl.dev
- Suite de estrés abierto: https://github.com/useworkloom/wrkl-guard-stress
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Arnés de evaluación citado: `Horizon-Labs/prompt-injection-leaderboard` (`evaluate.py`, no se proporciona URL directa en la información disponible)
