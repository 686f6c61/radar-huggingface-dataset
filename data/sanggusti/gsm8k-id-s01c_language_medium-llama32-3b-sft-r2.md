# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el dataset GSM8K (problemas de matematicas de nivel escolar) en su variante en indonesio (`id`), con una configuracion identificada como `s01c_language_medium` y una segunda ronda de entrenamiento (`r2`). El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

El modelo resuelve una tarea acotada: el razonamiento aritmetico de varios pasos en indonesio, un dominio donde los modelos multilingues pequenos suelen tener un rendimiento limitado. Su relevancia practica radica en que es un ejemplo de especializacion de bajo coste sobre un modelo abierto de 3B, lo que permite desplegarlo en hardware modesto. Sin embargo, la model card esta generada automaticamente y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.

La informacion disponible es muy escasa: no se declaran idiomas, licencia ni resultados de benchmarks. La ficha que sigue refleja unicamente los datos verificables del repositorio (tamano, parametros, tags y fecha) y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino supervisado con TRL |
| Parametros totales | 3.212.749.824 (3,21 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128.000 tokens, pero el autor no lo confirma) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el nombre del repo sugiere indonesio para la tarea GSM8K-ID) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags | llama, text-generation, trl, sft, conversational, text-generation-inference, endpoints_compatible |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de 128.000 entradas, y se ha ajustado mediante SFT con la libreria TRL (tag `trl` y `sft`). El identificador del repositorio (`gsm8k-id-s01c_language_medium-llama32-3b-sft-r2`) indica que el dataset de entrenamiento es GSM8K en indonesio, con una configuracion de "idioma medio" y una segunda iteracion (`r2`). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO posterior ni los hiperparametros utilizados.

No se declara ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modo thinking, etc.). La model card es la plantilla automatica de Hugging Face y todos los campos de detalles de entrenamiento aparecen como "More Information Needed". El unico dato objetivo de entrenamiento es la inferencia del nombre del repositorio sobre el dataset GSM8K-ID; no hay confirmacion explicita en la model card.

## Capacidades

- Generacion de texto conversacional (tag `conversational`), heredada del ajuste SFT sobre Llama 3.2 3B.
- Razonamiento aritmetico de varios pasos sobre problemas tipo GSM8K, presumiblemente en indonesio segun el nombre del repositorio.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso general: no disponible (no se documenta).
- Capacidades multilingues: no disponible; el autor no declara idiomas. El modelo base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, pero el ajuste fino puede haber degradado el resto de idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluacion de razonamiento aritmetico en indonesio: el modelo sirve para reproducir el experimento GSM8K-ID y medir la calidad del ajuste fino frente al Llama 3.2 3B original en el mismo conjunto de problemas.
- Prototipado de tutores de matematicas en indonesio: un asistente que resuelve problemas de primaria y secundaria paso a paso, adecuado por el tamano reducido que permite desplegarlo en una sola GPU.
- Investigacion sobre especializacion de modelos pequenos: sirve como punto de comparacion en estudios sobre como el SFT en un dominio concreto afecta al rendimiento general de un modelo de 3B.
- Generacion de cadenas de razonamiento para destilacion: las respuestas del modelo pueden usarse como datos sinteticos para entrenar modelos aun mas pequenos en tareas aritmeticas.
- Despliegue en entornos con recursos limitados: al ocupar 6,5 GB en precision completa, cabe en GPUs de consumo con cuantizacion (aunque el autor no publica versiones GGUF, es convertible con llama.cpp).
- Base para nuevos ajustes finos: al ser un checkpoint SFT sobre Llama 3.2 3B, puede servir como punto de partida para tareas posteriores dentro de la comunidad indonesia de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y el autor no reporta metricas de GSM8K-ID ni de ningun otro conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 8-10 GB.
- VRAM estimada con cuantizacion a 8 bits: unos 3,5 GB; a 4 bits: unos 2 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4); con cuantizacion 4 bits cabe en GPUs de 4-6 GB (RTX 3050, GTX 1660).
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas en fp16 y en practicamente cualquier GPU con 4 GB o mas cuantizado.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-llama32-3b-sft-r2 | 3,21 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Llama 3.2 3B Instruct (Meta) | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5 3B Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia porque el modelo no publica benchmarks. Frente a los modelos base de la misma categoria, este checkpoint es un ajuste fino de nicho (GSM8K en indonesio) sin evaluacion publica, por lo que no es directamente comparable en rendimiento.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta sesgos, datos de entrenamiento ni evaluacion; no hay garantia sobre el comportamiento del modelo fuera del dominio GSM8K-ID.
- Riesgo de alucinacion elevado en tareas fuera del dominio aritmetico, ya que el ajuste fino sobre un dataset unico puede degradar capacidades generales del modelo base.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; ademas, al derivar de Llama 3.2, hereda potencialmente las restricciones de la Llama 3.2 Community License, pero el autor no lo aclara.
- Idiomas no declarados: el ajuste fino en indonesio puede haber reducido el rendimiento en espanol u otros idiomas respecto al modelo base.
- Longitud de contexto no confirmada; no se debe asumir la ventana de 128.000 tokens del Llama 3.2 original sin verificacion.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ); el despliegue en hardware limitado requiere conversion manual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos, lo que sugiere un posible error de marcado temporal o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Modelo base Llama 3.2 3B (Meta): no se proporciona enlace en la informacion disponible
- Dataset GSM8K: no se proporciona enlace en la informacion disponible
