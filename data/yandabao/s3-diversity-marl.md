# yandabao/s3-diversity-marl

## Resumen

`yandabao/s3-diversity-marl` es un repositorio de checkpoints de investigación publicado por el usuario `yandabao` que agrupa los pesos de dos benchmarks de aprendizaje por refuerzo multiagente (MARL) construidos sobre modelos Qwen. En ambos entornos, equipos de cuatro copias del mismo LLM coordinan sus acciones a través de un tablón de mensajes compartido (el arnés denominado s³). El repositorio no contiene un modelo único, sino decenas de directorios de modelo completos: el modelo base sin ajustar, checkpoints tras fine-tuning supervisado (SFT) sobre el protocolo de comunicación y checkpoints tras RL multiagente con distintos objetivos de equipo.

Los dos entornos son exploración coordinada de laberintos en árbol (sobre Qwen/Qwen3-1.7B) y razonamiento matemático sobre problemas Polaris (sobre Qwen/Qwen3.5-4B-Base). El interés del repositorio es metodológico: permite reproducir y comparar objetivos de equipo (normal MARL, éxito medio, polychromic y diversidad) manteniendo constante el coste en tokens del arnés s³. El tamaño del repositorio es de 144,3 GB, coherente con el almacenamiento de múltiples checkpoints completos en precisión bfloat16. No tiene descargas ni likes en el momento de la consulta y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen; detalles de capas y atención no disponibles) |
| Parametros totales | 1,7 B (checkpoints de `maze/`, base Qwen/Qwen3-1.7B) y 4 B (checkpoints de `math/`, base Qwen/Qwen3.5-4B-Base) |
| Parametros activos | No aplica (no se indica que los modelos base sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cada subcarpeta es un directorio completo de Hugging Face con `generation_config.json` en el caso de `math/base`) |

## Arquitectura y entrenamiento

Los checkpoints parten de dos modelos base distintos. El entorno de laberintos (`maze/`) usa Qwen/Qwen3-1.7B sin modificar en `maze/base` (commit `70d244cc`) y entrena sobre él mediante SFT con demostraciones generadas por script (50 actualizaciones) y después RL multiagente. El entorno matemático (`math/`) usa Qwen/Qwen3.5-4B-Base (commit `1001bb4d`), al que se añade un `generation_config.json` que lista ambos tokens de fin; el SFT se realiza sobre 1.637 historias de protocolo guiadas durante 45 actualizaciones.

El entrenamiento de RL emplea equipos de 4 agentes y, en el caso matemático, 8 problemas × 8 equipos × 4 agentes por paso con una tasa de aprendizaje de 1e-6. Los objetivos de equipo comparados son: `team`/`any_len` (1 si algún miembro acierta), `mean`/`acc_len` (proporción de miembros que aciertan), `poly`/`poly_len` (proporción de aciertos multiplicada por la proporción de estrategias distintas completadas con éxito) y `div` (media de éxito de equipo y diversidad de estrategias). Todos los objetivos se multiplican por el mismo coste en tokens del arnés s³, de modo que las comparaciones son homogéneas en coste. Los checkpoints `band_*` aplican muestreo dinámico sobre una banda de dificultad media (problemas donde 1 o 2 de 4 agentes base aciertan), descartando en cada paso los problemas en los que los 8 equipos fallan o aciertan todos.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de cada checkpoint (exploración de laberintos o resolución de problemas matemáticos).
- Coordinación multiagente mediante mensajes en un tablón compartido: los agentes publican qué puerta toman y qué ramas agotan en `maze/`, y un CLAIM del método y un REPORT con la respuesta en `math/`.
- Protocolo de comunicación aprendido por SFT y refinado por RL; los checkpoints `sft/` sirven como línea base del protocolo antes de RL.
- Ejecución de estrategias diversas cuando se entrena con objetivos `poly` o `div`, frente a la convergencia a una única estrategia típica del objetivo `team`.
- Integración con `transformers` (carga por subcarpeta con `AutoModelForCausalLM` y `AutoTokenizer` en bfloat16) y despliegue con vLLM descargando la subcarpeta deseada.
- Capacidades generales de Qwen (tool calling, multilingüismo, modos de razonamiento) no están documentadas para estos checkpoints en la información disponible.

## Casos de uso

