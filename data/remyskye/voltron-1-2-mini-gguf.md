# RemySkye/voltron-1.2-mini-GGUF

## Resumen

Voltron-1.2 Mini es un modelo de lenguaje compacto desarrollado por Akahsizrr, distribuido en formato GGUF por el usuario RemySkye. Se construye sobre una arquitectura híbrida denominada Lfm3ForCausalLM (24 capas, 1,73B parámetros activos) a la que se añade un módulo de memoria condicional de n-gramas de 6 capas y 3,035B parámetros dispersos, alcanzando un total de 2.047.703.878 parámetros. Esta combinación busca aportar capacidad de recuperación de patrones sin disparar el coste de inferencia del backbone.

El modelo está pensado como un agente ligero: sigue instrucciones razonablemente bien cuando se combina con herramientas, pero el propio autor advierte que no es un modelo de "vibe coding" y que no debe compararse con modelos más grandes de uso diario. Su ventana de contexto alcanza los 262.144 tokens (256K), lo que lo hace atractivo para tareas de contexto largo en hardware modesto.

La relevancia actual del repositorio radica en su empaquetado GGUF: ofrece cuantizaciones optimizadas por tensor (Q4_K_M a Q8_XL y BF16) con métricas de divergencia KL y Top-1 frente al baseline BF16, además de soporte para un fork propio de llama.cpp que implementa la memoria de n-gramas. Todo ello bajo la licencia lfm-open-license-v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM tri-hibrida (24 capas) + memoria condicional de n-gramas (6 capas) |
| Parametros totales | 2.047.703.878 |
| Parametros activos | 1,73B (backbone) + 3,035B dispersos (tabla de n-gramas) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16, Q8_XL, Q8_0, Q6_K_M, Q5_K_M, Q4_K_M (backbone); BF16, Q8_0, IQ4_NL, Q4_0 (n-gramas) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El backbone es un transformer de 24 capas con arquitectura Lfm3ForCausalLM y 1,73B parámetros activos. Sobre él se acopla un módulo de memoria condicional de n-gramas de 6 capas con 3,035B parámetros dispersos, que actúa como tabla de recuperación y se carga de forma independiente mediante el flag `--ple` del fork de llama.cpp. Esta separación permite emparejar cualquier cuantización del backbone con cualquier cuantización de la tabla de n-gramas, o ejecutar el backbone en solitario omitiendo `--ple`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor menciona que la tabla de n-gramas se mantiene fuera de la VRAM (en RAM o SSD) sin penalización de velocidad, y que el tensor `token_embd.weight` (500 MiB) se mantiene en BF16 y se puede offloadear a CPU con coste cero de rendimiento. La decodificación se apoya en un fork específico de llama.cpp (`RemySkye/llama.cpp-voltron`) con soporte nativo para la memoria de n-gramas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento con modo de pensamiento (etiquetas think), desactivado por defecto en la plantilla de chat y preservable con `preserve_thinking`.
- Generación de código y matemáticas, aunque el autor advierte que no es su punto fuerte frente a modelos mayores.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso en combinación con herramientas.
- Recuperación de patrones mediante memoria condicional de n-gramas, útil para consistencia en dominios repetitivos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes ligeros con herramientas: el modelo puede orquestar llamadas a funciones en pipelines de automatización, con la ventaja de que 1,73B parámetros activos caben en GPUs de 4-8 GB si se usa `--lazy-mode on`.
- Asistentes de contexto largo: con 256K tokens de ventana y una caché KV Q8_0 de solo 1,59 GiB a plena longitud, es adecuado para resumir o consultar documentos extensos en hardware consumer.
- Procesamiento por lotes en CPU o Vulkan: las builds de CPU y Vulkan del fork permiten desplegar el modelo sin GPU dedicada, manteniendo la tabla de n-gramas en SSD.
- Automatización de atención al cliente con contexto de conversación prolongado: la preservación de bloques think entre turnos facilita mantener trazas de razonamiento en historiales largos.
- Generación de código asistida en entornos con VRAM limitada: la cuantización Q4_K_M ocupa 1.106,7 MiB de VRAM y mantiene un 91,01% de Top-1 frente a BF16, suficiente para autocompletado y tareas acotadas.
- Investigación sobre memorias de n-gramas: el repositorio permite experimentar con el emparejamiento backbone/n-gramas y medir el impacto de distintas cuantizaciones en KLD y Top-1.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere integración con servicios de inferencia estándar, aunque requiere el fork específico para la memoria de n-gramas.

