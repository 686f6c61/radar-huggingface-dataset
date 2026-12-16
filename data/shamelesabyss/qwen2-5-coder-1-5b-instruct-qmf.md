# ShamelesAbyss/Qwen2.5-Coder-1.5B-Instruct-QMF

## Resumen

ShamelesAbyss/Qwen2.5-Coder-1.5B-Instruct-QMF es un paquete de artefactos de investigacion derivados de Qwen/Qwen2.5-Coder-1.5B-Instruct (revision 2e1fd397ee46e1388853d2af2c993145b0f1098a), publicado por el usuario ShamelesAbyss bajo el proyecto Quantum Morph Laboratory (QML) el 10 de diciembre de 2026. No es un modelo nuevo ni un fine-tuning: es una recompresion experimental del checkpoint original de 1.543.714.304 parametros (3.087.467.144 bytes en safetensors BF16) en un formato propietario denominado QMF-v1, con cuatro representaciones comprimidas (INT3 general, QMR-275 general, QMR-275 LaTeX y QMR-300 general).

El objetivo declarado es estudiar la fidelidad numerica y la degradacion de tareas tras compresion mediante calibracion de activaciones. El autor concluye que INT3 es la mejor linea base general del piloto y que ninguna variante QMR logra edicion de codigo o cientifica fiable. Los artefactos no son GGUF ni cargables por Transformers, llama.cpp o vLLM: requieren la CLI nativa QML v0.11.0. Su relevancia es, por tanto, metodologica y de reproducibilidad, no de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5-Coder (heredada del modelo base); el paquete QMF es una recompresion, no una arquitectura nueva |
| Parametros totales | 1.543.714.304 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuracion de ejecucion del paquete (runtime-config.json); el contexto por defecto de SCRIBE (4096) se sobrescribio a 2048 en la campana de evaluacion |
| Tipos de cuantizacion | INT3 (3.253185 bpp), QMR-275 (2.749996 bpp), QMR-275 LaTeX (2.749989 bpp), QMR-300 (3.000004 bpp); control BF16 local no redistribuido |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5-Coder es multilingue, pero el paquete declara solo ingles |
| Licencia | apache-2.0 |
| Formato de pesos | QMF-v1 nativo (quantum-morph-laboratory); no compatible con GGUF, safetensors ni Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros con tokenizer propio de Qwen. El paquete QMF no entrena ni hace fine-tuning: aplica calibracion de activaciones y compresion sobre el checkpoint original, que se preserva en solo lectura y no se redistribuye. La calibracion general uso seis fragmentos originales (196 tokens) y la calibracion LaTeX cuatro fragmentos (53 tokens); el autor advierte que los presupuestos de tokens desiguales confunden la atribucion causal por dominio.

Los artefactos publicados son cuatro contenedores QMF completos, con metadatos, escalas y checksums: int3-general.qmf (627.748.445 bytes), qmr-275-general.qmf (530.650.960 bytes), qmr-275-latex.qmf (530.649.762 bytes) y qmr-300-general.qmf (578.893.650 bytes). Se incluyen config.json original sin cambios, runtime-config.json con contexto maximo 2048, chat_template.jinja extraido literalmente de tokenizer_config.json, tokenizer.json, merges, vocabulario, licencia y atribucion upstream, ademas de manifiestos de procedencia con SHA-256. No hay innovaciones de decodificacion especulativa ni atencion lineal: la innovacion es el propio formato de compresion QMF y su runtime QML con backend GPU hibrido (197 operadores lineales residentes, cero fallbacks lineales a CPU, KV cache INT8).

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline text-generation, tag conversational), heredadas del modelo base.
- Generacion y edicion de codigo en el modelo base; en las variantes QMF el autor reporta degradacion sustancial y ningun QMR con edicion de codigo fiable.
- Razonamiento y matematicas: el modelo base las soporta; en QMF el autor documenta errores matematicos demostrados (por ejemplo, derivada de regla del producto incorrecta en LaTeX-QMR).
- Tool calling y function calling: no disponible en la informacion proporcionada para el paquete QMF.
- Soporte de agentes y razonamiento multi-paso: no disponible; las pruebas nativas (TITAN, CHIMERA, SCRIBE) son suites heuristicas/estructurales pequenas, no evaluaciones de capacidad general.
- Capacidades multilingues: la model card declara solo en.
- Capacidades especiales: modo chat mediante chat_template.jinja y CLI QML; no se mencionan vision, audio ni modo thinking.

