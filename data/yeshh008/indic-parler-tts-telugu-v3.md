# yeshh008/indic-parler-tts-telugu-v3

## Resumen

`yeshh008/indic-parler-tts-telugu-v3` es un ajuste fino (fine-tune) del modelo de síntesis de voz `ai4bharat/indic-parler-tts` orientado al telugu (`te`), publicado por el usuario yeshh008 bajo el paraguas de "YuLabs". El modelo parte de Parler-TTS, una arquitectura de text-to-speech basada en transformers que genera audio condicionado por una descripción textual de la voz, y se ha entrenado sobre el corpus Rasa Telugu. El repositorio ocupa 22,5 GB y contiene pesos en formato safetensors con 937.803.241 parámetros según los metadatos del Hub.

La relevancia de esta ficha es, sobre todo, como advertencia: el propio autor declara en la model card que se trata de un **experimento que rinde peor que el modelo base**, con un MOS de 2,7 y un CER del 3,2 %, frente al MOS de 3,14 y el CER del 2,3 % de `ai4bharat/indic-parler-tts`. La razón aducida es que el modelo base ya estaba entrenado con Rasa Telugu, por lo que el ajuste fino no aporta y degrada la calidad. Para producción en telugu, el autor recomienda explícitamente otro modelo de su catálogo: `yeshh008/yulabs-telugu-tts` (MOS 3,66, CER 1,5 %).

