# ParavisseOfPervasive/Daworng80M-v1.5-onnx

## Resumen

Daworng80M-v1.5-onnx es la conversión a formato ONNX del modelo Daworng 1.5 80M Instruct (variante `attn30_rest65`), desarrollado por el autor ParavisseOfPervasive. Se trata de un modelo de generación de texto de pequeño tamaño (80 millones de parámetros) pensado para ejecutarse directamente en navegador y dispositivos móviles, según indica la propia model card.

El objetivo del modelo es ofrecer inferencia local en entornos con recursos muy limitados, sin necesidad de GPU ni de infraestructura de servidor. La versión publicada incluye un archivo `model.onnx` y una variante cuantizada `model_q8.onnx` de 124,5 MB, con una ventana de contexto de 512 tokens.

Su relevancia radica en el nicho de modelos ultraligeros ejecutables en cliente (web y móvil) con licencia MIT, lo que facilita su integración en aplicaciones sin coste de licencia. La información pública disponible es muy escasa: no se detallan datos de entrenamiento, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante `attn30_rest65`, detalles no disponibles) |
| Parametros totales | 80M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | INT8 (`model_q8.onnx`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica que se trata de un transformer denominado `attn30_rest65`, sin especificar la configuración interna (número de capas, dimensiones, mecanismo de atención). El nombre sugiere una distribución concreta de atención, pero no se aporta documentación técnica que lo confirme.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de ajuste (SFT, RLHF, DPO) ni innovaciones técnicas. La model card solo reporta una métrica de fidelidad de la cuantización: coseno de 0,9887 y top-1 de 9/10 frente al modelo original en precisión completa.

## Capacidades

- Generación de texto en modo instruct (según el nombre del modelo).
- Ejecución en navegador y móvil mediante ONNX Runtime.
- Ventana de contexto corta (512 tokens), adecuada para tareas puntuales.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe ni idiomas concretos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado y sugerencias en formularios web: el modelo cabe en 124,5 MB en INT8 y puede cargarse en el cliente para sugerir texto sin enviar datos a un servidor.
- Asistentes embebidos en aplicaciones móviles offline: al ejecutarse con ONNX Runtime en el dispositivo, permite respuestas básicas sin conexión.
- Clasificación y etiquetado ligero de texto corto: con 512 tokens de contexto, es viable para resumir o categorizar entradas breves en el propio navegador.
- Generación de respuestas plantilla en chatbots de bajo coste: útil para prototipos donde no se requiere alta calidad y se prioriza latencia y privacidad.
- Filtrado previo de contenido en el cliente: puede actuar como primera capa para detectar o reformular texto antes de enviarlo a un modelo mayor.
- Demostraciones educativas de inferencia en navegador: su tamaño reducido y formato ONNX lo hacen adecuado para tutoriales sobre despliegue web de modelos.
- Pruebas de concepto de privacidad por diseño: al no requerir backend, sirve para validar arquitecturas donde los datos del usuario no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad de la cuantización INT8 respecto al modelo original: coseno 0,9887 y top-1 9/10.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal (ejecución en CPU/navegador); en GPU, el modelo INT8 de 124,5 MB ocupa menos de 1 GB incluyendo overhead.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, y el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime (web y nativo), transformers.js en navegador; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Daworng80M-v1.5-onnx | 80M | 512 | MIT | ONNX | Ejecución en navegador/móvil |
| SmolLM2-135M | 135M | 8192 | Apache 2.0 | safetensors, GGUF | Modelo pequeño de referencia de Hugging Face |
| Qwen2.5-0.5B | 500M | 32768 | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto, requiere más recursos |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Más capacidad, no orientado a navegador |

La comparación es orientativa: no hay benchmarks públicos de Daworng80M que permitan medir su calidad frente a estas alternativas.

## Limitaciones y advertencias

- Contexto muy limitado (512 tokens), insuficiente para conversaciones largas o documentos extensos.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Sin benchmarks publicados: no hay evidencia de calidad en razonamiento, código o matemáticas.
- Riesgo de alucinación alto en modelos de este tamaño, especialmente sin datos de ajuste documentados.
- La model card está redactada en árabe y la documentación técnica es mínima.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad ni mantenimiento verificable.
- No se documenta soporte de tool calling ni integración con frameworks de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ParavisseOfPervasive/Daworng80M-v1.5-onnx
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
