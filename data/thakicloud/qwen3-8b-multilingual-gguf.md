# ThakiCloud/Qwen3-8B-Multilingual-GGUF

## Resumen

ThakiCloud/Qwen3-8B-Multilingual-GGUF es un repositorio de un unico archivo GGUF cuantizado a 3,00 bits por peso (BPW) derivado del modelo base Qwen/Qwen3-8B de Alibaba (revision `b968826d9c46dd6066d109eabc6255188de91218`). Lo publica ThakiCloud, que no introduce un metodo de cuantizacion propio: emplea la asignacion automatica orientada a tamano de llama.cpp (`--target-scoring measured`) junto con una importance matrix (imatrix) calculada sobre texto de calibracion multilingue.

El modelo esta pensado para ejecucion local con llama.cpp en un entorno de 4 a 6 GB de VRAM, con el modelo base de 8.190.735.360 parametros comprimido a 3.071.476.288 bytes (un 81,3 % menos que el BF16 de 16,388 GB). La model card documenta de forma transparente los resultados comparativos frente a otros GGUF publicos de tamano similar, incluyendo donde el archivo pierde (matematicas y coreano), lo cual es infrecuente y util para evaluar la eleccion de cuantizacion.

Su relevancia practica reside en que, para un presupuesto de 3 GB, el archivo logra el KLD mas bajo del conjunto medido (0,1946), aunque no la mayor precision en tareas de opcion multiple ni en GSM8K frente a alternativas como ISTA-DASLab `qwen3-8b-Q2_K.gguf` o Intel `Qwen3-8B-8.2B-Q2_K_S.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3-8B; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 (pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a 3,00 BPW (un solo archivo: `Qwen3-8B-Multilingual-3.00bpw.gguf`, 3.071.476.288 bytes) |
| Idiomas soportados | en, ko, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano del repositorio | 3.1 GB |
| Base de cuantizacion | Qwen/Qwen3-8B revision `b968826d9c46dd6066d109eabc6255188de91218` |
| Metodo | Asignacion automatica de llama.cpp (`--target-scoring measured`) + imatrix multilingue |
| Pipeline | no disponible |
| Descargas / likes | 936 descargas, 0 likes |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El repositorio es una distribucion cuantizada del modelo base Qwen/Qwen3-8B: no hay entrenamiento adicional, solo un proceso de cuantizacion post-entrenamiento. El autor declara explicitamente que no se trata de un metodo de cuantizacion nuevo, sino de la asignacion automatica orientada a tamano existente en llama.cpp, guiada por una importance matrix calculada sobre texto de calibracion multilingue (en, ko, ja y zh).

El pipeline de empaquetado registra las metricas de cada archivo en `recipes/<nombre sin .gguf>.json`, incluyendo KLD medido sobre cinco conjuntos de texto de 16 x 512 tokens, precision en opcion multiple, GSM8K y repeticion en coreano. Hay una correccion fechada el 2026-12-26 que anade una busqueda adicional de archivos publicos GGUF en el rango 0,90-1,10x del tamano de este archivo para verificar que la referencia de menor KLD sigue siendo valida. Todas las metricas de la model card se midieron en modo no-thinking.

## Capacidades

- Generacion de texto conversacional en ingles, coreano, japones y chino, segun los idiomas declarados en los metadatos y en la imatrix de calibracion.
- Razonamiento y resolucion de problemas mediante el modo no-thinking del modelo base; la model card no documenta metricas en modo thinking.
- Aritmetica y problemas matematicos de tipo GSM8K, con precision inferior a las alternativas de tamano similar segun los datos del autor.
- Capacidad multilingue limitada a los cuatro idiomas citados; no se declaran otros.
- Compatibilidad con endpoints a traves de la etiqueta `endpoints_compatible`.
- No se documenta soporte de tool calling, function calling, vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en portatiles o equipos sin GPU dedicada: con 3,07 GB de pesos en GGUF, el modelo se puede cargar en llama.cpp o Ollama con cuantizacion de 3 BPW en CPU con suficiente RAM, lo que permite asistencia conversacional local sin infraestructura de nube.
- Asistente multilingue en ingles, coreano, japones y chino: la imatrix se calibro sobre esos idiomas y los resultados de repeticion en coreano se reportan explicitamente, lo que lo hace adecuado para traduccion o generacion de texto en esas cuatro lenguas dentro de un presupuesto de 3 GB.
- Prototipado rapido de aplicaciones conversacionales: la etiqueta `endpoints_compatible` permite integrarlo en endpoints compatibles con OpenAI dentro de un flujo de pruebas antes de escalar a un modelo mayor.
- Evaluacion de cuantizaciones en pipelines de investigacion: el repositorio publica KLD, precision en opcion multiple, GSM8K, intervalos de bootstrap del 90 % y registros de empaquetado, lo que sirve como referencia metodologica para comparar esquemas de cuantizacion.
- Generacion de codigo ligera: el paquete incluye texto de codigo en el texto de calibracion de la imatrix, aunque no se documentan benchmarks de codigo como HumanEval en la informacion disponible.
- Chat en modo no-thinking para aplicaciones de baja latencia: al no requerir el modo thinking, se evita el coste adicional de tokens de razonamiento en tareas de respuesta directa, segun la configuracion documentada.

## Benchmarks y rendimiento

Los datos publicados en la model card son comparativos entre archivos GGUF, expresados como diferencia en puntos porcentuales (archivo de este repositorio menos archivo comparado, con intervalos bootstrap del 90 %). Todas las mediciones son en modo no-thinking.

| Metrica | `Qwen3-8B-Multilingual-3.00bpw.gguf` | Referencia de comparacion | Diferencia |
|---|---|---|---|
| KLD (menor es mejor) | 0,1946 | unsloth `Qwen3-8B-UD-IQ2_M.gguf`: 0,2885 | -0,0939 |
| KLD (menor es mejor) | 0,1946 | ISTA-DASLab `qwen3-8b-Q2_K.gguf`: 0,3050 | -0,1104 |
| Opcion multiple | — | unsloth `Qwen3-8B-UD-IQ2_M.gguf` (3,111 GB) | +3,8 pp [+2,2, +5,5] |
| Opcion multiple | — | ISTA-DASLab `qwen3-8b-Q2_K.gguf` (3,282 GB) | -5,4 pp [-7,2, -3,5] |
| Opcion multiple | — | Intel `Qwen3-8B-8.2B-Q2_K_S.gguf` (3,095 GB) | +3,5 pp [+1,8, +5,3] |
| Opcion multiple | — | BF16 (16,388 GB) | -7,1 pp [-8,6, -5,5] |
| GSM8K | — | unsloth `Qwen3-8B-UD-IQ2_M.gguf` | -2,0 pp [-3,8, -0,4] |
| GSM8K | — | ISTA-DASLab `qwen3-8b-Q2_K.gguf` | -2,5 pp [-4,3, -0,7] |
| GSM8K | — | Intel `Qwen3-8B-8.2B-Q2_K_S.gguf` | -2,5 pp [-4,2, -0,8] |
| GSM8K | — | BF16 | -8,0 pp [-9,6, -6,4] |
| Repeticion en coreano (menor es mejor) | — | unsloth `Qwen3-8B-UD-IQ2_M.gguf` | -7,5 pp [-9,6, -5,4] |
| Repeticion en coreano (menor es mejor) | — | ISTA-DASLab `qwen3-8b-Q2_K.gguf` | -9,6 pp [-12,0, -7,1] |
| Repeticion en coreano (menor es mejor) | — | Intel `Qwen3-8B-8.2B-Q2_K_S.gguf` | -32,2 pp [-35,5, -28,9] |
| Repeticion en coreano (menor es mejor) | — | BF16 | +1,9 pp [+0,9, +3,0] |

KLD de otros archivos publicos medidos en el rango 0,90-1,10x: bartowski `Qwen_Qwen3-8B-IQ2_M.gguf` 0,3178; mradermacher `Qwen3-8B.i1-IQ2_M.gguf` 0,3241; mradermacher `Qwen3-8B.i1-Q2_K_S.gguf` 0,3931; Intel `Qwen3-8B-8.2B-Q2_K_S.gguf` 0,4003; Mungert `Qwen3-8B-iq2_xs.gguf` 0,4491.

No se han publicado valores absolutos de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB solo para pesos en 3,00 BPW; hay que sumar el contexto KV cache, que depende de la longitud de contexto configurada (no disponible en la informacion proporcionada). Con 4 GB de VRAM se cubre el peso mas un contexto moderado.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; la model card no recomienda modelos concretos. Con arquitecturas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 el archivo es compatible a efectos de memoria, pero no se publican mediciones de latencia.
- Cabe en GPU consumer: si, con 4 GB o mas de VRAM; tambien en CPU con al menos 4 GB de RAM libre para el modelo (mas el contexto).
- Opciones de despliegue: llama.cpp (libro de llama.cpp, ya que el archivo es GGUF) y, por extension, cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documenta vLLM, TGI ni Ollama de forma explicita en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Archivo | Tamano | KLD | Opcion multiple vs este | GSM8K vs este | Repeticion KO vs este | Fuente |
|---|---|---|---|---|---|---|
| `Qwen3-8B-Multilingual-3.00bpw.gguf` (este) | 3.071.476.288 B | 0,1946 | — | — | — | ThakiCloud |
| unsloth `Qwen3-8B-UD-IQ2_M.gguf` | 3.110.897.472 B (1,013x) | 0,2885 | -3,8 pp | +2,0 pp | +7,5 pp | unsloth/Qwen3-8B-GGUF |
| ISTA-DASLab `qwen3-8b-Q2_K.gguf` | 3.281.732.960 B (1,068x) | 0,3050 | +5,4 pp | +2,5 pp | +9,6 pp | ISTA-DASLab/Qwen3-8B-GGUF-GSQ |
| Intel `Qwen3-8B-8.2B-Q2_K_S.gguf` | 3.095.343.776 B (1,008x) | 0,4003 | -3,5 pp | +2,5 pp | +32,2 pp | Intel/Qwen3-8B-gguf-q2ks-AutoRound-inc-v2 |
| bartowski `Qwen_Qwen3-8B-IQ2_M.gguf` | 3.051.914.784 B (0,994x) | 0,3178 | no medido | no medido | no medido | bartowski/Qwen_Qwen3-8B-GGUF |
| Mungert `Qwen3-8B-iq2_xs.gguf` | 3.011.032.544 B (0,980x) | 0,4491 | no medido | no medido | no medido | Mungert/Qwen3-8B-GGUF |
| BF16 del modelo base | 16.388 GB (5,336x) | no disponible | +7,1 pp | +8,0 pp | -1,9 pp | Qwen/Qwen3-8B |

Todos los archivos comparados comparten el mismo modelo base y, segun la model card, la licencia apache-2.0 del modelo original. El autor reconoce que ISTA-DASLab `qwen3-8b-Q2_K.gguf` obtiene mayor precision en opcion multiple pese a su mayor KLD, y recomienda ese archivo si la precision es prioritaria y caben 3,282 GB.

## Limitaciones y advertencias

- La model card advierte de una debilidad clara en matematicas: en GSM8K, archivos publicos de tamano similar (Intel `Qwen3-8B-8.2B-Q2_K_S.gguf` +2,5 pp y unsloth `Qwen3-8B-UD-IQ2_M.gguf` +2,0 pp) superan a este archivo. Si la tarea principal es matematica, el autor recomienda probar esos archivos antes.
- ISTA-DASLab `qwen3-8b-Q2_K.gguf`, un 6,8 % mas grande (3,282 GB), puntua 5,4 pp mas en la media de opcion multiple; el autor lo indica explicitamente como preferible si el espacio lo permite.
- La cuantizacion a 3,00 BPW implica perdidas frente a BF16: -7,1 pp en opcion multiple y -8,0 pp en GSM8K, con una reduccion de tamano del 81,3 %. No es adecuado para tareas que requieran la precision del modelo original.
- El KLD de este archivo (0,1946) es el mas bajo del conjunto medido, pero el autor aclara que su regla de producto elige la referencia por KLD y que la comprobacion frente a archivos de mayor precision solo cubre hasta 1,05x el tamano; ISTA-DASLab (1,068x) queda fuera de esa comprobacion.
- La imatrix se calculo sobre texto de calibracion multilingue; los idiomas declarados son solo en, ko, ja y zh. No hay datos para otros idiomas, incluido el espanol.
- La repeticion en coreano empeora un 1,9 pp frente a BF16 y un 7,5 pp frente a unsloth en este archivo, por lo que la generacion en coreano puede degradarse en comparacion con cuantizaciones alternativas.
- Todas las metricas se midieron en modo no-thinking; no hay datos de rendimiento en modo thinking.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-8B debe verificarse contra sus propios terminos si se redistribuye.
- No se publican benchmarks absolutos (MMLU, HumanEval) ni mediciones de latencia o throughput, lo que limita la evaluacion en produccion.
- El repositorio tiene 0 likes y 936 descargas, con fecha de creacion el 2026-12-26, lo que implica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-8B-Multilingual-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Comparativa unsloth: https://huggingface.co/unsloth/Qwen3-8B-GGUF
- Comparativa ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3-8B-GGUF-GSQ
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
