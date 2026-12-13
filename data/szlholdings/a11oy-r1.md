# SZLHOLDINGS/a11oy-r1

## Resumen

Llamk'aq r1 (identificador de repositorio `SZLHOLDINGS/a11oy-r1`) es un adaptador PEFT publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen3.5-0.8B`. Se trata, por tanto, de un ajuste fino ligero (LoRA/QLoRA presumiblemente, dado el uso de la librería `peft` y de las herramientas de Unsloth) que no redistribuye pesos completos, sino únicamente los del adaptador. Su propósito declarado es servir como base de la línea de producto "a11oy" en su versión r1, con fines de evaluación de humo ("smoke-eval") y de demostración de doctrina de entrenamiento interna.

El modelo se presenta bajo licencia Apache 2.0 y la etiqueta de pipeline `text-generation`. La model card está dominada por elementos de presentación (banners SVG, métricas "holo", insignias de estado) y por recibos de entrenamiento en formato JSON, pero no aporta información sustantiva sobre la composición del dataset, la metodología de ajuste ni resultados de evaluación con puntuaciones.

La relevancia práctica del repositorio es limitada: el propio autor reconoce que no se reclaman puntuaciones en la evaluación de humo, que el estado es "MEASURED" únicamente en el sentido de que existen artefactos de recibo, y que el modelo ocupa la posición 55 de 57 en el ranking interno de descargas de la organización. No hay información publicada sobre benchmarks, idiomas soportados ni detalles de arquitectura más allá del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer decoder-only (base: `unsloth/Qwen3.5-0.8B`) |
| Parametros totales | No disponible (adaptador; el modelo base tiene 0,8B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador PEFT (probablemente LoRA) entrenado sobre `unsloth/Qwen3.5-0.8B`. Según el recibo de entrenamiento `adapter-unsloth/training_receipt.json`, el ajuste se realizó sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `091bf9a5df693649d129974e20af2014e78a4e1e`), con 73 filas, 120 pasos de entrenamiento y una pérdida final de entrenamiento (`train_loss`) de 0,9317. El modelo base referenciado en el recibo es `Qwen/Qwen3.5-0.8B` en la revisión `2fc06364715b967f1860aea9cf38778875588b17`.

No se especifica en la información disponible la técnica exacta de ajuste (rango LoRA, alpha, target modules), la composición del dataset más allá del número de filas, ni si hubo etapas de RLHF o DPO. La mención a Unsloth en el nombre del directorio y en el recibo sugiere el uso de su stack de entrenamiento optimizado, pero no se detalla. No se documenta ninguna innovación técnica propia del adaptador.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Ajuste orientado a un dataset de doctrina interna (`szl-1-doctrine-sft`) del que no se detalla el contenido.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles.
- El alcance funcional real del adaptador es indeterminado, dado que no se publican ejemplos de uso ni evaluaciones cualitativas.

## Casos de uso

- Evaluación de la técnica de ajuste LoRA sobre Qwen3.5-0.8B: el adaptador sirve como referencia para reproducir el pipeline de entrenamiento de SZLHOLDINGS con Unsloth y verificar la pérdida reportada (0,9317 en 120 pasos).
- Pruebas de integración de PEFT con el modelo base: permite validar la carga de adaptadores safetensors en frameworks como PEFT o vLLM antes de desplegar adaptadores propios.
- Investigación sobre datasets de doctrina interna: el dataset `szl-1-doctrine-sft` (73 filas) puede estudiarse como ejemplo de ajuste de bajo volumen, aunque su contenido no está documentado.
- Reproducción de recibos de entrenamiento: los ficheros JSON de recibos permiten auditar la trazabilidad de revisiones del modelo base y del dataset.
- Docencia sobre empaquetado de adaptadores: útil como ejemplo de estructura de repositorio PEFT con artefactos de evaluación y manifiestos.
- No se recomienda su uso en producción para atención al cliente, generación de código, agentes u otras tareas reales, dado que no hay evidencia publicada de calidad ni de comportamiento del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El recibo `evaluations/smoke-eval-r1.json` declara explícitamente "MEASURED outputs, no scores claimed", es decir, contiene salidas de una evaluación de humo sin puntuaciones reclamadas. La tabla de "Measured Results" de la model card muestra guiones ("-") en las columnas de puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3.5-0.8B y de la cuantización elegida para este.
- Para un modelo base de 0,8B en FP16 se estima un uso de VRAM del orden de 2 GB solo para pesos, más overhead de contexto y activaciones; en cuantización de 4 bits podría caber en GPUs de consumo con 4-6 GB. Estas cifras son estimaciones generales para el tamaño, no datos publicados para este adaptador.
- GPU recomendadas: no disponibles. Por tamaño del modelo base, cualquier GPU consumer reciente (RTX 3060 en adelante) sería suficiente en teoría, pero no hay validación publicada.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), potencialmente vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/a11oy-r1 | Adaptador sobre base 0,8B | No disponible | Apache 2.0 | Hugging Face (203 descargas) | Sin benchmarks publicados |
| Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | Según su propia licencia | Hugging Face | Modelo base del adaptador |
| Adaptadores LoRA comunitarios sobre Qwen | Variable | Heredado del base | Variable | Hugging Face | Sin comparación directa disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; los datos de benchmarks del adaptador no están publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay puntuaciones verificables de MMLU, HumanEval, GSM8K ni de ninguna otra métrica, lo que impide evaluar su calidad objetivamente.
- Dataset de entrenamiento mínimo (73 filas) y no documentado: alto riesgo de sobreajuste y de comportamiento impredecible fuera del dominio de doctrina interna.
- La model card contiene principalmente elementos de presentación (banners, insignias, métricas "holo") y recibos JSON, sin información técnica sustantiva sobre el adaptador.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación: inherente a los modelos de 0,8B y agravado por la falta de evaluación; no hay datos que lo cuantifiquen.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base queda sujeto a la licencia de `unsloth/Qwen3.5-0.8B`, que debe verificarse por separado.
- El estado "MEASURED" del recibo se refiere únicamente a la existencia de artefactos de auditoría, no a una validación de calidad o de despliegue.
- Posición 55 de 57 en descargas de la organización y 0 descargas en los últimos 30 días según la propia model card: baja adopción y escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación de humo: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/evaluations/smoke-eval-r1.json
- Recibo de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/training_receipt.unsloth.json
- Recibo de entrenamiento (adaptador): https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/adapter-unsloth/training_receipt.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/holo/holo-manifest-v1-1.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
