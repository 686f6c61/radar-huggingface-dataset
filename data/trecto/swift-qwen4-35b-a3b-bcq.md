# Trecto/Swift-Qwen4-35B-A3B-BCQ

## Resumen

Swift-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ v3.0 del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 afinado sobre el base Qwen/Qwen4-35B-A3B. La publica el usuario Trecto y está específicamente optimizada para ejecutarse en una GPU AMD BC-250 con 16 GB de VRAM, un hardware de gama baja para el que el modelo original no cabe. El paquete ocupa 47,4 GB en disco y deja 11,98 GiB residentes en GPU, con una ventana de contexto segura de unos 128K tokens usando cuantización Q8/Q4 y hasta unos 180K con Q4/Q4 desactivando MTP.

El modelo es multimodal (pipeline image-text-to-text) y multilingüe, con soporte declarado para inglés, chino, portugués, español, japonés, coreano, ruso y árabe. Su relevancia actual radica en demostrar que un MoE de ~35B de parámetros totales (20.480.458.752 pesos según los metadatos del Hub) puede ejecutarse en una única tarjeta de 16 GB con un rendimiento de decodificación de 97,1–97,3 tokens por segundo sin decodificación especulativa y de 153,2–155,0 tokens por segundo activando MTP, manteniendo una divergencia KL de 0,0576 frente al modelo maestro en BF16.

No se trata de un GGUF estándar: el formato BCQ v3.0 solo se ejecuta en el runtime PreonStar (p36), lo que limita su despliegue a ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4, con proyecciones GatedDeltaNet y cabecera MTP |
| Parametros totales | 20.480.458.752 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, pero la model card no detalla el número exacto de parámetros activos) |
| Longitud de contexto | ~128K con cuantización Q8/Q4 y ~180K con Q4/Q4 (MTP desactivado) en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ v3.0 (codecs por tensor; cabecera particionada en q8r y nf4b), Q8_0 para PLE (opcional, 20,27 GiB mmap en host) |
| Idiomas soportados | Inglés, chino, portugués, español, japonés, coreano, ruso y árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 (no GGUF), safetensors por capas en `experts/`, más `trunk.safetensors`, `head.safetensors` y `mtp.safetensors` en la raíz; visión en safetensors separado (q6r o q8r) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de la familia Qwen4 con proyecciones GatedDeltaNet en la atención y una cabecera de predicción multi-token (MTP) que permite decodificación especulativa. El proceso de cuantización BCQ v3.0 divide el paquete en expertos por capa (40 ficheros `experts_00..39.safetensors`), un tronco, la cabecera de salida y las tablas PLE mmap del host. La cabecera `lm_head` está particionada en 73.005 filas calientes en q8r (que concentran el 99,5 % de la masa de evaluación) y filas frías en nf4b, con un error medio en filas frías de 0,093.

Respecto al modelo base Qwen/Qwen4-35B-A3B, el ajuste Swift solo modifica las capas 11-33: expertos enrutados, routers, expertos compartidos, atención, proyecciones GatedDeltaNet y la cabecera MTP. Las capas 1-10, `lm_head`, `embed_tokens` y las tablas PLE n-gram son idénticas bit a bit a las del original, por lo que `ple/ple_ngram.bin` se comparte entre paquetes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación se realizó con el evaluador `bcq_eval6.py` en PyTorch sin cuantización del KV, comparando el paquete cuantizado frente al modelo maestro BF16 de Swift sobre 47.398 tokens del turno del asistente.

## Capacidades

