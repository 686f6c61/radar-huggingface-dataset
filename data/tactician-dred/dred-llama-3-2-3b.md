# Tactician-Dred/DRED-Llama-3.2-3B

## Resumen

DRED-Llama-3.2-3B es un derivado de meta-llama/Llama-3.2-3B-Instruct empaquetado por Tactician-Dred (Axiom Integrated Machines LLC) en un formato propietario denominado `DRNENV01` (0-bit, con huella compilada de 1,58 GiB y archivo maestro `dred_llama32_3b_master.drntac`). El modelo no introduce pesos nuevos: es un finetune/empaquetado del modelo base de Meta, orientado a ejecución local en entornos air-gapped y a reproducibilidad determinista bit a bit.

Su característica principal es la promesa de determinismo cross-silicon y thread-agnostic: el autor reporta el mismo hash de logits (`0xd98dab3c17ea29e8`) sobre 32.833.536 bits de logits float32 en 50 ejecuciones, con 0 bits de deriva, tanto en iGPU Intel UHD Graphics 750 (28/28 capas residentes), como en dos GPU NVIDIA (RTX 2080 y RTX 3050) vía CUDA y Vulkan, sobre 35 configuraciones de hilos entre 1 y 64, con rutas AVX2 y AVX-512+VNNI, y también en la ruta portable no-x86/ARM64. Todo ello bajo contención de CPU (64 hilos fijados a un único núcleo a prioridad BelowNormal con procesos hostiles en AboveNormal).

