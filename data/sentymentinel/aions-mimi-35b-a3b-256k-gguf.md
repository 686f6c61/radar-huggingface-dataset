# SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF

## Resumen

AIONS-MiMi-35B-A3B-256k-GGUF es una cuantización en formato GGUF del modelo MoE Qwen3.6-35B-A3B, publicada por el usuario SENTYMENTINEL (el autor de la model card se identifica como Marcin-Szul). Se trata de un modelo de mezcla de expertos con 34.660.610.688 parámetros totales y aproximadamente 3B parámetros activos por token, orientado a generación de código (especialmente Rust) y conversación en modo no-thinking. El repositorio ocupa 20,7 GB e incluye pesos cuantizados con imatrix.

La relevancia de esta ficha radica en que documenta una configuración de despliegue concreta y verificada: el autor reporta ejecutar el modelo en una única GPU NVIDIA Tesla P40 de 24 GB con llama.cpp (`llama-server`), usando Q4_K_M para el modelo principal (~17 GB) y un draft MTP en Q4_K_M (~1,6 GB), con todas las capas en GPU (`-ngl 99`). El contexto objetivo es de 256k tokens (`-c 262144`), aunque el propio autor advierte que es una configuración objetivo y no una garantía en todos los dispositivos.

El modelo se presenta como parte del ecosistema "AIONS Terminator" (`aions-revolver`, `aions-spitfire`, `aions-firestarter`, `aions-smack`), un conjunto de herramientas y motores de ejecución para agentes de código. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen3.6-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen3.6; detalles internos no disponibles |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (35B-A3B) |
| Longitud de contexto | 256k tokens (objetivo declarado por el autor; no garantizado en todos los dispositivos) |
| Tipos de cuantizacion | GGUF con imatrix; configuración reportada: Q4_K_M para el modelo principal y Q4_K_M para el draft MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y ~3B activos. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La cuantización se realizó con imatrix, según las etiquetas del repositorio.

La innovación destacable en esta publicación no está en el entrenamiento, sino en la configuración de inferencia: el autor combina el modelo principal con un draft MTP (multi-token prediction) cuantizado en Q4_K_M (~1,6 GB) y decodificación especulativa con `--spec-type draft-mtp --spec-draft-n-max 2`. Además, el modelo se ejecuta en modo no-thinking por defecto (`enable_thinking: false`), lo que según el autor elimina los bucles de prosa asociados a las etiquetas think y reduce los bloqueos por límite de tokens. El modelo está integrado con el sandbox `aions-spitfire` (v0.3.0), que ejecuta `rustc` y `cargo test` de forma determinista en `bwrap`.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Generación de código, con énfasis declarado en Rust y en el benchmark Aider Polyglot Rust.
- Ejecución en modo no-thinking por defecto, con soporte para desactivar explícitamente el razonamiento extendido.
- Integración con tooling de agentes de código: el ecosistema AIONS Terminator incluye sandbox de compilación y pruebas (`aions-spitfire`) y motores auxiliares (`aions-revolver`, `aions-firestarter`, `aions-smack`).
- Decodificación especulativa mediante draft MTP para acelerar la generación.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el repositorio).
- Capacidades de visión, audio o tool calling nativo: no disponibles en la información proporcionada.

## Casos de uso

- Generación y reparación de código Rust en producción: el modelo está validado con el benchmark Aider Polyglot Rust (90/90, 100% en los tres ejercicios reportados) y se integra con un sandbox que ejecuta `rustc` y `cargo test` en menos de un segundo, lo que permite iterar directamente contra el compilador.
- Agentes de código autónomos con bucle de compilación y pruebas: la combinación de modelo MoE de 3B activos, decodificación especulativa MTP y sandbox determinista permite ciclos de edición-compilación-prueba con baja latencia en una única GPU de 24 GB.
- Asistencia conversacional técnica multi-turno: la etiqueta `conversational` y el contexto objetivo de 256k tokens permiten mantener conversaciones largas con historial extenso de código y documentación.
- Despliegue en hardware de gama media: el autor demuestra ejecución completa en una Tesla P40 de 24 GB con llama.cpp, lo que hace viable el modelo en servidores con GPUs no consumer de generaciones anteriores.
- Evaluación de pipelines de cuantización GGUF con imatrix: el repositorio sirve como referencia reproducible de cuantización Q4_K_M con draft MTP para modelos MoE de ~35B.
- Prototipado de herramientas de agente (tooling) sobre llama.cpp: la compatibilidad con endpoints y el servidor `llama-server` permiten integrar el modelo en flujos existentes de inferencia local.
- Benchmarking comparativo de modelos MoE en tareas de código: los resultados publicados en el repositorio de benchmarks del autor permiten comparar configuraciones de cuantización y decodificación especulativa.

