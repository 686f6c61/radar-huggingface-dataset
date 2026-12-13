# rasgaard/Embla1-4bit-webgpu

## Resumen

Embla1-4bit-webgpu es una exportación a ONNX del modelo Embla1-4bit, publicada por el desarrollador independiente rasgaard para ejecutar inferencia de texto en el navegador mediante WebGPU. No se trata de un modelo completo en este repositorio: contiene únicamente el grafo ONNX que ejecuta un paso del modelo (un bloque de prefill de hasta 64 tokens o un token de decode) con la caché KV y la caché de convolución engram como entradas y salidas explícitas. Los pesos de los expertos enrutados (3,9 GB) se transmiten en streaming desde el repositorio original sevren-ai/Embla1-4bit durante la ejecución.

El modelo base Embla1-4bit es un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) desarrollado por sevren.ai y publicado bajo licencia MIT. La variante aquí descrita está pensada exclusivamente para el motor [embla-webgpu](https://github.com/rasgaard/embla-webgpu), un runtime de navegador que aprovecha el execution provider WebGPU de onnxruntime-web. Los pesos no expertos se almacenan en formato 4-bit de MLX, representados como operaciones `MatMulNBits` con un término de offset exacto para el sesgo afín.

La relevancia de esta ficha es acotada: no es un modelo para desplegar en servidores ni para fine-tuning, sino un artefacto de inferencia derivado que permite ejecutar un LLM MoE de forma local en el navegador con aceleración GPU. Los detalles sobre tamaño total de parámetros, contexto, idiomas o datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con caché KV y caché de convolución engram; grafo ONNX para un paso de prefill (hasta 64 tokens) o decode (1 token) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (formato MLX, representado como `MatMulNBits` con offset afín) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`embla_step.onnx` + `embla_step.onnx.data`, 0,48 GB); los expertos enrutados (3,9 GB) se transmiten desde `model.safetensors` del repo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con enrutamiento disperso y una innovación denominada "engram-conv": el grafo incluye como entradas tanto la caché KV como una caché de convolución engram, y las filas de engram se consultan en `engram_table.safetensors` del repositorio base. El artefacto publicado aquí no es un modelo entrenado, sino un grafo ONNX exportado desde la referencia en PyTorch y sometido a cuatro reescrituras de grafo documentadas en el repositorio de GitHub, optimizadas para el execution provider WebGPU de onnxruntime-web.

Los pesos no expertos (0,48 GB) están en formato 4-bit de MLX. Los expertos enrutados, que suman 3,9 GB, no forman parte de este repositorio y se cargan como entradas del grafo mediante streaming desde el repositorio base. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva: el grafo ejecuta un paso de prefill de hasta 64 tokens o un token de decode, encadenable para generar secuencias completas.
- Ejecución en navegador con aceleración WebGPU mediante onnxruntime-web.
- Soporte de caché KV y caché de convolución engram como entradas y salidas explícitas, lo que permite mantener estado entre pasos.
- Carga diferida de expertos: los pesos de los expertos enrutados se transmiten en streaming, lo que reduce el tamaño inicial de descarga.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Demostración interactiva en navegador: el caso de uso principal es el demo en vivo (rasgaard.com/embla-webgpu), donde el grafo permite ejecutar el modelo sin instalación local ni backend, útil para mostrar LLMs a usuarios finales o en contextos educativos.
- Prototipado de aplicaciones web con IA local: desarrolladores que quieran integrar generación de texto sin depender de una API externa pueden usar este grafo junto con el motor embla-webgpu para mantener los datos en el cliente.
- Evaluación de MoE en el edge: investigadores pueden medir el comportamiento de un modelo de mezcla de expertos con streaming de pesos en hardware de consumo, comparando latencia y uso de memoria frente a despliegues en servidor.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en el navegador, el texto del usuario no sale del dispositivo, lo que encaja en escenarios de asistencia de escritura o resumen de documentos sensibles.
- Pruebas de portabilidad de formatos: sirve como referencia para estudiar la exportación de pesos 4-bit de MLX a ONNX y las reescrituras de grafo necesarias para WebGPU.
- Educación sobre inferencia de LLM: el grafo expone explícitamente las cachés como entradas y salidas, lo que facilita explicar el funcionamiento de prefill y decode en un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo no experto ocupa 0,48 GB y los expertos enrutados 3,9 GB, que se cargan en streaming y deben residir en memoria de GPU o memoria unificada durante la inferencia.
- GPU recomendadas: no disponibles. El requisito funcional es un navegador con soporte de WebGPU (Chrome/Edge en versiones recientes, entre otros).
- Cabe en GPU de consumo: previsiblemente sí en GPUs con suficiente memoria unificada o VRAM para alojar los expertos (3,9 GB) más el grafo y las cachés, aunque no hay cifras confirmadas.
- Opciones de despliegue: onnxruntime-web con execution provider WebGPU, a través del motor embla-webgpu; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Embla1-4bit-webgpu | no disponible (expertos 3,9 GB + no expertos 0,48 GB) | no disponible | ONNX (WebGPU) | MIT | Hugging Face |
| sevren-ai/Embla1-4bit (base) | no disponible | no disponible | safetensors (4-bit MLX) | MIT | Hugging Face |
| Alternativas de inferencia en navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no contiene el modelo completo: los expertos enrutados y la tabla engram se cargan desde el repositorio base, por lo que no es autocontenido.
- Está diseñado exclusivamente para onnxruntime-web con WebGPU; no es utilizable directamente en frameworks de servidor convencionales.
- El grafo procesa como máximo 64 tokens por paso de prefill, lo que condiciona el rendimiento en prompts largos.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del repositorio base y de los pesos originales antes de un despliegue en producción.
- El rendimiento real depende del soporte de WebGPU del navegador y del hardware del cliente; no hay métricas publicadas de latencia ni throughput.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rasgaard/Embla1-4bit-webgpu
- Modelo base: https://huggingface.co/sevren-ai/Embla1-4bit
- Repositorio del motor: https://github.com/rasgaard/embla-webgpu
- Demo en vivo: https://rasgaard.com/embla-webgpu/
- Organización del modelo: https://huggingface.co/sevren-ai
