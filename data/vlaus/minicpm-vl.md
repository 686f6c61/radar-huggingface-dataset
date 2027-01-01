# Vlaus/MiniCPM-VL

## Resumen

MiniCPM-VL es un ajuste fino (fine-tuning) de texto de 2,52 mil millones de parámetros sobre el modelo base openbmb/MiniCPM5-2B, publicado por Vlaus. A pesar de la denominación "VL" del identificador, no es un modelo de visión-lenguaje: el sufijo "VL" se refiere al autor (Vlaus) y el modelo es explícitamente solo de texto. Su propósito es la verificación formal de software y sistemas en Lean 4.24.0, la demostración de teoremas en Mathlib, el razonamiento sobre semántica de Python y el uso de agentes con llamadas a herramientas estructuradas.

Se distribuye con licencia Apache-2.0 y pesos nativos en BF16 en un único archivo safetensors de 5,03 GB (381 tensores), con una ventana de contexto de 131.072 tokens y un vocabulario de 130.560 tokens. La arquitectura es un decoder transformer de tipo LlamaForCausalLM con 42 capas, hidden_size=2048 y atención con consultas agrupadas (GQA) de 16 cabezas Q y 2 KV.

Su relevancia actual radica en que demuestra que un modelo de aproximadamente 2B puede obtener resultados competitivos en verificación formal y revisión de código en Python frente a alternativas de tamaño similar, ejecutándose localmente en Apple Silicon o en una única GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder LlamaForCausalLM con GQA (16Q/2KV), 42 capas, hidden_size=2048 |
| Parametros totales | 2.516.756.480 (2,52B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (RoPE theta = 5.000.000) |
| Tipos de cuantizacion | No disponible (pesos nativos en BF16; no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (single model.safetensors, 5,03 GB, 381 tensores) |

Datos adicionales de la model card: vocabulario de 130.560 tokens, bos_token_id = 0 (<s>) y eos_token_id = [1, 130073] (</s>, <|im_end|>).

## Arquitectura y entrenamiento

El modelo es un ajuste fino posterior (post-training) del base openbmb/MiniCPM5-2B, una arquitectura LlamaForCausalLM de 2B con 42 capas de decodificador, dimensión oculta de 2048 y atención con consultas agrupadas (16 cabezas de consulta y 2 de clave-valor). No emplea mezcla de expertos ni arquitecturas híbridas como SSM: es un transformer denso convencional.

El autor justifica la elección del base por ser un modelo de 2B en BF16 con buenos resultados de razonamiento, pese a que el base original apenas tenía conocimiento previo de Lean. El entrenamiento se centró en verificación formal de software y sistemas en Lean 4.24.0, demostración de teoremas de olimpiada en Mathlib, flujos de agente con llamadas a herramientas estructuradas con etiquetas tool_call y revisión de código y scripting en Python. El modelo soporta doble modo en ChatML: reasoning activado mediante etiquetas think y reasoning desactivado para completado directo de Lean o código.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento estructurado en el ámbito de la verificación formal y la semántica de lenguajes.
- Demostración de teoremas en Lean 4.24.0, incluyendo verificación de software y sistemas con comprobación estricta (sin sorry, admit, axiom ni native_decide).
- Demostración de problemas de olimpiada en Mathlib y síntesis de pruebas por inducción.
- Razonamiento sobre semántica operacional de CPython 3 y revisión de código en Python, incluidos casos límite.
- Scripting en Python cuando se le concede un presupuesto de razonamiento adecuado.
- Uso de herramientas y llamadas a funciones estructuradas (etiquetas tool_call) en flujos agénticos.
- Modo de razonamiento dual: activado (etiquetas think) y desactivado para completado directo.
- Conversación multi-turno en ChatML.
- No dispone de capacidades de visión, audio ni multimodalidad, a pesar del sufijo "VL" del identificador.
- Soporte lingüístico limitado al inglés.

## Casos de uso

- Verificación formal de software en Lean 4: el modelo genera demostraciones completas y verificables en Lean 4.24.0 para propiedades de funciones y sistemas; es adecuado porque su entrenamiento específico en verificación formal de código con comprobación estricta y sin axiomas evita atajos inválidos en las pruebas.
- Demostración asistida de teoremas matemáticos: puede proponer demostraciones y sugerir tácticas para objetivos en Mathlib, con especial rendimiento en pruebas por inducción; es adecuado para asistentes de demostración que operan sobre objetivos Lean activos.
- Revisión de código en Python en entornos de integración continua: revisa fragmentos y detecta casos límite en la semántica de CPython 3; se integraría como paso de revisión automatizada en pipelines de CI/CD gracias a su soporte de ChatML y tool calling.
- Agentes de software con llamadas a herramientas: el modelo puede gestionar flujos multi-paso con llamadas estructuradas a herramientas en formato JSON; es adecuado para agentes que orquestan comprobadores Lean o ejecutores de Python en bucles controlados.
- Asistencia a desarrolladores en scripting de Python: con un presupuesto de razonamiento suficiente, genera scripts y razona sobre el comportamiento de operaciones del lenguaje; puede servirse localmente en estaciones de trabajo por su tamaño de 2B.
- Despliegue local en Apple Silicon o GPU única: su huella BF16 de 5,03 GB permite inferencia local sin infraestructura de nube, útil para flujos de desarrollo confidenciales o prototipado rápido.
- Evaluación y prototipado de técnicas de demostración automática: investigadores pueden usarlo como generador dentro de bucles de búsqueda (BFS de candidatos) contra verificadores Lean reales, dado su diseño y documentación de protocolos de evaluación.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron en BF16 nativo contra verificadores reales de Lean 4.24.0 y CPython 3.

| Benchmark (Lean 4.24.0, BF16) | MiniCPM5-2B RAW_BASE | Qwen/Qwen3.5-2B | Kimina-Prover-RL-1.7B | Nabu-2B | MiniCPM-VL |
|---|---:|---:|---:|---:|---:|
| miniCodeProps-40 | — | — | — | 6/40 (15,0%) | 7/40 P@1 (17,5%) / 17/40 P@4 (42,5%) |
| Core Lean 10 | 0/10 | 0/10 | 0/10 | 0/10 | 6/10 determinista / 8/10 P@4 (80,0%) |
| Vlaus infile-6 | 0/6 | 1/6 | 0/6 | 1/6 (16,7%) | 4/6 (66,7%) |
| Agentic Tool-JSON (4 familias) | 0/4 | 0/4 | 0/4 | N/A | 4/4 (100%) |
| 12-Repo Frontier Math (has_code / zero_sorry) | — | 11/12 / 7/12 | 2/12 / 2/12 | N/A | 12/12 / 12/12 (100%) |
| Live-Goal Active Scope | — | 3/4 | 1/4 | N/A | 4/4 (100%, 0 fantasma) |
| miniF2F-orig smoke8 | 0/8 (0,0%) | 4/8 (50,0%) | 3/8 (37,5%) | 5/8 (62,5%) | 4/8 (50,0%, 0 fallos de parseo) |
| miniF2F-v2s-24 | — | — | — | 13/24 (54,2%) | 6/24 (25,0%) |
| miniF2F-v2c-24 | — | — | — | 13/24 (54,2%) | 6/24 (25,0%) |
| VeriSoftBench-33 | — | — | — | 0/33 (0,0%) | 0/33 (0,0%) |

Notas del autor: MiniCPM-VL resolvió de forma única `induction_11div10tonmn1ton` en 2-3 llamadas (0,9 s de CPU en Lean). En miniF2F-v2s-24 y v2c-24 salió antes de agotar su presupuesto de 32 llamadas (media de 12,9-14,0), y Nabu-2B mantiene ventaja en búsqueda de tácticas puras de Mathlib. Los resultados de la segunda sección de benchmarks de la model card (revisión de código Python, scripting y razonamiento general) aparecen truncados en la información proporcionada y no se pueden reproducir completos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para pesos BF16 sin cuantizar (archivo de 5,03 GB); el overhead de KV cache depende de la longitud de contexto. No se publican cifras de cuantización.
- GPU recomendadas: no disponibles en la información proporcionada; el tamaño de 2,52B en BF16 cabe en GPUs de consumo con al menos 8-12 GB de VRAM efectiva, aunque el autor no especifica modelos.
- Cabe en Apple Silicon y en GPU única de consumo, según la model card, pero sin detallar qué GPUs concretas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag de la ficha), endpoints compatibles. No se mencionan GGUF, llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles. La única cifra de rendimiento temporal publicada es 0,9 s de CPU en Lean para una prueba de inducción concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-VL | 2,52B | 131.072 | Apache-2.0 | miniCodeProps-40: 17/40 P@4; miniF2F-orig: 4/8 | Hugging Face (Vlaus/MiniCPM-VL) |
| MiniCPM5-2B | ~2,52B | no disponible | no disponible | miniF2F-orig: 0/8; miniCodeProps-40: 0/40 | Hugging Face (openbmb) |
| Qwen3.5-2B | ~2,27B | no disponible | no disponible | miniF2F-orig: 4/8; 12-Repo: 11/12 / 7/12 | Hugging Face (Qwen) |
| Nabu-2B | ~2,27B | no disponible | no disponible | miniF2F-v2s/v2c: 13/24 (54,2%); miniCodeProps-40: 6/40 | Hugging Face (referenciado en la model card) |

El modelo supera a MiniCPM5-2B en todos los benchmarks Lean y en revisión de código Python, gaps claros de MiniCPM5-2B. Frente a Nabu-2B, MiniCPM-VL es superior en miniCodeProps-40, Core Lean 10, revisión de Python y tool calling, pero inferior en miniF2F-v2 (25% frente a 54,2%).

## Limitaciones y advertencias

- El identificador "VL" no implica visión: es un modelo solo de texto; cualquier caso de uso multimodal debe descartarse.
- El idioma soportado es únicamente inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de modelos de este tamaño, particularmente en demostraciones de Mathlib donde Nabu-2B mantiene ventaja en búsqueda de tácticas.
- VeriSoftBench-33 (verificación entre archivos en 5 repos) obtiene 0/33, igual que Nabu-2B: la verificación a gran escala entre archivos queda fuera de su alcance.
- En miniF2F-orig y miniF2F-v2, el rendimiento (50% y 25%) es inferior a Nabu-2B en las variantes v2; el autor atribuye la salida temprana a la ausencia de re-muestreo de raíz.
- Los benchmarks publicados son del propio autor y están sujetos a sesgo de evaluación; las notas sobre protocolos de línea base (por ejemplo, fallos de parseo de Kimina-Prover) preceden de la propia model card.
- MiniCPM-VL no está validado anecdotalmente: descargas 0 y likes 0 en el momento de la consulta; se trata de un modelo recién publicado (creado el 2027-01-01).
- No se han documentado sesgos ni restricciones adicionales más allá de la licencia Apache-2.0, que permite uso comercial y servicio vía API según la model card.
- No hay datos de cuantización ni de despliegue en llama.cpp/Ollama; en producción habría que añadir variantes cuantizadas o usar BF16 con VRAM suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/Vlaus/MiniCPM-VL
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Autor: https://vlaus.com
- Licencia y avisos: LICENSE y NOTICE en el repositorio de Hugging Face
- Repositorio de código, paper o demo: no disponibles en la información proporcionada
