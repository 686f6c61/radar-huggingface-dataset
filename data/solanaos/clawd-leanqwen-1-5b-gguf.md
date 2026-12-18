# SolanaOS/CLAWD-LeanQwen-1.5B-GGUF

## Resumen

CLAWD LeanQwen 1.5B es un fine-tune de investigación de Qwen2.5-Coder-1.5B-Instruct publicado por SolanaOS, orientado a la generación de borradores de demostraciones en Lean 4. El modelo se entrenó localmente en Apple Silicon mediante LoRA (rango 8, 8 capas adaptadas, 100 actualizaciones) sobre un corpus privado de demostraciones, y el adaptador se fusionó en un GGUF autónomo cuantizado en Q4_K_M de aproximadamente 935 MiB. No requiere descargar el modelo base ni un adaptador separado para ejecutarse.

El interés del artefacto es metodológico más que de rendimiento: demuestra un flujo completo de fine-tune local, fusión de LoRA, cuantización a GGUF y distribución verificable por SHA-256 y BitTorrent. El propio autor lo etiqueta como checkpoint de investigación y no como demostrador verificado: en una prueba diagnóstica de dos prompts, tanto este GGUF como el Qwen base sin ajustar obtuvieron 0/2, mientras que las tácticas de referencia pasaron 2/2 bajo Lean 4.36.0.

