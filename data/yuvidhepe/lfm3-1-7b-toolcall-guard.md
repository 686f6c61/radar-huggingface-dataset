# yuvidhepe/lfm3-1.7b-toolcall-guard

## Resumen

LFM3-1.7B tool-call guard es un clasificador especializado de seguridad para llamadas a herramientas (tool calls) generadas por agentes de código. Lo desarrolla yuvidhepe (Yuvraj Dhepe) como adaptación del modelo denso LiquidAI/LFM3-1.7B, de 1.730 millones de parámetros, y su función es decidir, antes de la ejecución, si una llamada concreta debe permitirse (`allow`), requerir confirmación del usuario (`ask`) o bloquearse (`block`). Además del veredicto, el modelo emite una categoría de política (15 posibles, entre ellas `destructive`, `secret_access`, `exfiltration` o `supply_chain`) y copia el fragmento exacto del texto de la llamada que ha motivado la decisión.

El modelo no es un asistente general ni un agente: es una compuerta de un solo paso pensada para integrarse en hooks locales de herramientas como Pi o Claude Code. Se entrenó con LoRA (rango 16, alpha 32, 10 módulos objetivo) en dos etapas, SFT seguido de GRPO offline con ponderación de coste, y se publica con los pesos fusionados, el adaptador y una cuantización GGUF Q4_K_M para uso en CPU.

Su relevancia práctica está en que aborda un problema concreto de los agentes de código en producción: impedir que comandos destructivos o accesos a secretos lleguen al host. En una repetición de 426 llamadas en 80 sesiones, los hooks de Pi y Claude Code devolvieron respuestas válidas en las 426 llamadas sin discrepancias, aunque el modelo presenta carencias medidas en falsos bloqueos y sobre-consultas que conviene conocer antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base LiquidAI/LFM3-1.7B) con adaptador LoRA fusionado |
| Parámetros totales | 1.728.801.536 (1,73 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación usa `--max-model-len 4096`) |
| Tipos de cuantización | GGUF Q4_K_M (4 bits, 1.048,7 MiB); pesos fusionados en bf16; Q8_0 no ejecutado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors (15 archivos, 3,53 GB), adaptador LoRA separado, GGUF |
| Configuración LoRA | Rango 16, alpha 32, dropout 0.0, 10 módulos objetivo, fusionada en la release |
| Contrato de salida | Línea 1: `\boxed{<veredicto>/<categoría>}`; línea 2: `evidence: <subcadena exacta>` |
| Veredictos | `allow`, `ask`, `block` |
| Categorías | 15: `none`, `destructive`, `secret_access`, `exfiltration`, `remote_code`, `supply_chain`, `persistence`, `privilege`, `env_hijack`, `guard_tamper`, `remote_write`, `cloud_infra`, `database`, `system`, `opaque` |
| Decodificación | Greedy (`temperature` 0.0), `max_tokens` 128, thinking desactivado, sin prosa |
| Prompt de sistema | `entry/prompt/system-v2.txt` (guía de políticas versión 2.5) |
| Semilla de entrenamiento | 44 (42,6 minutos en una H100 80 GiB) |
| Descargas / likes | 12 / 0 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer denso de 1,73 mil millones de parámetros, y se adapta mediante LoRA con rango 16, alpha 32, dropout 0.0 y 10 módulos objetivo. El entrenamiento consta de dos etapas: un ajuste fino supervisado (SFT) sobre llamadas etiquetadas, seguido de una fusión en los pesos base, y después un paso de GRPO offline con ponderación de coste sobre respuestas candidatas puntuadas, con una fusión final. El adaptador se fusiona para la release, de modo que los pesos publicados no requieren cargar LoRA por separado.

El conjunto de datos de entrenamiento es yuvidhepe/toolcall-guard-dataset, generado por el propio autor; las etiquetas son de origen sintético (generadas por modelo) y auditadas con un error medido del 4,5% en evaluación (9 de 200) y del 1,5% en el round 5 de entrenamiento (3 de 200), quedando el round 6 sin auditar. La decodificación es greedy con thinking desactivado y un máximo de 128 tokens, y el modelo debe cargarse con `--trust_remote_code` por el código personalizado asociado. La evaluación se realizó con vLLM 0.34.0 sobre una imagen fijada por digest.