- Generación de texto con soporte multilingüe en inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Visión multimodal (image-text-to-text): acepta imágenes mediante los proyectores `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) o `mmproj-Qwen4-35B-A3B-q8r.safetensors` (444 MiB), con codificación de imagen aproximadamente 2 veces más rápida en q6r.
- Razonamiento de múltiples pasos y uso en modo agente, con evaluación específica en dominios `tools` y `agentic_code`.
- Capacidad matemática y de código, evaluada en los dominios `math` y `agentic_code` del conjunto eval6.
- Decodificación especulativa mediante cabecera MTP con los parámetros `--mtp-draft 5 --mtp-margin 1.0`.
- Modo de razonamiento con etiquetas think (el modelo base emite menos tokens de pensamiento, lo que reduce el tiempo hasta la respuesta).
- Soporte de cuantización opcional del PLE en Q8_0 mediante mmap en el host (20,27 GiB).

## Casos de uso

- Despliegue local en hardware AMD BC-250: el modelo cabe en los 16 GB de VRAM con 11,98 GiB residentes, siendo uno de los pocos MoE de ~35B que puede ejecutarse íntegramente en GPU en este hardware.
- Atención al cliente multilingüe: con ~128K tokens de contexto seguro, el modelo puede gestionar conversaciones multi-turno extensas en ocho idiomas sin perder el hilo del historial.
- Asistentes con visión para documentación: el soporte image-text-to-text permite procesar capturas, diagramas o documentos escaneados mediante los proyectores separados, con encodificación de imagen acelerada en q6r.
- Generación de código en pipelines agénticos: la evaluación en `agentic_code` alcanza una perplejidad de 2,341 (frente a 2,340 en BF16), un KL de 0,0470 y un top-1 del 93,00 %, lo que indica que las capacidades de código se preservan tras la cuantización.
- Llamadas a herramientas y function calling: el dominio `tools` registra perplejidad 1,426 frente a 1,419 en BF16, con top-1 del 97,11 % y top-5 del 99,94 %, indicando una pérdida despreciable para agentes que invocan APIs.
- Resolución de problemas matemáticos en producción: el dominio `math` mejora ligeramente la perplejidad frente al maestro (1,803 frente a 1,819), con top-1 del 95,22 %.
- Experimentación en investigación con runtime PreonStar: los parámetros MTP permiten duplicar el rendimiento en código (153,2–155,0 t/s frente a 97,1–97,3 t/s) para prototipar agentes en tiempo real.
- Razonamiento en español y portugués: la evaluación KL sobre la cabecera particionada en siete idiomas es 0,0010 para español y 0,0015 para portugués, con una concordancia top-1 global del 99,13 %.

## Benchmarks y rendimiento

Evaluación eval6 sobre 47.398 tokens del turno del asistente, comparando el paquete BCQ frente al maestro BF16 (top-4096, evaluador PyTorch):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,419 | 1,426 | 0,0274 | 97,11 % | 99,94 % |
| agentic_code | 10.013 | 2,340 | 2,341 | 0,0470 | 93,00 % | 99,71 % |
| math | 14.916 | 1,819 | 1,803 | 0,0562 | 95,22 % | 99,91 % |
| chat | 17.080 | 2,992 | 3,022 | 0,0747 | 90,20 % | 99,79 % |
| Todos los tokens del asistente | 47.398 | 2,232 | 2,234 | 0,0576 | 93,16 % | 99,83 % |

Comparativa con el paquete base Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, maestro propio):

| Modelo | KL global | Top-1 |
|---|---:|---:|
| Swift BCQ (este) | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 0,0671 | 92,79 % |

Verificación adicional del GPTQ: 0,1440 KLD y 87,4 % top-1, frente a 0,1525 y 87,6 % en el paquete base. La cabecera particionada se validó frente al mismo paquete con la cabecera completa en un conjunto multilingüe de tujuh idiomas, obteniendo un KL conjunto de 0,0021 y una concordancia top-1 del 99,13 %; desglose por idioma: portugués 0,0015, español 0,0010, chino 0,0037, japonés 0,0018, ruso 0,0015, árabe 0,0018 y coreano 0,0034.

Rendimiento en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar de9ae39, 2026-12-12, tres repeticiones intercaladas):

| Modo de decodificación | Qwen4-35B-A3B-BCQ v3.0 | Swift BCQ |
|---|---:|---:|
| MTP desactivado | 96,8–97,6 t/s | 97,1–97,3 t/s |
| MTP activado (draft 5, margin 1,0) | 163,3–164,0 t/s | 153,2–155,0 t/s |

## Requisitos de hardware

- VRAM en GPU: 11,98 GiB residentes en el dispositivo, según la model card.
- GPU objetivo: AMD BC-250 con 16 GB, única tarjeta mencionada y para la que está optimizado.
- Cabe en GPU de consumo de 16 GB de AMD; no hay datos sobre ejecución en RTX 4090 u otras GPU de NVIDIA ni sobre CUDA.
- Opciones de despliegue: exclusivamente el runtime PreonStar (p36-server) con soporte Vulkan, en commits 4882b3d como mínimo para cabecera particionada y 9c7d94e para PLE en Q8_0. No es compatible con vLLM, llama.cpp ni Ollama, ya que el formato BCQ no es GGUF.
- Rendimiento: 97,1–97,3 t/s con MTP desactivado y 153,2–155,0 t/s con MTP activado (draft 5, margin 1,0) en 2K de contexto; el MTP proporciona aproximadamente un 59 % de aceleración adicional.
- La decodificación PLE en Q8_0 ocupa 20,27 GiB en memoria del host vía mmap.
- No hay datos de latencia hasta la primera ficha (time-to-first-token) ni de throughput con contextos más largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto | Runtime | Licencia |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-BCQ | 20.480.458.752 totales, MoE | BCQ v3.0 | ~128K–180K en 16 GB | Solo PreonStar (p36) | Apache 2.0 |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | MoE, no disponible | BCQ | no disponible | PreonStar (p36) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B | MoE, no disponible | safetensors / GGUF | no disponible | Varios | Apache 2.0 |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | MoE, no disponible | safetensors BF16 | no disponible | Varios | Apache 2.0 |

En la misma categoría de cuantización para BC-250, el paquete base Qwen4-35B-A3B BCQ v3.0 rinde a 96,8–97,6 t/s sin MTP y a 163,3–164,0 t/s con MTP, mientras que Swift BCQ obtiene 97,1–97,3 t/s y 153,2–155,0 t/s respectivamente; la pérdida de velocidad con MTP se compensa porque el modelo ajustado emite menos tokens de razonamiento. Frente al maestro BF16 de Swift, la cuantización BCQ mantiene una divergencia KL global de 0,0576 y un top-1 del 93,16 %. Frente a GGUF, BCQ no es interoperable: solo se ejecuta en PreonStar.

## Limitaciones y advertencias

- El formato BCQ v3.0 no es GGUF: no funciona con llama.cpp, Ollama, vLLM ni TGI. Está atado al runtime PreonStar y a una versión mínima de commit, lo que limita la portabilidad.
- La evaluación eval6 se realizó en PyTorch antes de particionar la cabecera y no se repitió en el runtime p36; la cabecera particionada no se reevaluó en eval6, aunque sí en un conjunto multilingüe de siete idiomas.
- La ejecución en hardware NVIDIA no está documentada; no hay pruebas de que el modelo funcione en GPU CUDA con el runtime actual.
- El contexto seguro depende de la cuantización del KV cache: ~128K con Q8/Q4 y ~180K con Q4/Q4, y este último requiere desactivar MTP.
- Los parámetros activos de la arquitectura MoE no se detallan en la card, por lo que el coste computacional efectivo por token no es verificable a partir de la información disponible.
- El modelo hereda los sesgos del base Qwen4 y del ajuste Swift, sin datos de auditoría de sesgos en la información proporcionada.
- Riesgo de alucinación propio de los LLM; no se ofrecen datos específicos de verificación de hechos.
- La licencia Apache 2.0 permite uso comercial, pero el runtime PreonStar y el hardware objetivo limitan los escenarios de producción realistas.
- El soporte de visión requiere descargar por separado los proyectores (338 o 444 MiB) y una compilación de PreonStar con soporte BCQ de visión; el proyecto GGUF mmproj sigue funcionando como alternativa.
- La tabla de PLE en Q8_0 ocupa 20,27 GiB en memoria host vía mmap, lo que puede ser problemático en sistemas con poca RAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Banner BCQ: ./banner.svg (referenciado en la model card del repositorio)