## Benchmarks y rendimiento

El autor publica un resultado destacado en Aider Polyglot Rust, en modo non-thinking `fast` por defecto (`enable_thinking: false`, `--spec-type draft-mtp --spec-draft-n-max 2`), con sandbox `aions-spitfire` v0.3.0 (`rustc` + `cargo test` en `bwrap`):

| Ejercicio | Resultado | Tiempo |
|---|---|---|
| `pig_latin` (`pig_latin_mimi_v1`) | 22 / 22 PASS | 610 ms |
| `bowling` (`bowling_mimi_v4`) | 31 / 31 PASS | 738 ms |
| `poker` (`poker_mimi_v4`) | 37 / 37 PASS | 865 ms |
| Total | 90 / 90 (100%) | — |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. El autor indica que desactivar los bucles de prosa de las etiquetas think y iterar directamente contra la retroalimentación sub-segundo del compilador y las pruebas de `aions-spitfire` eliminó los bloqueos por límite de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17 GB para el modelo principal en Q4_K_M más ~1,6 GB para el draft MTP en Q4_K_M, es decir, aproximadamente 18,6 GB en total.
- GPU recomendadas: NVIDIA Tesla P40 de 24 GB (hardware de referencia probado por el autor); GPUs con 24 GB o más de VRAM son el requisito práctico para la configuración reportada.
- Cabe en GPU consumer: no se ha confirmado en la información disponible; una GPU consumer de 24 GB (por ejemplo, RTX 3090/4090) tiene VRAM suficiente en teoría para la configuración Q4_K_M + draft, pero el autor solo reporta pruebas en Tesla P40.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 99` para todas las capas en GPU y `-c 262144` para el contexto objetivo de 256k. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se reportan cifras de throughput; los tiempos de los benchmarks de Aider (610–865 ms por ejercicio) corresponden al ciclo de compilación y pruebas en el sandbox, no a la latencia de generación del modelo.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para modelos de la misma categoría (MoE de ~35B con ~3B activos). La tabla siguiente recoge únicamente los datos disponibles del modelo base y de esta cuantización:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| AIONS-MiMi-35B-A3B-256k-GGUF | ~35B | ~3B | 256k (objetivo) | Apache 2.0 | GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B | ~3B | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada alternativas comparables con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modo no-thinking por defecto puede reducir el razonamiento explícito y aumentar el riesgo en tareas que requieren verificación.
- Limitaciones de contexto: los 256k tokens son una configuración objetivo declarada por el autor, no una garantía en todos los dispositivos; el rendimiento real puede degradarse con contextos muy largos.
- Idiomas: no declarados en el repositorio; no se puede confirmar el soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen3.6-35B-A3B, que no está disponible en la información proporcionada.
- Caveats para producción: el modelo se ha validado en un entorno muy específico (Dell PowerEdge R730, Tesla P40 24 GB, llama.cpp con draft MTP y sandbox `aions-spitfire`); la reproducibilidad fuera de esa configuración no está garantizada. Los benchmarks publicados son únicamente de Aider Polyglot Rust y no cubren otras tareas.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base en fp16/bf16; no se han publicado evaluaciones de degradación.
- El repositorio tiene solo 1 like y 3.425 descargas en el momento de la consulta; se trata de una publicación reciente (creada el 2026-12-09) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de motores y código fuente: https://github.com/Marcin-Szul/aions-terminator-office
- Repositorio de benchmarks: https://github.com/Marcin-Szul/aions-cortex-benchmarks
- Perfil del autor en GitHub: https://github.com/Marcin-Szul
- Vídeo de demostración (grabación en vivo de 3 minutos): https://youtu.be/OVHGnFwuwBE
- Película "AIONS — Welcome to the Future": https://youtu.be/-Sn9ft-X64U
