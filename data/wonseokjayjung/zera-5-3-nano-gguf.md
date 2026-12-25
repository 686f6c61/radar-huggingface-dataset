# WonseokJayJung/ZERA-5.3-Nano-GGUF

## Resumen

ZERA 5.3 Nano es una distribucion GGUF en un unico fichero de 5,3 GiB del modelo base Qwen/Qwen3.5-9B, publicada por WonseokJayJung (CONNECT AI LAB) y licenciada bajo ZERA SF-1.1. El modelo esta cuantizado en Q4_K_M y se presenta como un agente local "standalone" para navegador y smartphone, orientado a ordenadores Mac y PC con entre 8 y 16 GB de memoria.

El modelo base Qwen3.5-9B contiene 8.953.803.264 parametros, de modo que la variante Nano conserva la arquitectura completa pero con cuantizacion mixta de 4 bits, lo que reduce el peso del repositorio a 5,7 GB. Su ventana de contexto efectiva en la configuracion recomendada es de 8.192 tokens.

Es relevante ahora por su enfoque de agente local sin dependencia de nube: integra puntuaciones propias deterministas en tareas de navegador, telefono, identidad "zero-prompt" y ejecucion en un Galaxy SM-A175N fisico, ademas de buena competencia en coreano y ingles. Su publicacion se acompana de un working paper v4.0 en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen/Qwen3.5-9B (no se detalla en la informacion disponible) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada `-c 8192` en llama-server) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero, 5,3 GiB) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | ZERA SF-1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); repositorio compatible con endpoints |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que ZERA 5.3 Nano es una cuantizacion GGUF del modelo Qwen/Qwen3.5-9B, es decir, hereda la arquitectura completa del backbone de 9B parametros y lo reempaqueta en un fichero Q4_K_M de 5,3 GiB. El autor no detalla en la model card la arquitectura interna (atencion, capas, capas MoE/SSM), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO adicional sobre el modelo base.

Los elementos diferenciadores que si aparecen son propietarios de la distribucion: la etiqueta "step-unrolled tool supervision" del working paper, la paridad entre runtime (llama.cpp en Mac/PC y ejecucion en dispositivo movil), y un conjunto de 34 tareas deterministas que miden gates especificos de agente (browser, posting, video/coreano y ELDO Phone). La model card recomienda ejecutar con `--jinja --reasoning-budget 0` en llama-server, lo que sugiere que la cuantizacion se ha ajustado para un modo de respuesta directa sin razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multilingue en coreano e ingles.
- Agente local de navegador (ELDO Browser): el autor reporta 12/15 en el "Gate A".
- Agente local de smartphone (ELDO Phone): 7/10 en el "Gate D", con ejecucion sobre un Galaxy SM-A175N fisico.
- Ejecucion atomica de interacciones en aplicaciones moviles (por ejemplo, la calculadora de Samsung en 12 pasos).
- Identidad "zero-prompt": 6/10 con 2/2 en la variante directa, es decir, el modelo mantiene su persona ZERA sin prompt de sistema.
- Navegacion de pasos en flujos tipo "posting" (4/6 en Gate B segun la tabla del autor).
- Capacidad de razonamiento hibrido: la receta sugiere desactivar el razonamiento extendido (`--reasoning-budget 0`) via etiquetas think a nivel de plantilla.
- No se reportan capacidades de vision, audio, tool calling estandar o function calling formal en la informacion disponible.

## Casos de uso

- Automatizacion personal en Mac o PC con 8-16 GB: usar el modelo como agente local de navegador para tareas repetitivas (rellenar formularios, navegar secciones) sin salir del dispositivo; la huella de 5,3 GiB y los 8.192 tokens de contexto permiten ejecutarlo en hardware consumer.
- Asistencia en smartphone via ELDO Phone: el modelo puntua 7/10 en Gate D y ejecuta acciones sobre aplicaciones Android reales como la calculadora de Samsung, lo que encaja con flujos de automatizacion movil asistida.
- Agente de productividad offline: al ser standalone y no depender de red, se puede usar para resumir, reorganizar y autocompletar contenido en entornos sin conexion.
- Soporte bilingue coreano-ingles: atencion o redaccion asistida en empresas que operan con ambos idiomas, aprovechando el 1/50 CJK reportado por el autor (aproximadamente 98 % limpio).
- Prototipos de agentes con identidad fija: por su puntuacion "zero-prompt" 6/10, es adecuado para productos donde se requiere una persona consistente (chat de marca, asistente de laboratorio) sin prompt de sistema extenso.
- Investigacion sobre cuantizacion y runtime de agentes: el autor publica un working paper con metodologia de evaluacion determinista de 34 tareas, util como baseline para reproducir resultados en llama.cpp y diseno de pruebas de agentes locales.
- Demos reproducibles en portatil: con 47-71 tok/s segun el autor, se pueden presentar demos interactivas de agente local en charlas y talleres sin GPU de datacenter.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los publicados por el autor en la model card, medidos con su propia bateria determinista de 34 tareas y un Galaxy SM-A175N fisico. No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks publicos en la informacion disponible.

