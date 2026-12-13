# RTorney/Qwen4-35B-A3B-Tarkh-v2

## Resumen

Qwen4-35B-A3B-Tarkh-v2 es una cuantización agresiva del modelo base Qwen/Qwen4-35B-A3B, un transformer disperso de tipo Mixture-of-Experts con 35.040 millones de parámetros totales, distribuidos en 256 expertos y 40 capas. El autor, RTorney, publica esta versión bajo el formato propietario `.tarkh` (versión TARKH001), diseñado específicamente para inferencia en dispositivos con recursos limitados: teléfonos Android, iOS, Raspberry Pi 5 y equipos x86-64 sin GPU dedicada. El objetivo declarado es llevar un modelo de clase frontera a un entorno local con un peso principal de 8,79 GiB.

La propuesta técnica se apoya en una cuantización por rol de tensor: los expertos MoE se comprimen a 2 bits vectoriales (TVQ2) con ajuste PV-Tuning, las capas de atención y los expertos compartidos a 2,5 bits (TVQ2.5), el `lm_head` a 3 bits (TVQ3) y los embeddings a INT8. Los routers, RMSNorms y sesgos se mantienen en BF16/FP32. El autor afirma que no se poda ningún experto (0 % de poda) y que el modelo conserva las 256 rutas de expertos intactas.

El modelo se distribuye junto a un sidecar de embeddings por capa (`qwen4_ple.tarkh`, 5,07 GiB) y un drafter de decodificación especulativa (`DF2P v2`, 144 MiB). La licencia es Apache 2.0 y el repositorio ocupa 15,0 GB. Es relevante ahora porque demuestra una vía para ejecutar un MoE de 35B en hardware móvil con pérdida de calidad declarada moderada, aunque las cifras de rendimiento proceden exclusivamente de la documentación del autor y no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos, 40 capas), con componentes DeltaNet/SSM en atención |
| Parametros totales | 35,04B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ2 (expertos, 2 bits), TVQ2.5 (atención y expertos compartidos), TVQ3 (lm_head), INT8 (embeddings), BF16/FP32 (routers, normas, sesgos) |
| Idiomas soportados | no disponible (la model card menciona calibración multilingüe y pruebas en inglés, francés, chino y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001), sidecar `.tarkh` para PLE, `.pack` para el drafter, GGUF para el proyector de visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos repartidos en 40 capas, e incorpora módulos DeltaNet/SSM junto a la atención clásica, según se desprende de la tabla de cuantización por componente. La versión Tarkh-v2 no reentrena el modelo: aplica una cuantización por rol sobre los pesos del base, con TVQ (vector trellis quantization) y PV-Tuning en los expertos. El autor indica que los routers, RMSNorms, Conv1D y sesgos se conservan en BF16/FP32 para no degradar el gating.

El pipeline de publicación incluye un drafter de decodificación especulativa de 5 capas (`DF2P v2`) entrenado con QAT y un vocabulario híbrido BPE con lista corta multilingüe de 24K entradas. También se menciona el uso de la técnica de escalado de router `token_alpha` descrita en el paper "Watch Your Norms" (EMNLP 2026, Eq. 4) y la preservación de normas en el drafter. No se detalla el número de tokens de entrenamiento del modelo base ni la composición del dataset, y no se confirma si hubo RLHF o DPO en el base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Tool calling y function calling: la model card reporta una suite de 16 tareas con esquemas tipados, JSON anidado, llamadas paralelas y trampas de abstención.
- Soporte multilingüe en tool calling: inglés, francés, chino y japonés evaluados explícitamente.
- Decodificación especulativa integrada mediante el drafter `DF2P v2`, con verificación declarada como 100 % sin pérdida.
- Capacidad de visión opcional mediante el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (ViT de 27 capas, 586 MiB), verificado según el autor en Galaxy S24 Ultra y Raspberry Pi 5.
- Ejecución en ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2), Android, iOS y Raspberry Pi 5.
- Gestión automática de memoria mediante el "Quanta Hot-Expert RAM Pool" en dispositivos de 8–12 GB, con expertos calientes fijados en RAM y acceso `pread` a expertos fríos.
- No se documenta modo de razonamiento explícito (thinking mode) ni capacidades de audio.

## Casos de uso

- Asistente local en Android e iOS: el formato `.tarkh` y el motor C++20 permiten ejecutar el modelo en teléfonos de gama alta sin GPU dedicada, usando el pool de expertos calientes para mantener la latencia en dispositivos de 8–12 GB.
- Automatización de agentes con tool calling en producción: la suite de 16 tareas con abstención y JSON estricto sugiere uso en pipelines donde el modelo debe decidir cuándo invocar una herramienta y cuándo no, con validación de esquema.
- Procesamiento en el borde (edge computing) con Raspberry Pi 5: el autor declara soporte para modelos de 8 y 16 GB, lo que habilita asistentes locales en entornos sin conectividad o con requisitos de privacidad.
- Atención al cliente multilingüe: las pruebas en inglés, francés, chino y japonés con plantilla nativa de Hugging Face permiten desplegar conversaciones multi-turno en varios idiomas, aunque la longitud de contexto no está documentada.
- Generación de código asistida en IDE local: el modelo base Qwen4 está orientado a código y la cuantización conserva el `lm_head` en TVQ3 con logits "0-ULP", lo que reduce el riesgo de tokens corruptos en la salida.
- Visión por computador en dispositivo: con el proyector ViT opcional, se puede hacer descripción de imágenes o extracción de información de documentos en un teléfono, sin enviar datos a la nube.
- Despliegue en estaciones de trabajo x86-64 sin GPU: el soporte AVX2 y el motor Tarkh permiten servir el modelo en CPU con un peso principal de 8,79 GiB más el sidecar de 5,07 GiB.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor; no hay evaluaciones independientes.

