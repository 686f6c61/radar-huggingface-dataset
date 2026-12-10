# Pan-Wang-123456/gemma-4-31B-it-qat-q4_0-gguf

## Resumen

Este repositorio es un espejo (mirror) del modelo `google/gemma-4-31B-it-qat-q4_0-gguf`, publicado por el usuario Pan-Wang-123456 con fines exclusivos de respaldo. No se trata de un modelo nuevo ni de un ajuste propio: es una copia servidor-a-servidor del artefacto original de Google, realizada el 10 de diciembre de 2026 a partir del commit `59dde24573e7e61570dba08b18a2e1fe246955ed`. El objetivo declarado es preservar la disponibilidad de los pesos en caso de que el repositorio original sea retirado o cambie de licencia.

El artefacto contiene un único fichero GGUF, `gemma-4-31B_q4_0-it.gguf`, de 17,65 GB, que corresponde a una cuantización Q4_0 de un modelo Gemma 4 de 31B parámetros en su variante instruct y con cuantización consciente del entrenamiento (QAT, quantization-aware training). Los metadatos de safetensors del repositorio declaran 30.697.345.596 parámetros totales, coherentes con la denominación "31B".

La relevancia de este repositorio es logística más que técnica: permite descargar los pesos en formato GGUF listos para llama.cpp u Ollama, con licencia Apache 2.0 según la model card, sin depender de la disponibilidad del repositorio de Google. No aporta información propia sobre arquitectura, datos de entrenamiento o evaluación; todo lo que se documenta a continuación procede de los metadatos del repo y de la propia model card, y cualquier dato ausente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la describe; se infiere familia transformer propia de Gemma 4, sin confirmar) |
| Parametros totales | 30.697.345.596 (según metadatos safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (único fichero incluido); el autor remite al repo original para otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (según model card; se indica que prevalece la del repo de origen) |
| Formato de pesos | GGUF (`gemma-4-31B_q4_0-it.gguf`, 17,65 GB) |

## Arquitectura y entrenamiento

La model card de este espejo no describe la arquitectura interna del modelo. Se trata de un artefacto derivado de `google/gemma-4-31B-it`, del que solo se conoce la designación "31B", la variante instruct ("it") y el uso de QAT (quantization-aware training) combinado con cuantización Q4_0. El sufijo QAT implica que el modelo fue entrenado teniendo en cuenta la cuantización posterior, lo que habitualmente reduce la pérdida de calidad respecto a una cuantización post-entrenamiento aplicada a un modelo entrenado en precisión completa.

No hay información disponible en este repositorio sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas (atención lineal, decodificación especulativa, mezcla de expertos, etc.). Cualquier afirmación al respecto requeriría consultar la documentación oficial de Google para Gemma 4, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo instruct, según la denominación "it" del fichero.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags), lo que sugiere uso tras una API compatible con el formato de Hugging Face.
- Ejecución en llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF.
- Capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp: el fichero GGUF Q4_0 de 17,65 GB permite ejecutar un modelo de 31B en una sola GPU consumer de gama alta con 24 GB de VRAM, sin necesidad de infraestructura en la nube.
- Integración en Ollama para prototipado rápido: al ser un GGUF estándar, puede importarse con un Modelfile y servirse como endpoint local compatible con la API de OpenAI, útil para pruebas de asistentes conversacionales.
- Respaldo y continuidad operativa: si el repositorio original de Google desaparece o cambia de licencia, este espejo permite seguir descargando los mismos pesos para pipelines ya existentes.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q4_0 frente a otras cuantizaciones (Q5_K_M, Q8_0) del mismo modelo para medir degradación de calidad en tareas concretas.
- Entornos con conectividad restringida o air-gapped: al estar alojado en un repositorio independiente, puede descargarse y transferirse a redes aisladas donde no se accede al repo de Google.
- Investigación sobre QAT: permite estudiar empíricamente el comportamiento de un modelo entrenado con cuantización consciente frente a cuantizaciones post-entrenamiento equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,7 GB solo para los pesos en Q4_0; con overhead de contexto y caché KV, se recomienda al menos 20-24 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 3090/4090 (24 GB) para ejecución completa en una sola tarjeta; A100 40 GB, H100 o L40S para mayor contexto y concurrencia.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB (RTX 3090, 4090, 5090) con contexto limitado; en 16 GB no cabe entero y requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la configuración de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este espejo (gemma-4-31B-it QAT Q4_0) | 30,7 B | no disponible | GGUF Q4_0 | Apache 2.0 | Repo de respaldo, 0 descargas |
| google/gemma-4-31B-it-qat-q4_0-gguf (original) | 30,7 B | no disponible | GGUF Q4_0 | Apache 2.0 | Repo oficial de Google |
| Otras cuantizaciones del mismo modelo | 30,7 B | no disponible | GGUF (Q5, Q8, etc.) | Apache 2.0 | Solo en repo original según la model card |
| Modelos de ~30B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación se limita a aspectos de empaquetado y licencia.

## Limitaciones y advertencias

- Es un espejo no oficial: el mantenedor es un usuario particular, no Google, por lo que no hay garantía de actualización, integridad a largo plazo ni soporte.
- La model card indica explícitamente que la licencia del repo de origen prevalece; conviene verificar la licencia vigente de `google/gemma-4-31B-it-qat-q4_0-gguf` antes de uso comercial, ya que los términos de Gemma han variado históricamente entre versiones.
- Solo se incluye la cuantización Q4_0; otras variantes (Q5, Q8, f16) no están en este repositorio.
- La cuantización Q4_0 introduce pérdida de precisión respecto al modelo en precisión completa; el impacto concreto en tareas específicas no está documentado aquí.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no disponibles en la información proporcionada, pero aplicables por tratarse de un modelo generativo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan requisitos de contexto, idiomas ni capacidades multimodales; no deben asumirse.

## Enlaces

- Repositorio espejo: https://huggingface.co/Pan-Wang-123456/gemma-4-31B-it-qat-q4_0-gguf
- Repositorio original: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Commit de origen: `59dde24573e7e61570dba08b18a2e1fe246955ed`
- Documentación oficial de Gemma: no disponible en la información proporcionada.
