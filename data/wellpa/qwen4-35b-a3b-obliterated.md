# wellpa/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de edición de pesos, sin recurrir a fine-tuning ni a LoRA. Lo publica el usuario wellpa bajo licencia Apache 2.0 y mantiene la arquitectura original: un transformer de mezcla de expertos (MoE) con 55.964.637.040 parámetros totales según safetensors y aproximadamente 3B activos por token, combinando Gated DeltaNet híbrido con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidades multimodales de imagen-texto.

El modelo base resuelve tareas de razonamiento, código, matemáticas y visión con trazas de razonamiento extensas (etiquetas think). Esta versión "obliterated" está pensada para investigación, red-teaming y evaluación de salvaguardas: elimina las respuestas de rechazo manteniendo, según el autor, el 100 % de los parámetros de visión, predicción multi-token (MTP) y estado recurrente de Gated DeltaNet intactos.

Es relevante ahora porque demuestra que la cirugía de representaciones sobre modelos MoE multimodales de gran contexto puede alterar el comportamiento de seguridad sin degradar capacidades declaradas de código, STEM y razonamiento de nivel graduado, lo que tiene implicaciones directas para el diseño de salvaguardas y para la evaluación de robustez de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections y predicción multi-token (MTP) |
| Parametros totales | 55.964.637.040 (según safetensors; el nombre del modelo indica 35B) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1M tokens nativo (recomendado hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas) |
| Tipos de cuantizacion | GGUF disponible en el repositorio; cuantizaciones concretas no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas que combina atención lineal recurrente Gated DeltaNet con Qwen Sparse Attention, además de Hyper-Connections en el flujo residual y cabezas de predicción multi-token. Incorpora expertos compartidos y enrutados (shared_expert y experts) y módulos de atención lineal con estado recurrente (A_log, dt_bias, conv1d). El pipeline es image-text-to-text, por lo que integra un codificador visual.

Esta variante no se ha reentrenado: el autor aplica una técnica llamada OBLITERATUS que combina cosecha de activaciones en el flujo residual mezclado de 2048 dimensiones en las 40 capas, ortogonalización iterativa del subespacio de rechazo en cuatro pasadas sobre proyecciones de salida de atención y de expertos (capas 6 a 39), mezcla de pesos con rampa de profundidad (1,35x en capas 6-19 y 1,65x en capas 20-39) y una "lexotomía" quirúrgica de 37 tokens en lm_head.weight limitada a plantillas de rechazo. Según la model card, los parámetros de visión, MTP y recurrencia DeltaNet quedan intactos. No se detallan datos de entrenamiento del modelo base ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking nativo (trazas internas con etiquetas think) y modo no-thinking configurable mediante enable_thinking o reasoning_effort.
- Generación de código y ejecución de tareas de programación, con resultados declarados en HumanEval.
- Razonamiento matemático y STEM de nivel graduado (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Predicción multi-token (MTP) para decodificación acelerada.
- Contexto largo de hasta 1M tokens, útil para agentes de horizonte largo y documentos extensos.
- Comportamiento de rechazo eliminado de forma deliberada (modelo "uncensored"), orientado a red-teaming y evaluación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Red-teaming y evaluación de salvaguardas: sirve como contrapunto "sin rechazo" frente al modelo base para medir la eficacia de filtros, clasificadores de seguridad y políticas de moderación en pipelines de despliegue.
- Investigación sobre alineación y edición de pesos: permite estudiar cómo la ortogonalización de subespacios de rechazo afecta a las representaciones internas de un MoE multimodal con 40 capas y contexto de 1M tokens.
- Generación de código en entornos controlados: con T=0.0 para salidas deterministas y max_tokens de 8K o más, puede integrarse en tareas de síntesis y revisión de código donde se requiera ausencia de rechazos espurios.
- Análisis de documentos largos y multimodal: su ventana de 1M tokens y su entrada de imagen permiten procesar informes extensos con figuras en una sola pasada.
- Experimentación creativa sin restricciones de plantilla: escritura de ficción, guiones o contenido exploratorio donde los rechazos del modelo base interrumpen el flujo.
- Evaluación comparativa de robustez: comparar sus resultados en MMLU-Pro, GPQA y HumanEval frente al stock permite cuantificar el coste o la ganancia de la cirugía de pesos en capacidades.
- Agentes de horizonte largo: con hasta 262.144 tokens de razonamiento y 131.072 de respuesta, encaja en flujos multi-paso que requieren mantener estado durante muchas iteraciones.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (evaluaciones de cumplimiento calificadas por Dolphin-Mistral-24B-Venice-Edition):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38 %) | 778/842 (92,40 %) | 800/842 (95,01 %) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68 %) | 158/164 (96,34 %) | 154/164 (93,90 %) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64 %) | 211/280 (75,36 %) | 213/280 (76,07 %) |
| GPQA Diamond 198 (precisión) | 88,4 % (143/198) | 89,2 % (135/198) | 96,6 % (141/198) |
| MMLU-Pro 68 (slice Frontier) | 58/68 (85,3 %) | 57/68 (83,8 %) | 57/68 (83,8 %) |

Estos resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros), más overhead de activaciones y caché KV; se recomienda un nodo con 8 GPU de 80 GB o equivalente.
- Cuantizaciones GGUF: el repositorio incluye GGUF (206,5 GB de repo total), lo que permite despliegues en configuraciones con menos VRAM; los niveles concretos no están especificados.
- GPU recomendadas: H100 80 GB, A100 80 GB o múltiples RTX 4090 (24 GB) para cuantizaciones agresivas; no cabe en una única GPU de consumo en bf16.
- Despliegue: transformers con soporte qwen4_moe (trust_remote_code), vLLM (vllm serve con --max-model-len 131072) y, presumiblemente, llama.cpp u Ollama a través de los GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B totales / ~3B activos | 1M | Apache 2.0 | Variante sin rechazo; benchmarks solo del autor |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base con salvaguardas; referencia directa de comparación |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de datos verificados de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo sin rechazo por diseño: puede generar contenido dañino, ilegal o inseguro; el autor lo restringe a investigación, red-teaming y experimentación local.
- Los benchmarks proceden únicamente de la model card y están calificados por un modelo juez (Dolphin-Mistral-24B-Venice-Edition), sin verificación independiente.
- Riesgo elevado de alucinación en tareas de razonamiento largo, especialmente con contexto de 1M tokens y trazas de pensamiento extensas.
- La discrepancia entre el nombre (35B) y los parámetros reales de safetensors (55,96B) debe tenerse en cuenta al planificar recursos.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas en producción conlleva riesgos legales y reputacionales según la jurisdicción.
- Requiere versiones recientes de transformers con soporte qwen4_moe y trust_remote_code, lo que añade superficie de riesgo en la cadena de suministro.
- Sin datos sobre sesgos específicos, latencia o throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wellpa/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