| Métrica | Tarkh v2.0 (8,79 GiB) |
|---|---|
| Divergencia KL forward vs BF16 | 0,2769 (agéntico 0,156; estructurado 0,138; STEM 0,177; código 0,188) |
| Acuerdo top-1 exacto | 82,28 % (agéntico 88,0 %; estructurado 88,6 %; STEM 87,1 %; código 85,8 %) |
| Acuerdo top-5 | 97,32 % (agéntico 99,4 %; estructurado 99,4 %; STEM 99,1 %; código 98,6 %) |
| Tasa de volteo de alta confianza | 1,875 % (estructurado 0,19 %; agéntico 0,36 %) |
| Perplejidad 6 dominios (BF16 → Tarkh v2) | 3,405 → 3,531 (+3,71 %; código +1,89 %; multilingüe +3,06 %) |

Suite de tool calling multilingüe (16 tareas, temperatura 0,0):

| Variante | Tamaño | Tasa de acierto | JSON válido | Nombre de herramienta | Argumentos exactos | Abstención |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B Tarkh v2.0 | 8,79 GiB (+5,07 GiB PLE) | 15/16 (93,8 %) | 92,3 % | 92,3 % | 92,3 % | 100,0 % |
| Unsloth UD-IQ2_XXS | 21,79 GiB | 15/16 (93,8 %) | 100,0 % | 100,0 % | 92,3 % | 100,0 % |
| Unsloth UD-Q4_K_M | 32,77 GiB | 16/16 (100,0 %) | 100,0 % | 100,0 % | 100,0 % | 100,0 % |

El autor menciona además que un experimento de 1 bit (`Qwen4-S`, 7,52 GiB) redujo GSM8K del 73,0 % al 10,0 % y fue descartado. No se publican resultados de MMLU, HumanEval ni GSM8K para la versión final en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8,79 GiB para el peso principal más 5,07 GiB del sidecar PLE; en total, aproximadamente 13,9 GiB si ambos residen en memoria. El pool de expertos calientes permite operar en dispositivos de 8–12 GB con acceso a expertos fríos vía `pread`.
- GPU recomendadas: no se especifican GPU dedicadas; el diseño apunta a CPU ARM64 y x86-64. El proyector de visión se verificó en Galaxy S24 Ultra y Raspberry Pi 5.
- Cabe en GPU de consumo: no se documenta soporte CUDA ni ROCm; el motor Tarkh es C++20 orientado a CPU.
- Opciones de despliegue: motor Tarkh v2.0 (C++20), app Android, app iOS (beta), compañero de escritorio en Rust (CLI anunciada pero no disponible). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor cita decodificación especulativa con drafter `DF2P v2` y verificación sin pérdida, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-v2 | 35,04B (MoE) | no disponible | TVQ2/2.5/3, INT8 | Apache 2.0 | Hugging Face, formato `.tarkh` |
| Qwen4-35B-A3B (base) | 35,04B (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ2_XXS (Qwen4-35B-A3B) | 35,04B (MoE) | no disponible | GGUF IQ2_XXS, 21,79 GiB | Apache 2.0 | Hugging Face |
| Unsloth UD-Q4_K_M (Qwen4-35B-A3B) | 35,04B (MoE) | no disponible | GGUF Q4_K_M, 32,77 GiB | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de calidad y tool calling proceden únicamente del autor; no hay evaluación independiente que las confirme.
- El formato `.tarkh` es propietario y requiere el motor Tarkh v2.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- La cuantización a 2 bits en los expertos introduce una degradación medible: perplejidad +3,71 % y acuerdo top-1 del 82,28 % frente a BF16.
- El modelo requiere el sidecar PLE de 5,07 GiB para funcionar; el consumo real de memoria supera el peso principal.
- No se documenta la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- No se detallan los idiomas soportados oficialmente; las pruebas multilingües son limitadas a cuatro idiomas.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos del modelo base no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el motor Tarkh y el formato `.tarkh` tienen su propia licencia y condiciones que deben verificarse por separado.
- El drafter de decodificación especulativa y el proyector de visión son componentes opcionales con verificación declarada por el autor, no auditada externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Tarkh v2.0: https://github.com/RubenTorney/tarkh
- Documentación de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Protocolo de benchmarks: https://github.com/RubenTorney/tarkh/blob/main/benchmarks/QUALITY-PROTOCOL.md
- Modelo alternativo recomendado para 8 GB: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-v2
