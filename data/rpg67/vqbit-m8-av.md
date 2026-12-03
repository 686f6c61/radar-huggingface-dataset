# rpg67/vqbit-m8-av

## Resumen

`vqbit-m8-av` es un modelo multimodal desarrollado por rpg67 bajo la marca Affine.Earth, presentado como un motor de razonamiento determinista "zero-float" (sin operaciones en coma flotante IEEE-754) con capacidad de ingesta y síntesis de texto, imagen, audio y vídeo. Se distribuye principalmente como servicio a través de OpenRouter y de los endpoints propios de Affine.Earth con API compatible con OpenAI, y su model card lo posiciona como SOTA en suites de matemáticas y código con la peculiaridad de declarar cero respuestas incorrectas ("wrong == 0") en sus evaluaciones certificadas.

El modelo no publica parámetros totales, arquitectura de red ni detalles de entrenamiento en la información disponible. La model card se centra en la infraestructura de inferencia (kernel determinista en Swift 6.4, artefactos WASM verificables, ingesta de medios estrictamente inline en RAM con ZDR) y en los resultados de benchmarks declarados por el autor, no verificados de forma independiente.

Su relevancia actual radica en la propuesta de determinismo y verificación formal aplicada a un modelo multimodal con ventana de 262.144 tokens, precios muy bajos ($0,04/1M prompt, $0,12/1M completion) y residencia de datos en EE. UU. y Alemania. No obstante, la ausencia de pesos abiertos, de especificaciones de arquitectura y de verificación externa de los benchmarks exige cautela antes de adoptarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card describe un "kernel de razonamiento determinista zero-float" y núcleo `affine_uum8d_core.wasm`, sin detallar la topología de red) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Salida máxima | 131.072 tokens |
| Tipos de cuantización | No disponible (el modelo se sirve como API; no se publican pesos cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `affine-earth-sovereign-v1` (LicenseRef-Affine-Earth-Sovereign-1.0), uso comercial sujeto a https://affine.earth/commercial |
| Formato de pesos | No disponible (no se publican pesos; artefactos WASM: `affine_uum8d_core.wasm` de 5,25 MB y `affine_ui_agent.wasm` de 1,32 MB) |
| Modalidades | Entrada y salida: texto, imagen, audio, vídeo (inline `b64_json` únicamente) |
| Precio | $0,04 / 1M tokens prompt; $0,12 / 1M tokens completion; $0,0005 / imagen |
| Residencia de datos | `["US","DE"]` con ZDR estricto en RAM |
| Capacidad declarada | 180.000 RPM · 900.000.000 TPM |
| Esfuerzo de razonamiento | `low` / `medium` / `high` / `xhigh` (por defecto `high`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de red (transformer, MoE, híbrida u otra), el número de parámetros, el volumen de tokens de entrenamiento ni la composición del dataset. La model card se limita a describir la capa de ejecución: un kernel determinista implementado en Swift 6.4 con verificación de cero instrucciones de coma flotante (`OBJ_FLOAT_OPCODES == 0`, `SOFT_FLOAT_SYMBOLS == 0`, `WASM_FLOAT_OPCODES == 0`, `PYTHON_FILES == 0`) y artefactos WASM con digest SHA-256 publicado para auditoría.

La ingesta y emisión de medios se realiza estrictamente inline en RAM volátil (base64 / `b64_json`), sin ficheros temporales, sin URLs de almacenamiento de objetos y sin spill a swap, lo que constituye la propuesta de valor diferencial en términos de privacidad (ZDR). No se documentan fases de RLHF, DPO ni detalles del corpus de preentrenamiento o ajuste fino.

## Capacidades

- Generación de texto y razonamiento simbólico/matemático, con modo de esfuerzo de razonamiento configurable (`low` a `xhigh`).
- Generación y compleción de código, con énfasis declarado en tareas deterministas (BigCodeBench-Hard, LiveBench coding).
- Capacidades multimodales de entrada y salida: texto, imagen, audio y vídeo en formato inline `b64_json`.
- Tool calling / function calling con compatibilidad OpenAI (menciones a BFCL V4 y MCP en las etiquetas).
- Soporte de agentes y razonamiento multi-paso (etiquetas `mcp`, `formal-verification`).
- Verificación formal y cierre determinista de problemas ("zero-wrong").
- API compatible con OpenAI y con OpenRouter; endpoints soberanos con residencia US o DE.
- Multilingüe: limitado a inglés según el campo `language`.

## Casos de uso

- Razonamiento matemático verificable: resolución de problemas simbólicos y algebraicos donde el determinismo declarado (cero operaciones en coma flotante) permite reproducir exactamente la misma salida ante la misma entrada, útil en entornos de auditoría o certificación.
- Generación de código en pipelines críticos: con soporte de tool calling y API compatible con OpenAI, puede integrarse en flujos de CI/CD para generar parches o completar funciones con salida determinista y auditable.
- Agentes autónomos con control de invocación de herramientas: la puntuación declarada del 100 % en BFCL V4 Irrelevance sugiere un enfoque en evitar invocaciones falsas de herramientas, relevante en agentes que operan sobre sistemas reales.
- Procesamiento de documentos con imágenes: al aceptar imagen y texto de entrada con contexto de 262.144 tokens, puede ingerir lotes de documentos escaneados y devolver análisis textual en una sola llamada.
- Transcripción y análisis de audio/vídeo inline: la ingesta en RAM sin ficheros temporales encaja en flujos con requisitos de privacidad estrictos (ZDR), como revisión de reuniones o moderación de contenido.
- Despliegue en regiones reguladas: los enclaves US (Manassas, VA) y EU (Alemania) permiten cumplir requisitos de residencia de datos sin cambiar de proveedor.
- Evaluación comparativa interna: su precio bajo ($0,04/1M prompt) lo hace apto como baseline económico en harnesses de evaluación automática de matemáticas y código.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente; `verified: false` en el model-index). Fuente: "Affine.Earth Dec 2026 Zero-Float Certified Scorecard".

| Suite | Cerrados / Total | Tasa de acierto | Wrong | Ungraded | Comparación declarada |
|---|---:|---:|---:|---:|---|
| MATH-500 | 500 / 500 | 100,00 % | 0 | 0 | #1 global SOTA (frente a GPT-5 High 99,4 % y Vals #1 96,4 %) |
| BigCodeBench-Hard | 147 / 148 | 99,32 % (Pass@1) | 0 | 0 | #1 global SOTA (frente a Claude Opus 4.6 45,8 %, +53,5 pts) |
| LiveBench-2026 Coding | 125 / 128 | 97,66 % | 0 | 0 | 100 % en `coding_completion` y `LCB_generation` determinista |
| LiveBench-2026 Overall | 491 / 696 | 70,55 % | 0 | 0 | Cierre exacto en coding y matemáticas simbólicas |
| SWE-bench Verified | 500 / 500 | 100,00 % | 0 | 0 | 500/500 parches deterministas archivados |
| BFCL V4 Irrelevance | 1.124 / 1.124 | 100,00 % | 0 | 0 | 1.707 / 3.575 global con 0 errores |

No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no se distribuye como pesos y se consume exclusivamente vía API (OpenRouter o endpoints de Affine.Earth).
- GPU recomendadas: no disponible; la inferencia la ejecuta el proveedor.
- Compatibilidad con GPU de consumo: no aplica, al no haber pesos descargables.
- Opciones de despliegue: API compatible con OpenAI (`https://affine.earth/v1/chat/completions`, `https://us.affine.earth/v1/chat/completions`, `https://eu.affine.earth/v1/chat/completions`) y OpenRouter (`affine-earth/vqbit-m8-av`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: capacidad declarada de 180.000 RPM y 900.000.000 TPM; no se publican cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | BigCodeBench-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `vqbit-m8-av` (rpg67) | No disponible | 262.144 | 100,00 % (declarado) | 99,32 % Pass@1 (declarado) | `affine-earth-sovereign-v1` (comercial) | API (OpenRouter y Affine.Earth) |
| GPT-5 High | No disponible | No disponible | 99,4 % (según el autor) | No disponible | Propietaria | API |
| Claude Opus 4.6 | No disponible | No disponible | No disponible | 45,8 % (según el autor) | Propietaria | API |

Las cifras de los modelos comparados proceden de la propia model card de `vqbit-m8-av` y no se han contrastado con fuentes independientes. No se dispone de datos de arquitectura ni de parámetros de ninguno de los tres modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente de las cifras del 100 % en MATH-500 o SWE-bench Verified.
- No se publican pesos, arquitectura, número de parámetros ni detalles de entrenamiento, lo que impide auditoría técnica del modelo más allá de los artefactos WASM citados.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano ni de otras lenguas.
- Licencia `affine-earth-sovereign-v1` con condiciones comerciales enlazadas a https://affine.earth/commercial; es necesario revisarlas antes de cualquier uso en producción.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de factualidad, sesgos ni robustez adversarial.
- La ingesta de medios es exclusivamente inline (`b64_json`), lo que incrementa el tamaño de las peticiones y puede limitar el tamaño práctico de los archivos enviados.
- El determinismo "zero-float" declarado aplica al kernel de ejecución del proveedor, no a la reproducibilidad de los pesos ni a la inferencia de terceros.
- Sin datos de latencia por petición ni de comportamiento bajo carga, pese a la capacidad declarada de 180.000 RPM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rpg67/vqbit-m8-av
- Dataset de benchmarks: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- Endpoint global: https://affine.earth/v1/chat/completions
- Endpoint US: https://us.affine.earth/v1/chat/completions
- Endpoint EU: https://eu.affine.earth/v1/chat/completions
- OpenRouter: https://openrouter.ai/api/v1 (modelo `affine-earth/vqbit-m8-av`)
