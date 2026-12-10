# SZLHOLDINGS/KHIPU-R2

## Resumen

KHIPU-R2 es un adaptador QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se enmarca en un experimento de investigación sobre "abstención y reentrenamiento" (abstain-retrain), es decir, la capacidad del modelo de abstenerse de responder cuando no dispone de información fiable. El repositorio contiene tanto el adaptador LoRA como un checkpoint fusionado en precisión completa, generado por un merge documentado en CPU.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado explícitamente como "research-only", "proposal-only" y "governed-agent". La model card indica que la elegibilidad para publicación y para autonomía permanece en falso, y que la tasa de abstención registrada es de 3 sobre 6, un resultado que el propio autor no considera superado. No se trata de un modelo listo para producción ni de un reemplazo del modelo previo SZL-Khipu-1.5B.

Con 1.543.714.304 parámetros heredados del modelo base, arquitectura transformer decoder-only y un tamaño de repositorio de 0,1 GB (el adaptador es la parte dominante en tamaño reducido), KHIPU-R2 es relevante como artefacto de investigación reproducible: incluye recibos de entrenamiento, evaluación y merge con hashes SHA-256 verificables, lo que permite auditar el proceso. Su interés práctico es limitado; su interés metodológico es alto para quienes estudian mecanismos de abstención y trazabilidad de artefactos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador QLoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct; el valor exacto no se declara en la model card) |
| Tipos de cuantizacion | QLoRA (cuantización durante el entrenamiento del adaptador); el checkpoint fusionado se distribuye en precisión completa (safetensors). No se declaran GGUF ni otras cuantizaciones publicadas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado en `model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA entrenado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El adaptador se entrenó con cuantización de bajo rango (QLoRA) y posteriormente se fusionó en el modelo base mediante un merge en CPU documentado en `merge_receipt.json`. El repositorio incluye además un checkpoint fusionado en precisión completa cargable con `transformers`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí documenta un proceso de "abstain-retrain": el modelo se reentrenó específicamente para abstenerse ante consultas sin información fiable, con una tasa medida de 3/6. Los recibos de entrenamiento (`training_receipt.json`), evaluación (`eval_measured.json`, `eval_verified_2026-09-13.json`) y merge (`merge_receipt.json`) están publicados con hashes SHA-256, lo que permite verificar la integridad de los artefactos. No se declara ninguna innovación arquitectónica propia; la novedad es metodológica (gobernanza y trazabilidad del artefacto).

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Mecanismo de abstención entrenado específicamente: el modelo está diseñado para no responder cuando no dispone de información fiable (tasa registrada 3/6, no superada).
- Etiquetado como "governed-agent" y "proposal-only": pensado para operar en modo propuesta, sin autonomía de ejecución.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica que la elegibilidad para autonomía es falsa.
- Capacidades multilingües: limitadas al inglés según la declaración de idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre abstención en LLM: el modelo sirve como banco de pruebas para estudiar cuándo y cómo un modelo debe declinar responder, con recibos de evaluación auditables que permiten reproducir el experimento.
- Auditoría de artefactos de aprendizaje automático: los hashes SHA-256 de los recibos de entrenamiento, evaluación y merge permiten verificar la integridad de cada etapa del pipeline, útil en entornos que exigen trazabilidad.
- Evaluación de técnicas QLoRA y merge en CPU: el repositorio documenta el proceso completo de fusión del adaptador en el modelo base, lo que lo convierte en un caso de estudio para quienes implementan pipelines de merge reproducibles.
- Prototipado de agentes gobernados en modo propuesta: el etiquetado "proposal-only" y "governed-agent" lo hace adecuado para experimentos donde el modelo sugiere acciones pero no las ejecuta, con supervisión humana obligatoria.
- Docencia y formación en gobernanza de modelos: la estructura de "evidence passport" con observaciones fechadas y límites explícitos es un ejemplo didáctico de documentación rigurosa de artefactos de investigación.
- Comparación de estrategias de reentrenamiento: al ser un experimento separado del modelo SZL-Khipu-1.5B, permite comparar el efecto del reentrenamiento por abstención frente al modelo previo, siempre dentro de un contexto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara una tasa de abstención medida de 3/6, que el propio autor describe como no superada y no equivalente a un aprobado. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fusionado en precisión completa (1.543.714.304 parámetros) requiere aproximadamente 3 GB en FP16 (2 bytes por parámetro) más overhead de activaciones y caché KV; el adaptador LoRA por sí solo es mucho más ligero (repositorio de 0,1 GB) pero necesita cargar el modelo base.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el checkpoint fusionado en FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para el adaptador, se necesita además cargar Qwen2.5-1.5B-Instruct.
- Cabe en GPU de consumidor: sí, en la mayoría de GPUs consumer modernas con 6 GB o más de VRAM.
- Opciones de despliegue: `transformers` (el checkpoint fusionado es cargable directamente), PEFT para el adaptador. No se declaran soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica que la GPU estaba "UNAVAILABLE" durante la generación de los registros.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KHIPU-R2 | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face (research-only) | Adaptador QLoRA con abstención entrenada; gates de publicación y autonomía cerrados |
| Qwen2.5-1.5B-Instruct | 1.500 millones (aprox.) | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base; sin mecanismo de abstención específico; uso general |
| SZL-Khipu-1.5B | no disponible | no disponible | no disponible | Hugging Face (SZLHOLDINGS) | Modelo previo del mismo autor; KHIPU-R2 no lo reemplaza |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente "research-only": la model card declara que la elegibilidad para publicación y para autonomía es falsa. No debe usarse en producción ni en sistemas autónomos.
- Tasa de abstención de 3/6: el propio autor indica que no es un resultado superado; el modelo falla en la mitad de los casos de abstención registrados.
- El adaptador es el artefacto de referencia para todas las cifras; el checkpoint fusionado no tiene una cualificación separada en held-out. No se debe asumir que el checkpoint fusionado rinde igual que el adaptador evaluado.
- La referencia al modelo base en el momento del merge no es una identidad inmutable; el modelo base puede haber cambiado desde entonces.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos en la model card, pero al ser un modelo de 1.500 millones de parámetros, la alucinación es un riesgo inherente.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones de la model card (research-only, proposal-only) limitan de facto el uso en producción.
- No se han verificado los bytes de los pesos ni la identidad del firmante en la revisión documentada; la evidencia es de integridad documental, no de verificación de pesos.
- No se declaran soportes para motores de inferencia optimizados (vLLM, llama.cpp, TGI), lo que limita el despliegue a `transformers` y PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/tree/3a698a0f9a96eb80c38b11a77e114f318f6e4820
- Snapshot de revisión de la model card: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/tree/9fc2f7bebeaf4b3d6d26f7a2a1788a27f8c9ed52
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica (GitHub): https://github.com/szl-holdings/szl-forge/tree/main/khipu-r2
- README revisado (GitHub): https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-r2/card/README.md
- Baseline de autoría revisada: https://github.com/szl-holdings/szl-forge/blob/2f1f7636acf4e77d87de34319c34507f9441dc71/khipu-r2/card/README.md
- Solicitud de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12786
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/training_receipt.json
- Evaluación medida: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/eval_measured.json
- Evaluación verificada (2026-09-13): https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/eval_verified_2026-09-13.json
- Recibo de merge: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/merge_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
