# wcardia/WM1-250M-GGUF

## Resumen

WM1-250M-GGUF es la exportación en formato GGUF del modelo instructivo WM1-250M, un transformer denso de 251 millones de parámetros entrenado desde cero en portugués e inglés por el desarrollador wcardia. El modelo está pensado para ejecutarse en llama.cpp y llama-server, e incluye una plantilla de chat v7.1 embebida con roles reservados Leire y un contrato de herramientas basado en bloques `tool_call`, compatible con el autoparser de herramientas de llama.cpp.

La propuesta diferencial es un modelo pequeño con tokenizador optimizado para portugués de Brasil (Leire, BPE con vocabulario de 32.768 tokens), entrenado con 17.000 millones de tokens en GPUs de consumo y ajustado posteriormente para seguir instrucciones, mantener conversaciones y emitir llamadas a herramientas en formato estructurado. Su arquitectura es híbrida: 14 capas de atención lineal/DeltaNet y 4 capas de atención completa con intervalo 4, GQA 16Q/8KV y embeddings atados.

Es relevante porque demuestra que un modelo de 250M puede alcanzar resultados competitivos en tareas de portugués (gramática, conocimiento) frente a alternativas como LFM2.5-230M o gemma-3-270m-it, con una huella de apenas 162 MB en cuantización Q4_K_M. No obstante, el autor lo marca explícitamente como uso experimental y no apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen3_5_text`: 14 capas de atención lineal/DeltaNet + 4 capas de atención completa (intervalo 4), GQA 16Q/8KV, embeddings atados |
| Parametros totales | 251.222.848 (251M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens de entrenamiento; ventana operativa honesta ~2k. Con YaRN (`rope-scale 4`) se puede arrancar a 8.192, pero solo escala las 4/18 atenciones completas |
| Tipos de cuantizacion | F16 (referencia sin pérdida, ~504 MB) y Q4_K_M (~162 MB) |
| Idiomas soportados | Inglés y portugués (portugués de Brasil optimizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en bfloat16 en el repo base WM1-250M |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida denominada `qwen3_5_text` que combina 14 capas de atención lineal (DeltaNet) con 4 capas de atención completa dispuestas cada 4 capas. Usa Grouped Query Attention con 16 cabezas de consulta y 8 de clave/valor, vocabulario de 32.768 tokens mediante el tokenizador Leire (BPE optimizado para portugués de Brasil) y embeddings atados. Los pesos completos suman 251.222.848 parámetros.

El preentrenamiento se realizó desde cero con 17.000 millones de tokens en GPUs de consumo, seguido de ajuste de instrucciones para seguir órdenes, conversar y emitir llamadas a herramientas en formato estructurado. La plantilla de chat v7.1 embebida en los GGUF define roles reservados Leire y un contrato de herramientas con bloques `tool_call`, que el autoparser de llama.cpp (versión ≥ b11886) traduce a `tool_calls` estructurados en la API compatible con OpenAI. El autor recomienda penalizaciones anti-repetición específicas para chat y herramientas: `presence-penalty 1.5`, `repeat-penalty 1.0` junto con `--repeat-last-n`, y DRY o `frequency-penalty` a criterio. La conversión a GGUF se verificó con paridad f16×fp32 dentro de lo esperado para la familia.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y portugués.
- Seguimiento de instrucciones (instruct tuning); no obstante, el rendimiento en IFEval strict es bajo (10,5).
- Llamada a herramientas en formato estructurado mediante el contrato `tool_call` y el autoparser de llama.cpp, con soporte en la API compatible con OpenAI.
- Razonamiento básico y tareas de conocimiento, con resultados destacados en gramática y conocimiento en portugués.
- Capacidades multilingües limitadas a inglés y portugués, con tokenizador optimizado para PT-BR.
- No dispone de visión, audio, modo de razonamiento explícito ni capacidades de agente multi-paso maduras.

## Casos de uso

- Experimentación con modelos pequeños en portugués: evaluación de arquitecturas híbridas (DeltaNet + atención completa) en entornos de investigación con presupuesto reducido, aprovechando que el modelo cabe en 162 MB en Q4_K_M.
- Pruebas de pipelines de tool calling en llama.cpp: validación del autoparser de herramientas y del contrato `tool_call` con la plantilla v7.1 embebida, útil para desarrolladores que integran llama-server en prototipos.
- Generación de texto en portugués de Brasil con requisitos de despliegue mínimos: aplicaciones de chat o completado en dispositivos con poca VRAM, donde un modelo de 250M es suficiente para tareas de baja complejidad.
- Benchmarking y reproducción de resultados: el modelo publica métricas con LM Evaluation Harness y datasets propios (Knowledge-PT v1, Grammar-PT v1), lo que permite reproducir y comparar protocolos de evaluación en PT.
- Educación y divulgación: ejemplo didáctico de entrenamiento desde cero con 17.000 millones de tokens en GPUs de consumo, con informe técnico en portugués.
- Prototipado de asistentes conversacionales en inglés o portugués con ventana corta (~2k tokens), para tareas acotadas como clasificación, extracción o respuestas breves.
- Evaluación de cuantización: comparación entre F16 y Q4_K_M para medir el impacto de la cuantización en un modelo de 250M con arquitectura híbrida.

## Benchmarks y rendimiento

Datos medidos sobre el modelo en formato HF (bfloat16), convertido al mismo checkpoint que los GGUF, con LM Evaluation Harness (EleutherAI). Comparativa con modelos instructivos de tamaño similar:

| Metric | LFM2.5-230M | gemma-3-270m-it | WM1-250M |
|---|---|---|---|
| **Portuguese** | | | |
| knowledge PT | 49.1 | 52.5 | 63.5 |
| Grammar PT | 61.7 | 75.8 | 86.7 |
| Winograd PT | 50.5 | 54.4 | 53.3 |
| InferBR | 34.1 | 33.3 | 34.1 |
| ASSIN2 | 39.7 | 50.0 | 47.5 |
| MMLU-PT | 33.8 | 25.2 | 24.6 |
| **English** | | | |
| GPQA | 23.7 | 23.2 | 31.3 |
| HellaSwag | 40.9 | 39.3 | 32.5 |
| ARC Easy | 56.1 | 50.8 | 38.8 |
| ARC | 31.8 | 27.0 | 26.3 |
| PIQA | 64.8 | 66.5 | 59.1 |
| ArithMark3 | 67.3 | 38.3 | 37.3 |
| MMLU-EN | 38.7 | 24.9 | 25.0 |
| IFEval (strict) | 65.2 | 25.3 | 10.5 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en F16 y ~0,16 GB en Q4_K_M, más el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o iGPU moderna, e incluso en dispositivos móviles o Raspberry Pi con llama.cpp.
- Opciones de despliegue: llama.cpp y llama-server (requiere `--jinja` y versión ≥ b11886 para el autoparser de herramientas). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| WM1-250M | 251M | 2.048 (operativo ~2k) | Apache-2.0 | Grammar PT 86.7; knowledge PT 63.5; IFEval strict 10.5 |
| LFM2.5-230M | ~230M | no disponible | no disponible | IFEval strict 65.2; ArithMark3 67.3 |
| gemma-3-270m-it | ~270M | no disponible | no disponible | Grammar PT 75.8; PIQA 66.5 |

WM1-250M lidera en portugués (gramática y conocimiento) y en GPQA, pero queda muy por detrás en IFEval strict, HellaSwag, ARC Easy y PIQA frente a LFM2.5-230M y gemma-3-270m-it. La comparativa se limita a los tres modelos del benchmark publicado; no hay datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Ventana útil de 2.048 tokens: YaRN (`rope-scale 4`) solo escala 4 de las 18 atenciones, por lo que el techo real de calidad es ~2k tokens.
- Tool calling frágil: con 250M de parámetros la disciplina de selección de herramientas es inmadura; puede alucinar herramientas o entrar en bucles. Se mitiga con `presence-penalty` y anti-repetición en inferencia.
- El tokenizador Leire (optimizado para PT) afecta a `acc_norm` en benchmarks en inglés frente a tokenizadores en inglés.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, engañoso o inapropiado, según el propio aviso del autor.
- Uso experimental únicamente: no destinado a producción ni a aplicaciones críticas (médicas, legales, financieras). Verificar cualquier salida.
- Licencia Apache-2.0 para los pesos; el modelo no redistribuye los datos de entrenamiento y quien reutilice los pesos debe respetar las licencias de las fuentes indicadas.
- IFEval strict de 10.5: el seguimiento de instrucciones estrictas es muy limitado en comparación con alternativas del mismo tamaño.
- El autor no documenta sesgos específicos más allá de las advertencias generales de uso experimental.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wcardia/WM1-250M-GGUF
- Modelo base: https://huggingface.co/wcardia/WM1-250M
- Informe técnico (portugués): https://wcardia.com.br/2026/12/treinei-um-modelo-de-linguagem-em-portugues-do-zero-conheca-o-wm1-250m/
- Dataset Knowledge-PT v1: https://huggingface.co/datasets/wcardia/knowledge-pt
- Dataset Grammar-PT v1: https://huggingface.co/datasets/wcardia/grammar-pt
