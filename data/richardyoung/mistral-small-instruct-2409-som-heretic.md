# richardyoung/Mistral-Small-Instruct-2409-SOM-heretic

## Resumen

Mistral-Small-Instruct-2409-SOM-heretic es un ajuste fino del modelo Mistral-Small-Instruct-2409 de Mistral AI, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" (tambien etiquetada como decensored o abliterated), una tecnica de modificacion de pesos que elimina o atenua el comportamiento de rechazo aprendido durante el alineamiento del modelo base, manteniendo el resto de capacidades. El modelo conserva la arquitectura y el tamano del original: 22.247.282.688 parametros (aproximadamente 22,2 mil millones), pesos en safetensors y soporte para vLLM.

El modelo base, Mistral-Small-Instruct-2409, es un transformer denso de Mistral AI disenado para instrucciones multilingues, con contexto de 128.000 tokens segun la documentacion publica de Mistral (dato no verificable en la informacion proporcionada para este ajuste). Este derivado mantiene los diez idiomas declarados en las etiquetas (ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano) y anade la particularidad de reducir las negativas del modelo ante peticiones que el original rechazaria.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de "abliteration" aplicada a un modelo de ~22B con licencia no estandar; por otro, advierte de las implicaciones practicas de desplegar una variante sin las salvaguardas del modelo original. El acceso esta restringido (gated) y la licencia es "mrl" (Mistral Research License), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Small-Instruct-2409) |
| Parametros totales | 22.247.282.688 (~22,2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base declara 128k tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Mistral-Small-Instruct-2409, con aproximadamente 22,2 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimension oculta, cabezas de atencion ni mecanismos especificos (GQA, sliding window attention, etc.) de esta variante; estos datos deberian consultarse en la model card del modelo base de Mistral AI.

El proceso de entrenamiento de este derivado se enmarca en la tecnica conocida como "abliteration" o "heretic": se identifican las direcciones de activacion asociadas al comportamiento de rechazo y se aplican transformaciones sobre los pesos (tipicamente proyecciones ortogonales o ediciones selectivas) para suprimir esa direccion sin reentrenar el modelo completo. La informacion proporcionada no detalla el dataset, el numero de tokens ni si hubo RLHF o DPO adicional; solo se indica que parte del modelo base Mistral-Small-Instruct-2409 y que se publica bajo la libreria vLLM con pesos safetensors. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y seguimiento de instrucciones multilingue en los diez idiomas declarados (en, fr, de, es, it, pt, zh, ja, ru, ko).
- Razonamiento y respuesta a preguntas de dominio general, heredadas del modelo base Instruct-2409.
- Generacion de codigo y matematicas, presumiblemente al nivel del modelo base (sin datos de benchmark especificos en la informacion proporcionada).
- Comportamiento "decensored": reduce o elimina las negativas del modelo original ante peticiones que este rechazaria, segun la etiqueta heretic/abliterated.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este ajuste; el modelo base lo soporta segun su documentacion publica.
- Capacidades de agente y razonamiento multi-paso: no confirmadas especificamente para este derivado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada; el modelo base es solo texto.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para analizar como la abliteration afecta a la distribucion de respuestas y a las tasas de rechazo, comparandolo con el modelo base en conjuntos de prompts controlados.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborden temas sensibles donde el modelo original tiende a negarse; adecuado por su supresion del comportamiento de rechazo, con la advertencia de revision humana posterior.
- Evaluacion de robustez de filtros: equipos de seguridad pueden usar esta variante como "red team" interno para probar clasificadores y guardrails propios frente a un modelo que no se autolimita.
- Procesamiento multilingue de documentos: con soporte para diez idiomas, puede emplearse en tareas de resumen, extraccion o traduccion asistida en entornos de investigacion donde la licencia MRL lo permita.
- Experimentacion con vLLM: al publicarse con integracion vLLM y pesos safetensors, es util para probar pipelines de inferencia de alto rendimiento con un modelo de ~22B en una o varias GPU.
- Analisis de sesgos y contenido: util para estudiar que tipo de contenido genera un modelo sin salvaguardas, informando el diseno de politicas de moderacion y de datasets de evaluacion.
- Fine-tuning posterior para dominios especificos: al estar disponible en safetensors, puede servir como punto de partida para ajustes supervisados en nichos donde el comportamiento del modelo base resulta demasiado restrictivo, siempre dentro de los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16 (~44,5 GB), se necesitan al menos 48 GB de VRAM para cargar el modelo sin cuantizar; con cuantizacion a 8 bits, en torno a 24-26 GB; a 4 bits, aproximadamente 13-15 GB (estimaciones basadas en el numero de parametros, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precision completa; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; configuraciones multi-GPU para tensor parallelism en vLLM.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar el modelo solo con cuantizacion a 4 bits; una RTX 3090/4090 con 24 GB es el minimo practico para variantes cuantizadas.
- Opciones de despliegue: vLLM es la libreria declarada en las etiquetas; tambien cabria llama.cpp, Ollama o TGI si se generan conversiones GGUF/AWQ/GPTQ, aunque no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-SOM-heretic (este) | ~22,2B | no disponible (base: 128k) | mrl | gated en HF | Variante abliterated, 33 descargas |
| Mistral-Small-Instruct-2409 (base) | ~22,2B | 128k (segun Mistral) | mrl | publico en HF | Modelo original con alineamiento completo |
| Mistral-Nemo-Instruct-2407 | ~12B | 128k | Apache 2.0 | publico en HF | Alternativa mas ligera y permisiva de Mistral AI |
| Gemma-2-27B-it | ~27B | 8k | Gemma license | gated en HF | Comparable en tamano, contexto menor |

La comparativa se limita a datos publicos de los modelos citados; no se dispone de benchmarks especificos de esta variante heretic frente a las alternativas.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o sexualmente explicito; no es apta para aplicaciones de cara al publico sin guardrails externos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos; la supresion del rechazo no corrige este problema y puede agravar la confianza en respuestas erroneas.
- Licencia "mrl" (Mistral Research License): restringe el uso comercial; es imprescindible revisar los terminos exactos antes de cualquier despliegue productivo. El acceso esta ademas restringido (gated) en Hugging Face.
- Idiomas: aunque declara diez idiomas, el rendimiento real por idioma no esta documentado en la informacion proporcionada; el espanol figura entre los soportados, pero sin evaluacion especifica.
- Contexto: no se confirma en la informacion disponible si el ajuste conserva los 128k tokens del modelo base; conviene verificar en la model card antes de disenar aplicaciones con contexto largo.
- Sesgos: hereda los sesgos del corpus de entrenamiento del modelo base, y la edicion de pesos puede alterar de forma no controlada la calidad en tareas sensibles.
- Produccion: al ser un ajuste de terceros con pocas descargas (33) y sin benchmarks publicados, no hay evidencia de estabilidad ni de calidad frente al original; se recomienda evaluacion propia antes de usarlo.
- Soporte de tool calling y agentes no confirmado para este derivado; verificar antes de integrarlo en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Paper referenciado en las etiquetas (arXiv:2611.17846): https://arxiv.org/abs/2611.17846
- Documentacion de vLLM: https://docs.vllm.ai
