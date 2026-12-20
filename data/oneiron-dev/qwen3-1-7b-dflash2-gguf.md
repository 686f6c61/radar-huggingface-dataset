# oneiron-dev/Qwen3-1.7B-DFlash2-GGUF

## Resumen

Qwen3-1.7B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, publicado por oneiron-dev en formato GGUF y pensado para acelerar la inferencia de Qwen/Qwen3-1.7B en llama.cpp. No es un modelo generativo independiente: se carga como draft junto al modelo objetivo y propone tokens que el modelo grande verifica en paralelo, manteniendo la distribución de salida exacta del objetivo. La versión v2 introduce cabezales de borrador con vocabulario reducido (`d2t`, 65 536 tokens) cuantizados en Q4_0, lo que reduce el tamaño del archivo y el coste de verificación.

Según las mediciones del autor en una RTX 4090, la variante `q4mix-d2t64k-hQ4_0` alcanza 667,61 tok/s en decodificación greedy de un solo usuario, frente a 434,11 tok/s del Qwen3-1.7B-Q4_K_M sin borrador (1,538x) y 644,44 tok/s de la v1 con vocabulario completo en Q8_0 (1,036x). El pico de VRAM medido es de 2648 MiB. El repo ocupa 1,4 GB y los pesos registrados en el Hub suman 304.894.976 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (draft-dflash2) para Qwen3-1.7B; arquitectura interna no detallada en la información disponible |
| Parametros totales | 304.894.976 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio del borrador; el ejemplo de ejecución usa `-c 4096` |
| Tipos de cuantizacion | Q4_0-mix (cuerpo) con cabezal d2t Q4_0; Q4_0 con cabezal d2t Q4_0; Q8_0 con vocabulario completo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa diseñado para emparejarse con Qwen/Qwen3-1.7B (relación `drafter` respecto al modelo base). En la decodificación especulativa, el borrador genera una ráfaga de tokens candidatos y el modelo objetivo los verifica en un solo paso; el resultado mantiene la distribución exacta del objetivo, por lo que no hay degradación de calidad. La integración se hace mediante `--spec-type draft-dflash2` en llama.cpp, sin parches ni cambios en el cliente.

La innovación de la v2 es el cabezal `d2t` ("VocaTrim") de 65 536 tokens cuantizado en Q4_0, que sustituye al vocabulario completo del modelo base. Los tokens fuera de la tabla reducida se resuelven por verificación del objetivo. Se ofrecen tres variantes: `q4mix-d2t64k-hQ4_0` (297.113.888 bytes, la más rápida), `Q4_0-d2t64k-hQ4_0` (253.761.824 bytes, la más pequeña) y `Q8_0` con vocabulario completo (330.143.968 bytes). No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Aceleración de la inferencia de Qwen3-1.7B mediante decodificación especulativa en llama.cpp.
- Propuesta de borradores de hasta 7 tokens por paso (`--spec-draft-n-max 7`), con longitud de aceptación en vivo de 3,11 a 3,13 tokens en la variante v2.
- Compatibilidad con muestreo greedy y no greedy; el autor documenta `--spec-draft-sampling probabilistic` para T=1.0, top_p=0.95, top_k=20.
- Funciona con KV cache cuantizada (`q8_0`) y `--jinja` en el servidor.
- No es un modelo de chat ni de generación autónoma: no aporta capacidades propias de razonamiento, código o multilingüismo; hereda las del objetivo Qwen3-1.7B.
- No soporta tool calling ni agentes por sí mismo; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia con Qwen3-1.7B: cargar el borrador con `-md` acelera la generación de un solo usuario en un servidor `llama-server`, con ganancias de hasta 1,538x en RTX 4090.
- Extracción estructurada de JSON: la categoría "extraction" del benchmark muestra 1,878x frente al modelo plano, lo que lo hace adecuado para pipelines que convierten texto en JSON con latencia crítica.
- Razonamiento matemático interactivo: en la categoría "math" la aceleración llega a 2,170x, útil en tutores o calculadoras conversacionales donde el usuario espera respuestas rápidas.
- Generación de código asistida: la categoría "coding" rinde 1,627x; encaja en asistentes de autocompletado o revisión de código con Qwen3-1.7B como modelo objetivo.
- Despliegue en GPU de consumo: con 2648 MiB de pico de VRAM, el conjunto objetivo más borrador cabe en tarjetas de 8 GB o superiores, permitiendo servir Qwen3-1.7B acelerado en estaciones de trabajo locales.
- Evaluación de pipelines de decodificación especulativa: el repo ofrece tres variantes con mediciones reproducibles (SHA-256, orden A/B/B/A, 80 prompts de MT-Bench) para comparar configuraciones en un entorno propio.
- Reducción de coste por token en entornos de un solo usuario: al subir el throughput de 434 a 667 tok/s, se reduce el tiempo de GPU por petición en servicios con baja concurrencia.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream, 80 prompts de MT-Bench (greedy, un usuario, `--spec-draft-n-max 7`, KV cache q8_0):

