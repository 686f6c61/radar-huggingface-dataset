# zenlm/zen6-nano-4b

## Resumen

Zen 6 Nano 4B (identificador `zenlm/zen6-nano-4b`) es un modelo multimodal de lenguaje y agentes, publicado en pesos abiertos bajo licencia Apache-2.0 por Hanzo AI y Zen LM en colaboración con Zoo Labs Foundation. Se distribuye como GGUF ternario verdadero (`PTQ1_0`, GGML tipo 143, 1,75 bits por peso), lo que reduce un modelo de 4B a un archivo de aproximadamente 950 MB, por debajo del gigabyte.

El modelo parte de `Qwen/Qwen3.5-4B` y de `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`, y se cuantiza desde maestros BF16 de 16 bits mediante cuantización post-entrenamiento con recuperación QAT supervisada por el profesor BF16. Su propuesta principal es ofrecer capacidades de razonamiento con modo de pensamiento activado por defecto, llamadas a herramientas y uso multimodal (image-text-to-text) en hardware de consumo, con soporte nativo para CUDA, Metal, ROCm, Vulkan y CPU a través de `hanzo-engine`.

Es relevante ahora porque combina tres elementos poco habituales en un mismo paquete: cuantización ternaria real (`{-1, 0, +1}·d_g`), protocolo MCP con llamadas a herramientas multi-paso y un pipeline de CI en CPU sin coste por token. El autor lo marca explícitamente como pre-lanzamiento pendiente de certificación completa `hanzo-gate` (12/12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: bloques Gated-DeltaNet (atención lineal) intercalados 3x con atención completa Grouped-Query 1x, MLP SwiGLU y proyector de visión multimodal (`mmproj`) |
| Parametros totales | 782.004.736 según metadatos del Hub (nota: el nombre comercial indica 4B; los metadatos de pesos completos del repositorio registran ~782M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `PTQ1_0` ternario verdadero (1,75 bpw, GGML tipo 143, empaquetado base-3 con 5 trits por byte); `Q4_K_M`; `Q8_0`; BF16 (proyector de visión); BF16 draft (`DFlash2`) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`); pesos `PTQ1_0`, `Q4_K_M`, `Q8_0`, BF16 y BF16 draft |

Artefactos publicados:

| Archivo | Formato | Tamano |
|---|---|---|
| `zen6-nano-4b-PTQ1_0.gguf` | `PTQ1_0` (1,75 bpw, GGML tipo 143) | 950 MB |
| `zen6-nano-4b-DFlash2-BF16.gguf` | BF16 draft (difusión por bloques) | 1,58 GB |
| `zen6-nano-4b-mmproj-Q8_0.gguf` | `Q8_0` (proyector de visión) | 367 MB |
| `zen6-nano-4b-mmproj-BF16.gguf` | BF16 (proyector de visión) | 676 MB |

## Arquitectura y entrenamiento

El backbone es híbrido: combina bloques de atención lineal Gated-DeltaNet (GDN) con bloques de atención completa Grouped-Query en una proporción de 3 a 1, con MLP SwiGLU y un proyector de visión separado (`mmproj`) que habilita el pipeline `image-text-to-text`. La innovación que hace viable la cuantización ternaria es la rotación de valores atípicos mediante una base ortonormal de Sylvester-Walsh-Hadamard: los pesos lineales se rotan con `H_B[r,c] = (-1)^popcount(r & c)/√B` de modo que se eliminan los valores atípicos de activación y los pesos ternarios agrupados en grupos de 128 (`{-d, 0, +d}`) conservan capacidad.

El proceso de cuantización parte de maestros alineados en BF16 de 16 bits (`zen6-*-aligned-bf16`) y aplica `PTQ1_0` con recuperación QAT supervisada por el profesor BF16. El formato ternario usa empaquetado en base 3 con 5 trits por byte y un coste de 28 bytes por cada 128 pesos, equivalente a 1,75 bits por peso. Se mencionan además exportaciones directas a `Q4_K_M`, `Q8_0` y MLX 4 bits. No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon fases de RLHF o DPO. El modelo arranca con el modo de pensamiento activado por defecto y respeta personas personalizadas definidas por el desarrollador sin envoltorios adicionales en el prompt de sistema.

## Capacidades

- Generación de texto en inglés y chino, con modo de pensamiento activado por defecto (se mencionan "etiquetas think" en la documentación de referencia).
- Multimodalidad de imagen a texto: el proyector de visión `mmproj` permite entrada de imágenes combinadas con texto.
- Llamada a herramientas multi-paso: ejecución de `<tool_call>`, síntesis de `<tool_response>`, recuperación de errores y abstención calibrada de herramientas.
- Integración con MCP de Hanzo: herramientas `fs`, `exec`, `code`, `git`, `test` y `hanzo`.
- Razonamiento agéntico multi-paso y uso en flujos automatizados con recuperación tras fallos de herramienta.
- Endpoint compatible con la API de OpenAI (`/v1/chat/completions`) servido por `hanzo model serve` o `hanzo-engine serve`.
- Decodificación especulativa mediante el draft `DFlash2` en BF16 (difusión por bloques).
- Ejecución nativa en CUDA, Metal, ROCm, Vulkan y CPU.
- Capacidades de razonamiento, código y matemáticas: no se documentan evaluaciones cuantitativas en la información disponible.

## Casos de uso

- Agente local de desarrollo sobre repositorios: el modelo puede leer archivos, ejecutar tests y editar código mediante las herramientas `fs`, `exec`, `git` y `test`, con la ventaja de un GGUF de 950 MB que cabe en equipos de desarrollo sin GPU dedicada.
- Automatización de CI/CD en CPU sin coste por token: el autor documenta el uso de la variante hermana `zenlm/zen6-nano-2b` (429 MB) en runners de CPU para pruebas de integración de extremo a extremo de LLM y llamadas a herramientas, sin claves de API.
- Asistente conversacional multilingüe inglés-chino en producto: adecuado para atención al usuario bilingüe con despliegue on-device en portátiles o estaciones de trabajo modestas.
- Procesamiento de documentos con imágenes: el proyector de visión `mmproj` permite extraer contenido de capturas, diagramas y páginas escaneadas combinándolo con generación de texto posterior.
- Servidor local compatible con OpenAI: se puede exponer como endpoint en `127.0.0.1:36900/v1` y sustituir llamadas a APIs comerciales en prototipos internos, manteniendo el formato de mensajes y herramientas.
- Agentes con herramientas MCP en flujos empresariales: la integración con las herramientas `hanzo` y `code` permite orquestar tareas sobre sistemas internos con abstención calibrada cuando la herramienta no aplica.
- Inferencia en dispositivos de borde: al estar disponible en `PTQ1_0` (950 MB) y en `Q4_K_M`/`Q8_0`, el modelo se puede empaquetar en aplicaciones de escritorio o mini-PCs con CPU, Metal o Vulkan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los recibos completos (`eval_receipts/*.json` y `SHA256SUMS`) se publicarán tras la certificación `hanzo-gate` (12/12), que en el momento de la redacción está pendiente.

## Requisitos de hardware

- VRAM estimada para pesos `PTQ1_0`: ~950 MB de pesos; con el proyector `mmproj-Q8_0` (~367 MB) se supera ligeramente el gigabyte de memoria dedicada. Con `Q4_K_M` o `Q8_0` se eleva por encima de 2 GB, según el formato elegido.
- GPU recomendadas: al ser un modelo pequeño cuantizado a 1,75 bpw, no requiere A100 ni H100. Se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 sobradamente; también en Apple Silicon vía Metal y en GPUs AMD con ROCm o Vulkan.
- Cabe en GPU de consumo: sí, tanto en dedicadas de gama media como en iGPU modernas por la baja huella de memoria.
- Opciones de despliegue: `hanzo-engine` (soporta CUDA, Metal, ROCm, Vulkan y CPU), `hanzo model serve` en el puerto 36900, o cualquier runtime GGUF estándar (llama.cpp, Ollama) para los formatos `Q4_K_M` y `Q8_0`; el formato ternario `PTQ1_0` (GGML tipo 143) requiere runtime con soporte del tipo.
- Latencia y throughput: no disponible en la información proporcionada.
- Decodificación especulativa opcional con `zen6-nano-4b-DFlash2-BF16.gguf` (1,58 GB), que añade carga de memoria a cambio de acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/quantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `zenlm/zen6-nano-4b` | 782M (metadatos); nombre comercial 4B | No disponible | GGUF ternario `PTQ1_0` (1,75 bpw), `Q4_K_M`, `Q8_0` | Apache-2.0 | Multimodal, MCP, modo de pensamiento por defecto |
| `zenlm/zen6-nano-2b` (variante hermana) | No disponible | No disponible | GGUF `PTQ1_0`, ~429 MB | Apache-2.0 | Pensada para CI en CPU sin coste por token |
| `Qwen/Qwen3.5-4B` (modelo base) | 4B (según nombre) | No disponible | Diversos (no especificados) | No disponible en la información | Fuente del backbone híbrido |
| `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit` | No disponible | No disponible | MLX 2 bits | No disponible en la información | Referencia ternaria previa para la cuantización |

No se dispone de métricas de benchmarks comparativas en la información proporcionada. La comparación anterior se limita a parámetros, formato y licencia según los datos disponibles.

## Limitaciones y advertencias

- Estado pre-lanzamiento: el autor declara explícitamente "Pre-release staging — pending full 12/12 `hanzo-gate` certification", por lo que la calidad de alineación y las métricas finales no están cerradas.
- El metadato del Hub declara 782.004.736 parámetros de pesos completos frente al nombre comercial "4B"; conviene verificar la correspondencia real antes de planificar despliegues basados en la etiqueta.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada: los casos de uso que dependan de ventanas largas deben validarse empíricamente.
- La cuantización ternaria `PTQ1_0` (GGML tipo 143) no es universal: solo funciona en runtimes con soporte del tipo, como `hanzo-engine`; en otros motores hay que recurrir a `Q4_K_M` o `Q8_0`.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones publicadas; en tareas de tool calling y agentes conviene validar la abstención calibrada con datos propios.
- La decodificación especulativa con `DFlash2` añade 1,58 GB de memoria y no se documenta su ganancia medida en tokens por segundo.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio conserva atribuciones de terceros en `NOTICE` que deben revisarse antes de redistribuir.
- La documentación indica que la identidad de pesos es nativa de Zen 6 y respeta personas personalizadas; el comportamiento con prompts de sistema muy largos o no documentados no se ha validado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-4b
- Colección Zen 6 Nano (on-device inference): https://huggingface.co/collections/zenlm/zen-6-nano-on-device-inference
- Variante hermana 2B: https://huggingface.co/zenlm/zen6-nano-2b
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio `hanzo-engine`: https://github.com/hanzoai/engine
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo ternario previo: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
