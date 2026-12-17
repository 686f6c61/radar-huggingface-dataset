# UGREENDEV/LLM-Qwen3-8B-T20

## Resumen

LLM-Qwen3-8B-T20 es una conversión a formato RKNN del modelo Qwen/Qwen3-8B, publicada por UGREENDEV y orientada específicamente al chip RK1828 de Rockchip. No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado del Qwen3-8B original para su ejecución en la NPU del RK1828, con dos configuraciones disponibles que difieren en la longitud de contexto y el formato de KVCache.

El repositorio incluye dos variantes: una con contexto de 2560 tokens y KVCache en fp16, y otra con contexto de 6144 tokens y KVCache en int4. Ambas usan cuantización w4a16 (pesos en 4 bits, activaciones en 16 bits) y están pensadas para ejecutarse sobre 8 núcleos NPU del RK1828 con el runtime RKNN v1.1.0.

Su relevancia radica en que permite desplegar un LLM de 8B parámetros en hardware de borde basado en RK1828 sin necesidad de GPU, algo poco habitual en el ecosistema open source. El tamaño del repositorio es de 5,9 GB, coherente con los pesos cuantizados a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles internos no disponibles en la model card) |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2560 tokens (configuracion w4a16-8-2560) o 6144 tokens (configuracion w4a16-8-6144-kv-int4) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache fp16 o int4 segun configuracion |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache-2.0 (modelo base); se aplican tambien los terminos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (no safetensors ni GGUF; el tag gguf aparece en metadatos pero el contenido es RKNN) |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen/Qwen3-8B original a RKNN, el formato de despliegue de Rockchip para sus NPUs. La model card no detalla la arquitectura interna más allá de la herencia del modelo base, por lo que se asume la arquitectura transformer de Qwen3-8B. La cuantización aplicada es w4a16, con pesos en 4 bits y activaciones en 16 bits, lo que reduce el tamaño de los pesos a aproximadamente 5,9 GB en el repositorio.

No se proporcionan datos sobre el entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esta ficha cubre únicamente la conversión. La innovación técnica destacable es el empaquetado para RK1828 con soporte de KVCache en fp16 o int4 y ejecución sobre 8 núcleos NPU, con dos configuraciones de contexto (2,5k y 6k tokens) que permiten ajustar el equilibrio entre memoria y longitud de contexto.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento y matemáticas (capacidades del Qwen3-8B original, no verificadas específicamente en esta conversión).
- Generación de código (heredada del modelo base).
- Soporte de tool calling y function calling: no disponible explícitamente en la model card; depende de las capacidades del modelo base y del runtime RKNN.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta conversión.
- Capacidades multilingües: no disponibles en la model card (el modelo base Qwen3-8B soporta múltiples idiomas, pero no se detalla aquí).
- Modo thinking: no documentado en esta conversión.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo puede ejecutarse localmente en hardware RK1828 sin conexión a la nube, gestionando conversaciones multi-turno con contexto de hasta 6144 tokens en la configuración con KVCache int4.
- Procesamiento de lenguaje natural en electrónica de consumo: integración en dispositivos con chip RK1828 (por ejemplo, altavoces inteligentes o asistentes de hogar) para generación de texto y respuestas en tiempo real sin depender de servidores externos.
- Generación de código en entornos embebidos: para desarrolladores que necesitan asistencia de código en dispositivos sin GPU, siempre que el contexto de 2,5k-6k tokens sea suficiente para el caso de uso.
- Resumen y extracción de información local: procesamiento de documentos o transcripciones en el dispositivo, aprovechando la ventana de contexto de 6144 tokens para textos moderados.
- Automatización de tareas de texto en kioscos o terminales industriales: el modelo puede gestionar interacciones de texto en entornos con requisitos de privacidad o sin conectividad.
- Prototipado de aplicaciones de IA en borde: para equipos que desarrollan sobre RK1828 y necesitan un LLM funcional para validar pipelines de inferencia antes de optimizar o cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de rendimiento (MMLU, HumanEval, GSM8K, latencia o throughput) para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional, ya que el modelo se ejecuta en la NPU del RK1828, no en GPU. El repositorio ocupa 5,9 GB, lo que da una idea del espacio de almacenamiento necesario.
- GPU recomendadas: no aplica; el modelo está diseñado exclusivamente para el chip RK1828.
- Cabe en consumer GPU: no, el formato RKNN no es compatible con GPUs convencionales.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre RK1828 (8 núcleos NPU). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito adicional: usar el runtime y driver RKNN correspondientes; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LLM-Qwen3-8B-T20 (este) | 8B | 2560 o 6144 tokens | RKNN | Apache-2.0 | RK1828 (NPU) |
| Qwen/Qwen3-8B (original) | 8B | No disponible en esta ficha | Safetensors | Apache-2.0 | GPU/CPU genéricos |
| Otras conversiones RKNN de LLMs | No disponible | No disponible | RKNN | Variable | RK1828 u otros chips Rockchip |

La comparativa se limita al modelo base, ya que no se dispone de información sobre otras conversiones RKNN comparables en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware: solo funciona en el chip RK1828; no es portable a GPUs, CPUs convencionales ni otros aceleradores.
- Dependencia del runtime: requiere RKNN Runtime v1.1.0 y el driver correspondiente; versiones distintas pueden no ser compatibles.
- Contexto limitado: la ventana máxima es de 6144 tokens (y 2560 en la configuración fp16), muy inferior a la del Qwen3-8B original.
- Idiomas no documentados: la model card no especifica qué idiomas soporta esta conversión.
- Riesgo de alucinación: heredado del modelo base Qwen3-8B; no se han publicado evaluaciones específicas para esta cuantización.
- Sesgos: no documentados en la model card; se asumen los del modelo base.
- Licencia: Apache-2.0 para el modelo base, pero se aplican también los términos de licencia de RKNN Toolkit y RKNN Runtime, que pueden imponer restricciones adicionales para uso comercial.
- Cuantización w4a16: puede degradar la calidad respecto al modelo original en tareas sensibles; no se han publicado comparativas de calidad.
- Verificación de integridad: es necesario comprobar los checksums SHA-256 antes del despliegue.
- Uso de archivos: deben usarse conjuntamente los archivos de un mismo directorio de configuración; mezclar configuraciones puede provocar fallos.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen3-8B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Documentación de configuración (ingles): Qwen3-8B-w4a16-8-2560/README.md y Qwen3-8B-w4a16-8-6144-kv-int4/README.md (dentro del repositorio)
- Documentación de configuración (chino): README_CN.md en cada subdirectorio del repositorio
- Licencia: LICENSE en la raíz del repositorio
