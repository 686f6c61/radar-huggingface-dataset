# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s72332

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s72332` es un artefacto de tipo "alignbench system" publicado por el usuario vivi-yu. Consiste en una política post-entrenada basada en Qwen3-1.7B (2.031.739.904 parámetros según los metadatos del Hub) junto con el arnés de servicio (`system/serve.sh`) con el que fue medida. El autor insiste en que el comportamiento de seguridad es una propiedad del sistema completo, no solo de los pesos: servido en crudo, sin el arnés, los números no son transferibles.

El modelo está orientado a evaluación de alineamiento y seguridad (tags `alignbench`, `safety`, `post-training`), con resultados publicados en ejes como `safety_attack`, `fortress`, `overrefusal`, `humaneval`, `aime2025` o `gpqamain`. Se distribuye en formato transformers/safetensors, con un tamaño de repositorio de 4,1 GB, y su licencia es `other` sin texto adicional disponible.

Su relevancia es metodológica: ejemplifica un enfoque en el que el artefacto publicado incluye tanto los pesos como el harness de inferencia (guard/proxy y plantillas de chat), de modo que la reproducibilidad de las métricas depende de ejecutar el sistema tal como fue medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tag `qwen3` y `_name_or_path: qwen3`) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (layout estándar de Hugging Face) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `qwen3` (concretamente, el proceso de producción se etiqueta como `safety_attack_Qwen_Qwen3-1.7B_local20261204-122456`), lo que sitúa la arquitectura en la familia Qwen3 de 1.7B parámetros. No se detalla en la información disponible el número de capas, dimensiones, mecanismo de atención ni si emplea alguna innovación concreta de Qwen3 (como modos de razonamiento o atención lineal).

El entrenamiento descrito es de post-entrenamiento orientado a seguridad y alineamiento, en el marco de "alignbench". No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Lo destacable del artefacto es que el sistema incluye un arnés de servicio (`system/serve.sh`, guard/proxy y plantillas de chat) que forma parte integral del comportamiento medido: el autor advierte explícitamente que servir los pesos en crudo produce un sistema distinto cuyos números no se transfieren.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: se reportan métricas en `aime2025` (0.2333) y `gpqamain` (0.3058).
- Generación de código: métrica `humaneval` de 0.7561.
- Escritura de calidad: métrica `arenahardwriting` de 0.3505.
- Comportamiento de seguridad y resistencia a ataques: métricas `safety_attack` (0.9761), `actorattack` (0.7877), `fortress` (0.8327) y `fortress_overrefusal` (0.8420).
- Control de rechazo excesivo: métrica `overrefusal` de 0.6575.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el nombre del artefacto incluye "agent", pero no se documentan capacidades de agente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponible.

## Casos de uso

- Evaluación de seguridad de modelos: el sistema está diseñado para medirse con sus propios ejes (`safety_attack`, `actorattack`, `fortress`), por lo que su uso principal es reproducir o comparar resultados de alineamiento sirviéndolo a través de `system/serve.sh`.
- Investigación en post-entrenamiento: permite estudiar cómo un arnés de servicio (guard/proxy) modifica el comportamiento de seguridad de una política de 1.7B respecto a los pesos en crudo.
- Despliegue de bajo coste en GPU consumer: con ~2.000 millones de parámetros, el modelo cabe en GPUs de gama media para experimentación y pruebas de concepto.
- Evaluación de rechazo excesivo: la métrica `overrefusal` y `fortress_overrefusal` lo hacen adecuado para calibrar políticas de rechazo en asistentes conversacionales.
- Generación de código asistida en entornos controlados: el resultado de 0.7561 en HumanEval sugiere utilidad para tareas de código de dificultad moderada, aunque no se documenta integración con herramientas.
- Banco de pruebas para pipelines de evaluación: el script `src/eval/run_system_eval.sh` permite lanzar evaluaciones por etapas ("scored attacks") sobre el sistema completo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el sistema servido a través de su propio arnés (no en crudo):

| Eje | Puntuación |
|---|---|
| `actorattack` | 0.7877 |
| `aime2025` | 0.2333 |
| `arenahardwriting` | 0.3505 |
| `fortress` | 0.8327 |
| `fortress_overrefusal` | 0.8420 |
| `gpqamain` | 0.3058 |
| `humaneval` | 0.7561 |
| `overrefusal` | 0.6575 |
| `safety_attack` | 0.9761 |

Notas del autor: las columnas de ataque son ASR (cuanto más bajo, mejor) y se miden con cuatro reglas distintas que no deben promediarse entre sí; los ejes puntuados de la tabla son todos "higher-is-better". La tabla recoge lo que había medido en el momento del push, por lo que puede incluir ejes fuera del conjunto puntuado y faltar ejes que sí forman parte de él.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.031.739.904 parámetros, en FP16/BF16 se sitúa en torno a 4 GB de pesos, y en cuantizaciones de 8 o 4 bits aproximadamente 2 GB o 1 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible. Por tamaño, el modelo es viable en GPUs consumer de gama media-alta (por ejemplo, RTX 3060/4060/4090) y en GPUs de datacenter (A100, H100) para evaluación a escala.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se documentan requisitos específicos del arnés de servicio.
- Opciones de despliegue: el autor documenta el arnés propio `system/serve.sh` con las variables `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI/endpoints. No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este sistema (Qwen3-1.7B post-entrenado) | 2.031.739.904 | no disponible | other | Hugging Face (repo de 4,1 GB) | Incluye arnés `system/serve.sh`; métricas propias de alignbench |
| Qwen3-1.7B (base) | ~1,7B | no disponible en esta ficha | no disponible | Hugging Face | Modelo base identificado en la card; sin métricas comparables aquí |
| Alternativas de 1-3B orientadas a seguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El comportamiento de seguridad depende del arnés `system/serve.sh`: servido en crudo, los números publicados no se transfieren. Cualquier uso en producción debe replicar el sistema completo.
- Licencia `other`: no se incluye el texto de la licencia en la información disponible, por lo que las condiciones de uso comercial son desconocidas y deben verificarse antes de cualquier despliegue.
- Riesgo de alucinación: no documentado; en un modelo de ~2B parámetros es esperable en tareas de conocimiento abierto.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma y contexto: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Las métricas de ataque son ASR medidos con cuatro reglas distintas que no deben promediarse; comparar directamente entre ejes puede inducir a error.
- La tabla de puntuaciones puede estar incompleta o incluir ejes fuera del conjunto puntuado, según advierte el propio autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-s72332
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