Aunque la model card se etiqueta con `language: [te]` y la librería es `transformers`, el pipeline declarado en el Hub es `text-generation`, lo que constituye una inconsistencia de metadatos: la tarea real es síntesis de voz (TTS), no generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parler-TTS (transformer de síntesis de voz condicionado por descripción textual); detalles internos no disponibles |
| Parametros totales | 937.803.241 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Telugu (`te`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `ai4bharat/indic-parler-tts`, un sistema TTS de la familia Parler-TTS en el que la generación de audio se condiciona mediante una descripción textual de la voz (estilo, tono, velocidad, ruido de fondo, etc.). No se dispone de información detallada sobre el número de capas, dimensión de los embeddings, códec de audio empleado ni configuración del tokenizador acústico en la información proporcionada.

El entrenamiento consiste en un ajuste fino sobre el corpus Rasa Telugu a partir del modelo base `ai4bharat/indic-parler-tts`. No se documentan en la información disponible el número de tokens o de horas de audio utilizadas, la composición exacta del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO (poco habituales en TTS). El autor señala que el ajuste fino resultó contraproducente porque el modelo base ya incluía Rasa Telugu en su entrenamiento, lo que sugiere un caso de sobreajuste o de redundancia de datos más que una mejora efectiva.

## Capacidades

- Síntesis de voz (text-to-speech) en telugu a partir de texto escrito.
- Condicionamiento de la voz mediante descripción textual, heredado de la arquitectura Parler-TTS (control de estilo, tono y características de locución, en la medida en que el ajuste fino lo preserve).
- Generación de audio en un único idioma: telugu (`te`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- No se documenta soporte multilingüe más allá del telugu.
- No se documentan capacidades de visión, audio de entrada ni otras modalidades distintas de la salida de audio TTS.

## Casos de uso

- **Locución de contenidos en telugu para experimentación**: el modelo puede generar audio a partir de texto en telugu para probar voces y estilos en prototipos, aunque el propio autor advierte de que la calidad queda por debajo del modelo base.
- **Evaluación comparativa de ajustes finos**: sirve como caso de estudio de un fine-tune que degrada el rendimiento respecto al base, útil para investigar sobreajuste en TTS y para calibrar metodologías de evaluación (MOS, CER).
- **Generación de datasets sintéticos de audio en telugu**: en pipelines de aumento de datos o de prueba de sistemas ASR en telugu, siempre que se acepte un CER del 3,2 % y un MOS de 2,7.
- **Pruebas de integración con la librería `transformers`**: al estar empaquetado con la librería `transformers` y pesos safetensors, puede usarse para validar pipelines de carga de modelos Parler-TTS en entornos de desarrollo.
- **Doblaje y narración de bajo riesgo**: para contenidos internos, demos o material no crítico donde la fidelidad de la voz no sea un requisito estricto.
- **Investigación sobre condicionamiento textual de voz**: permite estudiar cómo responde el modelo a descripciones de estilo en telugu tras el ajuste fino, comparándolo con el modelo base.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor:

| Metrica | Este modelo (v3) | Modelo base (`ai4bharat/indic-parler-tts`) | `yeshh008/yulabs-telugu-tts` |
|---|---|---|---|
| MOS | 2,7 | 3,14 | 3,66 |
| CER | 3,2 % | 2,3 % | 1,5 % |

El autor indica además que `yeshh008/yulabs-telugu-tts` supera a Sarvam Bulbul v3, aunque no se aportan cifras de esa comparación en la información disponible. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~938 millones de parámetros en precisión completa (fp32) ocuparía aproximadamente 3,75 GB solo en pesos, y en fp16/bf16 alrededor de 1,9 GB; a ello habría que sumar el coste del códec de audio y de los buffers de generación, no documentados.
- **GPU recomendadas**: no disponible. Por tamaño, el modelo es compatible con GPU de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- **Cabe en consumer GPU**: previsiblemente sí por número de parámetros, aunque no se confirma en la documentación.
- **Opciones de despliegue**: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM y no directamente aplicables a TTS).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MOS / CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yeshh008/indic-parler-tts-telugu-v3` | 937.803.241 | No disponible | 2,7 / 3,2 % | Apache 2.0 | Hugging Face |
| `ai4bharat/indic-parler-tts` (base) | No disponible en la información | No disponible | 3,14 / 2,3 % | No disponible en la información | Hugging Face |
| `yeshh008/yulabs-telugu-tts` | No disponible en la información | No disponible | 3,66 / 1,5 % | No disponible en la información | Hugging Face |
| Sarvam Bulbul v3 | No disponible en la información | No disponible | No disponible (el autor afirma que yulabs-telugu-tts lo supera) | No disponible en la información | No disponible en la información |

La comparativa muestra que este ajuste fino es inferior tanto al modelo base como a la alternativa recomendada por el propio autor.

## Limitaciones y advertencias

- **Rendimiento inferior al modelo base**: el autor reconoce explícitamente que el ajuste fino empeora la calidad (MOS 2,7 frente a 3,14; CER 3,2 % frente a 2,3 %). No se recomienda su uso en producción.
- **Redundancia de datos de entrenamiento**: el modelo base ya incluía Rasa Telugu, lo que probablemente provocó sobreajuste o degradación durante el ajuste fino.
- **Idioma único**: solo telugu; no hay soporte documentado de otros idiomas.
- **Riesgo de artefactos de audio**: con un MOS de 2,7 y un CER del 3,2 %, cabe esperar errores de pronunciación y calidad de voz limitada, aunque no se detallan tipos concretos de fallo.
- **Sesgos**: no se documentan sesgos conocidos, pero al entrenarse sobre un corpus concreto (Rasa Telugu) puede heredar sesgos de dominio y de locutores del dataset.
- **Licencia**: Apache 2.0 permite uso comercial, pero al derivar de `ai4bharat/indic-parler-tts` conviene verificar las condiciones del modelo base y de los datos de entrenamiento (Rasa Telugu) antes de un despliegue comercial.
- **Inconsistencia de metadatos**: el pipeline del Hub figura como `text-generation` cuando la tarea real es TTS; esto puede confundir a herramientas automáticas de descubrimiento.
- **Documentación escasa**: no hay información sobre cuantizaciones, contexto, hardware ni detalles de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/indic-parler-tts-telugu-v3
- Modelo base: https://huggingface.co/ai4bharat/indic-parler-tts
- Alternativa recomendada por el autor: https://huggingface.co/yeshh008/yulabs-telugu-tts
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
