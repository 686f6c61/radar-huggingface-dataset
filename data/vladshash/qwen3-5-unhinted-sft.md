# VladShash/Qwen3.5-unhinted-sft

## Resumen

Qwen3.5-unhinted-sft es un ajuste fino completo (full fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario VladShash en el Hub de Hugging Face. Se trata de un SFT (supervised fine-tuning) orientado a conversación y entrada imagen-texto, generado con Llama-Factory sobre 8 GPUs y que conserva la arquitectura y el tamaño del modelo base, con 5.174.964.736 parámetros en los pesos registrados por el Hub.

El modelo no aporta documentación técnica propia: la model card es la plantilla automática de Trainer y deja sin rellenar las secciones de descripción, usos previstos, datos de entrenamiento y resultados. Su interés es, por tanto, el de un checkpoint experimental derivado de Qwen3.5-4B, relevante para quien quiera reproducir el procedimiento de ajuste o evaluar el efecto del SFT sin datos de razonamiento explícitos ("unhinted"), no como un modelo listo para producción.

Al tratarse de un derivado directo del base, hereda las características de la familia Qwen3.5-4B (modalidad imagen-texto, etiquetas de decodificación conversacional), pero cualquier afirmación sobre mejoras concretas de este ajuste debe considerarse no verificada. El repositorio ocupa 10,4 GB en formato safetensors y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B; detalle interno no disponible |
| Parametros totales | 5.174.964.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning completo del modelo base Qwen/Qwen3.5-4B, entrenado sobre un dataset de SFT no especificado en la documentación. La model card no describe la arquitectura interna, los datos de entrenamiento ni el número de tokens utilizados; solo consta que se ha generado con Llama-Factory y que el campo base_model apunta a Qwen3.5-4B.

Los hiperparámetros declarados son: learning rate 1e-05, batch size de entrenamiento 1, batch size de evaluación 8, semilla 42, entrenamiento distribuido en 8 dispositivos con batch total 8 (batch de evaluación total 64), optimizador AdamW con variante fused y betas (0,9; 0,999), epsilon 1e-08, scheduler coseno con warmup del 5 % de pasos y 3 epochs. El entorno de entrenamiento fue Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. No se indica si hubo RLHF, DPO u otra fase posterior, ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional con formato de chat, según las etiquetas del repositorio (conversational).
- Procesamiento multimodal de entrada imagen-texto, según el pipeline declarado (image-text-to-text) y la arquitectura del base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de razonamiento, código o matemáticas: no verificadas para este checkpoint; el nombre "unhinted" sugiere que el ajuste no introduce datos de trazas de razonamiento, pero el autor no lo documenta.
- Tool calling / function calling y comportamiento de agente: no disponible.
- Multilingüismo: no disponible (el campo de idiomas aparece vacío en el Hub).

## Casos de uso

- Evaluación comparativa de técnica de ajuste: este checkpoint sirve para medir el efecto de un SFT sin trazas de razonamiento sobre Qwen3.5-4B frente a variantes con datos "hinted", usando el mismo dataset y semilla.
- Reproducción de pipelines de Llama-Factory: resulta útil como referencia de configuración de full fine-tuning multimodal en 8 GPUs con los hiperparámetros publicados.
- Investigación sobre datos de entrenamiento: permite estudiar cómo afecta la composición del dataset SFT al comportamiento conversacional en modelos de 5B parámetros.
- Fine-tuning posterior (continuación de SFT o DPO): parte de un punto de partida ya ajustado en dominio conversacional y multimodal, si el dataset de origen fuera relevante para el dominio objetivo.
- Prototipado de aplicaciones imagen-texto de bajo coste: con ~5,2B parámetros y safetensors, puede servirse en un único nodo de GPU para pruebas de descripción de imágenes o conversación sobre imágenes, siempre que se valide la calidad antes.
- Validación de licencias y trazabilidad: útil como caso práctico de gestión de derivados con licencia "other", para comprobar el flujo de publicación desde un modelo base de Qwen.
- Benchmarking interno de infraestructura: cuantificar throughput de un modelo multimodal 5B en vLLM o TGI antes de adoptar releases oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo model-index del modelo declara una entrada vacía (results: []) y la sección de resultados de entrenamiento de la model card está en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 10-11 GB solo para pesos (5,17B parámetros), más activaciones y caché de atención; en la práctica, 14-16 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 5-6 GB de pesos, con un margen total de 8-10 GB.
- En cuantización de 4 bits: aproximadamente 3 GB de pesos; cabe en GPUs consumer de 8-12 GB para contexto corto.
- GPU recomendadas: A100/H100 para servicio y entrenamiento con contexto largo; L40S o A6000 como opción intermedia; RTX 4090 (24 GB) para inferencia en bf16 con contexto acotado.
- Consumer GPU: sí es viable en RTX 4090 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3060/4060, siempre que el componente de visión admita esa cuantización en el runtime elegido.
- Despliegue: Transformers (librería declarada) y vLLM (configuración específica multimodal de Qwen); llama.cpp/Ollama solo si existe soporte conversor para la arquitectura Qwen3.5 multimodal, lo cual no se confirma en la información disponible; no se documenta soporte de TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-unhinted-sft | 5.174.964.736 | no disponible | imagen-texto | other | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4B según nombre | no disponible | imagen-texto | no disponible en la información | Hugging Face, modelo oficial |
| Otros derivados 4B de Qwen3.5 | no disponible | no disponible | imagen-texto | no disponible | no disponible |

La única comparación fiable es con el modelo base: este checkpoint no reduce parámetros, conserva el tamaño y declara únicamente un ajuste SFT, sin métricas que permitan afirmar superioridad o degradación. No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Documentación ausente: la model card no describe el dataset de SFT, los idiomas, la longitud de contexto efectiva ni las evaluaciones realizadas; cualquier despliegue exigiría evaluar antes el modelo.
- Riesgo de alucinación: no medido; al ser un SFT sin trazas de razonamiento ("unhinted"), el modelo puede mantenerse en patrones superficiales en tareas que requieren razonamiento multi-paso.
- Licencia "other": no se especifican términos de uso comercial; es obligatorio consultar la licencia en el repositorio y las del modelo base Qwen3.5-4B antes de cualquier uso en producción.
- Sin señales de adopción: 0 descargas y 0 likes; no hay evidencia de revisión por terceros ni de estabilidad del checkpoint.
- Contexto y comportamiento multilingüe no verificados; el campo de idiomas aparece vacío.
- Al ser un fine-tuning completo, no se ha publicado el dataset de entrenamiento, lo que impide auditar sesgos o contaminación.
- No se recomienda su uso como sustituto del modelo oficial Qwen3.5-4B sin una comparativa controlada.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/Qwen3.5-unhinted-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Llama-Factory (framework de entrenamiento citado): no se incluye enlace en la información disponible
- Paper, blog o demo: no disponible
