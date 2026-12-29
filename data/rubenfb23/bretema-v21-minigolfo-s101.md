# rubenfb23/bretema-v21-minigolfo-s101

## Resumen

Brétema v2.1 · Minigolfo · semilla 101 es un transformer causal de 97.692.081 parámetros (aproximadamente 97,7 millones) entrenado desde cero por el autor rubenfb23. El modelo se ha entrenado con 500 millones de predicciones y emplea un esquema de memoria de entrada poco convencional: cada pareja de tokens se representa mediante dos índices, uno por tabla, y las consultas se reinician en EOS. Está orientado a la investigación sobre predicción de texto y no incluye ajuste conversacional.

El modelo se distribuye en formato safetensors con código de inferencia personalizado (`custom_code`), lo que obliga a usar `trust_remote_code=True` y a auditar el código antes de ejecutarlo. Soporta cuatro idiomas ibéricos: castellano (es), catalán (ca), gallego (gl) y euskera (eu). Su relevancia es acotada: es un experimento de arquitectura y entrenamiento desde cero con un dataset propio (`rubenfb23/parametro-golfo-train`), no un modelo de propósito general listo para producción.

El repositorio ocupa 2,0 GB e incluye cinco cortes que usan la media móvil de pesos, siendo `ck_100` el corte final. La evaluación se realizó con lm-eval 0.4.13 y Transformers 4.57.6, con ventana de 1.000 tokens y prefijo 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con memoria de entrada por pares de tokens (dos índices, uno por tabla) y reinicio de consultas en EOS |
| Parametros totales | 97.692.081 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000 tokens (ventana empleada en evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer causal de 97,7 millones de parámetros entrenado desde cero con 500 millones de predicciones. La innovación principal reside en la memoria de entrada: cada pareja de tokens se codifica mediante dos índices, uno por tabla, y las consultas se reinician en EOS, lo que condiciona la forma en que el modelo atiende a secuencias largas. El repositorio incluye cinco cortes de pesos calculados con media móvil, siendo `ck_100` el corte final. El código de inferencia y el tokenizador oficial se distribuyen junto a los pesos.

Los datos de entrenamiento provienen del dataset `rubenfb23/parametro-golfo-train`. No se especifica en la información disponible la composición del dataset, el número exacto de tokens vistos ni si hubo etapas de RLHF o DPO. La evaluación se llevó a cabo con lm-eval 0.4.13 y Transformers 4.57.6, con una ventana de 1.000 tokens y prefijo 1. La ejecución emplea una sola semilla.

## Capacidades

- Predicción y puntuación de secuencias causales, sin relleno o con relleno a la derecha.
- Generación de texto autoregresiva básica en castellano, catalán, gallego y euskera.
- Scorings de probabilidad por token, útil para investigación sobre modelado del lenguaje.
- Soporte de relleno a la derecha en la interfaz de puntuación.
- No dispone de ajuste conversacional.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre arquitecturas de memoria: el esquema de doble índice por pareja de tokens permite estudiar alternativas a la atención estándar en secuencias de hasta 1.000 tokens.
- Evaluación de modelos pequeños en lenguas ibéricas: sirve como base para experimentos comparativos en es, ca, gl y eu con un modelo de menos de 100 millones de parámetros.
- Puntuación de perplejidad en corpus propios: la interfaz de scoring causal sin relleno o con relleno a la derecha permite medir probabilidades de secuencias para estudios lingüísticos.
- Ablación de checkpoints con media móvil: los cinco cortes disponibles (incluido `ck_100`) permiten analizar el efecto de la media móvil de pesos en la calidad de la predicción.
- Reproducción de recetas de entrenamiento desde cero: el repositorio y el dataset asociados permiten replicar el pipeline en un entorno aislado.
- Estudio de reinicio de consultas en EOS: el comportamiento del modelo al reiniciar consultas en EOS constituye un caso de análisis para ingeniería de contexto en modelos compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita la metodología de evaluación (lm-eval 0.4.13, Transformers 4.57.6, ventana de 1.000 tokens, prefijo 1), pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 200 MB en fp16 para los 97,7 millones de parámetros, más el overhead del entorno (tokenizador y código personalizado). No se dispone de datos sobre cuantización.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; no se requiere hardware de datacenter.
- Compatible con GPU consumer: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y superiores, así como ejecución en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` en Transformers 4.57.6 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La ventana máxima de 1.000 tokens limita el coste por secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Brétema v2.1 · Minigolfo · semilla 101 | 97,7 M | 1.000 tokens | no disponible | Hugging Face, safetensors + custom code | Entrenado desde cero, sin ajuste conversacional |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos equivalentes en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse desde cero con un dataset propio y limitado a cuatro idiomas, es probable que presente sesgos no medidos.
- Riesgo de alucinación: alto en generación libre, dado que no hay ajuste conversacional ni datos de alineación documentados.
- Limitación de contexto: la ventana es de 1.000 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitación de idioma: solo se declaran es, ca, gl y eu; el rendimiento fuera de esos idiomas no está garantizado.
- Licencia: no disponible en la información proporcionada; debe consultarse antes de cualquier uso comercial.
- Uso de código personalizado: requiere `trust_remote_code=True`; se recomienda revisar el código de la revisión concreta y ejecutarlo en un entorno aislado sin red.
- Una sola semilla de ejecución, lo que limita la reproducibilidad estadística de los resultados.
- No está destinado a producción conversacional ni a tareas de razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/rubenfb23/bretema-v21-minigolfo-s101
- Implementación y receta: https://github.com/cervanteslabs/parametro-golfo/tree/2085cac418fd6103c9177547f8ac584fd74ff970/bretema
- Datos y atribuciones (licencia y contribuciones): https://github.com/cervanteslabs/parametro-golfo/blob/2085cac418fd6103c9177547f8ac584fd74ff970/README.md#licencia-y-contribuciones
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