## Casos de uso

- Investigacion en compresion de modelos: reproducir la campana de evaluacion del autor con las cuatro representaciones y los checksums SHA-256 publicados, verificando fidelidad numerica (ratios PPL de referencia: INT3 1.118383, QMR-275 general 1.231887, LaTeX-QMR-275 1.430413, QMR-300 1.156029).
- Estudio de calibracion por dominio: comparar qmr-275-general.qmf frente a qmr-275-latex.qmf para analizar como cambia la estructura literal y la edicion exacta segun el dominio de calibracion, teniendo en cuenta el sesgo por presupuestos de tokens desiguales.
- Linea base de cuantizacion INT3: usar int3-general.qmf como referencia general-purpose del piloto, ya que el autor la identifica como la representacion evaluada mas solida, con 7/12 en TITAN, 7/12 en CHIMERA y 38/63 comprobaciones literales.
- Auditoria de reproducibilidad: validar los ficheros locales contra SHA256SUMS.txt y reconstruir el control BF16 desde la revision fijada del modelo base, sin depender de pesos redistribuidos.
- Pruebas de runtime QML: ejercitar la CLI qml generate con backend gpu-hybrid, KV cache INT8 y limite de contexto 2048 para medir comportamiento del runtime en hardware consumer (el autor uso RTX 4070 Laptop con Vulkan).
- Docencia y divulgacion sobre cuantizacion: ilustrar la diferencia entre fidelidad numerica (PPL) y evidencia de tarea, usando los resultados de TITAN, CHIMERA, SCRIBE y las sondas factoriales en Rust como material de discusion.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de CI/CD: el propio autor descarta fiabilidad general y de edicion exacta en las variantes QMR.

## Benchmarks y rendimiento

Evaluacion nativa del autor: Windows 11, i9-14900HX, ~32 GiB RAM, RTX 4070 Laptop GPU/Vulkan, QML 0.11.0 WGPU Hybrid, 197 operadores lineales residentes, cero fallbacks lineales a CPU, KV INT8, contexto 2048, decodificacion greedy, maximo 1024 tokens generados, una ejecucion por representacion y sin afirmacion de significancia estadistica.

| Representacion | TITAN /12 | CHIMERA /12 | SCRIBE tareas todas-check /16 | Comprobaciones literales /63 | Casos SCRIBE capados |
|---|---:|---:|---:|---:|---:|
| Control BF16 original | 8 | 7 | 2 | 44 | 0 |
| INT3 general | 7 | 7 | 1 | 38 | 1 |
| QMR-275 general | 5 | 4 | 1 | 30 | 4 |
| QMR-275 LaTeX | 5 | 3 | 2 | 42 | 0 |
| QMR-300 general | 7 | 6 | 2 | 38 | 0 |

