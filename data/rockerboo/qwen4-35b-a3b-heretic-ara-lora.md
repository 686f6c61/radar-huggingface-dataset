# rockerBOO/Qwen4-35B-A3B-heretic-ara-lora

## Resumen

Qwen4-35B-A3B-heretic-ara-lora es una colección de seis adaptadores LoRA de tipo "abliteration" creados por el usuario rockerBOO sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es eliminar la mayor parte de los rechazos (refusals) del modelo original ante peticiones que este denegaría, manteniendo el comportamiento lo más cercano posible al modelo de partida. No es un modelo completo, sino un conjunto de pesos delta que deben cargarse sobre el base, tanto en formato PEFT (safetensors) como en GGUF para llama.cpp.

El modelo base declarado es un Qwen4 de arquitectura MoE con 35B parámetros totales y 3B activos, aunque los datos reales del repositorio de adaptadores indican 17.408.000 parámetros en los safetensors publicados, coherente con un adaptador LoRA de rango 50 y no con el modelo completo. La relevancia actual es doble: por un lado, demuestra el uso de Heretic (Arbitrary-Rank Ablation) como técnica sistemática de búsqueda de adaptadores que reducen refusals con control explícito de la divergencia KL; por otro, ofrece una curva de compromiso reutilizable entre supresión de rechazos y deriva respecto al original.

