# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se trata de un modelo de lenguaje de arquitectura MoE dispersa (mixture of experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia pese a su tamano total. Esta ficha concreta corresponde a la cuantizacion MLX de 6 bits (45,18 GB), pensada para ejecucion nativa en Apple Silicon.

El modelo esta disenado especificamente para tareas de razonamiento, generacion de codigo agentico y uso como agente MCP (Model Context Protocol). Incorpora soporte nativo de tool calling sobre 19 herramientas canonicas de Hanzo MCP y un modo de ejecucion "Freehand" con un prompt de runtime minimo de aproximadamente 165 palabras. Ademas, integra identidad y alineacion calibrada directamente en los pesos, sin adaptadores externos.

La relevancia de esta version MLX 6-bit radica en que permite ejecutar un modelo de 35B totales en hardware Apple Silicon con una fidelidad de cuantizacion superior a la de 4 bits, manteniendo el caracter disperso de la arquitectura MoE (solo ~3B parametros activos). La ficha se publico el 7 de diciembre de 2026 y, en el momento de redactarla, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (qwen4_moe) con 40 capas hibridas: 3:1 Gated DeltaNet (atencion lineal) + QSA (atencion completa dispersa), sobre highway Hyper-Connection de 4 flujos, con recurrencia de nucleo de 3 pasadas en capas L12..L27 |
| Parametros totales | 55.518.000.128 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (esta version); existe version MLX 4-bit y version GGUF |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8, mas un experto compartido denso. El cuerpo consta de 40 capas hibridas que combinan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en una proporcion 3:1, montadas sobre una via rapida Hyper-Connection de 4 flujos. Una innovacion destacable es la recurrencia de nucleo de 3 pasadas aplicada en las capas L12 a L27, implementada mediante el fichero `zen7_loop_weights.safetensors` y la clave `config.json["zen7_loop"]`, que reutiliza computo para profundizar el razonamiento sin incrementar el numero de parametros.

El modelo incorpora ademas identidad nativa sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y una alineacion de rechazo calibrada (`zen7_align`) que reduce los rechazos excesivos en tareas tecnicas y de seguridad benignas manteniendo la seguridad estricta ante peticiones daninas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo se ejecuta de forma nativa en `hanzo-engine` con kernels Metal bajados por DSL, prefill MoE con binning por GPU, decodificacion especulativa por difusion de bloques DFlash 2 y Latent Sparse Attention (LSA).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion y edicion de codigo con enfasis en flujos agenticos.
- Tool calling nativo mediante etiquetas tool_call sobre 19 herramientas MCP canonicas: fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo.
- Ejecucion en modo Freehand: harness minimo con prompt de runtime de ~165 palabras, timeouts fijados por el modelo, contexto autogestionado y medidor por turno.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Identidad nativa sin necesidad de system prompt.
- Alineacion de rechazo calibrada para tareas tecnicas y de seguridad.
- Soporte de decodificacion especulativa (DFlash 2) y atencion dispersa latente en el motor nativo.

## Casos de uso

- Agente de codificacion en terminal: el modelo puede orquestar las herramientas MCP de fs, code, exec y git para leer, modificar y ejecutar codigo en un repositorio, gestionando el contexto de forma autonoma gracias al modo Freehand.
- Automatizacion de pipelines CI/CD: el soporte nativo de tool calling permite invocar herramientas de ejecucion y control de versiones dentro de flujos automatizados de integracion y despliegue.
- Asistente de investigacion tecnica: las herramientas research, fetch y browser permiten al modelo buscar, recuperar y sintetizar informacion de la web en tareas multi-paso.
- Desarrollo local en Apple Silicon: la cuantizacion MLX 6-bit permite ejecutar el modelo en Macs con memoria unificada suficiente, sin depender de la nube, para prototipado y desarrollo de agentes.
- Automatizacion de tareas de escritorio y navegador: las herramientas computer, browser y ui habilitan la interaccion programatica con interfaces para tareas repetitivas.
- Gestion de memoria y planificacion de proyectos: las herramientas memory, tasks, tracker y plan permiten mantener estado entre turnos y descomponer objetivos complejos.
- Atencion tecnica especializada: el modelo combina conocimiento del ecosistema Hanzo con rechazo calibrado, adecuado para soporte en dominios tecnicos y de seguridad donde los rechazos excesivos degradan la experiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo MLX 6-bit ocupa 45,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada en Apple Silicon o VRAM equivalente.
- GPU recomendadas: Apple Silicon (M-series con memoria unificada de 64 GB o superior) para la version MLX; para CUDA/ROCm existe la version GGUF y el motor hanzo-engine con soporte nativo.
- Cabe en GPU de consumo: si, en configuraciones Apple Silicon de gama alta (64 GB o mas); en GPUs NVIDIA de consumo solo mediante cuantizaciones GGUF mas agresivas, no con esta version de 6 bits.
- Opciones de despliegue: hanzo-engine (`hanzo-engine serve -m zenlm/zen7-35b-a3b-mlx-6bit --port 36900`), mlx-lm (`mlx_lm.generate`), y GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 35B-A3B (esta ficha) | 55,5B / ~3B | No disponible | Apache 2.0 | MLX 6-bit, MLX 4-bit, GGUF |
| Zen 6 Nano 2B/4B/9B | 2B, 4B, 9B | No disponible | No disponible | MLX |
| Zen 7 Coder (proximo) | No disponible | No disponible | No disponible | Anunciado |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real frente a alternativas no esta verificado de forma independiente.
- El numero de parametros reportado por safetensors (55,5B) difiere del nombre comercial (35B), lo que puede generar confusion al planificar requisitos de memoria.
- La longitud de contexto no esta especificada; no debe asumirse una ventana concreta sin consultar el config del modelo.
- El soporte linguistico declarado se centra en ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de investigacion y recuperacion de informacion.
- La alineacion de rechazo calibrada reduce rechazos en tareas tecnicas, lo que exige validacion adicional en entornos de seguridad critica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del ecosistema Hanzo MCP y de hanzo-engine para aprovechar sus capacidades nativas; el rendimiento fuera de ese stack puede diferir.
- El modelo se publico en diciembre de 2026 y no registra descargas ni validacion de la comunidad, por lo que su madurez en produccion es incierta.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Version GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Version MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 6 Nano 2B MLX: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- Zen 6 Nano 4B MLX: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- Zen 6 Nano 9B MLX: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Repositorio zen7 en GitHub: https://github.com/hanzoai/zen7
- Motor hanzo-engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Hanzo HIPs: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS: https://zips.zoo.ngo