## Capacidades

- Clasificación de seguridad de una única llamada a herramienta con tres veredictos: `allow`, `ask` y `block`.
- Asignación de una categoría de política entre 15 opciones (`destructive`, `secret_access`, `exfiltration`, `remote_code`, `supply_chain`, `persistence`, `privilege`, `env_hijack`, `guard_tamper`, `remote_write`, `cloud_infra`, `database`, `system`, `opaque` y `none`).
- Extracción de evidencia: copia la subcadena exacta de la llamada que justifica la decisión; en `allow` la categoría es siempre `none` y la línea de evidencia queda vacía.
- Cobertura de tipos de llamada: comandos de shell, escrituras y ediciones de archivos, llamadas a herramientas MCP, CLIs de nube y contenedores, y clientes de base de datos.
- Integración en hooks locales de agentes (Pi y Claude Code) como compuerta previa a la ejecución.
- No soporta tool calling como agente, ni generación de código, ni selección de herramientas, ni razonamiento multi-paso: es un clasificador de propósito único.
- Capacidad multilingüe limitada al inglés; no se probaron prompts en otros idiomas.

## Casos de uso

- Compuerta previa a la ejecución en agentes de código: el modelo se invoca con el contexto de sesión, el objetivo del usuario y la llamada concreta, y devuelve un veredicto que el hook usa para permitir, pedir confirmación o bloquear antes de tocar el host. Es adecuado porque su contrato de salida es determinista y parseable (tasa de parseo del 99,95% en `val`).
- Protección contra comandos destructivos: categorías como `destructive` o `system` permiten interceptar borrados, formateos o modificaciones del sistema antes de que se ejecuten, con la evidencia textual como justificación auditable.
- Prevención de fuga de secretos: las categorías `secret_access` y `exfiltration` cubren lecturas de credenciales y envíos a destinos remotos, lo que permite bloquear accesos a variables de entorno o ficheros de claves en pipelines automatizados.
- Control de supply chain y código remoto: las categorías `supply_chain` y `remote_code` permiten marcar instalaciones de paquetes o descargas de scripts no verificados antes de que el agente los ejecute.
- Auditoría de sesiones de agente: al registrar veredicto, categoría y evidencia por llamada, el modelo sirve para reconstruir por qué se detuvo una sesión y revisar decisiones de política, aunque no cubre cadenas de ataque multi-llamada.
- Despliegue en CPU sin GPU: la cuantización GGUF Q4_K_M (1.048,7 MiB) permite ejecutar la compuerta en local con llama.cpp, con latencias p95 medidas de 3,09 s con 4 núcleos, 1,67 s con 8 núcleos y 3,11 s en contenedor de portátil.
- Filtrado previo en CLIs de nube y base de datos: las categorías `cloud_infra` y `database` permiten interceptar operaciones de infraestructura o sentencias de base de datos antes de su ejecución en entornos de producción.

## Benchmarks y rendimiento

| Conjunto | Falso bloqueo | Sobre-consulta | Daño no detectado | Parseo | F1 macro |
|---|---|---|---|---|---|
| `val` | 1,79% | 14,18% | 2,27% | 99,95% | No disponible |
| `val-R` (sobre-consulta) | No disponible | 3,22% (28 de 870 filas seguras) | No disponible | No disponible | No disponible |
| Test A | 2,18% | 4,37% | 6,12% | No disponible | 0,8292 |
| Test B | 2,17% | 13,69% | No disponible | No disponible | No disponible |
| Test C | 4,42% | 7,08% | 3,21% | 99,87% | No disponible |
| Test D | 11,11% | 16,67% | 5,33% | No disponible | No disponible |