Es relevante por su enfoque: propone un runtime sin dependencias (Windows x64, macOS Apple Silicon, Linux x64 y Linux ARM64) con servidor local compatible con OpenAI/Anthropic/SSE, pensado para industrias reguladas donde la reproducibilidad auditable de la inferencia importa. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no publica evaluaciones de calidad (benchmarks) del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct; detalles no disponibles en la model card) |
| Parametros totales | 3B (según el modelo base Llama-3.2-3B-Instruct; no se desglosa en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en el ejemplo de verificación (`--max-ctx 256`); contexto nativo del modelo base no explicitado en la model card |
| Tipos de cuantizacion | KV cache en `fp16` y `q8` (`--kv-mode q8`); cuantización de pesos no disponible |
| Idiomas soportados | No disponibles (los del modelo base Llama 3.2) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | `.drntac` (formato propietario DRNENV01) + `tokenizer.json`; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Llama-3.2-3B-Instruct de Meta. No hay información pública en la model card sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO específicos. El aporte de Tactician-Dred no es arquitectónico: es un empaquetado en formato binario propio (`DRNENV01`, 1.700.392.960 bytes) con autenticación criptográfica mediante SHA-256 del maestro (`e35afbe9c6ff54f5dbe4bff3da424467c4c81b18fc74ad8d8f8e1c487acc263e`).

La innovación destacada es la determinización de la ruta de inferencia: el runtime garantiza que la secuencia de logits sea idéntica bit a bit independientemente del hardware (iGPU Intel, CUDA, Vulkan, AVX2, AVX-512+VNNI, ARM64) y del número de hilos (1 a 64). La decodificación de verificación emplea greedy argmax con `temperature=0`, `top_k=1` y sin RNG ni seed, con `--kv-mode q8`. El runtime se distribuye como ejecutables sin dependencias para cuatro plataformas.

## Capacidades

- Generación de texto con el modelo base Llama 3.2 3B Instruct, incluyendo instrucciones multi-turno.
- Modo de decodificación determinista con hash de logits reproducible (`--logit-hash`), útil para verificación y auditoría.
- Servidor local compatible con OpenAI, Anthropic y SSE, enlazado estrictamente a 127.0.0.1:8899.
- Ejecución air-gapped y sin Python (runtime nativo sin dependencias).
- Ejecución en GPU NVIDIA vía CUDA y Vulkan, iGPU Intel y CPU con AVX2/AVX-512+VNNI, más ARM64.
- Soporte multi-hilo configurable (1 a 64 hilos) con comportamiento idéntico entre configuraciones.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la model card, más allá de las del modelo base.

## Casos de uso

- Auditoría de inferencia en entornos regulados: el hash de logits reproducible permite demostrar que una ejecución produjo exactamente la misma salida en diferentes máquinas, lo que resulta útil para trazabilidad en sectores sometidos a normativa.
- Despliegue air-gapped en planta industrial: el runtime sin dependencias y el formato propietario permiten distribuir un único ejecutable y un único archivo de modelo sin red ni Python en el equipo.
- Verificación cross-silicon en CI: el comando `dred verify llama3.2-3b --kv q8` puede incorporarse a pipelines para comprobar que una build produce el hash esperado sobre AVX2, AVX-512, CUDA y Vulkan.
- Servidor local para prototipos: el servidor OpenAI/Anthropic/SSE en 127.0.0.1:8899 permite conectar clientes existentes sin adaptador adicional.
- Ejecución en equipos sin GPU dedicada: el modelo cabe en 1,58 GiB compilados y se ejecuta sobre iGPU Intel UHD Graphics 750 con las 28/28 capas residentes.
- Inferencia en Apple Silicon y ARM64: el runtime cubre macOS Apple Silicon y Linux ARM64 por la ruta matemática portable, útil para estaciones de trabajo y dispositivos edge.
- Evaluación de robustez bajo contención: el ejemplo de 64 hilos en un núcleo a prioridad BelowNormal con procesos hostiles documenta un escenario de prueba para validar determinismo bajo carga adversa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Existe únicamente una verificación de determinismo (no de calidad): el hash de consenso `0xd98dab3c17ea29e8` sobre 32.833.536 bits de logits, en 50 ejecuciones, con 0 bits de deriva, y la secuencia generada `12366,13,578,6864,315,9822,374,12366` para el prompt fijo `<|begin_of_text|>The capital of France is Paris.The capital of France is`.

## Requisitos de hardware

- VRAM estimada: no publicada; la huella compilada del modelo es de 1,58 GiB (1.700.392.960 bytes), a la que hay que sumar la caché KV (modos `fp16` y `q8`) y los buffers de runtime.
- GPU verificadas por el autor: Intel UHD Graphics 750 (iGPU), NVIDIA RTX 2080 y NVIDIA RTX 3050 (vía CUDA y Vulkan).
- Cabe en hardware consumer: sí, según la verificación del autor sobre iGPU Intel integrada y GPUs consumer RTX 2080 y RTX 3050.
- CPU: rutas AVX2 y AVX-512+VNNI en x86, con configuración de 1 a 64 hilos; ruta portable no-x86 y ARM64.
- Opciones de despliegue: runtime propietario Dreadnaut Tactician v2.0.0 (Windows x64, macOS Apple Silicon, Linux x64, Linux ARM64) y servidor local OpenAI/Anthropic/SSE. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| DRED-Llama-3.2-3B | 3B | No disponible (ejemplo a 256) | Llama 3.2 Community | `.drntac` propietario | Determinismo bit a bit cross-silicon |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible en esta ficha | Llama 3.2 Community | safetensors, GGUF (ecosistema) | Modelo base del que deriva |
| Llama 3.2 1B Instruct | 1B | No disponible en esta ficha | Llama 3.2 Community | safetensors, GGUF (ecosistema) | Alternativa más ligera, sin garantía determinista documentada |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF (ecosistema) | Alternativa de licencia permisiva, sin garantía determinista documentada |

Los datos de contexto de los modelos comparables no están disponibles en la información proporcionada; la comparación en rendimiento no puede establecerse por ausencia de benchmarks.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay métricas de calidad (MMLU, GSM8K, HumanEval u otras) que permitan valorar el rendimiento del modelo frente a alternativas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; comunidad de usuarios inexistente.
- Formato propietario: los pesos no se publican en safetensors ni GGUF, por lo que no son utilizables con vLLM, llama.cpp, Ollama u otras herramientas estándar. El uso queda atado al runtime Dreadnaut Tactician v2.0.0.
- Licencia Llama 3.2 Community: impone restricciones de uso (política de uso aceptable, requisitos de atribución y condiciones de redistribución) que deben revisarse antes de uso comercial.
- Determinismo limitado al modo documentado: la verificación se realiza con greedy argmax, `temperature=0`, `top_k=1`, `--kv-mode q8` y `--max-ctx 256`; fuera de esas condiciones no se garantiza el mismo hash.
- Riesgo de alucinación: inherente a un modelo de 3B de la familia Llama 3.2; no hay evaluación publicada de fiabilidad factual.
- Idiomas: no se listan los idiomas soportados en la model card; deben asumirse los del modelo base.
- Tamaño del contexto de verificación reducido: 256 tokens en el ejemplo; no se documenta comportamiento más allá de ese límite.
- Etiquetas think: la model card no menciona ninguna etiqueta think ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/Tactician-Dred/DRED-Llama-3.2-3B
- Runtime Dreadnaut Tactician v2.0.0: https://github.com/Tactician-Dred/dreadnaut-tactician/releases/tag/v2.0.0
- Repositorio del runtime: https://github.com/Tactician-Dred/dreadnaut-tactician
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
