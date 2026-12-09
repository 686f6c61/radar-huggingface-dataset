# ya9919/sharp-421m-3rounds-mlx

## Resumen

Sharp-421m-3rounds-mlx (denominación interna FinL-mlx, tres rondas) es un modelo de decisión financiera de 421 millones de parámetros desarrollado por el usuario ya9919 en el marco del proyecto S²-MAS, un entorno de simulación multiagente a escala social orientado a estudiar cómo las decisiones heterogéneas de los hogares se agregan en resultados poblacionales. El modelo parte del encoder Laya de ConvaiInnovations (aproximadamente 421M de parámetros, familia ModernBERT-large) y se adapta mediante fine-tuning supervisado en dos etapas y RLCD nativo a datos de encuestas financieras reales, con una cabeza de puntuación de alternativas que evalúa menús completos de opciones para un estado de hogar y una pregunta dados.

Este repositorio concreto empaqueta el checkpoint de tres rondas en formato MLX FP16, pensado para ejecución en hardware Apple Silicon, y se acompaña de una versión nativa en BF16. No es un modelo generativo de texto libre: es una política de decisión reutilizable que puntúa alternativas discretas, lo que permite aplicar la misma interfaz a distintas tareas de elección financiera (uso de tarjetas de crédito, cuentas de depósito, cuentas de valores, depósitos a plazo, etc.).

Su relevancia es acotada pero específica: sirve como componente de decisión dentro de simulaciones económicas a gran escala y como referencia para investigadores que necesiten replicar políticas de elección de hogares sobre datos sintéticos. La licencia Controlled Model Research License v1.2 restringe explícitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large, base Laya) con cabeza de puntuación de opciones |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (MLX); el checkpoint nativo se distribuye en BF16 |
| Idiomas soportados | inglés (en); el checkpoint bilingüe asociado cubre también chino |
| Licencia | s2-mas-controlled-research-v1.2 (Controlled Model Research License v1.2), con derechos upstream Apache-2.0 retenidos |
| Formato de pesos | safetensors, formato Laya-MLX FP16 |
| Libreria | laya |
| Tamano del repo | 0,8 GB |
| Modelo base | convaiinnovations/laya |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder ModernBERT-large de aproximadamente 421M de parámetros, adaptado por ConvaiInnovations como Laya, al que se añade una cabeza de scoring que asigna puntuaciones a cada alternativa de un menú de opciones condicionado por el estado del hogar y la pregunta. El modelo no genera texto: produce una distribución de preferencia sobre las clases candidatas de cada pregunta, lo que encaja con tareas de elección múltiple y encuestas.

El entrenamiento se realizó en dos etapas de SFT seguidas de RLCD nativo sobre datos de encuestas reales, con una partición de entrenamiento de 1.721.623 observaciones por idioma. Este repositorio es únicamente el runtime MLX FP16 del checkpoint de tres rondas; no incluye el proceso de entrenamiento ni los registros de evaluación. La innovación destacable es la interfaz de política reutilizable: la misma función de scoring sirve para cualquier tarea de elección financiera, lo que simplifica su integración en simulaciones multiagente.

## Capacidades

- Puntuación de alternativas discretas para preguntas de elección financiera de hogares (sí/no y menús de opciones).
- Clasificación binaria y multiclase sobre estados de hogar sintéticos o reales.
- Interfaz de política reutilizable apta para integrarse en motores de simulación multiagente.
- Soporte de inferencia en Apple Silicon mediante MLX (FP16).
- Capacidad monolingüe en inglés (el checkpoint bilingüe asociado cubre chino).
- No soporta generación de texto libre, tool calling, function calling, agentes autónomos, visión ni audio.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Simulación de decisiones de hogares a escala: el modelo puntúa alternativas financieras para millones de personas sintéticas dentro del marco S²-MAS, permitiendo estudiar cómo decisiones individuales se agregan en consumo, efectivo y rutas de pago a lo largo del tiempo.
- Investigación económica replicable: sirve para reproducir experimentos de elección financiera sobre la partición de test compartida, con una precisión documentada del 74,53% en preguntas financieras en inglés.
- Generación de datos sintéticos etiquetados: al puntuar menús de opciones, puede usarse para anotar o filtrar hogares sintéticos en pipelines de generación de datos companion, reduciendo la dependencia de encuestas reales.
- Evaluación de políticas públicas: permite simular la respuesta de hogares heterogéneos ante cambios en productos financieros (tarjetas, depósitos, cuentas de valores) antes de un despliegue real.
- Prototipado en estaciones de trabajo Apple Silicon: el formato MLX FP16 facilita la experimentación local sin GPU dedicada, útil para investigadores que iteran sobre escenarios.
- Componente de decisión en entornos multiagente: su interfaz de scoring puede integrarse como módulo de política dentro de motores de simulación que requieran una función determinista y ligera de elección.

