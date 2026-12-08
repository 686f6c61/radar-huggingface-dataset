# voicort/sn92-generalist-r2-f

## Resumen

sn92-generalist-r2-f es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, desarrollado por el usuario voicort y publicado en Hugging Face. Se trata de un modelo de decisión tipada: en lugar de generar texto libre, responde a preguntas de decisión estructuradas sirviéndose del mismo esquema de servicio que su modelo base, denominado `karpo-blocks-v1`, con atención bidireccional en las capas globales y una lectura de 255 códigos.

El modelo hereda la arquitectura del karpo-decision-31B, que a su vez se construye sobre Google Gemma 4, y cuenta con 31.273.088.876 parámetros (aproximadamente 31,3 mil millones). Solo las matrices de proyección de atención y MLP del modelo de lenguaje difieren del modelo base; el resto de ficheros (config.json, tokenizer, plantilla de chat, decision_config.json y readout.safetensors) son los del padre sin modificar.

Es relevante porque aborda el problema de la toma de decisiones automatizada con etiquetas de referencia (gold labels) y un formato de salida tipado, orientado a tareas de clasificación de decisiones en entornos laborales y de documentación profesional. La licencia Apache-2.0 facilita su reutilización comercial, aunque la model card incluye una corrección pública sobre la procedencia de parte de los datos de entrenamiento que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4, con atención bidireccional en capas globales (layout `karpo-blocks-v1`) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune del karpo-decision-31B, que se apoya en la arquitectura de Google Gemma 4. Mantiene el layout de servicio del padre (`karpo-blocks-v1`), su atención bidireccional en las capas globales y su lectura de 255 códigos. El ajuste se realizó mediante LoRA en el propio layout de servicio del padre y se fusionó en los pesos, de modo que en tiempo de ejecución se sirve un único modelo sin adaptador. Solo cambian las matrices de proyección de atención y MLP; el resto de artefactos son idénticos al modelo base.

El entrenamiento combinó datos públicos con licencia limpia, ejercicios generados de forma procedimental por el autor y datos sintéticos escritos por modelos de pesos abiertos. Las etiquetas objetivo son gold labels; para las preguntas sintéticas sobre documentos laborales (basadas en ocupaciones de O*NET 31.0, CC BY 4.0) se usó la respuesta mayoritaria de tres modelos abiertos (DeepSeek-V4-Pro, DeepSeek-V4.1-Flash y GLM-5.3), y para las preguntas de tipo "hold-in-place" se usó la distribución de respuestas del propio modelo base. Parte de los datos proviene del split `train_pref` de When2Call de NVIDIA (CC BY 4.0).

## Capacidades

- Respuesta a preguntas de decisión tipadas mediante un esquema de lectura de 255 códigos.
- Clasificación de decisiones (pipeline declarado: text-classification).
- Procesamiento de entrada imagen-texto (tag image-text-to-text), aunque no se detallan las capacidades de visión en la información disponible.
- Soporte de tool calling y function calling implícito en el formato de decisión (el modelo base se asocia a When2Call y a descripciones de funciones BFCL).
- Razonamiento multi-paso orientado a la selección de acciones o herramientas.
- Capacidades multilingües: no disponibles.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Automatización de decisiones en atención al cliente: el modelo puede clasificar y seleccionar la acción adecuada (escalar, responder, invocar herramienta) ante consultas tipadas, aprovechando el esquema de 255 códigos para respuestas consistentes.
- Enrutamiento de herramientas en agentes: dado que el modelo base se vincula a When2Call y BFCL, puede usarse para decidir qué función invocar en un pipeline de agentes con tool calling.
- Clasificación de documentos laborales: entrenado con documentos de ocupaciones O*NET 31.0, puede etiquetar y decidir sobre documentación profesional de recursos humanos.
- Soporte a la decisión en flujos de trabajo internos: preguntas de tipo "hold-in-place" para decidir si mantener o cambiar una acción en procesos administrativos.
- Filtrado y triaje de tickets: clasificación de incidencias en categorías tipadas para su derivación automática a equipos o herramientas.
- Evaluación de políticas y cumplimiento: selección de la respuesta preferida entre opciones según etiquetas gold, útil en sistemas de recomendación de acciones normativas.
- Integración en pipelines de CI/CD para decisiones de despliegue: el modelo puede clasificar solicitudes y decidir la acción (aprobar, bloquear, revisar) dentro de un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 B parámetros en safetensors (pesos en bf16/fp16), se requieren aproximadamente 62,6 GB solo para los pesos; el tamaño del repo es de 62,6 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para servir el modelo en precisión completa.
- Cabe en GPU de consumo: no en precisión completa; requeriría cuantización (no se ofrecen variantes GGUF/AWQ/GPTQ en la información disponible), por lo que no se puede confirmar compatibilidad con RTX 4090 (24 GB) u otras.
- Opciones de despliegue: transformers (librería declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sn92-generalist-r2-f | ~31,3 B | no disponible | Apache-2.0 | Hugging Face | Finetune de decisión tipada sobre Gemma 4 |
| MachinePulseAI/karpo-decision-31B | ~31 B (heredado) | no disponible | Apache-2.0 | Hugging Face | Modelo base; misma arquitectura y esquema de servicio |
| Gemma 4 (Google) | no disponible | no disponible | no disponible | no disponible | Arquitectura subyacente del modelo base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card incluye una corrección del 30 de noviembre de 2026: parte de los datos de entrenamiento (split `train_pref` de When2Call) contiene filas con consultas de test de ToolRet (benchmark del Hugging Face Decision Index), lo que supone una posible contaminación de benchmarks; el autor lo reportó a REAX.
- La comprobación del autor no puede detectar paráfrasis ni cubrir conjuntos de test privados o con acceso restringido.
- Riesgo de alucinación inherente a modelos generativos, aunque el formato de decisión tipada reduce la superficie de texto libre.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe respetar el NOTICE, los ficheros de `licenses/` y la atribución a O*NET (CC BY 4.0), que no avala ni respalda este modelo.
- El modelo está diseñado para el esquema `karpo-blocks-v1`; usarlo fuera de ese layout de servicio puede degradar su comportamiento.
- Solo 47 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-f
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- O*NET 31.0 Database (USDOL/ETA, CC BY 4.0): https://www.onetcenter.org/database.html
- When2Call de NVIDIA (split `train_pref`, CC BY 4.0): no disponible en la información proporcionada
- ToolRet (Hugging Face Decision Index): no disponible en la información proporcionada
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
