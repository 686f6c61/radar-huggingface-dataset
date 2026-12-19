# Pavithrapn-01/sentiment-analyzer-merged

## Resumen

`Pavithrapn-01/sentiment-analyzer-merged` es un ajuste fino del modelo `google/gemma-2b` orientado a clasificacion de sentimiento en tres categorias (positivo, negativo y neutro). El autor aplico LoRA (Low-Rank Adaptation) sobre el modelo base y posteriormente fusiono el adaptador con los pesos originales mediante `merge_and_unload()` de PEFT, generando un modelo autonomo en formato safetensors y precision FP16 que no requiere cargar el adaptador por separado.

El proyecto tiene un caracter marcadamente demostrativo: el conjunto de entrenamiento consta de 8 ejemplos (3 positivos, 3 negativos, 2 neutros) y 50 pasos de entrenamiento, lo que el propio autor reconoce como insuficiente para generalizacion fiable. El modelo conserva la arquitectura Gemma 2B original (GemmaForCausalLM, transformer decoder-only) y se distribuye con pipeline `text-generation`, por lo que la clasificacion se realiza generando texto tras un prompt del tipo "Review: ... Sentiment:".

Su relevancia es limitada en terminos de rendimiento, pero resulta util como referencia practica del flujo completo de fine-tuning con LoRA, fusion de adaptadores y despliegue en Hugging Face Transformers. El repositorio ocupa 5,0 GB y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GemmaForCausalLM (transformer decoder-only) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el modelo base es `google/gemma-2b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos publicados); el entrenamiento se realizo con cuantizacion de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2b`, un transformer causal decoder-only de la familia Gemma de Google. Sobre el se aplico un adaptador LoRA con rango r=8, alpha=16, dropout=0,05 y modulos objetivo `q_proj` y `v_proj`, con tipo de tarea `CAUSAL_LM`. El entrenamiento se ejecuto con cuantizacion de 4 bits y precision FP16, learning rate 0,0002, batch size por dispositivo de 2 y 50 pasos totales sobre 8 ejemplos etiquetados.

Tras el ajuste, el adaptador se fusiono con el modelo base mediante PEFT (`merge_and_unload()`) y el resultado se guardo en safetensors a FP16 junto con el tokenizer. No se documenta el numero de tokens de entrenamiento, la composicion del dataset mas alla del recuento por clase, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Gemma 2B.
- Clasificacion de sentimiento en tres etiquetas: Positive, Negative y Neutral, mediante generacion de texto tras un prompt "Review: ... Sentiment:".
- Extraccion de la etiqueta predicha mediante expresion regular sobre la salida generada (el autor proporciona la funcion `predict_sentiment`).
- Carga directa con Hugging Face Transformers sin necesidad de adjuntar el adaptador LoRA.
- Compatibilidad con text-generation-inference y endpoints del Hub segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de resenas de producto en prototipos academicos: el modelo acepta un prompt con la resena y devuelve una etiqueta de sentimiento, util para validar el flujo de fine-tuning con LoRA antes de escalar a un dataset real.
- Demostracion docente de fusion de adaptadores PEFT: sirve como ejemplo reproducible de como aplicar LoRA sobre Gemma 2B, fusionar pesos y publicar un modelo autonomo en el Hub.
- Evaluacion comparativa de pipelines de despliegue: al ser un modelo pequeno en FP16, permite probar integraciones con Transformers, TGI o vLLM en entornos de laboratorio.
- Generacion de etiquetas preliminares en conjuntos muy pequenos: para lotes reducidos de texto en ingles donde se acepte una calidad limitada y se revise manualmente la salida.
- Base para nuevos ajustes incrementales: el modelo fusionado puede servir como punto de partida para un segundo ciclo de LoRA con un dataset mayor, aprovechando que ya incorpora el adaptador original.
- Pruebas de extraccion de etiquetas con regex: el patron de generacion "Sentiment: <etiqueta>" facilita el parseo en scripts de evaluacion automatica.

## Benchmarks y rendimiento

El autor reporta una evaluacion externa en la plataforma TPN Workbench con el benchmark ARC Challenge (`arc_challenge`), motor `lm_eval` y backend vLLM, completada el 19 de diciembre de 2026. La informacion proporcionada no incluye la puntuacion obtenida, por lo que no se puede presentar una tabla de resultados numericos.

| Evaluacion | Benchmark | Motor | Backend | Resultado |
|---|---|---|---|---|
| TPN Workbench | ARC Challenge (`arc_challenge`) | `lm_eval` | vLLM | No disponible |

Ademas, el autor documento tres pruebas de humo de inferencia (una resena positiva, una negativa y una neutra) en las que el modelo devolvio la etiqueta esperada. El propio autor advierte que no son una evaluacion formal y que no se han establecido accuracy, precision, recall, F1 ni matriz de confusion sobre un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5 GB de pesos mas overhead de activaciones y cache KV; el repositorio ocupa 5,0 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). En GPUs de 4-6 GB seria necesario cuantizar a 8 o 4 bits.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en FP16; en 4-6 GB mediante cuantizacion.
- Opciones de despliegue: Hugging Face Transformers (con `device_map="auto"`), text-generation-inference (TGI), vLLM (usado por el autor en la evaluacion ARC), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Pavithrapn-01/sentiment-analyzer-merged` | Base Gemma 2B (recuento no verificado) | No disponible | Clasificacion de sentimiento (generativa) | No disponible | Hugging Face |
| `google/gemma-2b` | 2B | No disponible en la informacion | Generacion de texto general | Gemma Terms of Use | Hugging Face |
| Modelos de clasificacion de sentimiento tipo BERT/RoBERTa | 110M-355M | 512 tokens tipicos | Clasificacion discriminativa | MIT/Apache en la mayoria | Hugging Face |

La comparativa con alternativas especificas de clasificacion de sentimiento no esta disponible en la informacion proporcionada. Frente al modelo base `google/gemma-2b`, la diferencia principal es el ajuste LoRA para la tarea de sentimiento, aunque con solo 8 ejemplos de entrenamiento la mejora real no esta cuantificada.

## Limitaciones y advertencias

- El conjunto de entrenamiento tiene solo 8 ejemplos y 50 pasos, lo que el autor reconoce como insuficiente para generalizacion fiable o uso en produccion.
- No se han publicado metricas formales de evaluacion (accuracy, F1, matriz de confusion) sobre un conjunto de test independiente.
- Riesgo elevado de alucinacion y de etiquetas incorrectas fuera de los patrones vistos en entrenamiento.
- La licencia no esta declarada en el repositorio, lo que impide determinar las condiciones de uso comercial; ademas, el modelo base Gemma tiene sus propios terminos de uso que deben respetarse.
- Los idiomas soportados no estan documentados; el modelo base Gemma 2B esta orientado principalmente al ingles.
- La longitud de contexto no se especifica en la informacion disponible.
- El modelo se distribuye como generador de texto, no como clasificador discriminativo, por lo que requiere parseo de la salida (el autor usa una expresion regular) y puede fallar si la generacion no contiene una etiqueta reconocible.
- La evaluacion ARC Challenge figura como completada pero sin puntuacion publicada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pavithrapn-01/sentiment-analyzer-merged
- Modelo base: https://huggingface.co/google/gemma-2b
