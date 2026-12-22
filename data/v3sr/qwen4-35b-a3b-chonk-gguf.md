# V3sr/Qwen4-35B-A3B-chonk-GGUF

## Resumen

Qwen4-35B-A3B-chonk-GGUF es un paquete de artefactos complementarios (no un modelo completo) publicado por el usuario V3sr para acelerar la inferencia de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4. El paquete incluye un drafter especulativo DFlash2 cuantizado en Q4_K_M (229,22 MiB), una tabla de embeddings por capa (PLE) en Q8_0 de 20,27 GiB pensada para residir en RAM del sistema, un proyector de visión Q8_0 (585,74 MiB) y un adaptador LoRA de rango 1 en FP16 (489,3 KiB) que corrige fugas de fences de Markdown en benchmarks estrictos de código.

Su relevancia radica en la combinación de decodificación especulativa y offload híbrido de MoE: manteniendo la tabla PLE en RAM del host, los 256 expertos MoE y el drafter caben en una GPU de 24 GB. El autor reporta 195,66 tok/s de media en decodificación sobre una RTX 3090 con 64 GB de DDR5, con paridad bit-exacta SHA-256 frente a la ejecución de referencia. Requiere el runtime parcheado chonk.cpp v2.0 para el sidecar PLE y el runner DFlash2; los artefactos GGUF estándar (mmproj, LoRA y cuerpos base upstream) cargan en llama.cpp, LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (modelo base Qwen/Qwen4-35B-A3B); este repo contiene artefactos complementarios GGUF |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | No disponible (los benchmarks se ejecutaron a 8.192 tokens de contexto) |
| Tipos de cuantizacion | Q4_K_M (drafter DFlash2), Q8_0 (PLE y proyector de vision), FP16 (LoRA); cuerpos base upstream en UD-IQ4_XS, UD-Q4_K_XL, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con extension `.gguf_file` para el sidecar PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con capacidad multimodal image-text-to-text. Este repositorio no contiene pesos base: incluye un drafter especulativo DFlash2 en Q4_K_M (229,22 MiB, KLD 0.0000, paridad greedy bit-exacta frente al drafter Q8_0 de 411,15 MiB), una tabla PLE Q8_0 de 20,27 GiB (KLD 0.0000, Top-1 del 100,0 %), un proyector de vision Q8_0 de 585,74 MiB procedente de ggml-org y un adaptador LoRA de rango 1 en FP16 (KLD 0.000205) entrenado en espacio nulo sin entrenamiento adicional.

La innovacion principal es el offload hibrido: con `CHONK_QWEN4_HOST_PLE=1`, la tabla PLE se mantiene en RAM del sistema mientras los 256 expertos MoE y el drafter residen en VRAM. El LoRA elimina fugas de fences de Markdown en benchmarks estrictos de codigo, mejorando la conformidad estricta de 15/56 a 26/56 en una tarea retenida de 56 tareas y de 1/20 a 15/20 en Terminal-Bench strict. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO para el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante el proyector de vision incluido.
- Decodificacion especulativa con el drafter DFlash2 (aceptacion de borradores del 43-65 % segun el prompt en las pruebas del autor).
- Inferencia en GPU de 24 GB mediante offload hibrido de MoE y PLE en RAM del host.
- Compatibilidad con llama.cpp, LM Studio y Ollama para los artefactos GGUF estandar (mmproj, LoRA y cuerpos base).
- Soporte de LoRA en stock para correccion de conformidad en tareas de codigo.
- Endpoints compatibles segun las etiquetas del repositorio.
- Capacidades de tool calling, agentes y multi-step reasoning: no confirmadas en la informacion disponible.

## Casos de uso

- Edicion de codigo en produccion: el LoRA incluido reduce las fugas de fences de Markdown en salidas estrictas, lo que permite integrar el modelo en pipelines de CI/CD que validan el formato de las respuestas de codigo (conformidad estricta de 1/20 a 15/20 en Terminal-Bench strict).
- Asistentes de programacion en estaciones de trabajo con RTX 3090: la configuracion verificada alcanza 195,66 tok/s de decodificacion media, adecuada para autocompletado y edicion interactiva con baja latencia percibida.
- Analisis de documentos con imagenes: el proyector de vision Q8_0 permite procesar capturas, diagramas o documentacion escaneada junto con texto en tareas de image-text-to-text.
- Razonamiento matematico y pruebas formales: el modelo base MoE de 3B activos ofrece razonamiento a coste de computo reducido; el autor midio 178,17 tok/s en una prueba de demostracion de arbol de expansion minima.
- Despliegue en servidores con 64 GB de RAM y GPU de 24 GB: el sidecar PLE en RAM del host libera VRAM para mantener todos los expertos en GPU, util en entornos con presupuesto de memoria ajustado.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el paquete permite reproducir las mediciones de paridad bit-exacta SHA-256 y comparar drafter Q4_K_M frente a Q8_0 con ahorro de 182 MiB de VRAM.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 3090 de 24 GB con 64 GB de DDR5, cuerpo base UD-IQ4_XS, 8.192 tokens de contexto, 512 tokens generados y `k2048` con PLE en RAM del host:

