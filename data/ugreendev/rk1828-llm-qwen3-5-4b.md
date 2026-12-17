# UGREENDEV/RK1828-LLM-Qwen3.5-4B

## Resumen

RK1828-LLM-Qwen3.5-4B es una conversión a formato RKNN del modelo Qwen/Qwen3.5-4B, publicada por UGREENDEV para su ejecución sobre el acelerador NPU RK1828. El repositorio no contiene pesos en safetensors ni GGUF listos para GPU, sino artefactos cuantizados y compilados para el runtime RKNN v1.1.0, con dos configuraciones disponibles según la longitud de contexto y el tipo de KVCache.

El modelo hereda la arquitectura y las capacidades del Qwen3.5-4B original (4.000 millones de parámetros, pipeline de text-generation), pero el interés de esta publicación es la cuantización w4a16 con 8 núcleos NPU y la gestión de KVCache en fp16 o int4, que permite alcanzar ventanas de 32.768 y 68.608 tokens respectivamente sobre hardware embebido.

Es relevante para desarrolladores que despliegan LLM en dispositivos con NPU RK1828 y necesitan una ruta de conversión reproducible, verificable mediante SHA-256 y compatible con el runtime oficial. La licencia Apache 2.0 del modelo base se mantiene, aunque el uso del toolkit y runtime RKNN añade sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles internos no disponibles en la model card) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (config w4a16-8-32768) y 68.608 tokens (config w4a16-8-68608-kv-int4) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache fp16 o int4 según configuración |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base); se aplican además los términos del RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tags gguf y rknn, pero los artefactos descritos son RKNN |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Se indica únicamente que se trata de una conversión cuantizada de Qwen/Qwen3.5-4B con relación `base_model_relation: quantized`, orientada al chip RK1828 y ejecutada sobre RKNN Runtime v1.1.0. Los datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica destacable de esta publicación es la doble configuración de despliegue: una variante con KVCache en fp16 y contexto de 32.768 tokens, y otra con KVCache en int4 que amplía el contexto a 68.608 tokens. Ambas usan cuantización w4a16 y 8 núcleos NPU del RK1828, lo que reduce la huella de memoria del estado de atención a costa de precisión en la KVCache. El repositorio incluye manifiestos `config.json`, sumas SHA-256 y documentación por configuración.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno dentro de la ventana de contexto configurada (hasta 68.608 tokens con KVCache int4).
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Soporte de cuantización w4a16 con KVCache fp16 o int4.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo embebido con NPU RK1828: el modelo puede gestionar diálogos multi-turno aprovechando la ventana de 32.768 tokens de la configuración fp16, adecuada para contextos moderados con mayor fidelidad de atención.
- Procesamiento de documentos largos en el borde: la configuración con KVCache int4 y 68.608 tokens permite resumir o consultar documentos extensos sin salir del dispositivo, reduciendo la dependencia de la nube.
- Automatización de atención al cliente en hardware dedicado: al ser un modelo de 4B cuantizado a w4a16, cabe en plataformas con NPU RK1828 y ofrece respuestas conversacionales con baja latencia local.
- Generación de texto en aplicaciones de electrónica de consumo: integrable en dispositivos UGREEN con RK1828 para funciones de redacción, resumen y clasificación de texto.
- Prototipado de pipelines de inferencia RKNN: el repositorio sirve como referencia reproducible (con verificación SHA-256 y manifiestos) para validar despliegues antes de pasar a producción.
- Evaluación comparativa de configuraciones de KVCache: permite medir el compromiso entre contexto (32k vs 67k) y precisión al cambiar KVCache de fp16 a int4 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador objetivo: NPU RK1828 (chip soportado exclusivamente según la model card).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar versión en dispositivo con `rknn-smi -v`.
- Núcleos NPU utilizados: 8.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio completo ocupa 4,0 GB y la cuantización w4a16 reduce los pesos a 4 bits.
- GPU consumer (RTX 4090, etc.): no aplica; los artefactos son RKNN para NPU RK1828, no pesos GGUF/safetensors para GPU.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK1828-LLM-Qwen3.5-4B (esta ficha) | 4B | 32.768 / 68.608 tokens | RKNN (w4a16) | Apache 2.0 + términos RKNN | Hugging Face, UGREENDEV |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en esta ficha | Safetensors (presumible) | Apache 2.0 | Hugging Face, Qwen |
| Otras conversiones RKNN de modelos 4B | No disponible | No disponible | RKNN | Variable | No disponible |

La comparación directa con alternativas RKNN de la misma categoría no está disponible en la información proporcionada. Frente al modelo base Qwen3.5-4B, la diferencia principal es el formato (RKNN vs pesos originales), la cuantización w4a16 y el soporte específico para NPU RK1828.

## Limitaciones y advertencias

- El modelo solo está soportado en el chip RK1828; no es ejecutable en GPU ni en otras NPU sin reconversión.
- Requiere RKNN Runtime v1.1.0 y driver compatible; versiones distintas pueden fallar. Verificar con `rknn-smi -v`.
- Los archivos de una configuración deben usarse conjuntamente; mezclar configuraciones (32768 vs 68608-kv-int4) no está soportado.
- La cuantización w4a16 y, especialmente, la KVCache int4 pueden degradar la precisión respecto al modelo base; no se publican métricas de evaluación.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 del modelo base, pero el uso del RKNN Toolkit y RKNN Runtime añade términos adicionales que deben revisarse antes de uso comercial.
- El repositorio incluye tags `gguf` y `rknn`, pero la model card describe únicamente artefactos RKNN; no se garantiza la disponibilidad de pesos GGUF utilizables.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de configuración (referenciada en la model card): `Qwen3.5-4B-w4a16-8-32768/README.md` y `Qwen3.5-4B-w4a16-8-68608-kv-int4/README.md` dentro del repositorio.
- Repositorio de descarga: `UGREENDEV/LLM-Qwen3.5-4B-T20`, revisión `v1.1.0`.
