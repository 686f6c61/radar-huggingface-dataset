# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es una cuantización BCQ v3.0 del modelo multimodal Qwen/Qwen4-35B-A3B realizada por Trecto. No se distribuye en GGUF estándar, sino en el formato nativo BCQ v3.0, que solo se ejecuta en el runtime PreonStar (p36) del mismo autor. Está optimizada específicamente para la GPU AMD BC-250 de 16 GB, donde el modelo queda residente en 11,80 GiB de VRAM.

El modelo base es una arquitectura MoE de 35B parámetros totales y 3B activos (según la nomenclatura del repositorio base). La cuantización incluye una optimización de la cabeza de salida (`lm_head`) por frecuencia de predicción: las filas "calientes" mantienen precisión `q8r` y las "frías" pasan a `nf4b`, lo que reduce el peso de la cabeza sin degradar sustancialmente la distribución de probabilidad.

Es relevante porque demuestra una vía para ejecutar modelos MoE de 35B con contexto de hasta 128K en hardware de gama baja con 16 GB de memoria unificada, con velocidades de decodificación de 94-144 tokens/s y soporte de visión mediante un proyector BCQ opcional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; formato BCQ v3.0 con cabeza de salida por frecuencia |
| Parámetros totales | 20.480.458.752 (metadatos Hub); nomenclatura del base: 35B |
| Parámetros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | ~128K seguro / ~192K máximo con Q8/Q4; ~180K seguro con Q4/Q4 (MTP off); 64K verificado |
| Tipos de cuantización | BCQ v3.0: `q8r` (filas calientes del `lm_head`), `nf4b` (filas frías); KV cache `q8_0`/`q4_0`; PLE opcional `q8_0` |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe (tag de la model card); metadatos Hub: en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 nativo (safetensors por capas en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`); no es GGUF |
| Tamaño del repositorio | 62,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es una arquitectura MoE con 3B parámetros activos. La versión BCQ conserva byte a byte los expertos, el trunk, la cabeza MTP y la tabla PLE de la versión v2.0; el único cambio en v3.0 es el `lm_head`: de sus 248.320 filas, 72.700 (29,3 %) permanecen en `q8r` bit-identical a v2.0 —cubriendo el 99,5 % de la masa de probabilidad del profesor en eval6 (inglés y código) y otro 99,5 % en un conjunto de calibración de Wikipedia en 20 idiomas—, mientras que 175.620 filas pasan a `nf4b` (niveles NF4, una escala f16 por 128 pesos y búsqueda de recorte por grupo). Un tensor `lm_head_perm` (U32, 0,95 MiB) mapea cada fila almacenada a su token id.

La cuantización se evaluó contra un profesor BF16 con KL y acuerdo top-1/top-5. El runtime añade cuantización de KV (`q8_0` K / `q4_0` V) que penaliza ~0,0036 KL sin cambiar significativamente top-1 (92,81 frente a 92,99 %) ni top-5 (99,75 % en ambos). El modelo soporta decodificación especulativa MTP (`--mtp-draft 5 --mtp-margin 1.0`) y decodificación con visión mediante un proyector mmproj BCQ (`q6r` de 338 MiB o `q8r` de 444 MiB).

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino, portugués, español, japonés, coreano, ruso, árabe y multilingüe.
- Razonamiento y matemáticas (eval6 incluye dominio math).
- Generación de código y tareas agénticas (eval6 incluye dominio agentic_code).
- Tool calling / function calling (eval6 incluye dominio tools).
- Capacidades de imagen a texto mediante el proyector de visión BCQ opcional (`mmproj`, formatos `q6r` y `q8r`) o GGUF.
- Decodificación especulativa MTP para acelerar la generación.
- Contexto extendido de hasta ~128K tokens con KV cuantizado.
- Formato de pesos optimizado para memoria unificada de 16 GB (AMD BC-250).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta ~128K tokens de contexto, lo que permite mantener historial de sesión y documentación de producto en la misma ventana sin truncamiento.
- Generación de código en producción: con soporte de tool calling y decodificación a 94-144 t/s, puede integrarse en pipelines de asistencia de código en entornos con GPUs de 16 GB.
- Agentes autónomos multi-paso: el dominio agentic_code del eval6 valida el comportamiento en tareas de varios pasos con herramientas, adecuado para flujos de automatización.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el proyector de visión permiten extraer información de capturas, diagramas o formularios junto con texto.
- Asistencia matemática y resolución de problemas: el dominio math del eval6 muestra KL de 0,0665 y top-1 de 94,75 %, adecuado para tutoría o verificación numérica.
- Despliegue en hardware económico: con 11,80 GiB residentes en una AMD BC-250 de 16 GB mediante PreonStar y Vulkan, permite servir un MoE de 35B en equipos de bajo coste.
- Traducción y procesamiento multilingüe: el modelo cubre ocho idiomas, útil para normalización y resumen de contenidos multilingües.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno del asistente, profesor BF16, top-4096, runtime p36 con KV `q8_0`/`q4_0`):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,444 | 0,0306 | 96,85 % | 99,96 % |
| agentic_code | 10.013 | 2,382 | 2,427 | 0,0587 | 92,41 % | 99,60 % |
| math | 14.916 | 1,846 | 1,840 | 0,0665 | 94,75 % | 99,83 % |
| chat | 17.080 | 3,048 | 3,082 | 0,0797 | 90,06 % | 99,71 % |
| Todos los tokens del asistente | 47.398 | 2,268 | 2,285 | 0,0655 | 92,81 % | 99,75 % |

Evaluador torch (sin cuantización KV del runtime, medido en v2.0):

| Dominio | tools | agentic_code | math | chat | Todos | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| KL torch | 0,0292 | 0,0509 | 0,0634 | 0,0774 | 0,0619 | 92,99 % | 99,75 % |

Velocidad en AMD BC-250 (15,34 GiB UMA, 2K de contexto):

| Configuración | Decode |
|---|---:|
| MTP off | 94,1–95,7 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 141–147 t/s |

Métricas de contexto: 64K verificado con memoria mínima disponible de 1.305 MiB y buffers de contexto de 917 MiB; 192K no reverificado en esta versión. A 8K (v2.0): 88,5–89,3 t/s con MTP off y ~111–115 t/s con MTP on.

## Requisitos de hardware

- VRAM estimada: 11,80 GiB residentes en el pack principal; PLE `q8_0` opcional suma 20,27 GiB de mmap en host.
- GPU objetivo: AMD BC-250 con 16 GB de memoria unificada; decodificación verificada con Vulkan.
- No cabe en GPUs consumer convencionales (RTX 4090 de 24 GB podría, pero el formato BCQ solo se ejecuta en PreonStar, no en llama.cpp ni vLLM).
- Despliegue: exclusivamente mediante PreonStar (`p36-server`) con Vulkan; commit mínimo `4882b3d` (tag `bcq-v3.0`).
- Proyector de visión: `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) o `q8r` (444 MiB); también existe mmproj GGUF.
- Latencia y throughput: 94,2 t/s (MTP off) y 143,6 t/s (MTP on) a 2K en BC-250; variación entre ejecuciones de ±1-2 % (MTP off) y mayor con MTP on por no ser QSA determinista por encima de 2K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen4-35B-A3B-BCQ | 20,48B (metadatos) | ~128K seguro / ~192K máx | apache-2.0 | Hugging Face, solo PreonStar |

