# Ulomaster/GPTNeo-Nawasena-small

## Resumen

GPTNeo-Nawasena-small es un modelo de generacion de texto basado en GPT-Neo, publicado por el usuario Ulomaster bajo el nombre de proyecto Hll-AI Production. Su proposito declarado es construir historias de forma creativa, inspirado en el modelo Griffin de AI Dungeon, y se ha afinado con una coleccion de novelas ligeras japonesas traducidas al ingles.

El modelo es muy pequeno y su entrenamiento fue muy limitado: el autor indica que solo dispuso de 12 horas de computo en una GPU T4 de 15 GB en Google Colab y un dataset de aproximadamente 100 MB como maximo (el propio dataset, denominado dataset_light_novel_EN, se describe con 38,7 MB en una version y 73,4 MB en una actualizacion posterior). El autor reconoce explicitamente que el resultado es "inestable" y que la longitud de contexto es muy reducida.

Es relevante unicamente como ejemplo de fine-tuning comunitario de bajo coste sobre una arquitectura GPT-Neo, no como modelo competitivo para produccion. Tiene 57 descargas y 0 likes en Hugging Face, sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer autoregresivo de tipo decoder-only) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor la describe como "very small number of Context Sizes") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch / safetensors mediante la libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de GPT-Neo, la arquitectura transformer autoregresiva de tipo decoder-only con atencion causal. Se trata de un fine-tuning sobre pesos GPT-Neo, segun indica la model card en el campo "Finetuned from model". No se especifica el tamano concreto de la variante de GPT-Neo utilizada ni el numero de capas, cabezas o dimension de embedding. El tamano del repositorio es de 2,1 GB, lo que sugiere pesos en punto flotante de 32 bits de un modelo del orden de cientos de millones de parametros, aunque el dato exacto no esta publicado.

El entrenamiento se realizo durante 12 horas en una GPU T4 de 15 GB en la version gratuita de Google Colab, con una emision estimada de 0,47 kg de CO2eq. Los datos provienen de un dataset propio, dataset_light_novel_EN, formado por novelas ligeras japonesas traducidas al ingles; la model card cita primero 38,7 MB y luego 73,4 MB tras una actualizacion, mientras que en otro punto menciona "no more than 100 MB". No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva orientada a la continuacion de historias y narrativa creativa.
- Generacion de ficcion a partir de prompts en ingles, con estilo derivado de novelas ligeras traducidas.
- Continuacion de texto multi-turno limitada por una ventana de contexto muy reducida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a generacion narrativa.
- Capacidades multilingues: no disponibles; solo ingles declarado.
- Modo de razonamiento (thinking mode), vision o audio: no disponibles.
- Compatible con el pipeline text-generation de transformers y con endpoints compatibles segun las etiquetas del repositorio.

## Casos de uso

- Generacion de borradores narrativos: el modelo puede continuar prompts de historia en ingles para generar ideas argumentales o escenas preliminares, aprovechando su ajuste sobre novelas ligeras traducidas. Es adecuado solo como fuente de inspiracion, no como generador de texto final.
- Prototipado de interfaces de escritura creativa: sirve para probar pipelines de generacion en transformers y validar integraciones de UI antes de sustituir el modelo por uno mayor.
- Experimentos academicos de fine-tuning de bajo coste: el modelo documenta el resultado de entrenar 12 horas en una T4 con un dataset de menos de 100 MB, por lo que puede usarse como referencia para estudiar el efecto del tamano de dataset en modelos GPT-Neo.
- Generacion de datos sinteticos de narrativa en ingles: puede producir continuaciones de historias para ampliar datasets de entrenamiento, con revision humana obligatoria por su inestabilidad.
- Demostraciones de despliegue en endpoints compatibles: las etiquetas indican compatibilidad con endpoints, por lo que puede servir para probar infraestructura de inferencia con modelos pequenos.
- Base para fine-tuning posterior: al estar en formato transformers, es reentrenable con nuevos corpus narrativos o con un contexto mas largo mediante tecnicas de extension de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 2,1 GB en precision completa, la inferencia requerira del orden de 2 a 4 GB de VRAM, cifra estimada y no confirmada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 de 15 GB. Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente segun la estimacion anterior.
- Cabe en GPU de consumo: si, previsiblemente en GTX 1060 6 GB, RTX 2060, RTX 3050, RTX 3060 y superiores, aunque no hay datos confirmados.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun las etiquetas del repositorio; vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulomaster/GPTNeo-Nawasena-small | no disponible | no disponible (descrito como muy reducido) | no publicado | no disponible | Hugging Face, 57 descargas |
| GPT-Neo (EleutherAI) | 125M / 1.3B / 2.7B | 2048 tokens | benchmarks publicados por EleutherAI | MIT | Hugging Face, ampliamente usado |
| GPT-2 (OpenAI) | 124M / 355M / 774M / 1.5B | 1024 tokens | benchmarks publicados por OpenAI | MIT (pesos) | Hugging Face |

Nawasena-small se diferencia de sus alternativas en que es un fine-tuning con un dataset narrativo muy pequeno y sin metricas publicadas; no hay datos para comparar rendimiento con GPT-Neo base ni con GPT-2.

## Limitaciones y advertencias

- El autor califica el modelo como "not too big, even somewhat unstable" y afirma que "has not been able to do its job very well".
- Entrenamiento limitado a 12 horas en una T4 y a un dataset de menos de 100 MB, lo que implica una calidad muy baja y riesgo alto de generacion incoherente.
- Ventana de contexto muy reducida, segun el propio autor, lo que limita la coherencia en historias largas.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo elevado de alucinacion y de generacion de contenido sin sentido o repetitivo.
- Sin licencia declarada: no se puede asumir uso comercial permitido; habria que contactar al autor.
- Dataset basado en novelas ligeras japonesas traducidas: posibles sesgos culturales y de estilo derivados de ese corpus, y dudas sobre la procedencia y derechos de los textos originales.
- No hay benchmarks ni evaluacion independiente.
- No apto para produccion sin revision humana y sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Ulomaster/GPTNeo-Nawasena-small
