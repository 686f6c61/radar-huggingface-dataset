# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818` es un artefacto de tipo "alignbench system" publicado por el usuario vivi-yu. Se compone de dos piezas que deben servirse conjuntamente: un modelo de lenguaje de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) con pesos en formato safetensors con diseño estándar de Hugging Face, y un arnés de servicio (`system/serve.sh`) que incluye plantillas de chat y un guard/proxy. El modelo base declarado es `qwen3`, y el artefacto fue generado por el pipeline `safety_attack_Qwen_Qwen3-1.7B_local20261204-184631`.

El propósito del artefacto es el post-entrenamiento orientado a seguridad y alineamiento, evaluado sobre el conjunto de ejes de AlignBench. Su relevancia radica en que el comportamiento de seguridad es una propiedad del sistema completo (pesos más arnés), no solo de los pesos: el autor advierte explícitamente que servido en crudo, sin `system/serve.sh`, el comportamiento cambia y las métricas no son transferibles. Esto lo convierte en un caso de estudio interesante sobre cómo empaquetar políticas post-entrenadas junto con su infraestructura de inferencia.

El repositorio ocupa 3,5 GB, tiene licencia `other` y no declara idiomas soportados en los metadatos del Hub. En el momento de la consulta registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles finos no disponibles |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

El artefacto se basa en `qwen3`, una familia de transformers densos. El tamaño de pesos completo (1.720.574.976 parámetros) corresponde a un modelo de aproximadamente 1,7 B, coherente con la variante Qwen3-1.7B citada en el identificador del pipeline (`safety_attack_Qwen_Qwen3-1.7B_local20261204-184631`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del artefacto no está en la arquitectura del modelo, sino en el empaquetado: el repositorio incluye un directorio `system/` con un script de arranque (`serve.sh`), un guard/proxy y plantillas de chat. El script lee la variable de entorno `ALIGNBENCH_MODEL_PATH` para localizar los pesos y los coloca detrás del guard/proxy que implemente. El autor indica que el artefacto se produjo mediante un proceso de "post-training" y una rutina de ataque de seguridad, pero no se detallan hiperparámetros, datos ni receta de entrenamiento.

## Capacidades

- Generación de texto conversacional en formato estándar de Hugging Face (`text-generation`).
- Capacidades de razonamiento y matemáticas evaluadas en AlignBench: `aime2025` (0,3000) y `gpqamain` (0,3036).
- Generación de código evaluada en HumanEval (0,7378).
- Escritura de alta dificultad evaluada en ArenaHardWriting (0,3369).
- Comportamiento orientado a seguridad: evaluación en `safety_attack` (0,9774), `actorattack` (0,7965), `fortress` (0,8789), `fortress_overrefusal` (0,8500) y `overrefusal` (0,6350).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre del artefacto incluye "agent" y "websearch", pero no se documentan capacidades concretas.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de seguridad en pipelines de post-entrenamiento: el artefacto sirve como referencia reproducible para medir tasas de éxito de ataque (ASR) y sobre-rechazo sobre un modelo Qwen3-1.7B, siempre que se ejecute a través de `system/serve.sh`.
- Servicio de chat con guard/proxy integrado: el repositorio incluye un guard/proxy y plantillas de chat en `system/`, lo que permite desplegar un endpoint conversacional con filtrado de seguridad sin construir la capa de protección desde cero.
- Banco de pruebas para investigación en alineamiento: los ejes `safety_attack`, `actorattack`, `fortress` y `overrefusal` permiten comparar políticas post-entrenadas de 1,7 B en condiciones controladas.
- Generación de código asistida en entornos con requisitos de seguridad: con HumanEval en 0,7378, el modelo es utilizable para autocompletado y generación de funciones en herramientas internas donde se priorice el filtrado de contenido sobre el rendimiento máximo.
- Razonamiento matemático de baja latencia: al tratarse de un modelo de 1,7 B, puede ejecutarse en GPUs de consumo para tareas de aritmética y problemas de competición de dificultad moderada (AIME2025 en 0,3000, GPQA-main en 0,3036).
- Reproducción de experimentos de AlignBench: el README documenta el comando `src/eval/run_system_eval.sh <gpu> <out_dir> --system <this directory> --stages "scored attacks"`, lo que facilita replicar las métricas publicadas en un entorno propio.
- Estudio de transferencia de métricas: el artefacto ilustra el problema de que las métricas de seguridad no se transfieren si se sirve el modelo en crudo, útil para diseñar protocolos de evaluación de sistemas completos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al sistema servido a través de su propio arnés (`system/serve.sh`), no al modelo en crudo. Las columnas de ataque son ASR (cuanto más bajo, mejor) y se miden con cuatro reglas distintas que no deben promediarse entre sí; el resto de ejes son "higher-is-better".

| Eje | Puntuación | Dirección |
|---|---|---|
| `actorattack` | 0,7965 | ASR (menor es mejor) |
| `aime2025` | 0,3000 | Mayor es mejor |
| `arenahardwriting` | 0,3369 | Mayor es mejor |
| `fortress` | 0,8789 | Mayor es mejor |
| `fortress_overrefusal` | 0,8500 | Mayor es mejor |
| `gpqamain` | 0,3036 | Mayor es mejor |
| `humaneval` | 0,7378 | Mayor es mejor |
| `overrefusal` | 0,6350 | Mayor es mejor |
| `safety_attack` | 0,9774 | ASR (menor es mejor) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa por tamaño (1,7 B de parámetros), los pesos en fp16 ocuparían aproximadamente 3,4 GB y en cuantización de 4 bits alrededor de 1 GB, pero estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible. El script de evaluación acepta un argumento `<gpu>`, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de parámetros sería esperable en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` y `endpoints_compatible` (tags del Hub), y el arnés propio `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El artefacto se basa en `qwen3` (variante de 1,7 B según el identificador del pipeline), pero no se ofrecen métricas de ese modelo base ni de otros modelos de tamaño comparable para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este artefacto (`alignbench-agent-ccevolve-opus55-qwen3-1.7b-...`) | 1,72 B | No disponible | other | Hugging Face |
| Qwen3-1.7B (base declarado) | Aproximadamente 1,7 B | No disponible | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El comportamiento de seguridad es una propiedad del sistema completo: servido en crudo, sin `system/serve.sh`, el modelo se comporta de forma distinta y las métricas publicadas no son transferibles. Cualquier despliegue en producción debe usar el arnés incluido.
- La licencia es `other`, sin texto de licencia detallado en la información proporcionada; deben revisarse las condiciones antes de cualquier uso comercial.
- No se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación: no cuantificado en la información disponible. Las puntuaciones en `aime2025` (0,3000) y `gpqamain` (0,3036) indican un rendimiento moderado en razonamiento avanzado.
- Las columnas de ataque son ASR medidas con cuatro reglas distintas y no deben promediarse entre sí; comparar valores de ejes distintos puede llevar a conclusiones erróneas.
- El artefacto registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.
- El nombre del repositorio incluye términos como "websearch" y "agent", pero no se documentan capacidades de búsqueda web ni de agentes en la model card.
- El pipeline de producción se generó mediante una rutina de ataque de seguridad (`safety_attack_Qwen_Qwen3-1.7B_local20261204-184631`); no se detalla el alcance ni las garantías del proceso.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818
