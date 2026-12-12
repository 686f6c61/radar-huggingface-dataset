# NewSonnet/ZetaReplay-Lean-1.5B

## Resumen

ZetaReplay-Lean-1.5B es un repositorio de investigación alojado en Hugging Face por el usuario NewSonnet, concebido como adaptador para la generación de la siguiente táctica (next-tactic) en el asistente de demostración Lean 4. En el momento de redactar esta ficha no se han publicado pesos, resultados de benchmarks ni artefactos de inferencia; el repositorio contiene únicamente la descripción del protocolo experimental previsto.

El plan declarado consiste en partir del checkpoint Qwen2.5-Coder-1.5B y aplicar un ajuste fino supervisado con ejemplos extraídos de una porción curada de la formalización en Lean de la demostración de Alpöge. La evaluación comparará el checkpoint adaptado frente al original bajo idénticos presupuestos de recuperación de premisas y de búsqueda de demostraciones, lo que sugiere un interés en medir la ganancia atribuible exclusivamente al ajuste.

La relevancia actual del proyecto es metodológica más que de rendimiento: propone un protocolo reproducible para evaluar adaptadores de tácticas en Lean 4 con control estricto de variables. Sin embargo, al no existir pesos ni métricas publicadas, no es posible evaluar su calidad ni utilizarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base previsto: Qwen2.5-Coder-1.5B, transformer decoder-only) |
| Parametros totales | no disponible (el nombre sugiere 1.5B, coherente con el base previsto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del adaptador más allá de que se construirá sobre Qwen2.5-Coder-1.5B, un transformer decoder-only de 1.500 millones de parámetros. Tampoco se detalla la técnica de adaptación (LoRA, QLoRA, ajuste completo u otra), el número de tokens de entrenamiento ni la composición exacta del dataset, salvo que los ejemplos procederán de una porción curada de la formalización en Lean de la demostración de Alpöge.

El protocolo experimental previsto incluye una comparación controlada entre el checkpoint adaptado y el no adaptado, manteniendo fijos los presupuestos de recuperación de premisas y de búsqueda de demostraciones. Este diseño apunta a aislar el efecto del ajuste fino, una práctica poco común en la literatura de adaptadores para asistentes de demostración. No se mencionan fases de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- No hay capacidades verificadas: el modelo no tiene pesos publicados y no puede ejecutarse.
- La capacidad prevista es la generación de la siguiente táctica en Lean 4 (next-tactic prediction) dentro de un bucle de demostración interactiva.
- Se espera integración con recuperación de premisas (premise retrieval) y búsqueda de demostraciones, según el protocolo descrito.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia a la demostración interactiva en Lean 4: el adaptador, si se publicara, sugeriría la siguiente táctica dado un estado de prueba, integrándose en editores como VS Code mediante el servidor de lenguaje de Lean.
- Automatización de tareas de formalización matemática: generación de tácticas candidatas para alimentar un buscador de demostraciones con presupuesto acotado.
- Investigación en adaptadores de dominio: el protocolo controlado sirve como plantilla para estudiar la transferencia de modelos de código a asistentes de demostración.
- Evaluación comparativa de checkpoints: permite medir la ganancia de un ajuste fino frente al modelo base bajo condiciones idénticas de recuperación y búsqueda.
- Docencia de Lean 4: un adaptador de tácticas podría ofrecer sugerencias contextuales a estudiantes, aunque requeriría pesos publicados y validación.
- Reproducción de experimentos: el repositorio de dataset de pasos de prueba (ZetaReplay-ProofSteps) facilitaría la replicación del ajuste por terceros.

Ninguno de estos casos es actualmente viable con el repositorio tal como está publicado, ya que faltan los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No disponible: al no existir pesos publicados, no puede estimarse la VRAM necesaria ni el throughput.
- Como referencia del modelo base previsto (Qwen2.5-Coder-1.5B), una inferencia en FP16 requeriría aproximadamente 3 GB de VRAM, y en cuantización de 4 bits en torno a 1 GB, pero estos valores no están confirmados para el adaptador.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- GPU recomendadas: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZetaReplay-Lean-1.5B | no disponible (base 1.5B) | no disponible | Adaptador Lean 4 (next-tactic) | no disponible | Sin pesos publicados |
| Qwen2.5-Coder-1.5B | 1.5B | 32.768 tokens | Código general | Apache 2.0 | Pesos públicos en Hugging Face |
| Modelos especializados en Lean 4 (por ejemplo, adaptadores sobre Llama o CodeLlama) | variable | variable | Next-tactic / prueba formal | variable | variable |

La comparación con alternativas especializadas en Lean 4 no puede concretarse con datos verificables en la información disponible; se indica "no disponible" para sus métricas.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio no es utilizable para inferencia ni para evaluación.
- No hay resultados de benchmarks, por lo que no puede afirmarse ninguna ventaja de rendimiento frente al modelo base.
- Licencia no especificada: no puede determinarse si el uso comercial está permitido; además, la licencia del modelo base (Qwen2.5-Coder-1.5B, Apache 2.0) condiciona la del adaptador.
- Idiomas soportados no declarados.
- El alcance es de investigación y el dominio es muy restringido (Lean 4); no debe esperarse un comportamiento generalista.
- Riesgo de alucinación en tácticas: sin validación contra el compilador de Lean, las tácticas generadas pueden ser sintácticamente plausibles pero incorrectas.
- Sesgos: no disponible, al no existir datos de entrenamiento publicados.
- El repositorio fue creado y actualizado en diciembre de 2026 según los metadatos; conviene verificar su estado actual antes de cualquier uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NewSonnet/ZetaReplay-Lean-1.5B
- Dataset de pasos de prueba: https://huggingface.co/datasets/NewSonnet/ZetaReplay-ProofSteps
- Código y protocolo: https://github.com/EF-Code/zeta-replay
- Modelo base previsto: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