## Benchmarks y rendimiento

| Test | Idioma de entrada | Backend / precision | Denominador QA | Versiones de pregunta | Accuracy | Question-macro F1 |
|---|---|---|---:|---:|---:|---:|
| Preguntas financieras compartidas | Inglés | MLX FP16 | 240.458 | 119 | 74,53% | 38,01% |

La accuracy pondera por igual cada registro de QA; el question-macro F1 promedia el F1 sobre las clases candidatas de cada versión de pregunta y luego pondera por igual las versiones. No se han publicado en la información disponible resultados comparativos con otros modelos de decisión financiera.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP16 ocupa aproximadamente 0,8 GB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no requiere GPU dedicada; el formato MLX está pensado para Apple Silicon (M1/M2/M3/M4). En CUDA puede usarse el checkpoint nativo BF16.
- Cabe en GPU consumer: sí, en cualquier RTX 3060 o superior, y en iGPU Apple con memoria unificada suficiente.
- Opciones de despliegue: runtime MLX (formato Laya-MLX FP16); el checkpoint nativo BF16 admite despliegue estándar con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card remite a la checkpoint FinL-bilingual en una NVIDIA A100 PCIe 40GB en FP16 para los datos de timing del manuscrito, pero no se proporcionan cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sharp-421m-3rounds-mlx | 421M | no disponible | Scoring de elección financiera | Controlled Model Research License v1.2 | Hugging Face |
| YN-421m-3rounds (nativo) | 421M | no disponible | Scoring de elección financiera | Controlled Model Research License v1.2 | Hugging Face |
| YN-421m-mlx (seis rondas) | 421M | no disponible | Scoring de elección financiera | Controlled Model Research License v1.2 | Hugging Face |
| FinL-bilingual | 322M | no disponible | Scoring bilingüe (en/zh) | no disponible | Hugging Face |

No se dispone de comparativas con modelos de decisión financiera de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo puntúa alternativas discretas, por lo que no sirve para tareas generativas.
- La licencia Controlled Model Research License v1.2 restringe el uso comercial; es necesario revisar el texto completo antes de cualquier despliegue productivo.
- El modelo está entrenado principalmente en inglés; el rendimiento en otros idiomas no está documentado.
- Al ser un modelo de decisión sobre datos de encuestas, puede heredar sesgos de la población representada en el conjunto de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones erróneas en estados de hogar fuera de la distribución de entrenamiento.
- La longitud de contexto no está documentada, lo que limita el diseño de entradas largas.
- Los registros de entrenamiento y evaluación no se distribuyen con el modelo, lo que dificulta la auditoría completa.
- El motor GENESE/MAS del proyecto permanece privado, lo que limita la reproducibilidad de la simulación completa.
- El modelo tiene solo 23 descargas y 0 likes en Hugging Face, señal de adopción muy baja y escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/sharp-421m-3rounds-mlx
- Checkpoint nativo BF16: https://huggingface.co/ya9919/YN-421m-3rounds
- Runtime MLX de seis rondas: https://huggingface.co/ya9919/YN-421m-mlx
- Checkpoint bilingüe: https://huggingface.co/ya9919/YN-322m-mlx
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Repositorio del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Manuscrito S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-421m-3rounds-mlx/blob/main/LICENSE
