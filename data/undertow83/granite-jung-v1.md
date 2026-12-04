# undertow83/granite-jung-v1

## Resumen

Granite-jung-v1 es un adaptador LoRA (mediante PEFT) publicado por el usuario undertow83 sobre el modelo base ibm-granite/granite-4.2-8b de IBM. El adaptador se ha entrenado con técnicas de SFT (supervised fine-tuning) usando la librería TRL, y está orientado a tareas de recuperación aumentada (RAG) y contenido relacionado con psicología y el marco junguiano, según indican sus etiquetas.

El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador LoRA y no con pesos completos. El modelo resultante es de generación de texto y conversacional, con licencia Apache 2.0 heredada del modelo base, y está declarado únicamente para inglés. El acceso está restringido en Hugging Face y requiere aceptar condiciones antes de la descarga.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho, sin descargas ni interacciones registradas en el momento de la consulta, y sin documentación técnica publicada más allá de las etiquetas. Cualquier evaluación de rendimiento debe hacerse por tanto sobre el modelo base Granite 4.2 8B, cuyas capacidades y límites condicionan directamente el resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: ibm-granite/granite-4.2-8b) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 8B (dato declarado en el nombre del base model) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA se combina con la cuantizacion del modelo base (el tag qlora sugiere entrenamiento con cuantizacion en 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo sino un adaptador de bajo rango (LoRA) que debe cargarse junto al modelo base ibm-granite/granite-4.2-8b. Las etiquetas indican el uso de PEFT y TRL para el entrenamiento, con modalidad SFT y qlora, lo que sugiere un ajuste supervisado con los pesos del modelo base cuantizados en 4 bits durante el entrenamiento para reducir requisitos de memoria. No se especifican en la informacion proporcionada el rango del adaptador, los módulos objetivo, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El dominio declarado es psicología y el marco junguiano, junto con RAG, lo que apunta a un dataset de instrucciones o conversaciones especializado en ese ámbito. No hay información pública sobre la innovación técnica del adaptador ni sobre metodologías adicionales (decodificación especulativa, atención lineal, etc.). Las capacidades heredadas corresponden al modelo base Granite 4.2 8B, no documentadas en esta ficha.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Granite 4.2 8B.
- Especialización declarada en contenido de psicología y marco junguiano, según las etiquetas del repositorio.
- Orientación a flujos de recuperación aumentada (RAG), indicada por el tag rag.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.
- Modo thinking, visión o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional especializado en psicología junguiana: el adaptador puede desplegarse sobre Granite 4.2 8B para responder consultas sobre arquetipos, individuación o tipología, aprovechando el ajuste SFT sobre ese dominio concreto en lugar de un prompt genérico.
- Generación de material divulgativo: redacción de artículos, glosarios o resúmenes sobre conceptos junguianos, con la ventaja de un vocabulario y estilo alineados al corpus de entrenamiento del adaptador.
- Componente generativo en un pipeline RAG: el tag rag sugiere que el adaptador se entrenó para sintetizar respuestas a partir de contexto recuperado; puede integrarse tras un recuperador vectorial para responder preguntas sobre una base documental de psicología.
- Prototipado rápido de asistentes de nicho: al ser un adaptador de 0,1 GB, permite experimentar con un modelo especializado sin desplegar pesos completos adicionales, reutilizando una instancia del modelo base ya servida.
- Investigación sobre fine-tuning eficiente: sirve como ejemplo reproducible de SFT con QLoRA y TRL sobre Granite 4.2 8B para estudiar el efecto de adaptadores de dominio en modelos de 8B.
- Evaluación comparativa de especialización: útil para medir la degradación o mejora en tareas generales (código, matemáticas) al aplicar un adaptador de dominio muy acotado sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,1 GB, por lo que los requisitos reales vienen determinados por el modelo base Granite 4.2 8B.
- VRAM estimada para el modelo base: aproximadamente 16 GB en FP16/BF16; alrededor de 8-10 GB con cuantización de 8 bits; en torno a 5-6 GB con cuantización de 4 bits (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 o H100 para servir el modelo base en precisión completa con concurrencia; RTX 4090 (24 GB) para FP16 de una sola instancia; RTX 3090 o GPUs de 12-16 GB con cuantización.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits; en FP16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers + PEFT; para servir en producción, vLLM soporta adaptadores LoRA dinámicos, y llama.cpp/Ollama requieren fusionar el adaptador con el modelo base antes de convertir a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-jung-v1 | Adaptador sobre 8B | No disponible | Apache 2.0 | Gated en HF, 0 descargas | Especializado en psicología/RAG, solo inglés |
| ibm-granite/granite-4.2-8b (base) | 8B | No disponible | Apache 2.0 | Publico en HF | Modelo generalista sobre el que se aplica el adaptador |
| Adaptadores LoRA de dominio genericos | Variable | Depende del base | Segun base | Publicos en HF | Sin evaluación publicada comparable |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica la automatización de pipelines.
- Sin descargas ni likes registrados: no hay evidencia de validación por parte de la comunidad ni de reportes de calidad.
- Ausencia total de documentación técnica: no se publican datos de entrenamiento, hiperparámetros del LoRA ni evaluaciones, lo que impide reproducir o auditar el ajuste.
- Riesgo de alucinación: el dominio es psicología y el marco junguiano, un área donde el modelo puede generar afirmaciones pseudocientíficas o clínicamente inapropiadas; no debe usarse como sustituto de asesoramiento psicológico profesional.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Sesgos: no documentados, pero heredados del corpus del modelo base y del dataset de ajuste, no publicado.
- Licencia Apache 2.0 permite uso comercial, pero el carácter gated y la falta de garantías del autor trasladan todo el riesgo al desplegador.
- El adaptador debe combinarse con el modelo base; un cambio de versión del base puede romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/undertow83/granite-jung-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
