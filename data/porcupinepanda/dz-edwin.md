# PorcupinePanda/DZ.EDWIN

## Resumen

DZ.EDWIN es una conversión a ONNX del modelo Qwen3-0.6B, publicada por el usuario PorcupinePanda bajo el paraguas del proyecto "DutyZero". No se trata de un modelo entrenado desde cero, sino de una variante cuantizada (q4f16) del pequeño modelo denso de Qwen, empaquetada específicamente para ejecutarse en el navegador mediante transformers.js y WebGPU. El repositorio pesa 0,6 GB y contiene los pesos en formato ONNX, lo que permite inferencia en el lado del cliente sin necesidad de servidores GPU.

El modelo hereda la arquitectura transformer densa de Qwen3-0.6B, con soporte para modo de razonamiento (etiquetas think) y generación de texto conversacional. Su relevancia radica en el despliegue: al estar en ONNX y optimizado para WebGPU, puede integrarse en aplicaciones web estáticas o demos interactivas (como el Space DZai.Beta del mismo autor) sin infraestructura de backend. Es una pieza útil para prototipos de asistentes ligeros, no para cargas de producción exigentes.

La información pública es escasa: no hay model card detallada, ni datos de entrenamiento propios, ni benchmarks. Todo lo que se sabe del comportamiento del modelo deriva del Qwen3-0.6B original, del cual esta versión es una conversión cuantizada. La licencia Apache 2.0 se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), convertido a ONNX |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-0.6B soporta hasta 32 768 tokens, pero esta ficha no lo confirma para la conversion) |
| Tipos de cuantizacion | q4f16 (pesos en 4 bits, activaciones en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer denso con atención multi-cabeza estándar, normalización RMSNorm y activación SwiGLU, tal como se define en la familia Qwen3. Esta versión concreta no ha sido reentrenada ni ajustada: es una conversión directa del checkpoint original a ONNX con cuantización q4f16, realizada a partir de la conversión pública de onnx-community. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información proporcionada; todo ello corresponde al modelo base de Qwen, no a este repositorio.

La innovación técnica relevante aquí no está en el entrenamiento, sino en el formato de despliegue: la conversión a ONNX con cuantización q4f16 permite ejecutar el modelo en navegadores mediante transformers.js y WebGPU, reduciendo el peso a 0,6 GB y habilitando inferencia local en el dispositivo del usuario. El modelo base Qwen3 incorpora modo de razonamiento con etiquetas think, aunque no se confirma si esta conversión preserva dicho comportamiento de forma fiable tras la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-0.6B.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 0,6 mil millones de parámetros.
- Generación de código y matemáticas a nivel introductorio, sin garantías de precisión en tareas complejas.
- Soporte de etiquetas think para modo de razonamiento (según el modelo base; no verificado en esta conversión).
- Ejecución en navegador mediante transformers.js y WebGPU, sin backend.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Demos interactivas en navegador: el modelo puede cargarse en una página web estática mediante transformers.js y WebGPU, permitiendo a los visitantes probar generación de texto sin enviar datos a un servidor. Es adecuado por su tamaño reducido (0,6 GB) y su formato ONNX optimizado para el cliente.
- Asistentes conversacionales ligeros en aplicaciones web: se puede integrar en un chat de soporte básico o FAQ interactiva donde las respuestas se generan localmente, reduciendo costes de infraestructura y latencia de red.
- Prototipado rápido de interfaces de IA: investigadores y desarrolladores pueden validar flujos de conversación y UX antes de invertir en modelos mayores, gracias a la facilidad de despliegue en el navegador.
- Educación y experimentación: sirve para enseñar conceptos de inferencia en el borde (edge inference) y cuantización, ya que el repositorio incluye los pesos ONNX y un Space de demostración funcional.
- Generación de texto offline en dispositivos con recursos limitados: al ejecutarse en WebGPU, puede funcionar en portátiles sin GPU dedicada de gama alta, siempre que el navegador soporte la API.
- Pruebas de concepto de agentes conversacionales: aunque no hay confirmación de tool calling, el modelo puede usarse para simular diálogos multi-turno en entornos de prueba controlados, sin dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en q4f16 y pesar 0,6 GB, se estima un uso de memoria en torno a 1-1,5 GB durante la inferencia, aunque no hay mediciones oficiales en la información proporcionada.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (por ejemplo, Intel Iris Xe, AMD Radeon, NVIDIA GTX 1650 o superior). Para un rendimiento fluido se recomienda una GPU dedicada de gama media.
- Cabe en GPU consumer: sí, en la mayoría de portátiles y equipos de escritorio recientes con WebGPU habilitado.
- Opciones de despliegue: transformers.js con WebGPU (principal), y potencialmente ONNX Runtime en otros entornos. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ejecutarse en navegador, la latencia dependerá del hardware del cliente y del navegador; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DZ.EDWIN (esta ficha) | 0,6 B | No disponible | ONNX q4f16 | Apache 2.0 | Hugging Face, 18 descargas |
| Qwen/Qwen3-0.6B | 0,6 B | 32 768 tokens (según modelo base) | Safetensors | Apache 2.0 | Hugging Face, ampliamente disponible |
| onnx-community/Qwen3-0.6B-ONNX | 0,6 B | 32 768 tokens (según modelo base) | ONNX (varias cuantizaciones) | Apache 2.0 | Hugging Face, conversión de referencia |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de DZ.EDWIN que permitan comparar con alternativas de otros fabricantes. La diferencia principal frente a Qwen3-0.6B original es el formato ONNX y la cuantización q4f16, orientados a navegador; frente a la conversión de onnx-community, DZ.EDWIN es un empaquetado específico con un Space de demostración asociado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base Qwen3-0.6B, puede reproducir sesgos presentes en sus datos de entrenamiento, pero no hay documentación específica.
- Riesgo de alucinación: alto en un modelo de 0,6 mil millones de parámetros, especialmente en tareas de razonamiento complejo, matemáticas o hechos verificables.
- Limitaciones de contexto o idioma: no se confirma la longitud de contexto efectiva tras la conversión; los idiomas soportados no están documentados. La cuantización q4f16 puede degradar la calidad respecto al modelo original en FP16/BF16.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y atribuir al modelo base Qwen. No hay restricciones adicionales documentadas en este repositorio.
- Caveats para producción: el modelo está pensado para ejecución en navegador, no para servidores de alto rendimiento; no hay garantías de estabilidad, soporte ni mantenimiento por parte del autor (0 likes, 18 descargas). La fecha de creación (2026) y la ausencia de documentación detallada sugieren un proyecto experimental. No se recomienda su uso en aplicaciones críticas sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PorcupinePanda/DZ.EDWIN
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Conversión ONNX de referencia: https://huggingface.co/onnx-community/Qwen3-0.6B-ONNX/tree/79346d370dfae34801d26993fda9ae2372900fd0
- Demo en Space DZai.Beta: https://huggingface.co/spaces/PorcupinePanda/DZai.Beta
