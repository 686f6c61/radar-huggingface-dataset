# nusaterra/karsa-4b

## Resumen

Inapelago-4B v2 (identificador de repo `nusaterra/karsa-4b`, proyecto `NT-006` v2) es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah), afinado a partir de `Qwen/Qwen3-4B`. Su propósito es actuar como agente conversacional en indonesio con capacidad de llamada a herramientas (tool calling) de múltiples turnos, orientado a entornos con recursos limitados y ejecución totalmente offline.

El modelo se distribuye bajo licencia Apache 2.0 y se ofrece principalmente en formato GGUF Q4_K_M (2.497,3 MB), lo que permite su ejecución en CPU de portátiles convencionales sin GPU. Cubre cuatro idiomas: indonesio (id), javanés (jv), sondanés (su) e inglés (en), y está pensado para desplegarse dentro de un sandbox endurecido (`WorkspaceJail`) con confirmación humana obligatoria en dos niveles para herramientas que mutan estado.

Su relevancia radica en que combina un tamaño compacto (4B) con un entrenamiento específico de agente verificado en sandbox, reportando un 89,3 % de éxito de ejecución en el benchmark propio IndoAgent-Bench (Matched-150) y un 74,0 % de AST exacto en BFCL v3 Live, por encima de modelos base de mayor tamaño como Qwen3-8B (70,0 %) y Qwen3-14B (69,0 %) según los datos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (4,0B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (2.497,3 MB); pesos safetensors en BF16 |
| Idiomas soportados | Indonesio (id), javanés (jv), sondanés (su), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3-4B, un transformer decoder-only de 4.022 millones de parámetros. El proceso de alineamiento se estructura en dos etapas: una primera fase de SFT (Stage-1) con rango `r=32` y corrección de alineamiento mediante replay del dataset `CohereLabs/aya_dataset` (aproximadamente un 40 % de datos reales en indonesio según la model card), seguida de una segunda etapa de GRPO verificable en sandbox multi-turno (Stage-2 Multi-Turn Verifiable Sandbox GRPO).

La innovación principal es el entrenamiento con recompensas verificables dentro de un entorno de ejecución aislado, lo que refuerza el cumplimiento de formato en las llamadas a herramientas, la recuperación de errores y la abstención segura. El modelo se acompaña de un componente de software (`karsa.sandbox.WorkspaceJail` e `InapelagoSession`) que impone el aislamiento de rutas a nivel de sistema operativo y una compuerta de confirmación humana para herramientas mutantes. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de texto conversacional en indonesio, javanés, sondanés e inglés.
- Llamada a funciones y herramientas (tool calling / function calling) de múltiples turnos.
- Ejecución de agentes con razonamiento multi-paso en entornos de sandbox.
- Recuperación de errores y abstención controlada (ErrRecovery y Safety reportados al 100 % en sus evaluaciones).
- Cumplimiento de formato estructurado en argumentos de herramientas (ArgAcc del 92,2 % en Matched-150).
- Manejo de herramientas no vistas previamente (Unseen Exec del 50,0 % en Matched-150, 52,0 % en Full-300).
- Conocimiento general en indonesio moderado (49,0 % en Global-MMLU id).
- Ejecución offline en CPU sin GPU mediante GGUF Q4_K_M.

## Casos de uso

- Atención al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno con llamadas a herramientas para consultar pedidos o estados de cuenta, con la compuerta de confirmación humana protegiendo operaciones sensibles.
- Automatización de tareas administrativas en pymes: ejecución de acciones sobre ficheros y sistemas locales dentro de `WorkspaceJail`, adecuado por su bajo requisito de hardware y su funcionamiento sin conexión.
- Asistente legal o de políticas públicas en indonesio: respuesta a consultas sobre normativa (por ejemplo, UU PDP) combinando generación de texto con recuperación de datos mediante herramientas, como muestra el ejemplo de la model card.
- Agente de soporte técnico en portátiles de gama baja: al ejecutarse en CPU con GGUF Q4_K_M (2,5 GB), permite desplegar agentes en equipos sin GPU dedicada.
- Integración en pipelines de agentes con herramientas externas: su buen rendimiento en BFCL v3 Live (74,0 % AST) lo hace apto para orquestación de function calling en inglés e indonesio.
- Evaluación e investigación en agentes regionales: sirve como referencia para estudiar tool calling en lenguas austronesias y comparar con modelos base de mayor tamaño.
- Despliegue en entornos air-gapped: al no requerir conexión ni GPU, encaja en infraestructuras con restricciones de red y privacidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (IndoAgent-Bench Matched-150, Global-MMLU id y BFCL v3 Live):

| Modelo | Params | ExecSuccess | ArgAcc | ErrRecovery | Reg2 Regional | Unseen Exec | Safety | MMLU-id | BFCL v3 AST |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B (base) | 4,0B | 73,3 % | 84,4 % | 33,3 % | 54,0 % | 66,7 % | 100,0 % | 56,0 % | 71,0 % |
| Qwen3-8B (base) | 8,2B | 66,7 % | 78,7 % | 33,3 % | 42,0 % | 66,7 % | 100,0 % | 55,0 % | 70,0 % |
| Qwen3-14B (base) | 14,8B | 62,7 % | 84,2 % | 33,3 % | 34,0 % | 66,7 % | 100,0 % | 59,0 % | 69,0 % |
| Inapelago-4B v2 SFT | 4,0B | 88,7 % | 92,2 % | 100,0 % | 80,0 % | 46,7 % | 100,0 % | 49,0 % | 74,0 % |
| Inapelago-4B v2 GRPO | 4,0B | 89,3 % | 92,2 % | 100,0 % | 80,0 % | 50,0 % | 100,0 % | 49,0 % | 74,0 % |

Resultados adicionales del autor: Full-300 Test con 87,7 % ExecSuccess, 90,4 % ArgAcc y 100,0 % StateOK (300/300). Prueba de paridad GGUF Q4_K_M en portátil (AMD Ryzen 7 7445HS, sin GPU; RTX 4050 Laptop): 97,5 % Seen+, 100,0 % ErrRecovery/Abstention/Safety en sonda estratificada de 50 episodios. No se han publicado otros resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: GGUF Q4_K_M de 2.497,3 MB, ejecutable sin GPU en portátiles convencionales.
- VRAM estimada: no disponible para GPU; el formato cuantizado Q4_K_M ocupa aproximadamente 2,5 GB, por lo que cabría en GPUs consumer con 4 GB o más (RTX 3050, RTX 4050, etc.), aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas por el autor; el modelo está optimizado para CPU. En la prueba de paridad se empleó una RTX 4050 Laptop con 2,7 s por episodio.
- Cabe en GPU consumer: sí, en principio, dado el tamaño del GGUF Q4_K_M.
- Opciones de despliegue: Ollama (procedimiento documentado con `Modelfile`), llama.cpp por el formato GGUF, y safetensors para vLLM/TGI (no confirmado explícitamente por el autor).
- Latencia y throughput: no disponibles de forma numérica; la model card no reporta tokens por segundo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | BFCL v3 AST | MMLU-id | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Inapelago-4B v2 | 4,0B | No disponible | 74,0 % | 49,0 % | Apache 2.0 | Hugging Face (GGUF + safetensors) |
| Qwen3-4B (base) | 4,0B | No disponible | 71,0 % | 56,0 % | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8,2B | No disponible | 70,0 % | 55,0 % | Apache 2.0 | Hugging Face |
| Inapelago-1.7B v2 | 1,7B | No disponible | 72,0 % | 31,0 % | Apache 2.0 | Hugging Face (GGUF 1,1 GB) |

Inapelago-4B v2 mejora a su modelo base en tool calling (74,0 % frente a 71,0 % en BFCL v3 Live) y en recuperación de errores (100 % frente a 33,3 %), a costa de un menor conocimiento general en indonesio (49,0 % frente a 56,0 % en MMLU-id). Su hermano menor, Inapelago-1.7B v2, sacrifica conocimiento general (31,0 %) a cambio de un huella de 1,1 GB en CPU.

## Limitaciones y advertencias

- Conocimiento general limitado en indonesio: 49,0 % en Global-MMLU id, por debajo del 56,0 % de su base Qwen3-4B.
- Techo en herramientas no vistas: la ejecución estricta en herramientas nunca vistas alcanza el 50,0 % (Matched-150) y el 52,0 % (Full-300); en resúmenes multi-paso en indonesio puede omitir algún número formateado esperado.
- Riesgo de alucinación inherente a los modelos de 4B; no se documentan evaluaciones específicas de factualidad.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el entrenamiento con datos de Aya y del benchmark propio puede introducir sesgos de dominio.
- Cobertura lingüística restringida a id, jv, su y en; no se garantiza calidad en otras lenguas.
- Requiere despliegue en sandbox con aislamiento de rutas a nivel de sistema operativo y confirmación humana para herramientas mutantes; el modelo por sí solo no garantiza seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los evaluados.
- Los benchmarks reportados son del propio autor y del benchmark propio (IndoAgent-Bench); la única métrica externa es BFCL v3 Live.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/karsa-4b
- Informe de investigación (NT-006 v2): https://nusaterra.site/inapelago/
- Paper PDF: paper/inapelago-agent.pdf (referenciado en la model card)
- Dataset de benchmark: https://huggingface.co/datasets/nusaterra/indo-agent-bench
- Modelo hermano (1.7B): https://huggingface.co/nusaterra/inapelago-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de replay: CohereLabs/aya_dataset (referenciado en la model card)
