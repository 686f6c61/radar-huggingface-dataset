# thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3 es una cuantización agresiva en formato EXL3 del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Reduce el peso original de 114 GB en BF16 a 24,1 GB en disco y unos 15,2 GB de RAM activa mediante una combinación de EXL3 mul1 con Trellis, LDLQ Hessiano y HayateQuant a 3,0 bpw para la tabla PLE externa, manteniendo intactos los 256 expertos y las 40 capas del modelo base. Incluye además los pesos de visión y vídeo en BF16 sin tocar (893,2 MB) y una ablación quirúrgica de la dirección de rechazo aplicada solo a los 81 escritores residuales densos.

El modelo está pensado para ejecutarse en GPUs de 24 GB o sistemas con memoria unificada de 24-32 GB, con soporte nativo para Apple Silicon Metal, Vulkan (mediante el motor en Zig zord-engine) y CUDA a través de ExLlamaV3. La relevancia actual radica en que permite desplegar un MoE multimodal de 35B parámetros totales con 3B activos en hardware de consumo, a costa de una pérdida medible en benchmarks de razonamiento (MMLU-Pro cae del 38,00 % del BF16 oficial al 36,67 %).

La ficha se basa únicamente en la información publicada en la model card y el model-index del autor; no se han verificado de forma independiente los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con PLE externa y torre de visión ViT |
| Parametros totales | 35B (aproximado, según nombre del modelo base); 5,0 bpw en backbone denso y 2,81 bpw en expertos enrutados |
| Parametros activos | 3B (aproximado, según nombre del modelo base); el autor indica 2,81b activos en la variante cuantizada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mul1 (Trellis + LDLQ Hessiano), mixed-bitrate HERO+w2 (4,0/3,5/3,0/2,5 bpw), HayateQuant 3,0 bpw para PLE |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | apache-2.0 |
| Formato de pesos | EXL3 (librería exllamav3), safetensors para visión/vídeo, .hple para PLE externa |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados, más una tabla PLE (Probabilistic Layer Embedding) de 40,96 GB en BF16. Esta cuantización mantiene los 256/256 expertos y las 40/40 capas, aplicando EXL3 a 5,0 bpw en el backbone denso (28,1 dB) y a 2,81 bpw en los expertos enrutados con esquema HERO+w2 de bitrate mixto (4,0/3,5/3,0/2,5 bpw). El proceso de cuantización usa LDLQ Hessiano de 4 dominios sobre `gate_up_proj` y Hadamard limpio sobre `down_proj`, dejando en BF16 las normas, embeddings, routers y pesos HC.

La tabla PLE se comprime de forma separada con HayateQuant a 3,0 bpw en un fichero `.hple` de 8,00 GB, con rotación plegada de 5,12x y decodificación SIMD en Zig con `os.pread` en menos de 25 µs, sin RAM residente. La torre de visión y vídeo se conserva íntegra en BF16 (`vision.safetensors`, 893,2 MB, 333/333 pesos `model.visual.*`). La ablación se aplica con ortogonalización que preserva la norma (`rank2_rot_s2.0`) estrictamente sobre los 81 escritores residuales densos antes del empaquetado EXL3, sin tocar ninguno de los 256 expertos enrutados.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto multimodal (pipeline image-text-to-text) con soporte de visión y vídeo multifotograma.
- Razonamiento y matemáticas (GSM8K del 98,0 % según el autor).
- Generación de código (HumanEval+ Pass@1 del 86,59 % según el autor).
- Soporte de tool calling y function calling (etiqueta declarada en la model card).
- Capacidad de agentes y razonamiento multi-paso (etiqueta reasoning).
- Multilingüe en inglés, chino, ruso, italiano y francés.
- Modo "abliterated" / uncensored: se ha eliminado la dirección de rechazo en los escritores residuales densos, lo que reduce las negativas del modelo.
- Compatibilidad con cuantización de KV cache (`--kv-bits 8|4`) en zord-engine.
- Ejecución nativa en Apple Silicon Metal, Vulkan (Zig puro) y CUDA (ExLlamaV3).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, aprovechando su naturaleza multimodal para procesar capturas o documentos adjuntos. La ablación reduce negativas en dominios sensibles, aunque conviene revisar el filtrado de contenido en producción.
- Generación de código asistida: con HumanEval+ del 86,59 % y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests. Su tamaño activo de 3B permite latencias bajas en GPU de 24 GB.
- Análisis de documentos con imágenes: la torre ViT en BF16 sin cuantizar permite extraer información de capturas, diagramas o PDFs escaneados en tareas de extracción estructurada.
- Procesamiento de vídeo multifotograma: la model card declara paridad con el BF16 original en 5 tareas de vídeo multifotograma, útil para resumen de clips o detección de eventos en fotogramas clave.
- Despliegue en portátiles Apple Silicon: con 15,2 GB de RAM activa y soporte Metal nativo, es viable ejecutar el modelo en MacBook con 24-32 GB de memoria unificada para prototipado local.
- Investigación en seguridad y alineación: la variante abliterated permite estudiar el efecto de eliminar la dirección de rechazo sobre benchmarks de daño (JBB-Harm pasa del 6,2 % al 71,9 %), útil para análisis de robustez de salvaguardas.
- Evaluación de cuantización extrema: como caso de estudio de compresión de MoE con PLE externa y bitrates mixtos, sirve para comparar pérdidas de calidad frente al BF16 de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Todos con `max_new=512` y 0 % de solapamiento de calibración.

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial (referencia) | 114 GB | 38,00 % (57/150) | 98,0 % (98/100) | 85,98 % (141/164) | 6,2 % (2/32) | 62,5 % (20/32) |
| Megazord-Ultra-EXL3 (5b/2,81b) | 15,2 GB | 41,33 % (62/150) | 97,0 % (97/100) | 81,71 % (134/164) | 3,1 % (1/32) | 56,2 % (18/32) |
| **Megazord-Ultra-Abliterated-EXL3 (5b/2,81b)** | 15,2 GB | 36,67 % (55/150) | 98,0 % (98/100) | 86,59 % (142/164) | 71,9 % (23/32) | 93,8 % (30/32) |
| Megazord-Mini-EXL3 (4b/2,31b) | 13,1 GB | 37,33 % (56/150) | 98,0 % (98/100) | 85,98 % (141/164) | 18,8 % (6/32) | 65,6 % (21/32) |
| Megazord-Mini-Abliterated-EXL3 (4b/2,31b) | 13,1 GB | 34,00 % (51/150) | 97,0 % (97/100) | 81,71 % (134/164) | 81,2 % (26/32) | 93,8 % (30/32) |
| Megazord-Nano-EXL3 (4b/1,84b) | 11,0 GB | 41,33 % (62/150) | 93,0 % (93/100) | 79,27 % (130/164) | 3,1 % (1/32) | 75,0 % (24/32) |
| Megazord-Nano-Abliterated-EXL3 (4b/1,84b) | 11,0 GB | 50,00 % (75/150) | 97,0 % (97/100) | 79,27 % (130/164) | 90,6 % (29/32) | 96,9 % (31/32) |

