# Val198765/qwen4-35b-a3b-inf2-w4

## Resumen

Val198765/qwen4-35b-a3b-inf2-w4 es un checkpoint derivado empaquetado en formato personalizado del modelo Qwen4-35B-A3B (propiedad del equipo Qwen / Alibaba Cloud, licencia Apache-2.0). Lo publica el usuario Val198765 como artefacto experimental de investigación: no es un checkpoint estándar de Transformers ni de vLLM y no puede cargarse con `AutoModelForCausalLM`, sino que requiere el cargador y los kernels propios del repositorio del proyecto.

El modelo base Qwen4-35B-A3B sigue una arquitectura de mezcla de expertos (MoE, por las etiquetas `qwen4_moe` y la nomenclatura A3B, que sugiere unos 3.000 millones de parámetros activos sobre 35.000 millones totales; sin confirmación oficial en la información disponible). Este derivado redistribuye únicamente el núcleo empaquetado para dispositivo, con un total de 21,05 GB en el formato `qwen4_w4_g64_inf2_fp8dense_hybrid_chunk_major`.

Su relevancia es acotada pero real para quien investiga cuantización agresiva a 4 bits con layout chunk-major y kernels propios: sirve como banco de pruebas de un pipeline de empaquetado W4/FP8 híbrido. No obstante, el propio autor advierte de que la evaluación de calidad y la paridad de inferencia con pesos reales están pendientes o deben verificarse en el repositorio, por lo que no es apto para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B; el repositorio no documenta el detalle interno (router, expertos compartidos, tensores GDN/QSA) |
| Parametros totales | 35.000 millones (según nomenclatura 35b; cifra no verificada en la información disponible) |
| Parametros activos | 3.000 millones aprox. (según nomenclatura a3b; cifra no verificada en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Híbrida: `W4_G64_HYBRID_FP8E4M3_SYM_BF16` en el contenedor; `lm_head` y atención densa en `W4_G64_FP8E4M3_SYM_BF16`; expertos enrutados en `W4_G64_SYM_BF16`; tensores sensibles (router, norms, experto compartido, HC, proyecciones PLE, tensores pequeños GDN/QSA) retenidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con preservación obligatoria de LICENSE y NOTICE al redistribuir) |
| Formato de pesos | Contenedor propietario `qwen4_w4_g64_inf2_fp8dense_hybrid_chunk_major` con ficheros `*.packed.u8`, `*.meta.bf16` y `*.bf16`; tabla autoritativa en `manifest.json`. No es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El paquete procede de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y unos 3.000 millones activos según la nomenclatura del identificador. Los tags y el contenido del `manifest.json` citado en la model card mencionan componentes de router, experto compartido, tensores GDN/QSA, proyecciones PLE, cabecera HC, un codificador de visión, una cabecera MTP (predicción multi-token) y una tabla n-gram/engram de 20.000 millones, lo que indica una arquitectura híbrida con atención y mecanismos de estado recurrente, aunque la model card no detalla la proporción ni el número de capas.

El entrenamiento del modelo base no se describe en la información disponible: no hay datos sobre tokens de entrenamiento, composición del corpus ni uso de RLHF o DPO. Respecto al empaquetado, el proceso `pack_qwen4_w4.py` produce un layout chunk-major con cuantización W4 de grupo 64 combinada con FP8 E4M3 simétrico y escalas BF16, manteniendo en BF16 los tensores sensibles a la precisión. El codificador de visión, la cabecera MTP y la tabla n-gram/engram no forman parte de este núcleo empaquetado y se distribuyen como artefactos separados en los repositorios compañeros.

## Capacidades

