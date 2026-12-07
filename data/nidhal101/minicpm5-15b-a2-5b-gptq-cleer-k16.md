# Nidhal101/MiniCPM5-15B-A2.5B-GPTQ-CLEER-k16

## Resumen

MiniCPM5-15B-A2.5B-GPTQ-CLEER-k16 es una cuantizacion de 4 bits del modelo openbmb/MiniCPM5-15B-A2.5B-GPTQ, publicada por el usuario Nidhal101. Se trata de una variante derivada que aplica la tecnica de cuantizacion CLEER con granularidad de grupo k16 sobre los pesos ya cuantizados del modelo base de OpenBMB. El modelo pertenece a la familia MiniCPM5 en su configuracion MoE (mixture of experts), con un total declarado de 15B parametros de los cuales 2,5B estarian activos por token, segun la nomenclatura del identificador.

El repositorio es de tipo comunitario y no oficial: el autor del modelo base es OpenBMB, mientras que esta publicacion se limita a redistribuir una version cuantizada adicional. El peso real de los ficheros safetensors asciende a 2.763.999.664 parametros, un dato que no coincide con los 15B que sugiere el nombre y que conviene tener en cuenta al planificar el despliegue. El repo ocupa 2,2 GB y la licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada pero concreta: sirve para evaluar una cuantizacion de un modelo MoE orientado a eficiencia, con muy poca documentacion publica asociada (cero descargas, cero likes en el momento de la consulta) y sin model card detallada mas alla de la referencia al modelo base. Cualquier uso en produccion deberia contrastarse contra el repositorio original de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpm5_moe (mixture of experts, segun tag del repo) |
| Parametros totales | 2.763.999.664 (dato real de safetensors); el nombre del modelo indica 15B |
| Parametros activos | 2,5B (segun nomenclatura A2.5B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GPTQ con CLEER k16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es minicpm5_moe, es decir, un transformer con mezcla de expertos segun la nomenclatura del modelo base. El identificador indica 15B parametros totales y 2,5B activos, un patron tipico de MoE con enrutamiento disperso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO, ya que la model card de esta publicacion no incluye esos datos y solo remite al modelo base.

La innovacion tecnica de esta variante concreta es la cuantizacion CLEER con grupo k16 aplicada sobre pesos GPTQ de 4 bits. El proceso parte de openbmb/MiniCPM5-15B-A2.5B-GPTQ y aplica una segunda etapa de cuantizacion orientada a reducir el error de reconstruccion por grupos de 16 pesos. No se documentan en el repositorio detalles sobre calibracion, numero de muestras usadas ni metricas de degradacion respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base MiniCPM5, aunque no se documentan evaluaciones especificas tras la cuantizacion CLEER.
- Codigo y matematicas: presumiblemente soportadas por la familia MiniCPM5, sin datos verificables en esta publicacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Eficiencia de inferencia: al ser MoE con 2,5B parametros activos y cuantizacion de 4 bits, el coste por token es bajo en comparacion con un modelo denso de 15B.

## Casos de uso

- Despliegue en GPU de consumo: con 2,76B parametros almacenados en 4 bits y un repo de 2,2 GB, el modelo puede cargarse en tarjetas con 8-12 GB de VRAM, lo que lo hace adecuado para prototipado local en estaciones de trabajo con RTX 3060/4060 o superiores.
- Servicio de inferencia de bajo coste: la combinacion de MoE con 2,5B activos y cuantizacion de 4 bits reduce el coste por token, util para endpoints de generacion de texto con throughput moderado en una sola GPU.
- Experimentacion con cuantizacion: el modelo sirve como caso de estudio para comparar la tecnica CLEER k16 frente a GPTQ estandar, midiendo perplejidad y calidad de generacion sobre el modelo base.
- Fine-tuning con QLoRA: al estar en 4 bits y en safetensors, puede emplearse como base para adaptadores de bajo rango en tareas especificas, siempre que el framework de entrenamiento soporte la arquitectura minicpm5_moe.
- Evaluacion de modelos MoE en entornos academicos: util para investigadores que necesiten un MoE pequeno y cuantizado para estudiar enrutamiento de expertos o eficiencia energetica.
- Generacion de texto en entornos con restricciones de memoria: el tamano reducido del repo permite incluirlo en pipelines de CI o contenedores con limites estrictos de RAM/VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica, 6-8 GB son un minimo razonable para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: al ser GPTQ de 4 bits, es compatible con vLLM, TGI y AutoGPTQ; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles; dependeran del backend y del hardware, aunque el bajo numero de parametros activos (2,5B) sugiere latencias bajas en GPUs modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPTQ-CLEER-k16 (este) | 2,76B reales / 15B nominales, 2,5B activos | no disponible | Apache 2.0 | Hugging Face, repo comunitario |
| openbmb/MiniCPM5-15B-A2.5B-GPTQ | 15B nominales, 2,5B activos | no disponible | Apache 2.0 | Hugging Face, repo oficial |
| openbmb/MiniCPM5-15B-A2.5B (base sin cuantizar) | 15B nominales, 2,5B activos | no disponible | Apache 2.0 | Hugging Face, repo oficial |

La comparativa se limita a las variantes de la misma familia porque no se dispone de datos de rendimiento que permitan contrastar con otros MoE de tamano similar (por ejemplo, Qwen MoE o Mixtral de gama baja).

## Limitaciones y advertencias

- El numero real de parametros en safetensors (2,76B) no coincide con los 15B que indica el nombre del modelo; verificar la configuracion antes de asumir capacidades.
- La cuantizacion CLEER k16 sobre GPTQ puede introducir degradacion adicional respecto al modelo base; no se publican metricas de perplejidad ni evaluaciones comparativas.
- La model card es practicamente inexistente: no hay informacion sobre datos de entrenamiento, idiomas, sesgos ni alineacion.
- Riesgo de alucinacion no evaluado en esta variante cuantizada.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base y de los pesos GPTQ originales para uso comercial.
- No se garantiza compatibilidad con todos los backends de inferencia; la arquitectura minicpm5_moe puede requerir versiones recientes de vLLM o transformers.
- Ausencia de informacion sobre longitud de contexto efectiva tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nidhal101/MiniCPM5-15B-A2.5B-GPTQ-CLEER-k16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GPTQ
- Organizacion OpenBMB: https://huggingface.co/openbmb