No se dispone de datos de benchmarks de terceros para comparar con otros modelos de la misma categoría; los únicos datos cuantitativos son los del eval6 interno frente al profesor BF16.

## Limitaciones y advertencias

- Formato propietario BCQ v3.0: solo funciona en PreonStar (p36); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Requiere GPU AMD BC-250 o hardware con soporte Vulkan y 16 GB de memoria; la ventana de contexto segura depende del nivel de cuantización de KV elegido.
- La cuantización `nf4b` de las filas frías del `lm_head` introduce ruido en la cola de la distribución; KL máximo observado de 0,0797 en el dominio chat.
- Riesgo de alucinación inherente a modelos de 35B; los benchmarks top-5 están saturados (99,6-99,96 %) y no discriminan entre versiones.
- Los números de MTP on son indicativos y no deterministas por encima de 2K de contexto (QSA no determinista).
- Licencia apache-2.0 declarada, pero el uso comercial requiere evaluar el runtime PreonStar y las restricciones del modelo base Qwen4-35B-A3B.
- Idiomas: la model card declara 8 idiomas, pero los metadatos del Hub solo listan en y zh; el rendimiento fuera de inglés/código está calibrado con un conjunto de Wikipedia de 20 idiomas, no con benchmarks de tareas.
- 192K de contexto no reverificado en la versión v3.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
