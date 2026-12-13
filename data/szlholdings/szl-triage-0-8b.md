# SZLHOLDINGS/SZL-Triage-0.8B

## Resumen

SZL-Triage-0.8B es un adaptador LoRA (QLoRA con rsLoRA) publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen3.5-0.8B`, un transformer denso de aproximadamente 800 millones de parámetros. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero pensado para tareas de triaje y clasificación dentro de la campaña interna "W28T9 resurrection lane" de la organización. El repositorio contiene únicamente los pesos del adaptador en formato PEFT/safetensors, no los pesos completos del modelo base.

El modelo se entrenó sobre el dataset propietario `SZLHOLDINGS/szl-1-doctrine-sft` (41 filas, 120 pasos, 20 épocas, pérdida final de entrenamiento de 0,5816) en una única GPU NVIDIA RTX A6000 con 48 GB de VRAM. La model card incluye recibos de entrenamiento y evaluación verificables, lo que aporta trazabilidad poco habitual en adaptadores de este tamaño, aunque el alcance del ajuste es muy limitado: 41 ejemplos no permiten un aprendizaje generalizable.

Su relevancia es acotada. Se trata de un artefacto de investigación interna con métricas declaradas de 3 aciertos sobre 6 sondas de evaluación, publicado bajo licencia Apache 2.0. Resulta útil como ejemplo de flujo QLoRA reproducible y de gobernanza de artefactos, pero no como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B) con adaptador LoRA sobre atención y MLP |
| Parametros totales | Aproximadamente 0,8B en el modelo base; el adaptador LoRA añade un número reducido de parámetros (r=8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó max_seq 1536; el contexto del base no se detalla en la información) |
| Tipos de cuantizacion | Carga del base en 4 bits durante el entrenamiento (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base `unsloth/Qwen3.5-0.8B` |

## Arquitectura y entrenamiento

El adaptador se aplica mediante rsLoRA con rango 8 y alpha 16 sobre las proyecciones de atención (q, k, v, o) y las capas MLP (gate, up, down) del transformer Qwen3.5-0.8B. El modelo base se cargó en cuantización de 4 bits, técnica estándar de QLoRA para reducir el consumo de memoria durante el ajuste. La semilla de entrenamiento fue 20260721.

El entrenamiento consistió en 120 pasos con tasa de aprendizaje 1e-4, batch efectivo de 8 (2 × 4) y longitud máxima de secuencia de 1536 tokens, sobre 41 filas del dataset `szl-1-doctrine-sft` (sha256 `ddc5594bfb1c7844...`). Se completaron 20 épocas en 79,33 segundos en una RTX A6000. No se documenta uso de RLHF, DPO ni ninguna técnica de alineación adicional; el ajuste es puramente supervisado y de volumen muy reducido, por lo que el riesgo de sobreajuste a las 41 muestras es alto.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen3.5-0.8B.
- Triaje y clasificación de entradas según la doctrina interna del dataset de ajuste.
- Formato de chat conversacional (tag `conversational` en el repositorio).
- Soporte de tool calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de flujos QLoRA reproducibles: el repositorio incluye recibos de entrenamiento con hiperparámetros, semilla, hardware y tiempos, lo que permite replicar el pipeline en una GPU de 48 GB para estudiar la técnica rsLoRA con rango 8.
- Prototipado de triaje interno: el adaptador puede clasificar entradas cortas según la doctrina del dataset de 41 ejemplos, siempre como prueba de concepto y no como sistema en producción.
- Auditoría de gobernanza de artefactos: sirve como ejemplo de model card con recibos verificables (estado MEASURED, hashes sha256, comprobación de afirmaciones) para equipos que diseñan sus propias políticas de publicación.
- Experimentación con adaptadores pequeños sobre modelos de 0,8B: útil para medir el impacto de un ajuste mínimo en tareas acotadas antes de escalar a datasets mayores.
- Docencia y formación: caso práctico de entrenamiento QLoRA con Unsloth en una sola GPU, con métricas de pérdida y tiempo documentadas.
- Base para comparativas de sobreajuste: con 41 filas y 20 épocas, permite estudiar empíricamente el comportamiento de modelos pequeños ante datasets minúsculos.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado | Filas | Runtime |
|---|---|---|---|
| Estate battery (6 sondas) | 3/6 aciertos (3 PASS) | 6 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica de rendimiento es la batería interna de 6 sondas, con 3 aciertos y 3 fallos, insuficiente para extraer conclusiones generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en 4 bits ocupa aproximadamente 0,5-0,7 GB; en FP16, alrededor de 1,6 GB. El adaptador añade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA RTX A6000 (48 GB), pero el modelo cabe holgadamente en tarjetas mucho menores.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PEFT con Transformers, vLLM, llama.cpp (tras conversión a GGUF), Ollama y TGI, siempre cargando primero el modelo base y aplicando el adaptador.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Triage-0.8B | ~0,8B (base) + adaptador LoRA | No disponible | Apache 2.0 | safetensors (PEFT) | Adaptador sobre Qwen3.5-0.8B, dataset de 41 filas |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Según el modelo base | safetensors | Modelo completo sin ajuste; capacidades generales |
| Adaptadores LoRA genéricos de 0,5-1B | Variable | Variable | Variable | safetensors (PEFT) | Requieren modelo base; calidad dependiente del dataset |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Dataset de entrenamiento de solo 41 filas con 20 épocas: riesgo elevado de sobreajuste y de generalización muy limitada fuera de la doctrina interna.
- Evaluación con 6 sondas y 3 aciertos: muestra demasiado pequeña para inferir capacidades reales.
- El modelo se declara explícitamente como "no desplegado"; la finalización del entrenamiento no constituye aprobación para producción.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, puede reproducir sesgos de Qwen3.5-0.8B.
- Riesgo de alucinación: alto en tareas fuera del dominio de ajuste, dado el tamaño del modelo y la escasez de datos.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base `unsloth/Qwen3.5-0.8B`.
- El adaptador no funciona de forma autónoma: requiere descargar y cargar el modelo base, lo que añade dependencia externa.
- Nomenclatura y estructura de la model card (nombre en quechua, campaña interna, recibos) dificultan la interpretación por parte de usuarios externos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de ajuste: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/training_receipt.json
- Recibo de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/training_receipt.unsloth.json
- GitHub de la organización: https://github.com/szl-holdings