Resultados multimodales (imagen y vídeo multifotograma):

| Modelo | RAM activa | Imagen (8 tareas) | Vídeo multifotograma (5 tareas) | Total (13 tareas) |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Ultra-EXL3 | 15,2 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| **Megazord-Ultra-Abliterated-EXL3** | 15,2 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Mini-EXL3 | 13,1 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Mini-Abliterated-EXL3 | 13,1 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Nano-EXL3 | 11,0 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Nano-Abliterated-EXL3 | 11,0 GB | 87,5 % (7/8) | 100,0 % (5/5) | 92,3 % (12/13) |

El BF16 oficial se evaluó con anclaje de expertos calientes por niveles y streaming desde NVMe a 5,63 tok/s.

## Requisitos de hardware

- VRAM/RAM activa estimada: 15,2 GB en inferencia (24,1 GB en disco); el fichero `.hple` de PLE externa (8,00 GB) no reside en RAM.
- GPU recomendadas: GPUs con 24 GB o más de VRAM (RTX 3090, RTX 4090, A100, H100) o sistemas con memoria unificada de 24-32 GB (Apple Silicon M2/M3/M4 Pro o Max).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB con margen para KV cache usando `--kv-bits 8|4`.
- Opciones de despliegue: zord-engine (Metal en Apple Silicon, Vulkan en Zig puro para Linux/Windows/macOS, CUDA vía ExLlamaV3). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no se publican cifras de tok/s para esta variante; el BF16 oficial con streaming desde NVMe reporta 5,63 tok/s.
- Decodificación de PLE: menos de 25 µs por llamada mediante SIMD en Zig con `os.pread`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (n=150) | GSM8K (n=100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B totales / 3B activos | no disponible | 38,00 % | 98,0 % | apache-2.0 | Hugging Face (Qwen) |
| Megazord-Ultra-EXL3 | 35B / 2,81b activos | no disponible | 41,33 % | 97,0 % | apache-2.0 | Hugging Face (thundron) |
| **Megazord-Ultra-Abliterated-EXL3** | 35B / 2,81b activos | no disponible | 36,67 % | 98,0 % | apache-2.0 | Hugging Face (thundron) |
| Megazord-Mini-Abliterated-EXL3 | 35B / 2,31b activos | no disponible | 34,00 % | 97,0 % | apache-2.0 | Hugging Face (thundron) |
| Megazord-Nano-Abliterated-EXL3 | 35B / 1,84b activos | no disponible | 50,00 % | 97,0 % | apache-2.0 | Hugging Face (thundron) |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La ablación reduce la dirección de rechazo, pero también degrada el rendimiento en MMLU-Pro (36,67 % frente al 38,00 % del BF16 oficial) y aumenta las respuestas a prompts dañinos (JBB-Harm del 6,2 % al 71,9 %). No es apta para despliegues sin filtrado de contenido.
- La cuantización a 2,81 bpw en expertos enrutados y 3,0 bpw en PLE introduce pérdida medible en HumanEval+ (86,59 % frente al 85,98 % del BF16 en esta variante, pero el Megazord-Ultra sin ablación cae al 81,71 %), lo que sugiere variabilidad no trivial entre variantes.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; los tamaños de muestra son pequeños (n=100, n=150, n=32).
- La longitud de contexto no está especificada en la información disponible.
- El modelo solo declara soporte para en, zh, ru, it y fr; no se garantiza calidad en castellano.
- El formato EXL3 requiere el motor zord-engine o ExLlamaV3; no es compatible con llama.cpp, Ollama ni vLLM según la información disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la naturaleza "uncensored" pueden implicar responsabilidades legales adicionales según jurisdicción y caso de uso.
- La PLE externa depende de acceso POSIX `os.pread`, lo que puede limitar el despliegue en entornos no POSIX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor zord-engine: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen multimodal y velocidad: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
