# zooai/zen-guard-gen-8b

## Resumen

zen-guard-gen-8b es un modelo de generacion de texto con funcion de guardrail y moderacion de contenido, publicado por zooai como edicion "Zoo Labs Foundation Edition" de un finetune derivado del maestro canonico `zenlm/zen-guard-gen-8b`. Forma parte de la coleccion Zen Guard de la suite de seguridad de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (entidad 501(c)(3)). Su proposito es actuar como clasificador generativo de politicas de contenido: en lugar de devolver una etiqueta fija, genera la evaluacion o respuesta de politica sobre una entrada textual.

El modelo se apoya en la arquitectura Qwen3 (segun los tags del repositorio) con 8.190.735.360 parametros en formato safetensors, lo que lo situa en la categoria de 8B, adecuada para despliegue en una sola GPU. El repositorio ocupa 16,4 GB y la licencia es Apache-2.0, lo que permite uso comercial y modificacion. Su relevancia ahora radica en la demanda creciente de guardrails desplegables localmente y auditables, frente a APIs cerradas de moderacion.

No obstante, el repositorio presenta senales de madurez muy temprana: fue creado y actualizado el 1 de enero de 2027, registra 0 descargas y 0 likes, y la model card no incluye datos de entrenamiento, benchmarks, contexto ni cuantizaciones. Toda evaluacion en produccion deberia partir de una validacion propia del autor antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivada del tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de `zenlm/zen-guard-gen-8b` (relacion `base_model_relation: finetune`), que a su vez se apoya en la familia arquitectonica Qwen3, segun los tags del repositorio y la libreria de inferencia declarada (`transformers`). Se trata, por tanto, de un transformer autoregresivo de aproximadamente 8.190 millones de parametros orientado a generacion de texto, sin indicios de arquitectura MoE, hibrida ni SSM en la informacion disponible.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, ventana deslizante, etc.). La model card se limita a la filiacion institucional (Zen LM, Hanzo AI, Zoo Labs Foundation), la licencia y un ejemplo de carga con `AutoModelForCausalLM`.

## Capacidades

- Generacion de texto en ingles con proposito de moderacion y guardrail de politicas de contenido.
- Evaluacion generativa de seguridad: el modelo produce respuestas de politica/veredicto en lugar de una clasificacion limitada a etiquetas discretas.
- Integracion en pipelines de moderacion como componente de seguridad delante o detras de un LLM generador.
- Uso conversacional basico (tag `conversational`).
- Compatible con `text-generation-inference` y con endpoints alojados (tag `endpoints_compatible`).
- Idiomas: unicamente ingles; no hay soporte multilingue declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo pensamiento explicito, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido en foros y comunidades: usar el modelo como clasificador generativo que devuelve una justificacion de politica junto al veredicto, facilitando la revision humana posterior. Es adecuado porque su base Qwen3 de 8B permite inferencia local sin depender de APIs de terceros.
- Guardrail de entrada para asistentes conversacionales: filtrar prompts de usuario que intentan manipulacion, jailbreaks o solicitudes prohibidas antes de llegarlos al modelo generador principal. Su licencia Apache-2.0 evita restricciones de uso comercial en productos propios.
- Filtrado de salida de LLM en produccion: ejecutar zen-guard-gen-8b sobre las respuestas del modelo principal para detectar contenido inseguro y bloquear o reescribir la salida, aprovechando que es un modelo generativo que puede explicar el motivo del bloqueo.
- Investigacion en seguridad de IA y DeSci: el encuadre "Zoo Labs Foundation Edition" esta pensado para investigacion colectiva y evolucion federada en zoo.network, de modo que el modelo puede servir como base para experimentos comparativos de politicas de moderacion.
- Cumplimiento normativo y auditoria documental: registrar las evaluaciones generadas por el modelo como evidencia de trazabilidad en flujos sujetos a politicas de contenido, ya que el formato safetensors y la licencia abierta permiten despliegues auditables on-premise.
- Moderacion de contenido generado por usuarios en plataformas en ingles: clasificar textos de entrada y decidir acciones (permitir, marcar, rechazar) con un modelo de 8B que cabe en una GPU consumer de gama alta, evitando costes por peticion de APIs cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,4 GB solo de pesos, mas overhead de activaciones y cache KV; recomendable un minimo de 24 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-10 GB de pesos (estimacion por tamano de parametros; no confirmada por el autor).
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4-6 GB de pesos (estimacion; no confirmada por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para produccion con contexto largo y concurrencia; RTX 4090 24 GB o RTX A6000 48 GB para cargas moderadas.
- GPU consumer: cabe en una RTX 4090 24 GB en bf16 con margen reducido y en GPUs de 16 GB solo con cuantizacion de 8 bits o inferior; en 4 bits cabe en GPUs de 8-12 GB (estimacion no verificada).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`, `text-generation-inference` (declarado en tags), y, de forma probada por la comunidad, llama.cpp/Ollama/vLLM previa conversion a formatos apropiados; el repositorio solo publica safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-guard-gen-8b | 8.190.735.360 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| zenlm/zen-guard-gen-8b (maestro) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Altenativas de guardrail de 8B (p. ej. Llama Guard 3 8B) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Altenativas de moderacion abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer comparativas cuantitativas con modelos de la misma categoria.

## Limitaciones y advertencias

- Unicamente ingles: no hay soporte multilingue declarado, por lo que no debe usarse en flujos en castellano sin validacion previa.
- Ausencia total de benchmarks y de documentacion de entrenamiento: no es posible estimar precision, recall ni tasas de falsos positivos en moderacion.
- Repositorio recien creado (1 de enero de 2027) con 0 descargas y 0 likes: no existe evidencia de uso comunitario ni de mantenimiento continuado.
- Riesgo de alucinacion inherente a un modelo generativo de 8B: al producir justificaciones en texto libre, puede inventar motivos de bloqueo o pasar por alto politicas; conviene acompanarlo de validacion estructurada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero exige conservar avisos de licencia y NOTICE; conviene revisar los archivos LICENSE y NOTICE del repositorio.
- Linaje del finetune poco documentado: se desconoce el proceso de alineacion respecto al maestro `zenlm/zen-guard-gen-8b`, lo que dificulta predecir diferencias de comportamiento.
- Al ser un modelo de la coleccion Zen Guard, su uso previsto es como guardrail; usarlo como modelo generador general fuera de ese proposito no esta validado.
- Para produccion se recomienda evaluar en un conjunto propio de casos etiquetados antes de cualquier despliegue, dado que no hay metricas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen-guard-gen-8b
- Modelo base canonico: https://huggingface.co/zenlm/zen-guard-gen-8b
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red Zoo: https://zoo.network
