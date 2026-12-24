# ruisv/bllm-qwen3.5-2b

## Resumen

`ruisv/bllm-qwen3.5-2b` es una build nativa para BPU del modelo Qwen3.5-2B de Qwen, compilada y cuantizada por el autor ruisv para aceleradores Nash de D-Robotics (RDK S100 y S100P). No es un checkpoint cargable con `transformers`, sino un binario compilado (`.hbm`) que se ejecuta a través del runtime BLLM directamente sobre la BPU (`hbDNN`/`hbUCP`), sin GPU, sin CUDA y sin conexión con la nube.

El modelo base emplea una arquitectura híbrida con 18 capas Gated-DeltaNet (atención lineal del tipo SSM) y 6 capas de atención completa, con torre de visión incluida, lo que lo convierte en un modelo de visión-lenguaje (*image-text-to-text*) de 2B parámetros. La cuantización es int8 para pesos (per-channel) e int16 para activaciones (estática, *data-free*), con una ocupación del 100 % de la BPU en el decodificador de texto (`CPU_inference_time_cost == 0`).

Su relevancia práctica está en la inferencia *on-device* sobre hardware robótico y de borde: la arquitectura de atención lineal/híbrida de Qwen3.5 no está soportada por el toolchain oficial `libxlm` de D-Robotics porque su `head_dim=256` excede lo contemplado, y esta build existe precisamente para cubrir ese hueco con KERNEL nativos compilados directamente. La revisión de diciembre de 2026 fusionó los grafos de prefill y decode en un solo fichero, reduciendo la memoria de BPU un 44 % y el tiempo de carga de 6,9–7,7 s a 4,0 s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated-DeltaNet (atención lineal SSM) + 6 capas de atención completa |
| Parámetros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (`ctx4k`, por defecto y recomendado) o 512 tokens (`ctx512`, más rápido en decodificación) |
| Tipos de cuantización | Pesos int8 (per-channel), activaciones int16 (estática, data-free) |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hbm` compilado para BPU (grafos de texto y visión) + `model.json`, `embed_tokens.bin`, `tokenizer.json`, `visual.hbm`; no es un checkpoint safetensors/GGUF cargable con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B combina capas Gated-DeltaNet, una forma de atención lineal basada en SSM con estado recurrente, con un número reducido de capas de atención completa (18 frente a 6, es decir, un 75 % de la profundidad es lineal). Este diseño reduce el coste cuadrático de la atención en contextos largos y mantiene el estado recurrente compacto, lo que encaja con la restricción de memoria y ancho de banda DDR de un SoC de borde. La dimensión de cabeza es `head_dim=256`, un valor que la toolchain oficial `libxlm` de D-Robotics no cubre.

El repo no documenta el proceso de entrenamiento del modelo base (tokens de entrenamiento, composición del dataset, fases de SFT/RLHF/DPO): esa información corresponde a la model card de Qwen/Qwen3.5-2B y no se incluye en esta build. Lo que sí documenta el autor es el proceso de compilación: cuantización per-channel a int8/dat-free int16, compilación con BLLM por *march* del SoC (nash-e para S100, nash-m para S100P) y validación de equivalencia numérica bit a bit tras fusionar los grafos de prefill y decode (mismos bytes en cachés y logits tras 5, 31, 32, 64, 100 y 200 tokens, tres chats greedy con log-probabilidades y la descripción de una fotografía).

## Capacidades

- Generación de texto en inglés y chino con ventana de 4K tokens.
- Comprensión de imagen (pipeline `image-text-to-text`): torre de visión en bucket de 320 px con 100 tokens por imagen.
- Modo solo texto sin cargar la torre de visión en memoria (`vision=False`), útil para ahorrar memoria en la placa.
- Ejecución íntegra en BPU, sin GPU/CUDA y sin llamadas a la nube, con `CPU_inference_time_cost == 0` en el decodificador.
- Decodificación greedy validada con log-probabilidades (usada en la verificación de equivalencia numérica).
- Tool calling y function calling: no disponible (no documentado en la información proporcionada).
- Modo de razonamiento/thinking: no disponible (no documentado en la información proporcionada).
- Soporte de audio: no disponible.

## Casos de uso

- Robótica de borde con percepción visual: una plataforma RDK S100/S100P puede describir la escena captada por cámara (320 px, 100 tokens/imagen) y decidir acciones en local, sin latencia de red ni dependencia de nube, gracias a la ejecución íntegra en BPU.
- Asistente de banca/atención al cliente en dispositivo aislado: el modelo responde consultas en inglés o chino dentro de una ventana de 4K tokens, lo que permite mantener diálogos multi-turno de varias intervenciones en un entorno sin conectividad.
- OCR y resumen de documentos breves: la torre de visión procesa recortes de cartelería, etiquetas o formularios cortos, y la ventana de 4K permite resumir el resultado junto con el contexto del usuario.
- Inspección de calidad en línea de producción: con `ctx512` se reduce la huella de memoria a 3,3 GiB (texto+imagen) y se acelera la decodificación, adecuado para consultas cortas y repetidas por pieza o estación.
- Prototipado de asistentes industriales con requisitos de privacidad estrictos: al no haber round-trip cloud, los datos de cámara y las transcripciones no salen del dispositivo, lo que encaja con entornos donde no se permite exfiltración.
- Investigación en IA de borde: sirve como referencia reproducible de cómo compilar una arquitectura híbrida SSM con `head_dim=256` fuera del toolchain oficial `libxlm`, con datos de aceptación (memoria de BPU, tiempo de carga, tiempo a primer token) publicados en `bllm-model-zoo`.
- Sistema de preguntas y respuestas sobre un manual local breve: con 4K de contexto y modo solo texto (`vision=False`) la memoria de BPU baja a 2,4 GiB, dejando margen para otros procesos en la placa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento publicados son de ejecución en RDK S100P:

| Medida | s100p/ctx4k | s100p/ctx512 | s100/ctx4k | s100/ctx512 |
|---|---|---|---|---|
| Grafos de texto en disco | 2,09 GB (antes 3,99 GB) | 2,08 GB (antes 3,98 GB) | 2,09 GB (antes 3,99 GB) | 2,08 GB (antes 3,98 GB) |
| Memoria de BPU, solo texto | 2,4 GiB (antes 4,2 GiB) | 2,1 GiB (antes 3,8 GiB) | 2,4 GiB (antes 4,2 GiB) | 2,1 GiB (antes 3,8 GiB) |
| Memoria de BPU, texto + imagen | 3,6 GiB (antes 5,4 GiB) | 3,3 GiB (antes 5,1 GiB) | 3,6 GiB (antes 5,4 GiB) | 3,3 GiB (antes 5,1 GiB) |
| Tiempo de carga, solo texto | 4,0 s (antes 6,9 s) | 4,0 s (antes 7,2 s) | 4,0 s (antes 7,7 s) | 4,0 s (antes 7,7 s) |
| Tiempo a primer token (prompt 400–800 tokens) | 4,58 s con bllm ≥ 0.11 (antes 6,86 s) | no disponible | no disponible | no disponible |

El tamaño del repo (36,1 GB) incluye las cuatro variantes (`s100/` y `s100p/`, cada una con `ctx4k` y `ctx512`); el paquete `.hbm` desplegado pesa en torno a 5,3 GB antes de la actualización de diciembre de 2026.

## Requisitos de hardware

- Hardware obligatorio: D-Robotics RDK S100 (SoC J6E, 80 TOPS, 1 núcleo BPU, 12 GB de RAM; carpeta `s100/`, march `nash-e`) o RDK S100P (SoC J6M, 128 TOPS, 1 núcleo BPU, 24 GB de RAM; carpeta `s100p/`, march `nash-m`). Un `.hbm` solo carga en su propio tier; el march no es intercambiable. `nash-p` (J6P, RDK S600) está soportado en la tabla de compatibilidad, pero esta build no lo incluye.
- GPU: no se usa. El modelo no se ejecuta en A100, H100 ni RTX 4090 por esta vía; el artefacto es un binario BPU, no un checkpoint para CUDA.
- VRAM/RAM: memoria de BPU de 2,4 GiB (texto, `ctx4k`), 2,1 GiB (texto, `ctx512`), 3,6/3,3 GiB con torre de visión. En la placa S100 de 12 GB el paquete de ~5,3 GB debería caber junto a un carveout ION normal, pero el autor advierte que no se ha probado en S100; la opción de bajo riesgo es la build de 0,8B (~2,2 GB).
- Requisitos de software: D-Robotics `sw >= 4.0.5`, runtime BLLM instalado desde `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bllm` (versión ≥ 0.11 para los kernels de prefill optimizados) y un carveout ION ampliado (`hb_switch_ion.sh balanced` + reinicio).
- Opciones de despliegue: exclusivamente BLLM. No hay soporte para vLLM, llama.cpp, Ollama ni TGI: el artefacto no es un checkpoint estándar.
- Latencia y throughput: `ctx512` decodifica más rápido que `ctx4k` porque el estado consume menos tráfico DDR por token; el único número concreto publicado es el tiempo a primer token (4,58 s para 400–800 tokens en `s100p/ctx4k`). No se publican tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ejecución | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ruisv/bllm-qwen3.5-2b | 2B | 4K / 512 | BPU (RDK S100 y S100P), runtime BLLM | en, zh | Apache-2.0 | HF (build compilada) |
| ruisv/bllm-qwen3.5-0.8b | 0,8B | no disponible | BPU (RDK S100 y S100P), runtime BLLM | no disponible | no disponible | HF (~2,2 GB) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | GPU/CPU con transformers | no disponible | Apache-2.0 | HF |

No hay datos de benchmarks para comparar el rendimiento frente a alternativas. Frente al modelo base, esta build pierde la portabilidad de `transformers` y la posibilidad de usar la Inference API, pero gana ejecución íntegra en BPU con cuantización int8/int16 y sin GPU.

## Limitaciones y advertencias

- Es un binario BPU, no un checkpoint: no se carga con `transformers` y no tiene Inference API widget en la página de Hugging Face. Cualquier expectativa de uso con vLLM, llama.cpp, Ollama o TGI es inválida.
- Compatibilidad estricta por SoC: `s100/` (nash-e) solo corre en RDK S100 y `s100p/` (nash-m) solo en RDK S100P. Cargar el `.hbm` en el tier equivocado falla.
- Riesgo de memoria en RDK S100: el paquete de ~5,3 GB contra 12 GB de RAM no está probado en esa placa; la build de 0,8B es la opción segura.
- Idiomas limitados a inglés y chino; el castellano no está declarado como idioma soportado.
- Contexto efectivo de 512 o 4096 tokens; con `ctx4k` el coste por token decodificado en tráfico DDR es mayor que con `ctx512`.
- Licencia Apache-2.0 heredada del modelo base, permisiva; las condiciones del runtime BLLM y del SDK de D-Robotics (distribuido vía mirror conda propio) no están documentadas en la información disponible.
- Riesgo de alucinación y sesgos: no cuantificados en la información disponible; el modelo no ha sido evaluado con benchmarks publicados en esta build.
- La cuantización int8/int16 está validada en equivalencia numérica respecto a la versión previa de ficheros, no frente al modelo original en punto flotante.
- Se requiere software D-Robotics ≥ 4.0.5 y un carveout ION ampliado; entornos con el carveout por defecto pueden fallar al cargar.
- Ficheros anteriores a la actualización de diciembre de 2026 (`model_prefill.hbm`) deben borrarse si se actualiza una carpeta en sitio; la revisión previa está en `099db2803e61`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruisv/bllm-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime BLLM: https://github.com/ruisv/bllm
- Metodología y datos de aceptación: https://github.com/ruisv/bllm-model-zoo
- Build de 0,8B para S100 con menor consumo de memoria: https://huggingface.co/ruisv/bllm-qwen3.5-0.8b
- Repositorio conda con BLLM: https://mirrors.ruis.ai/conda
