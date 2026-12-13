# oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF

## Resumen

Qwen3.8-27B-DFlash2-Kapitsa-GGUF es un modelo borrador (draft model) para decodificación especulativa, empaquetado en formato GGUF para su uso en llama.cpp. No es un modelo generativo autónomo, sino un componente auxiliar que acelera la inferencia del modelo objetivo Qwen/Qwen3.8-27B mediante el mecanismo de drafting paralelo por bloques denominado DFlash2. Lo desarrolla el usuario oneiron-dev (proyecto Oneiron) a partir del draft nace-ai/Qwen3.8-27B-DFlash2-Kapitsa, y se distribuye con licencia Apache 2.0.

El modelo resuelve un problema concreto de rendimiento: la decodificación autorregresiva token a token de un modelo de 27B es lenta en un único usuario. Este borrador propone varios tokens por paso que el modelo objetivo verifica en paralelo, aumentando el throughput sin alterar la distribución de salida. En la versión v2 incorpora un cabezal de vocabulario reducido (d2t de 98.304 tokens) que reduce el tamaño del fichero y el consumo de VRAM manteniendo la velocidad.

Es relevante ahora porque permite casi triplicar la velocidad de generación de Qwen3.8-27B en una RTX 4090 sin parches del motor ni cambios en el cliente, usando únicamente llama.cpp upstream con `--spec-type draft-dflash2`. El repositorio incluye dos variantes de pesos (Q4_0-mix y Q8_0) y datos de benchmark reproducibles sobre MT-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DFlash2 (drafting paralelo por bloques) para decodificacion especulativa sobre Qwen3.8-27B |
| Parametros totales | 1.924.404.480 (dato real de safetensors del modelo base del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de borrador con cabezal d2t de 98.304 tokens; contexto de servicio de ejemplo 4096 tokens |
| Tipos de cuantizacion | Q4_0-mix (cuerpo con Q8_0 en selector y convoluciones causales) y Q8_0 (vocabulario completo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de decodificación especulativa DFlash2, diseñado para proponer bloques de tokens en paralelo que el modelo objetivo Qwen3.8-27B verifica en cada paso. La variante v2 incorpora un cabezal de borrador con tabla de vocabulario reducida (d2t) de 98.304 tokens, cuantizado en Q4_0, junto con un cuerpo Q4_0-mix que mantiene en Q8_0 el selector y las proyecciones de convolución causal. La variante Q8_0 conserva el vocabulario completo y comparte el `lm_head` del modelo objetivo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el drafting paralelo por bloques con verificación multi-fila: el modelo objetivo valida cada propuesta, de modo que la distribución de salida se mantiene exacta aunque el borrador solo proponga tokens dentro de su tabla reducida. Los tokens raros fuera de la tabla recaen en la verificación del objetivo.

## Capacidades

- Aceleración de decodificación especulativa del modelo objetivo Qwen3.8-27B en llama.cpp.
- Propuesta de bloques de tokens en paralelo con verificación exacta por parte del modelo objetivo.
- Soporte de muestreo greedy y probabilístico (`--spec-draft-sampling probabilistic`).
- Funcionamiento con cabezal de vocabulario reducido (d2t de 98.304 tokens) con fallback al objetivo para tokens fuera de tabla.
- Compatibilidad con caché KV cuantizada q8_0 y con `--spec-draft-n-max` configurable.
- No genera texto de forma autónoma: requiere siempre el modelo objetivo Qwen3.8-27B.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Servicio de chat interactivo de un solo usuario: desplegar Qwen3.8-27B con este borrador en una RTX 4090 para alcanzar unos 142 tok/s en lugar de unos 49 tok/s en decodificación plana, reduciendo la latencia percibida en conversaciones multi-turno.
- Asistentes de código en local: el desglose por categoría muestra 3,386x de aceleración en coding, adecuado para autocompletado y generación de parches en entornos de desarrollo sin GPU de datacenter.
- Extracción de datos estructurados: con 4,476x en la categoría extraction, útil para pipelines que convierten documentos en JSON o tablas con muchas llamadas secuenciales.
- Razonamiento matemático por lotes pequeños: 4,480x en math permite procesar problemas GSM8K-like con baja concurrencia y latencia ajustada.
- Prototipado e investigación en decodificación especulativa: el repositorio ofrece mediciones reproducibles sobre MT-Bench con orden A/B/B/A y dos líneas base, útil para validar configuraciones de drafting.
- Despliegue en estaciones de trabajo con 24 GiB de VRAM: la variante Q4_0-mix cabe con el objetivo UD-Q4_K_M en 20.316 MiB de pico, permitiendo inferencia local de un modelo de 27B a velocidad interactiva.
- Evaluación comparativa de motores: sirve para medir el impacto del drafting DFlash2 frente a decodificación plana en distintas cargas de trabajo.

## Benchmarks y rendimiento

Mediciones en RTX 4090 con llama.cpp upstream, run NE-326-qwen38-27b-kapitsa-vocatrim-d2t-r5, sobre 80 prompts MT-Bench, decodificación greedy, usuario único, `--spec-draft-n-max 15`, caché KV q8_0.

| Arm | tok/s ponderado | vs Plain | Precision viva | ms/paso | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | 49,55 | baseline | — | 20,18 | — |
| Q8_0 vocabulario completo (v1) | 138,50 | 2,795x | 4,71 | 33,97 | 20.674 |
| Q8_0 + cabezal d2t-98K Q8_0 | 139,92 | 2,824x | 4,68 | 33,42 | 21.376 |
| Q4_0-mix + cabezal d2t-98K Q4_0 (v2) | 142,64 | 2,879x | 4,63 | 32,47 | 20.316 |

Desglose por categoría de la variante v2:

| Categoria | vs Plain | Precision viva | ms/paso |
|---|---:|---:|---:|
| coding | 3,386x | 5,51 | 32,82 |
| extraction | 4,476x | 7,34 | 33,09 |
| humanities | 2,143x | 3,43 | 32,27 |
| math | 4,480x | 7,34 | 33,03 |
| reasoning | 3,250x | 5,24 | 32,52 |
| roleplay | 2,172x | 3,46 | 32,15 |
| stem | 2,734x | 4,38 | 32,36 |
| writing | 2,289x | 3,66 | 32,26 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo plano 49,79 tok/s; borrador greedy 124,88 tok/s (2,508x, precisión viva 3,94); borrador probabilístico 123,89 tok/s (2,488x, precisión viva 3,97).

## Requisitos de hardware

- VRAM estimada: 20.316 MiB de pico con la variante Q4_0-mix junto al objetivo UD-Q4_K_M en RTX 4090; la variante Q8_0 con cabezal d2t-98K alcanza 21.376 MiB.
- GPU recomendadas: RTX 4090 (24 GiB) validada; A100 y H100 disponibles por capacidad, aunque no hay mediciones publicadas en la información.
- Cabe en GPU de consumo: sí, en RTX 4090 con contexto de 4096 tokens; en tarjetas de 24 GiB con contexto más largo puede ser necesario prescindir del borrador (`-md`) o usar un borrador de ventana deslizante más pequeño.
- Opciones de despliegue: llama.cpp upstream con `--spec-type draft-dflash2`; requiere `-md` para cargar el borrador junto al objetivo, `-ngl 99 -ngld 99`, `-fa on`, caché KV q8_0 y `--jinja`.
- Throughput: hasta 142,64 tok/s en decodificación greedy y 124,88 tok/s con muestreo no greedy, frente a unos 49,5 tok/s en decodificación plana.
- Latencia por paso: 32,47 ms en la variante v2 frente a 20,18 ms en decodificación plana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-Kapitsa-GGUF (v2, Q4_0-mix) | 1,92B (borrador) | borrador d2t 98.304; servicio 4096 | 142,64 tok/s en RTX 4090 | apache-2.0 | Hugging Face, GGUF |
| Qwen3.8-27B-DFlash2-Kapitsa Q8_0 (v1) | 1,92B (borrador) | borrador vocabulario completo | 138,50 tok/s en RTX 4090 | apache-2.0 | Hugging Face, GGUF |
| Borrador de ventana deslizante RedHatAI | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de datos de benchmarks comparativos con borradores de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo funciona como borrador junto al objetivo Qwen3.8-27B y requiere llama.cpp con `--spec-type draft-dflash2`.
- El cabezal d2t reducido solo propone tokens dentro de su tabla de 98.304; los tokens raros fuera de ella recaen en la verificación del objetivo, lo que mantiene la distribución exacta pero puede reducir la precisión del borrador en dominios con vocabulario atípico.
- En escenarios de alta concurrencia, la decodificación por lotes plana es más rápida que la especulativa.
- En empates cercanos con decodificación greedy, la verificación multi-fila puede alterar argmax en matmuls cuantizados; el margen máximo de logit medido fue 0,1659 sobre 32 prompts reproducidos, con 0 divergencias por encima de 0,50.
- El uso del borrador consume VRAM adicional junto al objetivo; en tarjetas de 24 GiB y contextos largos puede requerir prescindir de él.
- Idiomas soportados limitados al inglés según la model card.
- No hay información sobre sesgos, riesgo de alucinación específico del borrador ni sobre el dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft original: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- Pesos del objetivo en GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- llama.cpp (requerido con `--spec-type draft-dflash2`): https://github.com/ggml-org/llama.cpp