| Prompt | Tokens de entrada | Decode tok/s | Borradores aceptados | Tiempo total | VRAM muestreada | Paridad |
|---|---:|---:|---:|---:|---:|---|
| Rust interval tree | 17 | 169,53 | 300/844 | 3,183 s | 22.382 MiB | Match (f2362d31bcf6) |
| Razonamiento de latencia de cola | 29 | 214,72 | 341/688 | 2,533 s | 22.416 MiB | Match (d015933fe990) |
| Prueba de arbol de expansion minima | 25 | 178,17 | 306/820 | 3,914 s | 22.416 MiB | Match (b118aaf65f79) |
| Funcion Python corta | 46 | 220,20 | 348/648 | 2,479 s | 22.434 MiB | Match (e769959975a2) |
| Media de los 4 prompts | 4 prompts | 195,66 | 1.295/3.000 | 3,027 s media | 22.292 MiB en carga | 4/4 bit-exacta |
| Edicion de cache Python (616 tokens) | 616 | 247,26 | 369/568 | 2,500 s | 22.476 MiB | Match (87c0cda96ddc) |

Paridad bit-exacta SHA-256 en 5/5 ejecuciones, 0 errores CUDA, 22.292 MiB de VRAM en carga y 22.476 MiB de pico muestreado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 22,3-22,5 GiB muestreados en la configuracion verificada con cuerpo UD-IQ4_XS, drafter Q4_K_M y proyector de vision, con la tabla PLE (20,27 GiB) en RAM del host.
- RAM del sistema: 64 GB recomendados por el autor para alojar el sidecar PLE Q8_0.
- GPU recomendadas: RTX 3090 de 24 GB (configuracion verificada); GPUs de 32 GB o mas permiten offload completo en GPU con pesos de mayor precision (UD-Q4_K_XL o Q4_K_M).
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) gracias al offload hibrido de MoE y PLE.
- Opciones de despliegue: chonk.cpp v2.0 parcheado (necesario para el sidecar PLE y el runner DFlash2, con `CHONK_QWEN4_HOST_PLE=1`); llama.cpp, LM Studio y Ollama para los artefactos GGUF estandar.
- Throughput: 195,66 tok/s de media en decodificacion (4 prompts) y 247,26 tok/s en una edicion de codigo de 616 tokens; las tasas excluyen prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-chonk-GGUF (este paquete) | 35B totales / 3B activos (base) | No disponible | 195,66 tok/s en RTX 3090 (medido por el autor) | Apache 2.0 | Hugging Face, requiere runtime chonk.cpp para PLE y DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | No disponible; cuerpo UD-IQ4_XS con KLD 0,160167 | Apache 2.0 | Hugging Face |
| NemoChonk-Nano-95B-A7B-chonk-GGUF | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face, mismo autor |

## Limitaciones y advertencias

- Este repositorio no contiene pesos base: es obligatorio descargar un cuerpo GGUF upstream (por ejemplo, unsloth/Qwen4-35B-A3B-GGUF) para poder ejecutar el modelo.
- El sidecar PLE y el runner DFlash2 solo funcionan con chonk.cpp v2.0 parcheado; en llama.cpp estandar, LM Studio u Ollama solo cargan los artefactos GGUF convencionales, sin la aceleracion medida.
- El cuerpo base UD-IQ4_XS obtuvo un KLD de 0,160167, por encima del limite de 0,050 que el autor considera aceptable, y queda excluido del paquete; las cifras de rendimiento se midieron con ese cuerpo y no con pesos de mayor precision.
- El KLD de logits de texto no aplica al proyector de vision, que se probo por separado; no hay datos de calidad de vision publicados.
- La longitud de contexto maxima no esta documentada; las mediciones se hicieron a 8.192 tokens.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del runtime chonk.cpp y del modelo base deben verificarse por separado.
- El recuento de parametros no esta verificado y procede del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/Qwen4-35B-A3B-chonk-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuerpos GGUF upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Quickstart e instaladores de chonk.cpp: https://github.com/V3sr/chonk.cpp#quickstart
- NemoChonk-Nano-95B-A7B-chonk-GGUF: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