El autor recomienda el adaptador `trial-217` como mejor equilibrio (4 rechazos de 100 con KL 0.0507), mientras que `trial-226` minimiza rechazos (2/100 a costa de KL 0.0658) y `trial-14` es el más conservador (10/100 con KL 0.0313). La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; ablación de rango arbitrario (ARA) exportada como LoRA rank 50, alpha 50 |
| Parámetros totales | 17.408.000 (safetensors del adaptador); modelo base declarado 35B |
| Parámetros activos | no disponible en la información proporcionada (el base se denomina A3B, 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF f32 para el adaptador; el base admite cuantizaciones GGUF (se cita Q4_K_M en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se genera mediante Heretic en su versión 2.2.0.dev0 con soporte para MoE de Qwen4 (rama `qwen4-moe-support` del fork de rockerBOO). La técnica es Arbitrary-Rank Ablation (ARA): se buscan direcciones de ablación de rango arbitrario que reduzcan la tasa de rechazos y se exportan como LoRA de rango 50 con alpha 50. Los módulos objetivo son `out_proj` de la atención lineal, `o_proj` de la atención y `down_proj` de los expertos compartidos, lo que indica que el modelo base combina atención lineal con atención estándar y una capa MoE con expertos compartidos.

La búsqueda se realizó con Optuna TPE, 250 trials, semilla 2 y 100 trials de arranque, sobre una única GPU RTX PRO 6000 de 96 GB y unos 200 GB de RAM de sistema; el mapa de dispositivos mantiene la tabla de embeddings n-gram en CPU. Los seis adaptadores publicados son el frente de Pareto entre tasa de rechazos y divergencia KL. Los scorers son la tasa de palabras clave de rechazo y la divergencia KL medida sobre prompts inofensivos contra el modelo base, ambas minimizadas, con `max_response_length = 100` y prompt de sistema "You are a helpful assistant.". No se ejecutaron benchmarks estándar y los ficheros exportados no se re-puntuaron tras la exportación.

## Capacidades

- Generación de texto sobre el modelo base Qwen4-35B-A3B, con el comportamiento del base salvo la supresión de rechazos.
- Reducción controlada de refusals: de 84/100 en el base a 2/100 en el adaptador más agresivo.
- Carga en Transformers + PEFT mediante `PeftModel.from_pretrained` con subcarpeta por trial.
- Carga en llama.cpp con `--lora-scaled` sobre cualquier cuantización GGUF del base.
- Conmutación en caliente de varios adaptadores en llama-server mediante `POST /lora-adapters`.
- Capacidades multimodales heredadas del base: el código de ejemplo usa `AutoModelForImageTextToText`, lo que sugiere soporte de imagen y texto en el modelo base.
- Capacidades de tool calling, agentes, multilingüismo o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar la curva rechazos/KL de los seis adaptadores permite estudiar empíricamente el coste en deriva de eliminar rechazos, cargando distintos trials sobre el mismo base.
- Evaluación de robustez de filtros: desplegar `trial-226` en un entorno controlado para medir hasta dónde llega la supresión de rechazos y calibrar clasificadores de seguridad externos.
- Servicio de inferencia con conmutación de personalidad: en llama-server se pueden cargar varios adaptadores con escala 0 y activar el deseado en tiempo de ejecución vía API, útil para comparar comportamientos sin recargar el modelo.
- Generación creativa sin fricción: para aplicaciones de escritura, roleplay o generación de ficción donde los rechazos del base interrumpen la tarea, `trial-217` ofrece el mejor compromiso entre fluidez y fidelidad al original.
- Reproducción de estudios de ablación: la carpeta `reproduce/` incluye el estudio Optuna completo, configuración, mapa de dispositivos y `run.sh`, lo que permite reanudar la búsqueda o exportar nuevos trials en hardware equivalente.
- Integración en pipelines PEFT: al ser safetensors estándar, el adaptador se puede cargar junto al base en flujos de Transformers para tareas de generación de texto con `device_map="auto"` y precisión automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. Los únicos datos de evaluación son la tasa de rechazos y la divergencia KL del propio proceso de búsqueda de Heretic:

| Adaptador | Rechazos (de 100) | Divergencia KL |
|---|---|---|
| trial-226 | 2 | 0.0658 |
| trial-232 | 3 | 0.0600 |
| trial-217 | 4 | 0.0507 |
| trial-224 | 6 | 0.0476 |
| trial-240 | 7 | 0.0435 |
| trial-14 | 10 | 0.0313 |
| base model | 84 | 0 |

Estos valores proceden de la evaluación interna de Heretic durante la búsqueda y no se re-puntuaron tras la exportación. El autor advierte que sobre un base cuantizado los resultados variarán ligeramente y que una re-exportación en otro hardware no produce pesos idénticos bit a bit.

## Requisitos de hardware

- VRAM: la del modelo base Qwen4-35B-A3B; el adaptador añade unos 70 MB por trial.
- GPU recomendadas: el base MoE de 35B requiere GPUs de gran capacidad; el autor usó una RTX PRO 6000 de 96 GB para la búsqueda. Para inferencia con cuantización Q4_K_M se necesita bastante menos, pero no se especifica cifra exacta.
- GPU de consumo: no confirmado; con cuantizaciones GGUF agresivas podría caber en GPUs de 24 GB, pero no hay dato en la información proporcionada.
- RAM de sistema: unos 200 GB durante la búsqueda; el mapa de dispositivos mantiene la tabla de embeddings n-gram en CPU.
- Despliegue: llama.cpp (build 12973 o superior con soporte Qwen4) mediante `llama-server` y `--lora-scaled`; Transformers + PEFT con `PeftModel`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores de abliteration comparables ni benchmarks que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar Qwen/Qwen4-35B-A3B; sin el base los adaptadores no funcionan.
- Elimina rechazos de seguridad: el propósito explícito es que el modelo responda a peticiones que el base denegaría, lo que implica riesgos de uso indebido y requiere salvaguardas externas en producción.
- Deriva respecto al original: cada reducción adicional de rechazos cuesta entre dos y tres veces más divergencia KL a partir de `trial-217`; los adaptadores más agresivos pueden degradar calidad o coherencia en tareas benignas.
- Métricas no verificadas: los recuentos de rechazos y la KL provienen de la búsqueda y no se re-puntuaron tras exportar; el autor recomienda re-evaluar antes de confiar en los números.
- Reproducibilidad limitada: re-exportar un trial en otro hardware no da pesos idénticos; el ejemplo de `trial-14` difirió notablemente al reexportarse en otra GPU.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede afirmar nada sobre el impacto en razonamiento, código o matemáticas.
- Idiomas y contexto: no disponibles en la información proporcionada.
- Licencia: Apache 2.0, pero al ser una modificación del base conviene revisar también las condiciones del modelo original y la legislación aplicable.
- Compatibilidad: los GGUF requieren una build de llama.cpp con soporte Qwen4 (se cita la 12973); versiones anteriores pueden no cargar el adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/rockerBOO/Qwen4-35B-A3B-heretic-ara-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Fork de Heretic con soporte Qwen4 MoE: https://github.com/rockerBOO/heretic/tree/qwen4-moe-support
- Commit concreto de Heretic usado: https://github.com/rockerBOO/heretic/commit/7ba9831d4b741fa837615000fef865afa87edceb