| Tarea / gate | ZERA 5.3 Nano |
|---|---|
| Gate A (browser) | 12/15 |
| Gate B (posting) | 4/6 |
| Gate C (video + KO50) | 1/3 (1/50 CJK) |
| Gate D (ELDO Phone) | 7/10 |
| Zero-prompt ID (directo) | 6/10 (2/2) |
| Total /34 | 24/34 (70,6 %) |
| Live Galaxy SM-A175N | 3/5 (incluye `1027 x 5 = 10,135` en la calculadora) |
| Velocidad reportada | 47-71 tok/s |

Conviene interpretar estos numeros con cautela: la metodologia la define el propio autor, el conjunto es pequeno (34 tareas) y no se ha validado de forma independiente. A titulo de comparacion, el autor situa a Nano en la parte media de su propia escalera de modelos ZERA, por debajo de Air-12 (32/34) y Air-15 (31/34).

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 5,3 GiB, por lo que se recomienda un minimo de 8 GB de memoria libre (unificada en Mac). Con 16 GB queda holgura para el runtime y el contexto de 8.192 tokens.
- GPU recomendadas (segun el autor): Macs de 8-16 GB (Apple Silicon), PC Windows/Linux con 8-16 GB de VRAM. No se especifican modelos concretos.
- Cabe en GPU consumer: si, en RTX con 8-16 GB y en Mac Apple Silicon de 8-16 GB. Los modelos de 8 GB son ajustados.
- Opciones de despliegue: llama.cpp, `llama-server` (opciones `-ngl 99 --jinja --reasoning-budget 0 -c 8192`), y compatibilidad con endpoints del Hub marcada en las etiquetas del repositorio.
- Latencia y throughput: 47-71 tok/s segun la model card en la configuracion recomendada. No se desglosan por hardware.
- Repositorio: 5,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado (bateria ZERA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZERA 5.3 Nano | 8,95 B (Q4_K_M, 5,3 GiB) | 8.192 tokens | 24/34 (70,6 %) | ZERA SF-1.1 | Hugging Face, GGUF |
| ZERA 5.3 Pico | 2,6 GiB aprox. | no disponible | 26/34 (76,5 %) | no disponible | Hugging Face, GGUF |
| ZERA 5.3 Air-12 | 12 GiB+PLE | no disponible | 32/34 (94,1 %) | no disponible | Hugging Face |
| ZERA 5.3 Pro | 33 GiB | no disponible | 32/34 (94,1 %) | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparacion significativa mas honesta es con el propio modelo base Qwen3.5-9B: ZERA 5.3 Nano conserva sus 8,95 B de parametros y solo cambia la cuantizacion e instrucciones de runtime. No hay datos publicos que permitan comparar frente a otros modelos open source de 7-9 B en benchmarks estandar.

## Limitaciones y advertencias

- Los benchmarks son internos, con 34 tareas y metodologia propia del autor; no estan validados por terceros.
- El modelo solo declara coreano e ingles. No se soporta espanol de forma explicita.
- Ventana de contexto efectiva de 8.192 tokens, inferior a la de modelos de 9 B con 32k o mas; limita casos de uso con documentos largos.
- La licencia ZERA SF-1.1 permite uso personal, investigacion y negocio de una sola persona, pero restringe otros usos; el autor remite al fichero LICENSE para el detalle. El codigo del backbone Qwen3.5-9B sigue siendo Apache-2.0.
- El modelo esta pensado para agentes con tool calling / function calling de dominio especifico (ELDO Browser, ELDO Phone); no hay evidencia de soporte de function calling estandar.
- Las etiquetas think del backbone Qwen pueden emitir razonamiento oculto si no se desactiva el presupuesto de razonamiento, lo que afecta al uso en produccion.
- Riesgo de alucinacion propio de cualquier modelo de 9 B cuantizado en 4 bits; el autor no reporta tasas de alucinacion.
- Dependencia de runtimes concretos (llama.cpp y ELDO/OPCT OS) para obtener los resultados que la model card presenta como propios.
- Repositorio con 463 descargas y 1 like en el momento de la ficha: baja validacion de la comunidad, lo que aumenta la incertidumbre sobre el comportamiento real.
- No se publican datos sobre sesgos, datos de entrenamiento ni composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-5.3-Nano-GGUF
- Working paper v4.0: https://doi.org/10.5281/zenodo.25519550
- DOI concepto: https://doi.org/10.5281/zenodo.25285054
- Ecosistema oficial (EZER AI / CONNECT AI LAB): https://www.ezerai.xyz
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante Air/Pro (ELDO LoRA): https://huggingface.co/WonseokJayJung/ZERA-5.3-ELDO-LoRA
- Variante Omni (vision): https://huggingface.co/WonseokJayJung/ZERA-5.3-Omni-LoRA
- Variante Pico (GGUF): https://huggingface.co/WonseokJayJung/ZERA-5.3-Pico-GGUF
