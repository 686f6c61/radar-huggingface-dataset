# zenlm/zen7-35b-a3b

## Resumen

Zen 7 (35B-A3B) es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa desarrollado por Hanzo AI en colaboración con Zoo Labs Foundation. Se presenta como el modelo insignia de pesos abiertos de la familia Zen, orientado a razonamiento, generación de código agéntico y ejecución de herramientas MCP. La arquitectura combina 35B parámetros totales con aproximadamente 3B activos por token, empleando 256 expertos enrutados con top-8 más un experto compartido denso.

El modelo destaca por integrar sus capacidades directamente en los pesos, sin adaptadores externos: identidad nativa sin system prompt, alineamiento de rechazo calibrado y soporte nativo de tool calling sobre 19 herramientas MCP canónicas. Incorpora innovaciones técnicas como atención lineal Gated DeltaNet combinada con atención dispersa QSA en 40 capas híbridas, una recurrencia central de tres pasadas y decodificación especulativa por difusión de bloques DFlash 2.

Es relevante ahora porque apunta a despliegue local y en nube con kernels nativos para Metal, CUDA y ROCm a través de hanzo-engine, y publica variantes GGUF y MLX 4-bit para hardware de consumo. La licencia Apache 2.0 facilita su adopción comercial. No obstante, el repositorio muestra cero descargas y cero likes en el momento de la consulta, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa híbrida (Gated DeltaNet linear attention + QSA sparse full attention), 40 capas, 4-stream Hyper-Connection, recurrencia central de 3 pasadas |
| Parametros totales | 56.823.261.843 (según safetensors); la model card indica 35B totales |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF y MLX 4-bit en repositorios separados |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 113,7 GB) |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8 más un experto compartido denso, lo que resulta en aproximadamente 3B parámetros activos por token sobre un total declarado de 35B. La estructura consta de 40 capas híbridas en proporción 3:1 de atención lineal Gated DeltaNet frente a atención completa dispersa QSA, montadas sobre una autopista de Hyper-Connection de 4 flujos. Además, incorpora una recurrencia central de tres pasadas en las capas L12 a L27, gestionada mediante el archivo zen7_loop_weights.safetensors y la clave zen7_loop del config.json.

El modelo integra alineamiento de rechazo calibrado (zen7_align) para reducir rechazos excesivos en tareas técnicas y de seguridad benignas, manteniendo la seguridad ante peticiones dañinas. Incluye soporte nativo de tool calling con etiquetas tool_call para 19 herramientas MCP canónicas y un modo de ejecución Freehand con prompt de runtime mínimo de unas 165 palabras. Para inferencia incorpora decodificación especulativa por difusión de bloques DFlash 2 y Latent Sparse Attention (LSA). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de recurrencia interna de tres pasadas.
- Codificación agéntica con soporte nativo de tool calling y function calling mediante etiquetas tool_call.
- Integración con 19 herramientas MCP canónicas: fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo.
- Ejecución Freehand con harness mínimo, timeouts gestionados por el modelo y contexto autogestionado.
- Identidad nativa Zen 7 sin necesidad de system prompt, con conocimiento del ecosistema Hanzo, Lux y Zoo.
- Alineamiento de rechazo calibrado que reduce falsos rechazos en tareas técnicas y de seguridad.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Procesamiento image-text-to-text según las etiquetas del repositorio (no detallado en la model card).
- Decodificación especulativa DFlash 2 y Latent Sparse Attention para acelerar inferencia.

## Casos de uso

- Asistencia de codificación en producción: el modelo soporta tool calling nativo sobre herramientas code, git y exec, lo que permite integrarlo en pipelines de CI/CD para generar parches, ejecutar tests y revisar cambios de forma autónoma.
- Agentes autónomos de larga duración: la recurrencia central de tres pasadas y el contexto autogestionado de Freehand permiten mantener coherencia en tareas multi-paso con múltiples llamadas a herramientas.
- Automatización de operaciones con MCP: el soporte de las herramientas fs, workspace, browser y computer habilita agentes que manipulan el sistema de archivos, navegan y controlan interfaces en entornos controlados.
- Investigación y recuperación de información: las herramientas fetch y research permiten construir asistentes que consultan fuentes externas y sintetizan resultados con trazabilidad.
- Despliegue local en estaciones de trabajo: las variantes GGUF y MLX 4-bit permiten ejecutar el modelo en hardware de consumo con kernels nativos Metal, CUDA o ROCm mediante hanzo-engine.
- Atención al cliente multilingüe: el soporte de inglés, chino y otros idiomas, junto con la identidad nativa sin system prompt, facilita asistentes conversacionales multi-turno.
- Gestión de memoria y tareas en agentes: las herramientas memory, tasks y tracker permiten construir asistentes que recuerdan contexto entre sesiones y organizan trabajo pendiente.
- Evaluación de seguridad y alineamiento: el alineamiento de rechazo calibrado lo hace útil para probar políticas de seguridad en tareas técnicas sin sobre-rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU.
- VRAM estimada en cuantización 4-bit (MLX 4-bit o GGUF Q4): alrededor de 20-30 GB, apto para GPU de consumo de gama alta.
- GPU recomendadas para BF16: múltiples A100 80 GB, H100 80 GB o configuraciones equivalentes.
- GPU de consumo: la variante MLX 4-bit está pensada para Apple Silicon; las variantes GGUF Q4 pueden caber en RTX 4090 (24 GB) con contexto reducido.
- Opciones de despliegue: hanzo-engine (nativo Metal/CUDA/ROCm), llama.cpp y Ollama mediante GGUF, MLX para Apple Silicon, y transformers para BF16.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa DFlash 2 y Latent Sparse Attention como aceleradores, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B (56,8B en safetensors) | ~3B | no disponible | Apache 2.0 | safetensors, GGUF, MLX 4-bit |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos concretos de la misma categoría. La model card cita la familia Zen (zen6-nano, zen7-coder, zen7-max) pero no ofrece comparaciones con modelos externos.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real no está verificado de forma independiente.
- El repositorio registra cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.
- Existe una discrepancia entre los 35B declarados en la model card y los 56,8B reales en safetensors; conviene verificar el recuento real de parámetros antes de planificar el despliegue.
- La longitud de contexto no está especificada, lo que dificulta dimensionar la caché KV y planificar casos de uso con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación más allá del alineamiento de rechazo.
- Sesgos conocidos: no documentados en la información disponible.
- El soporte multilingüe se declara de forma genérica (en, zh, multilingual); el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de las herramientas MCP y del ecosistema Hanzo puede estar sujeto a condiciones adicionales no detalladas.
- El despliegue en BF16 requiere hardware de múltiples GPU; las variantes cuantizadas reducen calidad y pueden afectar al rendimiento en tool calling.
- La dependencia de hanzo-engine para las optimizaciones nativas puede limitar la portabilidad a otros stacks de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Hanzo HIPs: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo ZIPs: https://zips.zoo.ngo
- zen6-nano 2B MLX: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- zen6-nano 4B MLX: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- zen6-nano 9B MLX: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
