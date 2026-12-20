# puretensor/Aion-1.0-Instruct-2.3B-NVFP4A16

## Resumen

Aion-1.0-Instruct-2.3B-NVFP4A16 es una cuantización de 4 bits (esquema W4A16) del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por PureTensor. El checkpoint mantiene los pesos de las capas `Linear` en 4 bits (formato FP4 E2M1 con escalas FP8 E4M3 por grupo de 16 y una escala FP32 por tensor) mientras que las activaciones, embeddings, `lm_head` y normas permanecen en BF16. El resultado es un repositorio de 1,88 GB frente a los 4,58 GB del modelo original en BF16.

La relevancia de esta ficha radica en que el autor publica una evaluación pareada contra el modelo BF16 de referencia: en MMLU completo (14 042 preguntas) la exactitud pasa de 54,88 a 54,60 y en GSM8K (1 319 problemas) de 61,26 a 61,33, sin diferencias estadísticamente significativas según el test de McNemar. La coincidencia de siguiente token con BF16 es del 90,3 % en WikiText-2 y del 92,8 % en conversaciones de chat.

Se trata de una publicación de prueba, sin afiliación ni respaldo de Microsoft, orientada a validar la receta GPTQ (`block_size` 128, `dampening_frac` 0,01, `actorder` estático) con llm-compressor sobre el modelo base. La información disponible sobre arquitectura interna, idiomas y entrenamiento del modelo original no está incluida en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, 28 bloques (según la model card del checkpoint cuantizado); detalles internos no disponibles |
| Parámetros totales | 2,3B (según el nombre del modelo); recuento sin verificar |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4A16 (W4A16): pesos 4-bit E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización GPTQ del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B en BF16 (sha256 del `model.safetensors` original: `6c779881...6984e`). Se cuantizan los pesos de todas las capas `Linear` de los 28 bloques transformer; quedan en BF16 los embeddings de tokens, la cabeza de salida atada, todas las normas y todas las activaciones. La receta usa llm-compressor 0.15.0 y compressed-tensors 0.20.1, con GPTQ de `block_size` 128, `dampening_frac` 0,01 y `actorder` estático. La calibración emplea 512 muestras de `mlabonne/open-perfectblend` con hasta 2 048 tokens por muestra.

El autor advierte de un sesgo en la calibración: 180 de las 512 muestras son problemas de matemáticas (MetaMathQA y Orca-Math, con MetaMathQA construida a partir de los conjuntos de entrenamiento de GSM8K y MATH) y 75 proceden de UltraChat, la misma familia de la que se extrae el conjunto de evaluación de chat. Por tanto, las columnas de GSM8K y chat pueden favorecer a las filas GPTQ; las columnas de MMLU y WikiText no están relacionadas con los datos de calibración.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) ni sobre innovaciones técnicas del modelo original.

## Capacidades

- Generación de texto conversacional en modo instructivo (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático básico: 61,33 de exact match en GSM8K según la evaluación del autor.
- Conocimiento general: 54,60 de exactitud en MMLU según la evaluación del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no figuran en la información.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de gama media o consumer con VRAM limitada: el checkpoint ocupa 1,88 GB en disco frente a 4,58 GB en BF16, lo que permite cargar el modelo en GPUs con 8 GB o menos de VRAM y deja margen para el contexto y el estado de inferencia.
- Servicio de chat conversacional de bajo coste: el modelo conserva el 92,8 % de coincidencia de siguiente token con BF16 en conversaciones de chat (KL media 0,022), por lo que es adecuado para asistentes conversacionales donde el ahorro de memoria prima sobre la fidelidad exacta al modelo original.
- Evaluación de recetas de cuantización: el repositorio incluye la receta completa de llm-compressor y métricas pareadas (McNemar, KL por token), lo que lo convierte en una referencia reproducible para validar GPTQ NVFP4A16 en modelos de 2-3B.
- Prototipado de aplicaciones de razonamiento matemático: con 61,33 en GSM8K, puede usarse en pipelines de resolución de problemas aritméticos de pocos pasos en entornos de desarrollo o pruebas.
- Generación de texto en entornos con restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución sin restricciones adicionales, siempre que se conserve el aviso de copyright.
- Inferencia en hardware con soporte FP4: el formato NVFP4 está pensado para GPUs con aceleración FP4 (por ejemplo, arquitecturas Blackwell); el checkpoint permite aprovechar esas unidades de cómputo con activaciones en 16 bits para preservar calidad.
- Investigación sobre degradación por cuantización: el autor publica una comparativa de siete variantes (W4A16, W4A4, round-to-nearest, escalas MSE) construidas desde los mismos pesos BF16, útil como material de estudio sobre el impacto de cuantizar activaciones frente a pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | BF16 (referencia) | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14 042 preguntas) | 54,88 | 54,60 | -0,28 | 541 perdidas, 502 ganadas, p = 0,24 |
| GSM8K, exact match (1 319 problemas) | 61,26 | 61,33 | +0,07 | 91 perdidas, 92 ganadas, p = 1,0 |
| WikiText-2, perplejidad (131 072 tokens) | 11,39 | 11,73 | +0,34 | no aplica |

