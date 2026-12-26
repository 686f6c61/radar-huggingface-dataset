# vyasankit/granite-4.0-micro

## Resumen
`vyasankit/granite-4.0-micro` es un ajuste fino por SFT del modelo base `ibm-granite/granite-4.0-micro` de IBM, publicado por el usuario vyasankit el 25 de diciembre de 2026. El ajuste se ha realizado sobre el conjunto de datos `HuggingFaceH4/Multilingual-Thinking`, orientado a entrenar capacidades de razonamiento multilingue, usando la libreria TRL de Hugging Face. El artefacto resultante se distribuye en formato `safetensors` y es compatible con `transformers` y con endpoints.

El problema que aborda es la adaptacion de un modelo pequeno de la familia Granite 4.0 a tareas de razonamiento explicito y multilingue mediante una unica fase de aprendizaje supervisado. Es relevante porque demuestra un flujo de trabajo reproducible y ligero (el repositorio ocupa 0,1 GB) para especializar modelos base abiertos, aunque al tratarse de un experimento personal con cero descargas y cero likes, su validacion en produccion es practicamente inexistente.

La ficha se centra en los datos disponibles en la model card y en los metadatos del repositorio. Los detalles arquitectonicos internos, el numero de parametros y los resultados de evaluacion no se han publicado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `ibm-granite/granite-4.0-micro`; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se especifican cuantizaciones GGUF o GPTQ) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento es multilingue, pero no se listan idiomas) |
| Licencia | no disponible (la model card declara un campo `licence: license` generico) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
El modelo parte de `ibm-granite/granite-4.0-micro` y se ha ajustado mediante aprendizaje supervisado (SFT) con TRL 1.20.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. El dataset empleado es `HuggingFaceH4/Multilingual-Thinking`, un conjunto orientado a generar trazas de razonamiento en varios idiomas. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros como tasa de aprendizaje o numero de epocas.

No hay informacion sobre innovaciones tecnicas especificas del ajuste ni sobre si se aplicaron fases adicionales de RLHF, DPO o RL. La model card menciona implicita o explicitamente el formato de razonamiento con etiquetas think asociado al dataset, pero no se describe el esquema exacto de plantilla utilizado.

## Capacidades
- Generacion de texto condicionada a conversacion mediante el pipeline `text-generation` de `transformers`.
- Razonamiento explicito: el ajuste sobre `Multilingual-Thinking` sugiere capacidad para producir trazas de razonamiento antes de la respuesta, aunque no se documenta el formato.
- Multilingueismo: entrenado sobre un dataset multilingue, pero sin lista de idiomas soportados.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Prototipado de razonamiento multilingue: el modelo puede usarse en entornos de investigacion para probar la generacion de cadenas de razonamiento en varios idiomas sobre el ajuste ligero del base, aprovechando que el repositorio cabe en 0,1 GB y se carga directamente con `transformers`.
- Experimentacion academica con SFT: sirve como referencia reproducible de un pipeline TRL sobre el dataset `Multilingual-Thinking`, util para comparar hiperparametros o tecnicas de ajuste.
- Generacion de texto conversacional en demos internas: el fragmento de quick start muestra su uso para responder preguntas abiertas con `pipeline("text-generation")`, adecuado para entornos de prueba con GPU unica.
- Evaluacion de specialised checkpoints: al ser un fine-tune sobre `granite-4.0-micro`, puede integrarse en suites de evaluacion para medir la ganancia del SFT frente al base en tareas de razonamiento.
- Base para nuevos ajustes: dado que es un artefacto pequeno y abierto en formato `safetensors`, puede servir como punto de partida para ajustes adicionales con LoRA o QLoRA en un solo GPU.
- Despliegue de bajo coste en endpoints de Hugging Face: al estar marcado como `endpoints_compatible`, es candidato para pruebas de inferencia gestionada a pequena escala, siempre que el licenciamiento del base lo permita.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,1 GB en `safetensors`, lo que sugiere un checkpoint muy pequeno (probablemente cuantizado o de baja precision), pero no se especifica la configuracion.
- GPU recomendadas: no disponible; el quick start usa `device_map="auto"`, por lo que puede ejecutarse en la GPU disponible.
- Cabe en consumer GPU: probablemente si, dado el tamano del repositorio (0,1 GB), pero no se confirma.
- Opciones de despliegue: `transformers` (`pipeline`), endpoints compatibles. No se documentan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vyasankit/granite-4.0-micro` | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| `ibm-granite/granite-4.0-micro` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros fine-tunes sobre `granite-4.0-micro` | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al ser un fine-tune de un base de IBM sobre un dataset publico, podria heredar los sesgos del dataset y del base, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; los modelos pequenos ajustados con SFT son especialmente propensos a fabricar contenido en razonamientos largos.
- Limitaciones de contexto: la longitud de contexto del base no se especifica en la informacion disponible.
- Idioma: aunque el dataset es multilingue, no se listan idiomas cubiertos ni su calidad relativa.
- Restricciones de licencia: la licencia no esta declarada (la model card usa un campo generico `licence: license`), por lo que no puede asumirse uso comercial sin verificar la licencia del base `ibm-granite/granite-4.0-micro` y del dataset `HuggingFaceH4/Multilingual-Thinking`.
- Validacion practica nula: el repositorio no tiene descargas ni likes, y no se han publicado benchmarks ni evaluciones de la calidad del ajuste; debe tratarse como un experimento no validado.
- Entrenamiento con una sola fase SFT y sin alineamiento adicional documentado (RLHF/DPO), lo que puede degradar la utilidad del modelo base en formato de chat.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vyasankit/granite-4.0-micro
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/Multilingual-Thinking
- Repositorio TRL: https://github.com/huggingface/trl
