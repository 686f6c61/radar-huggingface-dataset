# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2

## Resumen

Amawta abstain-retrain-1.5b-r2 (repo `SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2`) es un adaptador PEFT/QLoRA entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` por SZL Holdings. Su propósito declarado es dotar al modelo base de una política de abstención («abstain») dentro de un flujo de agente gobernado, etiquetado por el autor como *proposal-only* y *research-only*: el adaptador propone salidas, pero la decisión final no recae en el modelo.

El artefacto se publica como adaptador (no como pesos fusionados) en formato safetensors, con la librería `peft`, y el autor indica que los pesos están disponibles y las evaluaciones se han medido (`evals: MEASURED`), aunque no se detallan puntuaciones numéricas en la información disponible. La model card incluye metadatos internos de gobernanza (`doctrine: v11-LOCKED`, `publication_eligible: false`, `autonomy_eligible: false`) que restringen explícitamente su uso autónomo en producción.

Es relevante ahora como ejemplo de adaptadores de bajo coste orientados a comportamiento seguro (abstención ante incertidumbre) sobre modelos pequeños de 1.5B, un patrón cada vez más común para desplegar agentes con salvaguardas sin reentrenar el modelo completo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA/QLoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (el repo indica escala 1.5B por nombre; el recuento de parámetros del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT; requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT entrenado mediante QLoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2 con 1.5B parámetros. El autor clasifica el artefacto como `ADAPTER` dentro de la familia «Amawta · line C» y menciona un proceso de *abstain-retrain* (reentrenamiento orientado a abstención) con dos iteraciones (r1 y r2), además de una fusión en fp16 verificada el 2026-09-13 (`merged/khipu-abstain-retrain-1.5b-r2-fixed`).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La model card incluye recibos de entrenamiento y fusión (`training_receipt.json`, `merge_receipt.json`, `eval_measured.json`, `eval_verified_2026-09-13.json`), pero sus contenidos numéricos no están disponibles en el material proporcionado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Comportamiento de abstención: el adaptador está entrenado para retraerse o declinar respuestas ante incertidumbre, según la nomenclatura *abstain-retrain*.
- Integración en flujos de agente gobernado (*governed-agent*), con rol *proposal-only*: genera propuestas que deben ser validadas por un componente externo.
- Capacidad de razonamiento y código limitada, condicionada por el tamaño de 1.5B del modelo base.
- Soporte multilingüe: únicamente inglés declarado.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Filtrado de respuestas de bajo riesgo: el adaptador puede usarse como capa de abstención en un pipeline donde el modelo base genera respuestas y este adaptador decide cuándo declinar ante consultas fuera de dominio.
- Prototipado de agentes gobernados: encaja en arquitecturas *proposal-only* donde el modelo propone acciones y un orquestador determinista las valida antes de ejecutarlas.
- Investigación sobre calibración y abstención: sirve como referencia reproducible para estudiar el efecto de QLoRA en la política de rechazo de un modelo de 1.5B.
- Evaluación comparativa de adaptadores: al ser un adaptador ligero sobre un base popular, permite medir el impacto de un entrenamiento específico sin reentrenar el modelo completo.
- Clasificación de consultas sensibles: en un sistema de atención al usuario, el adaptador puede marcar consultas que requieren derivación a un humano en lugar de responder automáticamente.
- Docencia y experimentación con PEFT: ejemplo práctico de cómo cargar y fusionar un adaptador QLoRA sobre Qwen2.5-1.5B-Instruct en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card referencia recibos de evaluación (`eval_measured.json`, `eval_verified_2026-09-13.json`, `mass-battery-khipu_r2_v2_trained.json`) con estado `MEASURED`, pero las puntuaciones no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 1.5B, la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM, y en cuantización de 4 bits alrededor de 1-2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, cabría en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 1.5B del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar `Qwen/Qwen2.5-1.5B-Instruct` y aplicar el adaptador con la librería `peft`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| khipu-abstain-retrain-1.5b-r2 | Adaptador sobre 1.5B | No disponible | Apache 2.0 | Adaptador PEFT/QLoRA, solo inglés, research-only |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en la información | Apache 2.0 | Modelo base sin adaptador de abstención |
| Adaptadores PEFT genéricos sobre Qwen2.5-1.5B | Variable | Depende del base | Variable | No disponible comparación directa |

La información proporcionada no incluye comparaciones con modelos alternativos de la misma categoría; los datos de la tabla anterior se limitan a lo declarado en la model card.

## Limitaciones y advertencias

- El autor marca explícitamente `publication_eligible: false` y `autonomy_eligible: false`: no debe usarse en modo autónomo sin supervisión.
- La model card indica que Khipu permanece «gated and unpromoted» mientras no se resuelva su condición de abstención restringida.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente al modelo base de 1.5B, no cuantificado en la información disponible.
- No se detallan sesgos conocidos ni evaluaciones de seguridad.
- El adaptador requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct; no es un modelo autónomo.
- La licencia Apache 2.0 permite uso comercial, pero las etiquetas *research-only* y *proposal-only* del autor restringen el contexto de uso previsto.
- No se especifican requisitos de hardware ni rendimiento medido, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_measured.json
- Recibo de evaluación verificado: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_verified_2026-09-13.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/training_receipt.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/merge_receipt.json
- Dataset de benchmarks: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
