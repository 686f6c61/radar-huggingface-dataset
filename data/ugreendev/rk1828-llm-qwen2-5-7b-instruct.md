# UGREENDEV/RK1828-LLM-Qwen2.5-7B-Instruct

## Resumen

Este repositorio contiene una conversión a formato RKNN del modelo Qwen2.5-7B-Instruct de Alibaba, preparada por UGREENDEV para ejecutarse sobre el acelerador de IA RK1828 de Rockchip. No es un modelo nuevo: es una versión cuantizada (w4a16) y empaquetada para el runtime RKNN v1.1.0, orientada a despliegue en hardware embebido con NPU en lugar de GPU.

El modelo base, Qwen2.5-7B-Instruct, es un transformer denso de 7.000 millones de parámetros con capacidades de generación de texto, razonamiento, código y soporte multilingüe. La conversión limita la longitud de contexto a 5120 tokens (5k) y utiliza 8 núcleos NPU con KVCache en fp16. El interés de esta ficha radica en que documenta una ruta de despliegue alternativa para modelos de 7B fuera del ecosistema CUDA, algo poco habitual en el ecosistema open source.

La relevancia es acotada: el repositorio tiene 170 descargas y 0 likes, y su utilidad está estrictamente ligada a disponer de hardware RK1828. Para cualquier otro entorno, conviene usar el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-7B-Instruct); empaquetado RKNN |
| Parametros totales | 7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 5120 tokens (5k) en la configuracion RKNN |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (modelo base); aplicar tambien terminos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); el repo incluye config.json, SHA256SUMS y directorio de configuracion `Qwen2.5-7B-Instruct-w4a16-8-5120` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7B parámetros entrenado por Alibaba. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre el modelo base; esos datos corresponden a la model card original de Qwen y no se reproducen aquí.

La innovación técnica de este repositorio no está en el entrenamiento sino en la conversión: el modelo se ha cuantizado a w4a16 y compilado para el runtime RKNN v1.1.0, con 8 núcleos NPU y KVCache en fp16. El repositorio incluye sumas SHA-256 para verificar la integridad de los ficheros antes del despliegue, y requiere usar conjuntamente todos los ficheros del directorio de configuración seleccionado. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código, también heredada del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada (la model card no lista idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no soportados (el pipeline es text-generation).

## Casos de uso

- Inferencia en dispositivos embebidos con RK1828: el caso principal. El modelo se ejecuta sobre la NPU del chip RK1828 con 8 núcleos y contexto de 5k tokens, adecuado para asistentes locales en dispositivos UGREEN con ese SoC.
- Asistente conversacional offline en hardware de borde: con 5120 tokens de contexto y cuantización w4a16, cabe en memoria del dispositivo y permite conversaciones multi-turno sin conexión a la nube.
- Generación de texto en aplicaciones de domótica o paneles de control: el modelo puede redactar respuestas y resúmenes en local sobre el dispositivo, evitando enviar datos a servidores externos.
- Prototipado de pipelines de IA en hardware Rockchip: útil para validar flujos de inferencia RKNN antes de portar modelos propios, gracias a los ficheros de configuración y las sumas SHA-256 incluidas.
- Evaluación de cuantización w4a16 en NPU: el repositorio permite medir la degradación de calidad frente al Qwen2.5-7B-Instruct original en un entorno de 4 bits.
- Despliegue de un LLM de 7B sin GPU: para equipos con RK1828 pero sin CUDA, esta conversión es una de las pocas vías documentadas para ejecutar un modelo de ese tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 5,4 GB; con cuantización w4a16 y KVCache fp16 para 5120 tokens, el modelo requiere del orden de 4-6 GB de memoria en el dispositivo (estimación a partir del tamaño del repo, no confirmada en la model card).
- GPU recomendadas: no aplica; el modelo está compilado para NPU RK1828, no para GPU.
- Compatibilidad con GPU consumer: no; requiere el chip RK1828 y el runtime RKNN v1.1.0 con el driver correspondiente.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre RK1828; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas muestran `OK`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Qwen2.5-7B-Instruct | 7B | 5120 tokens | RKNN (w4a16) | Apache 2.0 | Hugging Face, 170 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha (modelo base) | safetensors | Apache 2.0 | Hugging Face (modelo oficial) |
| Otras conversiones RKNN de Qwen2.5-7B | 7B | No disponible | RKNN | Apache 2.0 | No disponible en la información proporcionada |

La comparación relevante es con el modelo base: esta versión sacrifica contexto (5120 tokens frente al contexto nativo de Qwen2.5-7B-Instruct, que no se detalla aquí) y precisión (w4a16) a cambio de ejecutarse en NPU RK1828. Para cualquier entorno con GPU, el modelo base oficial es la opción preferible.

## Limitaciones y advertencias

- Hardware exclusivo: solo funciona en chips RK1828 con runtime RKNN v1.1.0 y driver compatible; no es portable a GPU ni a otros aceleradores.
- Contexto reducido: 5120 tokens, muy por debajo del contexto nativo del modelo base, lo que limita tareas de documento largo.
- Cuantización agresiva: w4a16 puede degradar la calidad frente al modelo original, especialmente en razonamiento y código; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Idiomas no documentados: la model card no lista idiomas soportados; no asumir multilingüismo sin verificación.
- Licencia compuesta: además de Apache 2.0 del modelo base, aplican los términos de licencia de RKNN Toolkit y RKNN Runtime; revisar `LICENSE` y `Notice` antes de uso comercial.
- Riesgo de alucinación: inherente al modelo base Qwen2.5-7B-Instruct; no se han publicado evaluaciones específicas para esta conversión.
- Repositorio con poca tracción: 170 descargas y 0 likes; sin evidencia comunitaria de uso en producción.
- Integridad de ficheros: es obligatorio verificar SHA-256 y usar todos los ficheros del directorio de configuración juntos; mezclar versiones puede provocar fallos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen2.5-7B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Documentación de configuración (inglés): `Qwen2.5-7B-Instruct-w4a16-8-5120/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen2.5-7B-Instruct-w4a16-8-5120/README_CN.md` dentro del repositorio
- Licencia y atribución: ficheros `LICENSE` y `Notice` en la raíz del repositorio
