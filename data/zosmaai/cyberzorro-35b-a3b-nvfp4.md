# zosmaai/CyberZorro-35B-A3B-NVFP4

## Resumen

CyberZorro-35B-A3B-NVFP4 es un empaquetado en formato `.basalt` del modelo Cyber-Frost-35B-NVFP4 de Blackfrost AI, un ajuste fino de Qwen/Qwen4-35B-A3B, un MoE híbrido de 35B parámetros totales y 3B activos con atención híbrida, tabla de embeddings por capa (PLE) y torre de visión dinámica. Lo publica Zosma AI para el motor de inferencia Basalt, y no constituye un nuevo ajuste fino: son los mismos pesos en otro contenedor, con una cabeza drafter DFlash 2 añadida.

El problema que resuelve es de despliegue. El checkpoint NVFP4 original requiere vLLM o SGLang y, según su model card, entre dos y cuatro B300 de centro de datos. Este pack ejecuta los mismos pesos en una única RTX 5090 de 32 GB, con ocho sesiones concurrentes de 262.144 tokens y KV en int8, a 397 tok/s en decodificación de prosa y 1.020 tok/s en salida estructurada JSON.

La relevancia radica en que demuestra que un MoE de 35B con cuantización NVFP4 de 4 bits y decodificación especulativa puede caber en hardware consumer Blackwell (compute capability 12.0), manteniendo contexto largo y visión. El contenedor único ocupa 46.176.597.700 bytes y contiene 18 secciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido (atención híbrida + hyper-connections + PLE n-gram table + torre de visión dinámica) |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 (expertos MoE, 4 bits), Q6_K (tensores densos), Q8_0 (tabla PLE), int8 (hyper-connections y KV cache) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (contenedor único, 18 secciones; internamente GGUF + expertos NVFP4 + drafter DFlash 2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención híbrida, 40 capas y 256 expertos enrutados por capa, con 3B parámetros activos sobre 35B totales. Incorpora una tabla de embeddings por capa (Per-Layer Embedding, PLE) de 128 dimensiones por 160.003.584 filas, hyper-connections y una torre de visión dinámica con proyector `qwen3vl_merger`. Cyber-Frost es un ajuste fino de Blackfrost AI orientado a ciberseguridad y red team, con un desplazamiento real de distribución respecto al base: la divergencia KL media es 0.262, con un p99 de 2.199, y solo el 83,7 % de los tokens top-1 coinciden con el modelo base.

El empaquetado no recuantiza el MoE: los códigos y escalas de los expertos se copian bit a bit del checkpoint NVFP4 original. Los tensores densos se cuantizan una vez a Q6_K y la tabla PLE a Q8_0. Sobre esta base se añade una cabeza drafter DFlash 2 (z-lab, `RadixArk/Qwen4-35B-A3B-Dflash2`) de 0,74 GiB para decodificación especulativa, y se conserva la cabeza MTP propia del checkpoint como drafter alternativo. La conversión completa tarda 527 segundos con 8 workers; la unión del drafter, 2,5 segundos.

## Capacidades

- Generación de texto, razonamiento y chat multi-turno con contexto de hasta 262.144 tokens.
- Generación de código y salida estructurada (JSON), donde el drafter DFlash 2 alcanza 1.020 tok/s.
- Visión: torre de visión dinámica con proyector integrado en el contenedor.
- Especialización en ciberseguridad y red team (ajuste fino Cyber-Frost).
- Decodificación especulativa con dos drafters intercambiables (DFlash 2 y MTP).
- Recuperación exacta de información en prompts largos (needle retrieval verificado en mitad de prompt).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis de seguridad y red team: el ajuste fino Cyber-Frost está orientado a tareas ofensivas y defensivas, y el contexto de 262.144 tokens permite cargar logs completos o informes de auditoría en una sola sesión.
- Generación de salida estructurada en producción: con 1.020 tok/s en JSON y una aceptación del drafter del 81-89 %, es adecuado para pipelines que emiten objetos JSON validables a alta velocidad.
- Asistencia de código en IDE: 636 tok/s en decodificación de código permiten completado interactivo con contexto de repositorio largo.
- Procesamiento de documentos extensos con visión: la torre de visión y el contexto largo permiten analizar PDFs escaneados o capturas junto a texto de referencia.
- Atención al cliente automatizada: ocho sesiones concurrentes de 262.144 tokens con KV elástico (0,6 GiB en reposo) hacen viable mantener conversaciones largas con coste de memoria bajo.
- Despliegue en estación de trabajo única: al caber en una RTX 5090, permite prototipar y servir localmente sin acceso a clústeres B300.
- Evaluación de modelos y red teaming de LLM: la fidelidad medida frente al base (KLD 0.262) permite comparar comportamientos de seguridad en un entorno controlado.

## Benchmarks y rendimiento

Decodificación en RTX 5090, un solo stream (tok/s):

| Clase de prompt | DFlash 2 | MTP | Delta |
|---|---:|---:|---:|
| Prosa | 397 | 408 | — |
| Estructurado (JSON) | 1.020 | 680 | +50 % |
| Código | 636 | 531 | +20 % |
| Chat de prosa | 437 | 424 | — |
| 8 concurrentes (agregado) | 938 | 956 | — |

Aceptación del drafter: DFlash 2, 81-89 % a 5,6-6,2 tokens/ventana en salida estructurada; MTP, 64-71 % a 3,2-3,8.

Rendimiento por hardware (tok/s, decodificación single stream prosa/estructurado/código/chat; agregado 8 concurrentes):

| Hardware | Prosa | Estructurado | Código | Chat | Agregado |
|---|---:|---:|---:|---:|---:|
| 1× RTX 5090 32 GB | 397 | 1.020 | 636 | 437 | 938 |
| 3 GPU (5090 + 2× 5060 Ti, MTP) | 196 | 324 | 257 | 208 | 514 |
| 1× RTX 5060 Ti 16 GB | 153 | 362 | 237 | 155 | 327 |
| 2× RTX 5060 Ti 16 GB | 87 | 111 | 87 | 79 | 111 |

Prefill en 5090: 17.184 tok/s sobre un prompt de 126.062 tokens (7,4 s hasta el primer token).

Carga y memoria:

| | 5090 | 1× 5060 Ti | 2× 5060 Ti | Split 3 GPU |
|---|---|---|---|---|
| Tiempo de carga | 64 s | 50 s | 40 s | 60 s |
| VRAM | 18,9 GiB | 12,6 GiB | 4,8 + 1,8 GiB | 11,3 + 4,3 + 4,8 GiB |
| RAM host | 0,5 GiB | 6,8 GiB | 14,4 GiB | 8,1 GiB |

Fidelidad frente al base (wikitext-2, 8 × 512 tokens, 4.088 filas): KLD media/mediana/p99 de 0.262/0.110/2.199; 83,7 % de tokens top-1 idénticos; perplejidad 15.381 (base) frente a 14.210 (este modelo), una mejora del 7,6 %.

## Requisitos de hardware

- VRAM: 18,9 GiB en RTX 5090 (todo en tarjeta); 12,6 GiB en una 5060 Ti con expertos en RAM host; 4,8 + 1,8 GiB en dos 5060 Ti.
- GPU recomendadas: RTX 5090 32 GB para rendimiento completo; RTX 5060 Ti 16 GB para despliegue de menor coste con expertos en host.
- Solo admite GPUs con compute capability 12.0 (Blackwell); las tarjetas sm_89/sm_86 son rechazadas por el motor.
- Cabe en GPU consumer: sí, en RTX 5090 y RTX 5060 Ti.
- Despliegue: exclusivamente mediante el motor Basalt (versión ≥ `95ff7677`, compilado con `-DCMAKE_CUDA_ARCHITECTURES=120`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Comando de servicio: `basalt serve --model CyberZorro-35B-A3B-NVFP4.basalt --gpu 0 --max-context 262144 --kv int8 --max-running 8`.
- Latencia: 7,4 s TTFT con prompt de 126.062 tokens; throughput agregado de hasta 938 tok/s con 8 sesiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CyberZorro-35B-A3B-NVFP4 | 35B totales / 3B activos | 262.144 | apache-2.0 | Hugging Face, motor Basalt |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 (base) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, requiere vLLM/SGLang y 2-4 B300 |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

La diferencia clave frente al checkpoint de Blackfrost AI es el contenedor y el hardware objetivo: mismos pesos, pero ejecutables en una sola GPU consumer en lugar de un clúster de centro de datos. Frente al Qwen4-35B-A3B original, Cyber-Frost introduce un desplazamiento de distribución orientado a ciberseguridad, con perplejidad ligeramente mejor en wikitext-2.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: es un ajuste fino de dominio (ciberseguridad) con divergencia real respecto al base (p99 de KLD 2.199), por lo que el comportamiento en dominios generales puede desviarse.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del ajuste Cyber-Frost.
- Dependencia total del motor Basalt: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Restricción de hardware: solo GPUs Blackwell (compute capability 12.0); las tarjetas anteriores son rechazadas.
- En configuraciones multi-GPU con enlaces PCIe x4 el rendimiento se reduce a la mitad; dos 5060 Ti son más lentas que una sola.
- El uso en red team conlleva responsabilidad legal y ética; no se documentan salvaguardas específicas en la información disponible.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4
- Modelo base (ajuste fino): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga/basalt
- Perfil de Zosma AI: https://huggingface.co/zosmaai