Sondas factoriales compiladas en Rust con seis entradas (0, 1, 2, 5, 10, 20): BF16 e INT3 pasan 6/6; QMR-275 general pasa 2/6 pese a un checker nativo correcto; LaTeX-QMR pasa 6/6; QMR-300 pasa 2/6. Edicion exacta SCRIBE-10 sin recorte: BF16 y LaTeX-QMR pasan; INT3 y QMR-275 general fallan por una barra invertida extra; QMR-300 falla la misma comprobacion. El autor advierte que estas suites son heuristicas/estructurales pequenas y no miden inteligencia retenida, capacidad general ni precision matematica; el propio control original falla varias tareas y no se probo paridad independiente con Transformers. SHA-256 congelado de SCRIBE: 3bb9f39bceec23e0b6476f533286b8b1f21b2589ae21aaf2859c300150bef6e0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los contenedores QMF ocupan entre ~531 MB (QMR-275) y ~628 MB (INT3) en disco, y el control BF16 de origen son 3.087.467.144 bytes (~3,1 GB), por lo que la inferencia en BF16 requiere del orden de 4 GB o mas de memoria de GPU segun overhead del runtime.
- GPU recomendadas: el autor evaluo en una RTX 4070 Laptop GPU con Vulkan y backend WGPU Hybrid, por lo que cabe en GPU consumer de gama media-alta. No se reportan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en consumer GPU: si, segun la evidencia del autor en RTX 4070 Laptop; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente la CLI nativa QML v0.11.0 (qml generate) distribuida en GitHub Releases del proyecto; no es compatible con vLLM, llama.cpp, Ollama ni TGI. El ejemplo de la model card usa backend gpu-hybrid, KV cache int8 y context-limit 2048.
- Latencia y throughput: no disponibles; el autor indica que las observaciones de tiempos permanecen en informes crudos y no constituyen una afirmacion controlada de superioridad en velocidad. La ejecucion hibrida incluye trabajo en host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.543.714.304 | no disponible en la informacion proporcionada | Referencia BF16 del piloto: TITAN 8/12, CHIMERA 7/12, SCRIBE 2/16, literales 44/63 | apache-2.0 | Hugging Face, formato safetensors/Transformers |
| ShamelesAbyss/Qwen2.5-Coder-1.5B-Instruct-QMF (este) | 1.543.714.304 (heredados) | 2048 en runtime-config | INT3: TITAN 7/12, CHIMERA 7/12, SCRIBE 1/16, literales 38/63; QMR con degradacion | apache-2.0 | Hugging Face, formato QMF, requiere QML v0.11.0 |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa relevante es frente al propio BF16 de origen: INT3 pierde 1 punto en TITAN y 6 comprobaciones literales; QMR-275 general pierde 3 puntos en TITAN y 14 comprobaciones literales; QMR-300 recupera hasta 7/12 y 38/63 con un 9,1% mas de bytes que QMR-275. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- No es cargable por Transformers, llama.cpp ni vLLM; sin la CLI QML v0.11.0 los artefactos son inutilizables.
- Degradacion medida sustancial en las variantes QMR: QMR-275 general baja a 5/12 en TITAN y 30/63 en comprobaciones literales; el autor no recomienda ninguna variante QMR para edicion de codigo o cientifica fiable.
- Errores matematicos demostrados en LaTeX-QMR-275 (derivada de regla del producto incorrecta) pese a una expansion de Taylor correcta; no es un especialista LaTeX entrenado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; las suites nativas no miden capacidad general ni precision matematica.
- Presupuestos de calibracion desiguales (196 tokens generales frente a 53 LaTeX) confunden la atribucion causal por dominio.
- El rung QMR-300 se eligio tras observar fallos de QMR-275, por lo que no existe un conjunto de test final independiente y limpio.
- Los checkers congelados aceptan cierto JSON cercado y no establecen correccion ejecutable; los casos SCRIBE se limitaron a 2048 tokens frente a los 4096 por defecto.
- La model card declara solo ingles, aunque el modelo base es multilingue; no hay garantia multilingue en el paquete.
- Licencia apache-2.0 heredada: uso comercial permitido por licencia, pero la fiabilidad tecnica no esta acreditada para produccion.
- El control BF16 no se redistribuye y permanece local; la paridad independiente con Transformers no fue probada.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-1.5B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- CLI nativa QML v0.11.0 (GitHub Releases): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
- Repositorio Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
