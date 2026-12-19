# Useruser2statsaltalt/MathSupra

## Resumen

MathSupra es un ajuste fino (fine-tune) del modelo base SupraLabs/Supra-50M-Reasoning, desarrollado por el usuario Useruser2statsaltalt y publicado en Hugging Face. Se trata de un modelo de lenguaje de tipo transformer con arquitectura Llama y 51.786.240 parámetros totales (aproximadamente 50M), orientado a la generación de texto con énfasis en razonamiento matemático. El modelo se ha entrenado sobre un subconjunto de 25.000 ejemplos del dataset mrfakename/basic-math-10m durante una única época.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado para ejecución en CPU, lo que lo sitúa en la categoría de modelos pequeños de lenguaje (SLM) pensados para entornos con recursos muy limitados. Su relevancia es limitada: se trata de un experimento comunitario con 24 descargas y 1 like en el momento de la consulta, y el propio autor reconoce en la model card que los ajustes realizados no lograron mejorar sustancialmente la capacidad de razonamiento del modelo.

El dato de rendimiento declarado (GSM8K 0-shot con valor 1,0 en la métrica extractive_match) corresponde a un 1,00 % de precisión según la propia model card, lo que confirma que el modelo no resuelve problemas matemáticos de forma fiable y debe considerarse un artefacto experimental más que una herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`) |
| Parametros totales | 51.786.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Llama, según la etiqueta `llama` del repositorio, con 51.786.240 parámetros. No se dispone de información detallada sobre el número de capas, dimensiones de atención, mecanismo de atención (estándar o lineal), ni sobre el uso de decodificación especulativa u otras optimizaciones. El tamaño del repositorio es de 0,2 GB, coherente con un modelo de ~50M de parámetros en precisión completa o media precisión.

El entrenamiento consistió en un ajuste fino sobre un subconjunto de 25.000 ejemplos del dataset `mrfakename/basic-math-10m`, durante una sola época, partiendo del modelo base `SupraLabs/Supra-50M-Reasoning`. No se documenta el uso de RLHF, DPO, ni de técnicas de alineación adicionales. La model card indica que el modelo fue "corregido múltiples veces" para intentar hacerlo más inteligente, pero una nota del 19 de diciembre de 2026 aclara que esos ajustes no lograron el objetivo. No se especifica la composición completa del dataset de entrenamiento ni el número total de tokens procesados.

## Capacidades

- Generación de texto en inglés.
- Razonamiento matemático básico, aunque con precisión muy baja (1,00 % en GSM8K 0-shot según el autor).
- Ejecución en CPU, según la etiqueta `cpu` del repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Experimentación educativa con modelos pequeños: el modelo sirve para estudiar el efecto de un ajuste fino breve sobre un SLM de ~50M de parámetros y comparar su comportamiento antes y después del fine-tune.
- Pruebas de pipelines de inferencia en CPU: al ser un modelo de 0,2 GB, permite validar flujos de carga con `transformers` o `llama.cpp` en máquinas sin GPU.
- Investigación sobre degradación de capacidades: útil para analizar cómo un ajuste fino con un dataset matemático reducido (25.000 ejemplos, 1 época) afecta al rendimiento en tareas de razonamiento.
- Generación de texto de relleno en prototipos: puede emplearse como modelo de sustitución en demos de interfaces de chat donde no se requiera calidad lingüística alta.
- Benchmarking de infraestructura: sirve como carga de trabajo ligera para medir latencia y throughput en entornos de despliegue (vLLM, TGI, Ollama) antes de escalar a modelos mayores.
- Reproducción de experimentos comunitarios: permite replicar el ajuste fino sobre `mrfakename/basic-math-10m` y verificar los resultados declarados en el leaderboard Open SLM Leaderboard.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Benchmark | Metrica | Valor | Fuente |
|---|---|---|---|
| GSM8K (test, 0-shot) | extractive_match | 1,0 (1,00 % de precisión según la model card) | Open SLM Leaderboard (AxiomicLabs) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (modelo de ~51,8M parámetros, repositorio de 0,2 GB); en cuantización de 4 bits el peso sería de aproximadamente 25-30 MB.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo está etiquetado para CPU y no requiere acelerador.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o CPUs sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), `llama.cpp`, `Ollama` y `vLLM` son compatibles en principio con el formato safetensors y la arquitectura Llama, aunque no se documenta compatibilidad verificada con cada uno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MathSupra | 51,8M | no disponible | 1,00 % (0-shot, declarado) | Apache 2.0 | Hugging Face |
| SupraLabs/Supra-50M-Reasoning (base) | ~50M | no disponible | no disponible | no disponible | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se ofrece a título orientativo: no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, y MathSupra es un modelo experimental de nicho con un rendimiento matemático muy inferior al de los SLM de referencia de la comunidad.

## Limitaciones y advertencias

- Precisión matemática muy baja: 1,00 % en GSM8K 0-shot, según el propio autor; el modelo no es fiable para resolver problemas matemáticos.
- El autor reconoce explícitamente que los ajustes realizados "no lo hicieron realmente inteligente", por lo que no debe esperarse mejora sustancial sobre el modelo base.
- Riesgo alto de alucinación y de generación de texto incoherente, dado el tamaño reducido y el entrenamiento limitado (1 época, 25.000 ejemplos).
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada; no se recomienda su uso en conversaciones multi-turno largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no tiene calidad suficiente para producción.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- El resultado de GSM8K está marcado como no verificado (`verified: false`) en el model-index.
- Modelo con muy baja adopción (24 descargas, 1 like) y sin mantenimiento documentado más allá de la actualización de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Useruser2statsaltalt/MathSupra
- Modelo base: https://huggingface.co/SupraLabs/Supra-50M-Reasoning
- Dataset de entrenamiento: https://huggingface.co/datasets/mrfakename/basic-math-10m
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
