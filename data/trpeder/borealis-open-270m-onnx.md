# trpeder/borealis-open-270m-ONNX

## Resumen

Borealis-open-270m-ONNX es la conversión a formato ONNX del modelo NbAiLab/borealis-open-270m, un modelo de lenguaje de pequeño tamaño (270 millones de parámetros) orientado a generación de texto y conversación, desarrollado originalmente por el National Library of Norway (NbAiLab). Esta versión concreta ha sido publicada por el usuario trpeder para su uso con Transformers.js en el navegador, dentro de un componente llamado GlirOS Helper.

El modelo se basa en la arquitectura Gemma 3 (etiqueta `gemma3_text`), lo que lo sitúa en la familia de modelos abiertos de Google adaptados por NbAiLab para el noruego (bokmål, nynorsk) y el inglés. Su tamaño reducido lo hace apto para inferencia en entornos con recursos limitados, incluyendo ejecución en el navegador mediante WebAssembly o WebGPU.

La relevancia de esta ficha radica en que se trata de una conversión de pesos a ONNX con cuantización de 4 bits, pensada para despliegue cliente-side sin servidor. No obstante, la información pública disponible es muy escasa: el repositorio cuenta con 6 descargas y ningún "like", y la model card se limita a describir la conversión y remitir a los términos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 3 (etiqueta `gemma3_text`) |
| Parametros totales | 270 millones (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (`model_q4.onnx` para WebAssembly; `model_q4f16.onnx` con pesos de 4 bits y matemáticas de 16 bits para WebGPU) |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn), inglés (en) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | ONNX (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base NbAiLab/borealis-open-270m emplea una arquitectura transformer de la familia Gemma 3, según la etiqueta `gemma3_text` del repositorio. Se trata de un modelo denso de 270 millones de parámetros, sin mezcla de expertos. No se dispone de información pública en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión a ONNX no altera los pesos según el autor ("the weights are otherwise unchanged"). La innovación técnica de esta publicación es exclusivamente el formato de despliegue: dos variantes cuantizadas a 4 bits, una para ejecución en WebAssembly (CPU) y otra con acumulación en 16 bits para WebGPU, lo que permite inferencia en el navegador. No se documentan innovaciones arquitectónicas adicionales respecto al modelo original.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Soporte multilingüe limitado a noruego (bokmål y nynorsk) e inglés.
- Ejecución en navegador mediante Transformers.js, con backend WebAssembly o WebGPU.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- No se documentan capacidades de generación de código o matemáticas de forma específica.

## Casos de uso

- Asistente conversacional embebido en navegador: el modelo puede ejecutarse íntegramente en el cliente mediante Transformers.js, sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad estricta como asistentes de ayuda en páginas web.
- Procesamiento de texto en noruego en el cliente: útil para aplicaciones que necesitan generar o resumir texto en bokmål o nynorsk sin depender de una API externa, por ejemplo en herramientas de accesibilidad lingüística.
- Prototipado rápido de interfaces conversacionales: su tamaño reducido y formato ONNX permiten integrarlo en demos web con WebGPU sin infraestructura de servidor.
- Filtrado y clasificación ligera de texto: puede emplearse para tareas de generación corta como respuestas sugeridas o etiquetado en aplicaciones de edición de texto.
- Aplicaciones educativas offline: al ejecutarse en el navegador, puede funcionar en entornos con conectividad limitada o en dispositivos de bajos recursos, siempre que el navegador soporte WebAssembly.
- Componente de ayuda contextual (GlirOS Helper): el autor lo publica específicamente para este uso, lo que sugiere su integración como asistente embebido en una interfaz de usuario concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con cuantización de 4 bits, el tamaño del repo es de 1,4 GB, lo que sugiere que el modelo puede cargarse en memoria de forma holgada en la mayoría de dispositivos.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en el navegador, por lo que el hardware objetivo es la GPU integrada del cliente o la CPU.
- Compatibilidad con GPU de consumo: sí, por su tamaño (270M parámetros) cabe en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebAssembly y WebGPU). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| borealis-open-270m-ONNX (este) | 270M | no disponible | no, nb, nn, en | Gemma | ONNX |
| NbAiLab/borealis-open-270m (base) | 270M | no disponible | no, nb, nn, en | Gemma | safetensors |
| Gemma 3 270M (original de Google) | 270M | no disponible | multilingüe | Gemma | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es de 270 millones de parámetros, por lo que su capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es limitada en comparación con modelos de mayor tamaño.
- Riesgo elevado de alucinación en tareas que requieran conocimiento factual preciso.
- Cobertura lingüística restringida a noruego e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La licencia Gemma impone restricciones de uso comercial y remite a la Gemma Prohibited Use Policy; es necesario revisar los términos antes de cualquier despliegue en producción.
- La cuantización a 4 bits puede degradar la calidad de las respuestas respecto a los pesos originales en precisión completa.
- El repositorio tiene un uso muy bajo (6 descargas) y no cuenta con validación comunitaria; no hay evidencia publicada de su robustez en producción.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones con conversaciones largas.
- El soporte depende de Transformers.js y de las capacidades del navegador (WebGPU no está disponible en todos los navegadores ni dispositivos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trpeder/borealis-open-270m-ONNX
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-270m
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