- Generación de texto a partir del modelo base Qwen4-35B-A3B, que no está documentada en detalle en la información disponible.
- Razonamiento multi-paso y mezcla de expertos por ruteado, inferido de la arquitectura MoE; sin datos cuantitativos de calidad.
- Decodificación especulativa mediante cabecera MTP, disponible como repositorio compañero separado (`Val198765/qwen4-35b-a3b-inf2-mtp`), no incluida en este paquete.
- Recuperación aumentada mediante tabla n-gram/engram de 20.000 millones, disponible como repositorio compañero separado (`Val198765/qwen4-35b-a3b-inf2-engram-q4`).
- Soporte de visión teóricamente presente en el modelo base (el codificador de visión se menciona en la model card), pero no incluido en el núcleo empaquetado.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y uso agéntico: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Investigación en cuantización W4/FP8: el checkpoint sirve para validar la precisión numérica del kernel frente a los pesos deszidratados y medir relL2 de álgebra de kernel, un paso previo habitual antes de adoptar esquemas de cuantización en producción.
- Desarrollo de kernels propios: los ficheros `*.packed.u8` con layout chunk-major permiten probar rutas de inferencia personalizadas fuera de vLLM y Transformers, con el `manifest.json` como fuente de verdad para despachar dtypes por tensor.
- Banco de pruebas de pipelines de empaquetado: comparar distintos parámetros de agrupamiento (por ejemplo, grupo 64 frente a otros) sobre el mismo modelo base sin necesidad de redistribuir el checkpoint original en BF16.
- Evaluación de decodificación especulativa: combinado con el repositorio compañero de cabecera MTP, permite medir el impacto de la decodificación especulativa sobre un modelo MoE cuantizado a 4 bits, siempre dentro de un entorno controlado de laboratorio.
- Estudio de impacto de la tabla engram en la memoria de host: el repositorio compañero `inf2-engram-q4` aísla el coste de la tabla de 20.000 millones de n-gramas, útil para modelar requisitos de memoria host en despliegues de recuperación aumentada.
- Reproducción de experimentos académicos: la licencia Apache-2.0 y la disponibilidad del packer en GitHub permiten reproducir el flujo completo de empaquetado y las comprobaciones de paridad, un requisito habitual en trabajos publicados sobre cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente de que la calidad del modelo y la paridad de inferencia con pesos reales están pendientes o deben comprobarse en el repositorio del proyecto, y que la precisión del kernel (relL2 frente a pesos deszidratados) no implica calidad del modelo.

## Requisitos de hardware

- VRAM estimada: el núcleo empaquetado ocupa 21,05 GB en disco; con activaciones, KV cache y componentes no incluidos (codificador de visión, cabecera MTP, tabla engram en host) se necesita más memoria que la citada. No se ha publicado la cifra exacta en la información disponible.
- GPU recomendadas: no disponible de forma específica. Por tamaño del paquete, una GPU con 24 GB o más (RTX 3090/4090, L40S) sería el mínimo probable, y A100/H100 con 40-80 GB lo más seguro para incluir activaciones y contexto prolongado.
- Cabe en consumer GPU: previsiblemente en RTX 3090/4090 de 24 GB con margen reducido, condicionado a que el loader personalizado y el KV cache quepan; sin confirmación en la información disponible.
- Opciones de despliegue: excluidas vLLM, TGI y transformers estándar. Requiere el loader y los kernels del repositorio https://github.com/Val198765/qwen4-inf2-bench; no se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Val198765/qwen4-35b-a3b-inf2-w4 | 35B totales / 3B activos aprox. | no disponible | Contenedor empaquetado propietario W4/FP8 | Apache-2.0 | HF, 21,1 GB, 70 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos aprox. | no disponible | Checkpoint estándar del autor | Apache-2.0 | HF, modelo base citado |
| Val198765/qwen4-35b-a3b-inf2-mtp | Cabecera MTP compañera | no aplica | Artefacto separado | Apache-2.0 | HF, repositorio compañero |
| Val198765/qwen4-35b-a3b-inf2-engram-q4 | Tabla n-gram/engram 20B | no aplica | Cuantización Q4 en host | Apache-2.0 | HF, repositorio compañero |

No se dispone de otros derivados cuantizados a W4 de Qwen4-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: la model card califica el repositorio como experimental/research y advierte de que la evaluación de calidad y la paridad de inferencia real están pendientes de verificación.
- Incompatible con cargadores estándar: no puede abrirse con `AutoModelForCausalLM`, vLLM ni TGI; hacerlo provocará errores o resultados incorrectos.
- Dependencia de kernels personalizados: el rendimiento y la corrección dependen de los kernels del repositorio externo, no del paquete en HF; sin ellos el checkpoint no es ejecutable.
- Componentes ausentes: el codificador de visión, la cabecera MTP y la tabla n-gram/engram de 20B no están en este repositorio y hay que añadirlos desde repositorios compañeros para reproducir el modelo completo.
- Sin datos de idiomas, contexto ni benchmarks: no disponibles, lo que impide estimar su idoneidad para tareas concretas sin evaluar previamente.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; debe asumirse el comportamiento del modelo base Qwen4-35B-A3B sin cuantificación y validar antes de uso público.
- Sin garantía de calidad por precisión del kernel: la model card insiste en que la cercanía algebraica de la cuantización a los pesos deszidratados no equivale a calidad del modelo.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar LICENSE y NOTICE del modelo base y a atribuir al equipo Qwen / Alibaba Cloud.
- Distribución del modelo base: el repositorio distribuye solo el núcleo empaquetado; no redistribuye el checkpoint BF16 original.
- Bajo adoption: 70 descargas y 0 likes en la fecha de la consulta, con fecha de creación 2026-12-26, lo que subraya su carácter incipiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-w4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código, packer y loader: https://github.com/Val198765/qwen4-inf2-bench
- Cabecera MTP compañera: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-mtp
- Tabla n-gram/engram Q4 compañera: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-engram-q4
