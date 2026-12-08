# Nickyang/Qwen3.6-35B-A3B-Razor-28B-A4B-E192of256

## Resumen

Qwen3.6-35B-A3B-Razor-28B-A4B-E192of256 es una variante podada del modelo MoE Qwen3.6-35B-A3B, publicada por el usuario Nickyang. La poda se ha realizado con RAZOR, un metodo de poda de expertos sin entrenamiento (training-free) descrito en el paper arXiv:2609.30465 de Mingyang Song y Mao Zheng. El resultado conserva 192 de los 256 expertos enrutados de cada capa MoE, lo que reduce los parametros totales de 35B a 27,7B (27,0B sin el modulo MTP) manteniendo intactos los parametros activos por token (~3B).

La relevancia de este checkpoint es practica: reduce el almacenamiento de expertos aproximadamente un 25% sin modificar la atencion, el experto compartido, los embeddings, la LM head ni las filas restantes del router, de modo que el coste computacional por token es esencialmente el mismo que el del modelo base. Es un ejemplo de compresion de modelos MoE orientada a despliegue con memoria limitada, no a acelerar la inferencia.

El modelo se distribuye en formato safetensors en bfloat16 con tensores de expertos apilados, requiere una build de Transformers con la implementacion nativa `qwen3_5_moe` y hereda la licencia Apache-2.0 del modelo base. El repositorio ocupa 55,4 GB y acumula 30 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.5, `qwen3_5_moe`) con modulo de prediccion multi-token (MTP) |
| Parametros totales | 27.692.058.480 (27,7B; 27,0B excluyendo el modulo MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, tensores de expertos apilados) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas decodificadoras MoE, 256 expertos enrutados por capa, top-k de 8 expertos activos por token y 1 experto compartido. Incluye ademas una capa de prediccion multi-token (MTP). Este checkpoint aplica RAZOR, que elimina un cuarto de los expertos enrutados (ratio 0,25) en cada capa, incluida la capa MTP, dejando 192 expertos por capa.

RAZOR no mide la frecuencia ni la magnitud de activacion de un experto, sino si la computacion restante puede sustituir su funcion. Para un token enrutado al conjunto S con pesos normalizados, calcula el residuo de consenso de cada experto respecto a la mezcla enrutada y estima el cambio exacto de salida local al eliminar un experto, teniendo en cuenta la promocion del siguiente experto no seleccionado por el router. Las puntuaciones se agregan mediante la raiz cuadrada de la media condicional sobre los tokens de calibracion enrutados a cada experto y se retienen los de mayor puntuacion por capa.

No hubo actualizaciones de gradiente ni entrenamiento de recuperacion: los pesos retenidos son los originales del modelo base. La calibracion uso filas de 32.768 tokens del corpus multidominio RazorCal (2.048 muestras). El conjunto de expertos retenidos depende de la muestra de calibracion, por lo que una ejecucion independiente reproduce el procedimiento pero no exactamente este conjunto; el manifiesto `kept_expert_indices.json` permite verificarlo con `razor verify`.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto: la pipeline declarada es `image-text-to-text`, lo que indica capacidad multimodal heredada del base.
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas de forma independiente tras la poda.
- Soporte de tool calling y function calling: no documentado en la model card de este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card de este checkpoint.
- Capacidades multilingues: no disponibles; el autor no declara lista de idiomas.
- Modo thinking: no documentado en la model card de este checkpoint.

## Casos de uso

- Despliegue en memoria limitada: al reducir el almacenamiento de expertos un 25%, permite servir un modelo de la familia Qwen3.6 MoE en nodos con menos VRAM o disco que el modelo base, manteniendo el mismo coste por token.
- Evaluacion comparativa de tecnicas de poda: sirve como referencia reproducible para medir la perdida de calidad de RAZOR frente al base, usando el manifiesto de expertos y el comando `razor verify`.
- Investigacion sobre enrutamiento MoE: al conservar intactos router, experto compartido y atencion, permite estudiar como cambia la distribucion de enrutamiento al eliminar expertos.
- Generacion de texto conversacional: uso directo con `transformers` y `apply_chat_template` para prototipos de asistentes, con la advertencia de validar la calidad frente al base.
- Prototipado multimodal: la pipeline `image-text-to-text` permite experimentar con entradas de imagen y texto, aunque la model card no documenta el rendimiento tras la poda.
- Base para cuantizacion y despliegue en produccion: al ser un checkpoint safetensors estandar, puede convertirse a otros formatos y cuantizarse, aunque no se publican recetas ni resultados de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de retencion frente al modelo base; solo indica de forma cualitativa que la retencion en benchmarks no garantiza generacion estable.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y cache KV; no disponible la cifra oficial del autor.
- VRAM estimada en cuantizacion de 8 bits: del orden de 28 GB para pesos, estimacion derivada del tamano, no publicada por el autor.
- VRAM estimada en cuantizacion de 4 bits: del orden de 14-16 GB para pesos, estimacion derivada, no publicada por el autor.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) solo con cuantizacion agresiva y posible offload.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, aunque no hay confirmacion del autor ni recetas publicadas.
- Opciones de despliegue: `transformers` con una build que incluya `qwen3_5_moe`; vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; el autor indica que el coste computacional por token es esencialmente el mismo que el del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Expertos por capa | Contexto | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (RAZOR 192/256) | 27,7B | ~3B | 192 | no disponible | Apache-2.0 |
| Qwen3.6-35B-A3B (base) | 35B | ~3B | 256 | no disponible | Apache-2.0 |
| Qwen3.6-35B-A3B-RAZOR-19B-A3B-E128of256 | 19B | ~3B | 128 | no disponible | Apache-2.0 |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos es con perdida: la retencion en benchmarks y la fidelidad predictiva no garantizan generacion estable.
- El paper reporta cambios en diversidad, formato y comportamiento de terminacion de las respuestas, incluso cuando la precision en tareas se conserva en gran medida.
- El corpus de calibracion es multidominio pero finito; el comportamiento en dominios alejados de el no esta caracterizado por las mediciones publicadas.
- El conjunto exacto de expertos retenidos depende de la muestra de calibracion; no es reproducible bit a bit entre ejecuciones independientes.
- No hay lista declarada de idiomas soportados ni datos de sesgos del checkpoint podado.
- Riesgo de alucinacion: no cuantificado para este checkpoint; debe evaluarse en la carga de trabajo propia antes de desplegar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor recomienda evaluar en la carga de trabajo propia antes de produccion.
- Requiere una build de Transformers con implementacion nativa `qwen3_5_moe`; las versiones estandar pueden no cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Nickyang/Qwen3.6-35B-A3B-Razor-28B-A4B-E192of256
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante alternativa (128 expertos): https://huggingface.co/Nickyang/Qwen3.6-35B-A3B-RAZOR-19B-A3B-E128of256
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Codigo RAZOR: https://github.com/nick7nlp/Razor
- Corpus de calibracion RazorCal: https://github.com/nick7nlp/Razor/tree/main/data
- Licencia de datos RazorCal: https://github.com/nick7nlp/Razor/blob/main/data/LICENSE-DATA