| Configuración | tok/s ponderado | vs plano | vs v1 Q8_0 | Long. aceptación | ms/paso | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | 434,11 | base | — | — | 2,30 | — |
| Q8_0 vocabulario completo (v1) | 644,44 | 1,485x | base | 3,21 | 4,98 | 2552 |
| Q4_0 + d2t-64K Q4_0 (v2 compacto) | 664,40 | 1,531x | 1,031x | 3,11 | 4,68 | 2608 |
| Q4_0-mix + d2t-64K Q4_0 (v2) | 667,61 | 1,538x | 1,036x | 3,13 | 4,68 | 2648 |

Desglose por categoría de la variante v2 (`Q4_0-mix` + `d2t-64K`):

| Categoría | vs plano | Long. aceptación | ms/paso |
|---|---:|---:|---:|
| coding | 1,627x | 3,33 | 4,71 |
| extraction | 1,878x | 3,92 | 4,83 |
| humanities | 1,280x | 2,57 | 4,61 |
| math | 2,170x | 4,56 | 4,84 |
| reasoning | 1,638x | 3,34 | 4,69 |
| roleplay | 1,296x | 2,60 | 4,62 |
| stem | 1,367x | 2,75 | 4,63 |
| writing | 1,449x | 2,93 | 4,65 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo plano 433,61 tok/s; borrador greedy 651,39 tok/s (1,502x, longitud 3,06); borrador probabilístico 620,59 tok/s (1,431x, longitud 2,90). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2648 MiB de pico para el conjunto Qwen3-1.7B-Q4_K_M más el borrador v2 en RTX 4090 con KV cache q8_0 y contexto de 4096.
- GPU recomendadas: RTX 4090 (mediciones del autor); cualquier GPU con al menos 6-8 GB de VRAM debería poder alojar el par objetivo + borrador.
- Cabe en GPU de consumo: sí, en RTX 4090 y, por el pico de VRAM, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-server` con `-md` y `--spec-type draft-dflash2`); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: 4,68 ms/paso y 667,61 tok/s en RTX 4090 con la variante v2; 434,11 tok/s sin borrador.
- Requisito de software: versión de llama.cpp con soporte para `--spec-type draft-dflash2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3-1.7B-DFlash2-GGUF v2 (Q4_0-mix d2t-64K) | 304.894.976 | No disponible (ejemplo con 4096) | 667,61 tok/s (1,538x vs plano) | Apache 2.0 | GGUF en Hugging Face |
| oneiron-dev/Qwen3-1.7B-DFlash2-GGUF v1 (Q8_0 full-vocab) | 304.894.976 | No disponible | 644,44 tok/s (1,485x vs plano) | Apache 2.0 | GGUF en Hugging Face |
| rasyosef/Qwen3-1.7B-DFlash2 | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face (modelo fuente del GGUF) |
| Qwen/Qwen3-1.7B sin borrador (Q4_K_M) | 1.700 millones aprox. | No disponible | 434,11 tok/s | Apache 2.0 | GGUF en unsloth/Qwen3-1.7B-GGUF |

## Limitaciones y advertencias

- Cabezal `d2t` de vocabulario reducido: solo propone tokens dentro de su tabla de 65 536; los tokens raros fuera de la tabla se resuelven por verificación del objetivo, lo que puede reducir la aceleración en textos con vocabulario poco frecuente.
- La ganancia depende de la tarea: en prosa de alta entropía (humanities 1,280x, roleplay 1,296x) el beneficio es menor que en matemáticas (2,170x) o extracción (1,878x).
- Concurrencia alta: el autor advierte de limitaciones en escenarios de alta concurrencia; las mediciones son de un solo usuario.
- Es un modelo borrador, no un modelo generativo: no debe usarse de forma independiente ni como sustituto de Qwen3-1.7B.
- Idioma: la model card declara únicamente inglés; el comportamiento en otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- Requiere una versión de llama.cpp con `--spec-type draft-dflash2`; versiones antiguas no lo soportan.
- Los benchmarks proceden del propio autor y de un único hardware (RTX 4090); no hay validación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Modelo fuente del borrador: https://huggingface.co/rasyosef/Qwen3-1.7B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF del objetivo: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