- Investigación en RL multiagente: comparar objetivos de equipo (`team`, `mean`, `poly`, `div`) con el mismo coste en tokens usando los checkpoints emparejados por semilla y paso (`A_mean_s1` frente a `A6s_poly_s1`, `B2_poly_s1` frente a `B2_div_s1`, etc.).
- Estudio de diversidad de estrategias: analizar si el objetivo polychromic mantiene varias soluciones distintas con éxito en lugar de colapsar a una sola, usando los pares `poly_len_step100`/`poly_len_step200` y `band_poly_len_step110`.
- Reproducción de experimentos de comunicación emergente: partir de `maze/sft/setting_A_team` o `math/sft/update_45` y relanzar RL con la receta documentada en `run.env` (8 problemas × 8 equipos × 4 agentes, lr 1e-6).
- Evaluación de protocolos de mensajería en LLM: medir el efecto de un tablón compartido frente a agentes sin mensajes usando el control `maze/sft/setting_A_solo`.
- Análisis de sesgo de desempate en demostraciones: comparar `setting_A_team` (desempate aleatorio) con `setting_A_team_first_door` (desempate por primera puerta listada) para aislar el efecto del sesgo en el SFT.
- Docencia y experimentación académica: el repositorio permite cargar checkpoints individuales en una GPU de consumo (1,7 B en bfloat16) para ilustrar coordinación multiagente sin necesidad de infraestructura de gran escala.
- Estudio de dificultad curricular: los checkpoints `band_*` con muestreo dinámico permiten analizar el efecto de entrenar solo en problemas de dificultad intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de evaluación de los checkpoints no conservados están en los documentos de resultados (`FAIR_RESULTS.md`, `MEAN_RESULTS.md`) del repositorio privado `yandaboa/socialrl`, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para los checkpoints de 1,7 B en bfloat16 y aproximadamente 8 GB para los de 4 B en bfloat16 (estimación a partir del número de parámetros; no se documenta en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para los checkpoints de 4 B; los de 1,7 B caben en GPU de consumo como RTX 3060, RTX 4060 o superiores. Para entrenamiento de RL multiagente (múltiples agentes y rollouts por paso) se requiere hardware de mayor capacidad; no se especifica en la información disponible.
- Cabe en GPU de consumo: sí, ambos tamaños en bfloat16, siempre que se ejecute un agente por vez; la coordinación de 4 agentes simultáneos multiplica los requisitos.
- Opciones de despliegue: `transformers` (carga por subcarpeta con `AutoModelForCausalLM.from_pretrained(..., subfolder=...)` en bfloat16) y vLLM (descargando la subcarpeta con `hf download` y apuntando vLLM al directorio local). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, los checkpoints derivan de Qwen/Qwen3-1.7B y Qwen/Qwen3.5-4B-Base, pero no se ofrecen métricas comparativas frente a esos modelos base ni frente a otros trabajos de MARL.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yandabao/s3-diversity-marl (maze) | 1,7 B | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |
| yandabao/s3-diversity-marl (math) | 4 B | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |
| Qwen/Qwen3.5-4B-Base (base) | 4 B | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |

## Limitaciones y advertencias

- Los checkpoints están especializados en tareas concretas (laberintos y problemas Polaris) y no se documenta su comportamiento fuera de esos dominios; no deben tratarse como modelos de propósito general.
- El repositorio pesa 144,3 GB por la acumulación de checkpoints completos; la descarga selectiva por subcarpeta es imprescindible en la práctica.
- Faltan checkpoints: los de MARL normal (`team`) de laberintos, los runs `poly` y `div` del ajuste A con todos los callejones sin salida como salida, y `A6_div_s1` no se conservaron; deben reentrenarse según `sync_comm/s3_explore/ops`.
- El código y los documentos de resultados están en un repositorio de GitHub privado (`yandaboa/socialrl`, rama `s3-trainer-modes`), lo que limita la reproducibilidad completa desde el repositorio público.
- `B_div_s1` parte de un checkpoint SFT de ajuste B no conservado (misma receta que `setting_B_team`), por lo que su reproducibilidad exacta no está garantizada.
- Los checkpoints `band_*` se detuvieron por límite de tiempo (135 y 120 pasos) y solo los pasos 110 forman pareja emparejada; los pasos 120 de `band_acc_len` no tienen contraparte polychromic.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al derivar de modelos Qwen, heredan los sesgos y limitaciones de sus bases.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza experimental y de investigación de los checkpoints desaconseja su uso en producción sin evaluación propia.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creación y actualización son de diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yandabao/s3-diversity-marl
- Dataset de datos SFT, particiones de problemas e índice de dificultad: https://huggingface.co/datasets/yandabao/s3-diversity-marl-sft-data
- Repositorio de código (privado): GitHub `yandaboa/socialrl`, rama `s3-trainer-modes`, carpetas `sync_comm/s3_explore` (laberintos) y `sync_comm/s3_math` (matemáticas)
- Modelo base del entorno de laberintos: https://huggingface.co/Qwen/Qwen3-1.7B (commit `70d244cc`)
- Modelo base del entorno matemático: https://huggingface.co/Qwen/Qwen3.5-4B-Base (commit `1001bb4d`)
