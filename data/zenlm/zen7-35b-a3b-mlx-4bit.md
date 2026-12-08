# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation, distribuido en este repositorio como una cuantización MLX de 4 bits de 31,5 GB. Se trata de un modelo de mezcla de expertos (MoE) dispersa con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, diseñado específicamente para razonamiento, generación de código agéntico e integración con el protocolo MCP (Model Context Protocol) de Hanzo.

La arquitectura combina 40 capas híbridas (atención lineal Gated DeltaNet y atención completa dispersa QSA en proporción 3:1) con una recurrencia central de tres pasadas embebida en las capas L12..27, además de un enrutamiento top-8 sobre 256 expertos más un experto compartido denso. El modelo incorpora identidad y alineamiento calibrado directamente en los pesos, sin adaptadores externos, y soporta tool calling nativo sobre 19 herramientas canónicas MCP.

Su relevancia actual radica en ofrecer un modelo de escala frontier con licencia Apache 2.0, optimizado para ejecución local en hardware Apple Silicon mediante MLX y el motor hanzo-engine, con decodificación especulativa por difusión de bloques (DFlash 2) y atención dispersa latente (LSA) para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa con 40 capas híbridas (3:1 Gated DeltaNet linear attention + QSA sparse full attention), Hyper-Connection de 4 flujos y recurrencia central de 3 pasadas (L12..27) |
| Parametros totales | 55.518.000.128 (según safetensors); la model card indica 35B |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante GGUF en repositorio separado |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en zenlm/zen7-35b-a3b-GGUF |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8 más un experto compartido denso, lo que resulta en aproximadamente 3B parámetros activos sobre 35B totales. Las 40 capas híbridas alternan atención lineal Gated DeltaNet con atención completa dispersa QSA en proporción 3:1, montadas sobre una autopista Hyper-Connection de 4 flujos. Adicionalmente incorpora una recurrencia central de tres pasadas embebida en las capas L12..27, materializada en el archivo `zen7_loop_weights.safetensors` y configurada mediante `config.json["zen7_loop"]`.

El modelo integra identidad nativa sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y un alineamiento de rechazo calibrado (`zen7_align`) que reduce falsos rechazos en tareas técnicas y de seguridad benignas manteniendo la seguridad ante peticiones dañinas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La inferencia se acelera mediante decodificación especulativa por difusión de bloques DFlash 2, atención dispersa latente (LSA) y kernels Metal optimizados por DSL en hanzo-engine.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de recurrencia interna.
- Codificación agéntica con soporte nativo de tool calling sobre 19 herramientas MCP canónicas: `fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills` y `hanzo`.
- Ejecución Freehand con harness mínimo (~165 palabras de prompt de runtime), timeouts gestionados por el modelo, contexto autogestionado y medidor por turno.
- Soporte de agentes autónomos y razonamiento multi-paso mediante las herramientas `plan`, `think` y `tracker`.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Identidad nativa sin system prompt y alineamiento de rechazo calibrado.
- Aceleración nativa en Metal, CUDA y ROCm mediante hanzo-engine.

## Casos de uso

- Agentes de codificación autónomos: el modelo puede usar las herramientas `code`, `fs`, `exec` y `git` de forma nativa para leer repositorios, aplicar parches y ejecutar tests dentro de un bucle agéntico, aprovechando su soporte MCP sin necesidad de adaptadores externos.
- Orquestación de tareas con MCP: al soportar las 19 herramientas canónicas de Hanzo, se integra directamente en entornos que ya exponen servidores MCP para gestión de memoria, planificación y seguimiento de tareas.
- Ejecución local en Apple Silicon: la cuantización MLX 4-bit de 31,5 GB permite desplegar el modelo en estaciones de trabajo Mac con memoria unificada amplia, manteniendo capacidades de razonamiento frontier sin depender de la nube.
- Automatización de navegador y escritorio: las herramientas `browser`, `computer` y `ui` habilitan agentes que interactúan con interfaces web y de escritorio para tareas de investigación y automatización.
- Investigación asistida: combinando `research`, `fetch` y `memory`, el modelo puede recopilar información de fuentes externas, sintetizarla y mantener contexto entre turnos.
- Despliegue cloud con motores estándar: la variante GGUF permite servir el modelo con llama.cpp u Ollama, y el formato safetensors con vLLM o TGI en infraestructura GPU, facilitando pipelines de producción con throughput alto gracias a sus ~3B parámetros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 31,5 GB para la cuantización MLX 4-bit; se requiere memoria unificada o VRAM suficiente para alojar el repositorio completo más overhead de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2/M3/M4 Max o Ultra) para la variante MLX; A100, H100 o RTX 4090 para variantes en otros formatos.
- Cabe en GPU de consumo: la variante MLX 4-bit encaja en configuraciones Mac de gama alta con 32 GB o más de memoria unificada; en GPU discretas de consumo (RTX 4090 de 24 GB) no cabe en 4-bit sin offloading.
- Opciones de despliegue: hanzo-engine (Metal nativo), mlx-lm, llama.cpp u Ollama con la variante GGUF, y vLLM o TGI con safetensors en GPU.
- Latencia y throughput: no disponibles; la model card menciona aceleración mediante decodificación especulativa DFlash 2, kernels Metal optimizados y atención dispersa latente, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 55,5B (card: 35B) | ~3B | no disponible | Apache 2.0 | MLX 4-bit, GGUF, safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Existe una discrepancia entre los 35B declarados en la model card y los 55,5B reales en los safetensors; conviene verificar el tamaño efectivo antes de dimensionar infraestructura.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas con ventanas largas.
- El modelo está optimizado para el ecosistema Hanzo (hanzo-engine, MCP, Freehand); su rendimiento fuera de ese stack puede diferir del reportado por el autor.
- El alineamiento de rechazo calibrado reduce falsos positivos en tareas de seguridad, pero puede aumentar el riesgo de respuestas a peticiones límite; requiere validación propia en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la documentación.
- La cuantización 4-bit puede degradar ligeramente la calidad frente a los pesos completos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo incorpora identidad y conocimiento del ecosistema Hanzo que pueden influir en las respuestas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- HIPS: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS: https://zips.zoo.ngo
