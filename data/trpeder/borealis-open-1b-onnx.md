# trpeder/borealis-open-1b-ONNX

## Resumen

borealis-open-1b-ONNX es la conversión a formato ONNX del modelo NbAiLab/borealis-open-1b, un modelo de generación de texto de aproximadamente 1.000 millones de parámetros basado en la arquitectura Gemma 3 (etiqueta `gemma3_text`). Lo publica el usuario trpeder con el objetivo explícito de ejecutarlo en el navegador mediante Transformers.js, dentro de una aplicación llamada GlirOS Helper. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada del modelo base noruego de NbAiLab, con los pesos sin modificar más allá de la cuantización.

El interés práctico del repositorio reside en su formato: incluye dos variantes ONNX cuantizadas a 4 bits, `model_q4.onnx` pensada para ejecución con WebAssembly y `model_q4f16.onnx` con pesos de 4 bits y aritmética de 16 bits para WebGPU. Esto permite desplegar un modelo conversacional de tamaño medio directamente en el cliente, sin infraestructura de servidor, algo relevante para asistentes integrados en aplicaciones web.

La relevancia es por tanto de nicho: el modelo base está orientado al noruego (bokmål y nynorsk) y al inglés, y esta conversión hereda esa orientación lingüística. La licencia es la de Gemma, con sus términos de uso y su política de usos prohibidos, lo que condiciona cualquier uso comercial o redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 (texto), transformer decoder-only |
| Parámetros totales | aproximadamente 1B (según el nombre del modelo base; no confirmado en la información disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (`q4`, WebAssembly) y 4 bits con aritmética de 16 bits (`q4f16`, WebGPU) |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn), inglés (en) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX (variantes `model_q4.onnx` y `model_q4f16.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 3, según la etiqueta `gemma3_text` del repositorio. No se dispone en la información proporcionada de detalles sobre el número exacto de parámetros, la composición del corpus de entrenamiento, el número de tokens vistos ni si se aplicaron fases de ajuste supervisado o preferencias (RLHF/DPO). Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de las propias de la arquitectura Gemma.

La contribución de este repositorio es exclusivamente de conversión y cuantización: los pesos se transforman a ONNX y se cuantizan a 4 bits para reducir el tamaño y permitir la inferencia en el navegador. La model card indica explícitamente que los pesos por lo demás no se han modificado y que se aplican los términos y restricciones de uso del modelo original. No hay información sobre el proceso de calibración de la cuantización ni sobre la pérdida de calidad asociada.

## Capacidades

- Generación de texto conversacional en noruego (bokmål y nynorsk) e inglés.
- Ejecución en navegador mediante Transformers.js, con backend WebAssembly (`q4`) o WebGPU (`q4f16`).
- Uso como asistente integrado en aplicaciones web cliente, sin backend de inferencia.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; la etiqueta `gemma3_text` indica que se trata únicamente de la parte textual.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional embebido en una aplicación web: el modelo se carga en el navegador del usuario vía Transformers.js y atiende consultas en noruego o inglés sin enviar datos a un servidor, lo que reduce latencia de red y mejora la privacidad.
- Ayuda contextual dentro de una interfaz de escritorio o web (el caso declarado de GlirOS Helper): respuestas breves y guiadas sobre el funcionamiento de la propia aplicación, aprovechando que el modelo corre en el cliente.
- Prototipado rápido de funciones de texto en frontend: un desarrollador puede integrar generación de texto en una demo web sin montar infraestructura de GPU, usando la variante `q4f16` con WebGPU en navegadores compatibles.
- Procesamiento de texto local para usuarios noruegos: resumen o reformulación de textos en bokmål o nynorsk en entornos donde no se quiere depender de APIs externas.
- Aplicaciones educativas o de demostración offline: al empaquetar el modelo ONNX con la aplicación, esta puede funcionar sin conexión una vez descargados los pesos.
- Evaluación comparativa de despliegue en navegador: sirve como referencia para medir el rendimiento de un modelo de ~1B cuantizado a 4 bits en WebAssembly frente a WebGPU en distintos dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que la inferencia se ejecuta en el navegador; el repositorio ocupa 3,6 GB e incluye ambas variantes cuantizadas, por lo que cada archivo individual será sustancialmente menor, aunque el tamaño exacto no está disponible.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte de WebGPU para la variante `q4f16`; la variante `q4` funciona sobre WebAssembly y no requiere GPU.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de ~1B cuantizado a 4 bits; también en equipos sin GPU dedicada mediante WebAssembly.
- Opciones de despliegue: Transformers.js en navegador (WebAssembly o WebGPU). El uso con vLLM, llama.cpp, Ollama o TGI no está documentado para este repositorio ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| borealis-open-1b-ONNX (este) | ~1B | no disponible | no, nb, nn, en | Gemma | ONNX (q4, q4f16) |
| NbAiLab/borealis-open-1b | ~1B | no disponible | no, nb, nn, en | Gemma | safetensors (original) |
| Alternativas de ~1B para navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base del que deriva, del que solo se diferencia por el formato y la cuantización. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia Gemma impone los Gemma Terms of Use y la Gemma Prohibited Use Policy; es obligatorio revisarlos antes de cualquier uso comercial o redistribución.
- El modelo está orientado al noruego y al inglés; su rendimiento en castellano no está documentado y previsiblemente será limitado.
- La cuantización a 4 bits puede degradar la calidad de las respuestas respecto al modelo original; no se han publicado evaluaciones de esa pérdida.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base ni de esta conversión.
- La longitud de contexto no está documentada, lo que dificulta dimensionar aplicaciones con conversaciones largas.
- El repositorio tiene un uso muy bajo (17 descargas, 0 likes) y no procede del desarrollador original del modelo, sino de un tercero; conviene verificar la integridad de los archivos antes de usarlo en producción.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debería asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trpeder/borealis-open-1b-ONNX
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-1b
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