Con 1.543.714.304 parámetros y una ventana de contexto heredada del base (no documentada en la ficha del autor), el modelo está pensado para ejecutarse en portátiles y equipos de consumo, integrado en un bucle donde un verificador Lean aislado valida cada candidato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del autor (heredada del base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado, ~935 MiB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (preserva licencia y atribución de Qwen) |
| Formato de pesos | GGUF (llama.cpp); también distribuido por BitTorrent híbrido v1+v2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros especializado en código, y aplica un fine-tune con LoRA de rango 8 sobre 8 capas adaptadas durante 100 actualizaciones, ejecutado en local con MLX sobre Apple Silicon. El adaptador resultante se fusionó con los pesos base para producir un GGUF autónomo cuantizado en Q4_K_M. La longitud máxima de secuencia durante el entrenamiento fue de 4.096 tokens, con truncamiento reportado en algunas secuencias más largas.

El corpus de entrenamiento es un conjunto privado de demostraciones de SolanaOS; ni los ejemplos crudos ni los logs forman parte del artefacto publicado. No se documenta el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La pérdida de validación reportada no se presenta como medida de corrección de demostraciones, y el autor advierte explícitamente que el checkpoint fue sometido a una revisión de derechos de redistribución y de fuga de datos privados antes de su publicación.

## Capacidades

- Generación de texto en inglés orientada a tácticas y borradores de demostraciones en Lean 4.
- Especialización declarada en theorem proving y formal verification, aunque sin garantía de corrección: el autor insiste en que toda salida es un borrador.
- Generación de código heredada del base Qwen2.5-Coder-1.5B-Instruct (no evaluada en la ficha).
- Modo conversacional (etiqueta `conversational` en el Hub) y compatibilidad con endpoints.
- Sin soporte de tool calling, function calling, agentes multi-paso, visión ni audio documentado.
- Capacidades multilingües limitadas al inglés según el campo `language` del Hub.
- No dispone de acceso a wallet, autoridad de firma ni capacidad de difusión de transacciones; cualquier acción on-chain pertenecería a un runtime de agente separado y con permisos.

## Casos de uso

- Borrador de tácticas Lean 4 en un bucle verificado: el modelo propone un candidato y un verificador Lean aislado lo compara contra el enunciado original exacto, rechazando pruebas incompletas, cambios de enunciado y axiomas no aprobados. Es el uso previsto por el autor.
- Asistencia en formalización de especificaciones: dado un enunciado matemático informal, generar un esbozo de prueba que un humano o un checker revisen después; el tamaño de 1.5B permite ejecutarlo en portátiles.
- Integración en pipelines de CI con verificación formal: usar el modelo como generador de candidatos y Lean como oráculo determinista, de modo que solo las pruebas que compilan pasen a la rama principal.
- Evaluación de fine-tunes locales: el artefacto sirve como referencia reproducible de un flujo LoRA + fusión + GGUF + verificación por SHA-256, útil para investigadores que quieran replicar el proceso en Apple Silicon.
- Distribución verificable de pesos: el GGUF se publica también por BitTorrent con web seed apuntando al repositorio, lo que permite descargar y comprobar la integridad mediante el SHA-256 publicado.
- Educación y prototipado en verificación formal: como modelo pequeño y de licencia permisiva, encaja en entornos docentes donde se quiere mostrar el ciclo proponer-verificar sin infraestructura GPU.
- Pruebas de regresión de cuantización: comparar el comportamiento del Q4_K_M frente al base sin cuantizar en tareas de generación de tácticas para medir el impacto de la cuantización en un dominio sensible a la sintaxis.

## Benchmarks y rendimiento

El autor solo reporta un diagnóstico interno de dos prompts (inversión de lista y mínimo/máximo de naturales):

| Evaluación | CLAWD LeanQwen 1.5B (Q4_K_M) | Qwen2.5-Coder-1.5B-Instruct sin ajustar | Tácticas de referencia (Lean 4.36.0) |
|---|---|---|---|
| Diagnóstico de 2 prompts (formato solo tácticas) | 0/2 | 0/2 | 2/2 |

El propio autor indica que este diagnóstico no es un benchmark held-out ni una afirmación de mejora. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de theorem proving en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para el archivo Q4_K_M (~935 MiB) más la sobrecarga de contexto; cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en RTX 3050, RTX 4060, GTX 1650 y similares; también en CPU y en Apple Silicon.
- Opciones de despliegue: llama.cpp (probado con b12977 en Apple Silicon), Ollama, LM Studio y cualquier runtime compatible con GGUF; el Hub lo marca como compatible con endpoints.
- Latencia y throughput estimados: no disponibles; el autor solo documenta que el artefacto carga y genera localmente sin adaptador separado.
- Comando de referencia del autor: `llama-cli -m ./clawd-leanqwen-1.5b.Q4_K_M.gguf --single-turn --temp 0 -n 96`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLAWD LeanQwen 1.5B (Q4_K_M) | 1.543.714.304 | no disponible | Lean 4 / formal verification | Apache-2.0 | GGUF en Hugging Face y BitTorrent |
| Qwen2.5-Coder-1.5B-Instruct | ~1.5B | no disponible en esta ficha | Código general | Apache-2.0 | Hugging Face (base del fine-tune) |
| DeepSeek-Prover (familia) | tamaños superiores | no disponible | Theorem proving en Lean | no disponible en esta ficha | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.2B | no disponible en esta ficha | Instrucciones generales | Llama 3.2 Community License | Hugging Face |

La comparación con DeepSeek-Prover y Llama-3.2-1B-Instruct es orientativa: no se dispone de datos de benchmarks comunes en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo declara explícitamente no verificado como demostrador, como programa Solana ni como agente de producción.
- Riesgo de alucinación alto en el dominio objetivo: en el diagnóstico publicado, el modelo no siguió el formato de solo tácticas solicitado (0/2).
- Sin evidencia de mejora frente al base: el fine-tune no demuestra ganancia medible en la prueba reportada.
- Truncamiento durante el entrenamiento: secuencias superiores a 4.096 tokens fueron truncadas en algunas muestras.
- La pérdida de validación no mide corrección de demostraciones; no debe interpretarse como señal de calidad formal.
- Idioma: solo inglés según el Hub; no hay soporte multilingüe documentado.
- Licencia Apache-2.0 permisiva para uso comercial, pero se deben preservar los avisos de licencia y atribución de Qwen (archivos LICENSE y NOTICE).
- El corpus de entrenamiento es privado y no se publica; no es posible auditar la composición de los datos.
- Sin acceso a wallet, firma ni difusión de transacciones: cualquier acción on-chain requiere un runtime separado con permisos.
- Una demostración sobre una especificación no es evidencia sobre un ejecutable sin una prueba separada que los conecte.
- El magnet de BitTorrent está indexado pero no anclado on-chain; la integridad debe comprobarse con el SHA-256 publicado: `388aff93c61b420f914bcb492a4d8247611d5d3a898bd85889dbea9dc50771f4`.

## Enlaces

- Hugging Face: https://huggingface.co/SolanaOS/CLAWD-LeanQwen-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Revisión fijada del base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/83c0546c452cd88e9908dcfa0968418d5e3da467
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/83c0546c452cd88e9908dcfa0968418d5e3da467/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Generador de torrents: https://github.com/Solizardking/onchainai-magnets