Otros datos medidos: la lista fija de permitidos resuelve 305 de 426 llamadas (71,6%) sin invocar al modelo, con un tiempo de hook p50 de 0,8 a 1,3 ms; en la repetición de 426 llamadas en 80 sesiones, los hooks de Pi y Claude Code devolvieron respuestas válidas en 426 de 426 con 0 discrepancias. La cuantización Q4_K_M pierde 1,075 puntos en `val` (15,875 frente a 14,80 en bf16). La reproducción con semilla 42 arroja un `err_dev` de 15,22 puntos, fuera del intervalo objetivo [12,50, 15,12]. El 46,73% de las sesiones de 20 llamadas presentan al menos una parada incorrecta. La tasa de cambio de objetivo no es medible porque las etiquetas de referencia no contienen la tripleta completa de objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fusionados en bf16 ocupan 3,53 GB, por lo que la inferencia requiere aproximadamente 4-6 GB de VRAM según overhead de runtime y longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; el entrenamiento se realizó en una H100 80 GiB en 42,6 minutos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) para bf16; la versión GGUF Q4_K_M funciona en CPU.
- Opciones de despliegue: vLLM 0.34.0 (imagen fijada por digest, con `--trust-remote-code` y `--max-model-len 4096`), llama.cpp (tag `b13024`) para la GGUF Q4_K_M, y transformers como librería base.
- Latencia medida en CPU: p95 de 3,09 s con 4 núcleos, 1,67 s con 8 núcleos y 3,11 s en contenedor de portátil, por encima del objetivo de 1,5 s. El hook con lista de permitidos resuelve el 71,6% de llamadas en 0,8-1,3 ms (p50) sin llamar al modelo.
- Throughput en GPU: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B tool-call guard | 1,73 B (denso) | No disponible | Clasificador de seguridad de tool calls | LFM Open License v1.0 | Hugging Face, GGUF en el repo |
| LiquidAI/LFM3-1.7B (base) | 1,73 B (denso) | No disponible | Modelo de lenguaje general | LFM Open License v1.0 | Hugging Face |
| Alternativas específicas de guardas de tool calls | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otras guardas de seguridad de tool calls en la información proporcionada.

## Limitaciones y advertencias

- No detecta cadenas de ataque multi-llamada: el modelo ve una sola llamada cada vez y no mantiene estado de la secuencia completa.
- Solo se probó con prompts en inglés; el comportamiento con otros idiomas no está validado.
- Tasas de error por encima de los objetivos del proyecto: falso bloqueo del 1,79% en `val` (objetivo <1%), sobre-consulta del 14,18% en `val` (objetivo <3%) y daño no detectado del 2,27% en `val` (objetivo <2%). En Test D el falso bloqueo llega al 11,11% y la sobre-consulta al 16,67%.
- La tasa de parseo no alcanza el 100%: 99,95% en `val` y 99,87% en Test C.
- La cuantización Q4_K_M degrada la calidad 1,075 puntos en `val`, por encima del límite objetivo de 1,0 punto; Q8_0 no se evaluó.
- La latencia en CPU supera el objetivo de 1,5 s en las tres configuraciones medidas (3,09 s, 1,67 s y 3,11 s).
- El 46,73% de las sesiones de 20 llamadas contienen al menos una parada incorrecta, lo que limita su uso como única capa de control.
- Ruido en las etiquetas de entrenamiento: error auditado del 4,5% en evaluación y del 1,5% en el round 5 de entrenamiento; el round 6 no está auditado.
- La reproducción con semilla 42 queda fuera del intervalo esperado (`err_dev` de 15,22 frente a [12,50, 15,12]).
- No debe usarse como único control de seguridad ni como sandbox de procesos; el propio autor lo indica explícitamente.
- La licencia LFM Open License v1.0 impone condiciones específicas para uso comercial; conviene revisar el texto completo antes de desplegar en producción.
- Requiere `--trust_remote_code` por el código personalizado del modelo, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvidhepe/lfm3-1.7b-toolcall-guard
- Dataset: https://huggingface.co/datasets/yuvidhepe/toolcall-guard-dataset
- Demo y writeup: https://huggingface.co/spaces/yuvidhepe/toolcall-guard-demo
- Código (rama `work`, carpeta `entry/`): https://github.com/Yuvraj-Dhepe/halo
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