## Benchmarks y rendimiento

| Benchmark | LFM3-1.7B | Voltron-1.2 Mini | Δ vs LFM3-1.7B |
|---|---|---|---|
| LiveCodeBench test6 pass@1 | 20,1 | no disponible (dato truncado en la información) | no disponible |

Métricas de cuantización frente al baseline BF16 (backbone emparejado con n-gramas BF16):

| Cuantización | Tamaño total | VRAM GPU | KLD medio ↓ | Top-1 ↑ |
|---|---|---|---|---|
| BF16 | 3.914,6 MiB | 3.414,6 MiB | 0,000000 | 100,00% |
| Q8_XL | 2.429,6 MiB | 1.929,6 MiB | 0,001668 | 97,94% |
| Q8_0 | 2.330,2 MiB | 1.830,2 MiB | 0,002013 | 97,55% |
| Q6_K_M | 2.094,5 MiB | 1.594,5 MiB | 0,004539 | 96,47% |
| Q5_K_M | 1.850,9 MiB | 1.350,9 MiB | 0,009583 | 95,00% |
| Q4_K_M | 1.606,7 MiB | 1.106,7 MiB | 0,030608 | 91,01% |

No se han publicado resultados completos de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM para el backbone: desde 1.106,7 MiB (Q4_K_M) hasta 3.414,6 MiB (BF16), según la tabla del autor.
- La tabla de n-gramas puede mantenerse fuera de VRAM (0 MB) usando `--lazy-mode on` (SSD) o `-ot ".*ngram\.table\.weight=CPU"` (RAM), sin penalización de velocidad.
- El tensor `token_embd.weight` (500 MiB) se puede offloadear a CPU con `-ot "token_embd\.weight=CPU"` a coste cero de rendimiento.
- Caché KV en Q8_0: 204 MiB a 32K, 408 MiB a 64K, 816 MiB a 128K y 1.632 MiB a 256K. El autor desaconseja Q4_0 para la caché KV por pérdida de calidad (Top-1 cae al 92,45% y KLD sube 5,2×).
- Cabe en GPUs consumer de 4-8 GB usando cuantizaciones Q4_K_M o Q5_K_M con la tabla de n-gramas en SSD o RAM.
- Opciones de despliegue: fork `RemySkye/llama.cpp-voltron` con builds CUDA, Vulkan y CPU; servidor `llama-server` con flags `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 65536`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Voltron-1.2 Mini | 2,05B totales (1,73B activos + 3,035B dispersos) | 262.144 | lfm-open-license-v1.0 | GGUF, safetensors | Memoria de n-gramas acoplada |
| LFM3-1.7B | 1,7B | no disponible | no disponible | no disponible | Baseline citado por el autor; LiveCodeBench test6 pass@1 = 20,1 |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información |

## Limitaciones y advertencias

- El autor advierte explícitamente que no es un modelo de "vibe coding": no debe esperarse un rendimiento comparable a modelos más grandes de uso diario.
- Es un modelo compacto de 1,73B parámetros activos; su calidad en código y matemáticas es limitada frente a alternativas mayores.
- El modo de pensamiento está desactivado por defecto en la plantilla de chat; en flujos agénticos es necesario pasar `preserve_thinking` para conservar los bloques think en el historial.
- La cuantización Q4_0 de la caché KV degrada notablemente la calidad (Top-1 92,45%, KLD 0,0235); se recomienda Q8_0.
- La cuantización Q4_K_M del backbone reduce el Top-1 al 91,01% y multiplica el KLD por más de 6 frente a Q6_K_M.
- Requiere un fork específico de llama.cpp para aprovechar la memoria de n-gramas; sin `--ple` se ejecuta solo el backbone.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos compactos.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingüe.
- Licencia lfm-open-license-v1.0: es necesario revisar el archivo LICENSE del repositorio para confirmar las restricciones de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RemySkye/voltron-1.2-mini-GGUF
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.2-mini
- Fork de llama.cpp: https://github.com/RemySkye/llama.cpp-voltron
