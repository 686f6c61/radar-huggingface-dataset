# sc420/Llama-3.2-1B-smasher-onnx

## Resumen

Llama-3.2-1B-smasher-onnx es una exportación a ONNX en 4 bits del modelo meta-llama/Llama-3.2-1B-Instruct, publicada por el usuario sc420 en Hugging Face. Su propósito es ejecutar el modelo en entornos con WebGPU (navegador), mediante onnxruntime-genai, con un grafo que incorpora una entrada adicional denominada `attn_scale` que permite anular una capa de atención ("mutea" una capa).

El modelo parte de los pesos de unsloth/Llama-3.2-1B-Instruct y conserva la arquitectura transformer decoder-only de Llama 3.2 con 1.200 millones de parámetros aproximados, aunque la cuantización a 4 bits reduce drásticamente el tamaño del repositorio (0,8 GB). Es relevante porque demuestra un flujo de despliegue en cliente (browser, dispositivos sin GPU dedicada) para un LLM pequeño institucionalizado, con soporte conversacional y generación de texto.

La model card es mínima: no documenta datos de entrenamiento, idiomas, benchmarks ni evaluaciones. La información disponible se limita a la ficha del repositorio, el README del autor y los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), exportado a ONNX con grafo personalizado (`attn_scale`) |
| Parámetros totales | Aproximadamente 1.200 millones (1B) según el modelo base; no disponible el recuento exacto tras la cuantización |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 1B soporta 128k, pero no se confirma en esta exportación) |
| Tipos de cuantización | 4 bits (según la model card: "4-bit WebGPU ONNX export") |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | ONNX con pesos externos: `onnxruntime-genai/model.onnx` + `model.onnx.data` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.2 1B Instruct: un transformer decoder-only denso de aproximadamente 1.200 millones de parámetros, entrenado originalmente por Meta con instrucciones (Instruct) y ajuste de alineación. La exportación realizada por sc420 añade una entrada escalar `attn_scale` al grafo ONNX que permite "silenciar" o anular una capa de atención, según indica la model card, lo que facilita experimentos de ablación o reducción de coste computacional en el cliente.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, la metodología de RLHF/DPO, ni el procedimiento concreto de cuantización a 4 bits (excepto que se realiza para WebGPU con onnxruntime-genai). Los pesos provienen de unsloth/Llama-3.2-1B-Instruct, un mirror del modelo original de Meta; no hay innovaciones técnicas adicionales documentadas más allá de la entrada `attn_scale` y la exportación ONNX.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento básico y respuesta a instrucciones, heredados de la variante Instruct de Llama 3.2 1B.
- Soporte de ONNX Runtime y WebGPU, lo que permite inferencia en navegador y en dispositivos con GPU compatible con WebGPU.
- Posibilidad de anular una capa de atención mediante `attn_scale` (capacidad experimental del grafo, no del modelo original).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio u otras capacidades avanzadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Demos de LLM en navegador sin backend: el modelo puede cargarse en una página web vía onnxruntime-genai con WebGPU y servir un chat conversacional completamente en el cliente, sin servidor remoto.
- Aplicaciones de texto con requisitos de privacidad: al ejecutarse en el dispositivo del usuario, los datos no salen del navegador; adecuado para asistentes de escritura o resumen de notas locales.
- Prototipado de chatbots ligeros: la variante Instruct permite mantener conversaciones multi-turno para pruebas de concepto y validaciones de producto antes de pasar a modelos mayores.
- Investigación en eficiencia y cuantización: la entrada `attn_scale` permite estudiar el impacto de anular una capa de atención sobre la calidad de generación, útil para experimentos de ablación y compresión.
- Educación y formación en despliegue de modelos: el repositorio ejemplifica un flujo completo de exportación ONNX 4 bits con tokenizer en el navegador y pesos externos, como referencia didáctica.
- Generación de texto embebida en aplicaciones de escritorio o Electron: el tamaño de 0,8 GB y la librería onnxruntime facilitan su integración en clientes de escritorio con GPU integrada compatible con WebGPU.
- Completado y reescritura de textos cortos en herramientas de productividad: el tamaño del modelo (1B) y la cuantización 4 bits lo hacen viable para tareas de redacción asistida en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en cuantización 4 bits; el uso en memoria durante la inferencia depende de la implementación y del tamaño de la ventana de contexto, pero es previsible que se mantenga en el rango de pocos gigabytes (no confirmado).
- GPU recomendadas: al estar orientado a WebGPU, funciona en GPUs de navegador compatibles; en servidor o escritorio se podría ejecutar sobre GPUs con soporte ONNX Runtime, pero no se documentan modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: por el tamaño reducido (1B en 4 bits) es esperable que quepa en GPUs de consumo con WebGPU, aunque no hay datos publicados.
- Opciones de despliegue: onnxruntime-genai (indicado por la librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sc420/Llama-3.2-1B-smasher-onnx | ~1.200 M (4 bits ONNX) | No disponible | No disponible | Llama 3.2 Community License | Hugging Face (ONNX) |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 128k (según ficha de Llama 3.2) | Benchmarks publicados por Meta (no incluidos aquí) | Llama 3.2 Community License | Hugging Face |
| unsloth/Llama-3.2-1B-Instruct | 1.200 M | 128k | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros modelos pequeños ONNX/WebGPU (p. ej., versiones cuantizadas de Qwen2.5-1.5B) | ~1.500 M | Variable | No disponible | Variable | Hugging Face |

La comparativa se limita a los datos disponibles; no se dispone de benchmarks ni de evaluaciones independientes para la exportación `smasher`.

## Limitaciones y advertencias

- La model card es mínima: no hay documentación sobre datos de entrenamiento, idiomas, sesgos, evaluación ni uso previsto más allá de la exportación ONNX.
- Riesgo de alucinación inherente a un modelo de 1B parámetros; conviene verificar salidas en aplicaciones críticas.
- La cuantización a 4 bits puede degradar la calidad frente al modelo Instruct original; no se han publicado métricas de la degradación.
- La licencia Llama 3.2 Community License impone condiciones para uso comercial (incluye umbral de usuarios mensuales y requisitos de atribución "Built with Llama" y el archivo NOTICE); es necesario revisar los términos antes de producción.
- El repositorio no incluye `config.json` con detalle de la longitud de contexto efectiva en la exportación; no está confirmado que soporte los 128k tokens del modelo base.
- Los archivos `model.onnx` y `model.onnx.data` deben mantenerse juntos y no renombrar `.data` a `.onnx_data`; el grafo exige el nombre exacto.
- La entrada `attn_scale` es una modificación experimental del grafo; su efecto sobre la calidad de generación no está evaluado.
- No se documenta soporte de tool calling, agentes, visión ni audio; no asumir estas capacidades.
- Sin descargas ni likes en Hugging Face en el momento de la ficha; se trata de un repositorio recién creado y no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sc420/Llama-3.2-1B-smasher-onnx
- Modelo base citado en la model card: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