Acuerdo con BF16 token a token:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131 072 | 0,039 | 0,31 | 90,3 % |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones) | 224 534 | 0,022 | 0,16 | 92,8 % |

Comparativa con otras variantes de 4 bits del mismo modelo base, medidas por el autor con el mismo arnés:

| Variante | Activaciones en 4 bits | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 de referencia | ninguna | 54,88 | 61,26 | 0 | 0 |
| GPTQ, solo pesos (este checkpoint) | ninguna | 54,60 | 61,33 | 0,039 | 0,022 |
| GPTQ, mixta (`q_proj`, `k_proj`) | parcial | 54,31 | 60,65 | 0,045 | 0,027 |
| GPTQ, mixta (`q_proj`, `k_proj`, `o_proj`) | parcial | 54,37 | 59,29 | 0,055 | 0,034 |
| GPTQ, mixta (`q_proj`, `k_proj`, `o_proj`, `down_proj`) | parcial | 54,02 | 57,62 | 0,064 | 0,042 |
| GPTQ, W4A4 (repo hermano) | todas | 52,74 | 55,12 | 0,095 | 0,077 |
| Round-to-nearest, solo pesos | ninguna | 52,65 | 50,34 | 0,098 | 0,281 |
| Escalas MSE expandidas, solo pesos | ninguna | 52,32 | 53,37 | 0,098 | 0,263 |

Notas del autor: MMLU y GSM8K se evalúan con las configuraciones por defecto de lm-evaluation-harness 0.4.13 sin plantilla de chat; GSM8K usa la puntuación flexible-extract. La divergencia KL se calcula sobre la distribución completa de siguiente token en ventanas de 1 024 tokens. Las cifras deben compararse entre sí y no con la model card del modelo base, cuyo setup de GSM8K es distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,88 GB en disco; los pesos cuantizados se cargan en aproximadamente esa cantidad de VRAM, más el estado de activaciones y contexto, que depende de la longitud de secuencia (no disponible).
- GPU recomendadas: no hay datos específicos del autor; por el formato NVFP4, las GPUs con aceleración FP4 nativa (arquitecturas Blackwell) son las que aprovechan el esquema. En GPUs sin soporte FP4, el checkpoint puede cargarse pero la ventaja de rendimiento puede reducirse.
- Compatibilidad con GPU consumer: con 1,88 GB de pesos, cabe en GPUs consumer de 8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) siempre que el runtime soporte compressed-tensors NVFP4.
- Opciones de despliegue: la model card usa `transformers` con `trust_remote_code=True`; el formato compressed-tensors es compatible con vLLM y con las herramientas de llm-compressor. Soporte de llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Aion-1.0-Instruct-2.3B-NVFP4A16 (este) | 2,3B (4 bits) | no disponible | 54,60 | 61,33 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B (BF16) | 2,3B | no disponible | 54,88 | 61,26 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B-NVFP4 (W4A4) | 2,3B (4 bits) | no disponible | 52,74 | 55,12 | MIT | Hugging Face (PureTensorAI) |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de benchmarks de otros modelos de 2-3B en la información proporcionada.

## Limitaciones y advertencias

- Publicación de prueba: el autor indica explícitamente que es un test release y que no está afiliado ni respaldado por Microsoft.
- Sesgo de calibración: 180 de 512 muestras son problemas matemáticos (MetaMathQA, Orca-Math) y 75 proceden de UltraChat; las métricas de GSM8K y chat pueden estar favorecidas para las filas GPTQ.
- Las salidas no son idénticas a BF16: coinciden en el siguiente token top aproximadamente el 90 % de las veces; en aplicaciones sensibles a la fidelidad exacta debe considerarse esta divergencia.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; el modelo base tiene 2,3B de parámetros y 54,6 en MMLU, lo que limita el conocimiento factual.
- Idiomas soportados: no disponibles; no puede asumirse cobertura multilingüe.
- Restricciones de licencia: MIT, sin restricciones para uso comercial, pero debe conservarse el aviso de copyright y la licencia del modelo base.
- Compatibilidad de runtime: requiere `trust_remote_code=True` y soporte de compressed-tensors `nvfp4-pack-quantized`; no se ha confirmado el soporte en todos los motores de inferencia.
- El recuento de parámetros de 2,3B procede del nombre del modelo y no ha sido verificado.
- La longitud de contexto no está documentada en la información disponible, lo que impide dimensionar despliegues con ventanas largas.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/puretensor/Aion-1.0-Instruct-2.3B-NVFP4A16
- Modelo base en BF16: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Licencia del modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
- Variante W4A4 (repo hermano): https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4
- Conjunto de calibración: `mlabonne/open-perfectblend` (referenciado en la model card)
- Conjunto de evaluación de chat: `HuggingFaceH4/ultrachat_200k` (referenciado en la model card)
