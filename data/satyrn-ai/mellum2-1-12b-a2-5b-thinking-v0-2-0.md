# satyrn-ai/Mellum2.1-12B-A2.5B-Thinking-v0.2.0

## Resumen

Satyrn Mellum2.1-12B-A2.5B-Thinking-v0.2.0 es un ajuste fino (fine-tune) del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, desarrollado por el equipo de Satyrn. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token, tal como indica su denominacion A2.5B. El modelo esta orientado a generacion de texto conversacional y dispone de modo de razonamiento (thinking).

La relevancia de esta version radica en que aplica el pipeline de entrenamiento de Satyrn Models sobre Unsloth con la configuracion `experiment/py3.15-mellum2.1-12b-agentic`, orientada a flujos agenticos. En esta release concreta se ha desactivado la etapa de dataset de RL (`datasets.rl=null`), por lo que el ajuste se apoya unicamente en las etapas supervisadas del pipeline.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. Su idioma declarado es unicamente el ingles. El repositorio ocupa 24,3 GB y acumula 454 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la nomenclatura A2.5B del modelo base |
| Parametros totales | 12.149.923.072 |
| Parametros activos | Aproximadamente 2.500 millones (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ecosistema Unsloth suele permitir cuantizaciones, pero no se detallan en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer con capas de mezcla de expertos (MoE) en el que solo se activan aproximadamente 2.500 millones de parametros de los 12.150 millones totales por cada token procesado. Esta configuracion busca reducir el coste computacional de inferencia manteniendo la capacidad representacional de un modelo de mayor tamano. La informacion proporcionada no detalla el numero de expertos, la funcion de enrutamiento ni la composicion exacta de las capas.

El ajuste fino se realizo con el pipeline de Satyrn Models sobre Unsloth, empleando la configuracion `experiment/py3.15-mellum2.1-12b-agentic` y el commit `f4e8f25fbc77754aa54be5d6e06ffaea0076d152` de la rama `main`. El entrenamiento se ejecuto el 30 de noviembre de 2026 con las sobreescrituras `eval_stages=[]`, `pre_model_eval=false` y `push_to_hub=true`, y la etapa de RL se desactivo explicitamente. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de DPO o RLHF en esta release.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat aplicable mediante `apply_chat_template`.
- Modo de razonamiento (thinking), heredado de la variante Thinking del modelo base.
- Generacion de codigo, segun el ejemplo de uso de la model card (funciones Python) y la orientacion agentica de la configuracion de entrenamiento.
- Ajuste orientado a flujos agenticos, de acuerdo con el nombre de la configuracion `mellum2.1-12b-agentic`.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Asistencia conversacional en ingles: el modelo puede mantener dialogos multi-turno mediante su plantilla de chat y generar respuestas de hasta varios miles de tokens, adecuado para asistentes tecnicos en ese idioma.
- Generacion de codigo en pipelines de desarrollo: la model card incluye ejemplos de generacion de funciones Python, por lo que encaja en tareas de autocompletado y sintesis de codigo dentro de herramientas de desarrollo.
- Prototipado de agentes: al estar ajustado con una configuracion agentica, puede emplearse como nucleo de razonamiento en flujos de varios pasos, siempre que se valide su comportamiento en tool calling antes de produccion.
- Razonamiento con modo thinking: util para tareas que requieren cadenas de razonamiento explicitas, como resolucion de problemas tecnicos o analisis de requisitos.
- Experimentacion e investigacion: su licencia Apache 2.0 y su formato safetensors facilitan su uso como base para nuevos ajustes finos o estudios comparativos de arquitecturas MoE.
- Despliegue en entornos con recursos moderados: al activar solo unos 2.500 millones de parametros por token, el coste de inferencia es inferior al de un modelo denso de 12B, lo que lo hace atractivo para servicios con presupuesto de GPU limitado.
- Integracion con text-generation-inference: el modelo declara compatibilidad con TGI, lo que permite servirlo mediante una API estandar en infraestructuras de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos en safetensors suman 24,3 GB en precision de entrenamiento; en cuantizacion de 8 bits el modelo requeriria aproximadamente 12-13 GB y en 4 bits en torno a 6-7 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, una A100 de 40 GB o una H100 permitirian cargar los pesos sin cuantizar; una RTX 4090 de 24 GB quedaria al limite en precision completa.
- Cabe en GPU de consumo: probablemente en RTX 4090 o GPUs con 24 GB si se aplica cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: transformers, text-generation-inference (declarado en los tags) y, dado el uso de Unsloth, es plausible la conversion a GGUF para llama.cpp u Ollama, si bien no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| Satyrn Mellum2.1-12B-A2.5B-Thinking-v0.2.0 | 12,15 B | ~2,5 B | no disponible | Apache 2.0 | en |
| JetBrains Mellum2.1-12B-A2.5B-Thinking (base) | 12,15 B | ~2,5 B | no disponible | no disponible en la informacion | no disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto que permitan una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Alucinacion: como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en tareas de razonamiento prolongado.
- Etapa de RL desactivada: esta release no incluye la fase de aprendizaje por refuerzo, lo que puede afectar a la alineacion y al comportamiento en tareas agenticas respecto a versiones con RL.
- Sin evaluacion publicada: la configuracion de entrenamiento desactiva las etapas de evaluacion (`eval_stages=[]`, `pre_model_eval=false`), por lo que no hay metricas que respalden su calidad.
- Tool calling no confirmado: aunque la configuracion es agentica, no se documenta soporte explicito de function calling; conviene validarlo antes de usarlo en agentes en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base JetBrains por si impusieran restricciones adicionales.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; aun asi, los sesgos del corpus de entrenamiento del modelo base pueden persistir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satyrn-ai/Mellum2.1-12B-A2.5B-Thinking-v0.2.0
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Web de Satyrn: https://satyrn.ai/
- Repositorio de Satyrn Models: https://github.com/satyrn-ai/satyrn-models
- Configuracion de entrenamiento: https://github.com/satyrn-ai/satyrn-models/blob/f4e8f25fbc77754aa54be5d6e06ffaea0076d152/trainer/unsloth/configs/experiment/py3.15-mellum2.1-12b-agentic.yaml
- Ejecucion de entrenamiento en MLflow: https://mlflow.satyrn.ai/#/experiments/13/runs/604f11b9c77946d183c568c382404b54
- Equipo de Satyrn: https://satyrn-ai.github.io/team-compass/team/
- Unsloth: https://github.com/unslothai/unsloth
