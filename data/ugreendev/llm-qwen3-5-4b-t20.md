# UGREENDEV/LLM-Qwen3.5-4B-T20

## Resumen

LLM-Qwen3.5-4B-T20 es una conversión a formato RKNN del modelo Qwen/Qwen3.5-4B, publicada por el usuario UGREENDEV. No se trata de un modelo entrenado desde cero, sino de una cuantización empaquetada específicamente para ejecutarse en el acelerador NPU RK1828 de Rockchip, con runtime RKNN v1.1.0. El objetivo es habilitar la inferencia local de un LLM de 4.000 millones de parámetros sobre hardware embebido con NPU dedicada.

El repositorio ofrece dos configuraciones de cuantización w4a16 con 8 núcleos NPU: una con ventana de contexto de 32.768 tokens y KVCache en fp16, y otra con contexto extendido de 68.608 tokens y KVCache en int4. El tamaño total del repositorio es de 4,0 GB.

Su relevancia radica en que permite desplegar un modelo de la familia Qwen3.5 en dispositivos con NPU RK1828 sin necesidad de GPU, algo poco habitual en el ecosistema open source de LLMs, donde la mayoría de cuantizaciones se orientan a GGUF/CPU o a GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles especificos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (config w4a16-8-32768) o 68.608 tokens (config w4a16-8-68608-kv-int4) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache fp16 o int4 segun configuracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime RKNN v1.1.0), con config.json y SHA256SUMS por configuracion |
| Chip objetivo | RK1828 (8 nucleos NPU) |
| Runtime | RKNN Runtime v1.1.0 |
| Tamano del repositorio | 4,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros desarrollado por Alibaba. La model card no proporciona detalles adicionales sobre la arquitectura interna (número de capas, dimensión de atención, uso de atención lineal o híbrida, etc.), ni sobre los datos de entrenamiento, número de tokens, composición del dataset o métodos de alineación como RLHF o DPO. Toda esa información debe consultarse en la model card del modelo base.

La innovación técnica de esta ficha no está en el entrenamiento, sino en la conversión: el modelo se ha cuantizado a w4a16 y compilado para el NPU RK1828 mediante RKNN Toolkit, con dos variantes que difieren en la gestión de la KVCache y en la ventana de contexto resultante. La variante con KVCache en int4 permite duplicar aproximadamente el contexto (de 32k a 67k tokens) a costa de precisión en la caché de atención. El repositorio incluye checksums SHA-256 para verificar la integridad de los archivos antes del despliegue.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generación de código inherentes al modelo base Qwen3.5-4B (no detallados en la model card de esta conversión).
- Soporte de contexto largo: hasta 32.768 tokens en la configuración estándar y 68.608 tokens en la configuración con KVCache int4.
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0, con 8 núcleos NPU.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en dispositivos embebidos con NPU RK1828: el modelo se ejecuta íntegramente en el NPU del chip, lo que permite desplegar un LLM de 4B en hardware de bajo consumo sin GPU dedicada. Es adecuado porque la conversión RKNN está optimizada para ese acelerador concreto.
- Asistentes conversacionales en el borde (edge): con 32.768 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso en dispositivos locales, sin depender de la nube.
- Procesamiento de documentos largos en local: la configuración con 68.608 tokens de contexto y KVCache int4 permite resumir o analizar documentos extensos (informes, contratos, transcripciones) directamente en el dispositivo.
- Integración en productos de consumo con NPU Rockchip: el formato RKNN y el runtime v1.1.0 permiten empaquetar el modelo en firmware de dispositivos que integren el RK1828, con verificación de integridad mediante SHA256SUMS.
- Prototipado de aplicaciones de texto en hardware embebido: desarrolladores que evalúan capacidades de LLM en placas con RK1828 pueden usar esta conversión como punto de partida sin tener que compilar ellos mismos el modelo.
- Generación de texto offline en entornos sin conectividad: al ejecutarse en NPU local, el modelo funciona sin acceso a red, útil en escenarios industriales o de campo.
- Evaluación comparativa de cuantizaciones w4a16 frente a otras configuraciones: las dos variantes publicadas (KVCache fp16 vs int4) permiten medir el compromiso entre contexto y precisión en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas de MMLU, HumanEval, GSM8K ni de latencia o throughput. Cualquier dato de rendimiento del modelo base debe consultarse en la model card de Qwen/Qwen3.5-4B.

## Requisitos de hardware

- Hardware objetivo: NPU RK1828 (8 núcleos NPU), único chip soportado según la model card.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio completo ocupa 4,0 GB y los pesos están cuantizados a w4a16, por lo que la huella en memoria es sustancialmente menor que la de un modelo fp16 de 4B.
- GPU: no aplica; el modelo está compilado para NPU RK1828, no para GPU NVIDIA o AMD.
- Cabe en GPU consumer: no, al estar orientado exclusivamente a NPU RK1828.
- Opciones de despliegue: RKNN Runtime v1.1.0 con las herramientas de Rockchip; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LLM-Qwen3.5-4B-T20 (esta ficha) | 4B | 32k / 67k | RKNN w4a16 | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible en esta ficha | safetensors (original) | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4B | depende de la configuracion | GGUF | Apache 2.0 | CPU/GPU |

La comparativa se limita al modelo base y a cuantizaciones GGUF genéricas, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia clave de esta ficha frente al modelo base es el formato RKNN y el soporte de NPU RK1828; frente a GGUF, el público objetivo es hardware embebido con NPU en lugar de CPU o GPU.

## Limitaciones y advertencias

- El modelo solo es compatible con el chip RK1828; no se puede ejecutar en otras NPU, GPU o CPU sin reconversión.
- Requiere RKNN Runtime v1.1.0 y el driver correspondiente; versiones distintas pueden provocar fallos. Verificar con `rknn-smi -v`.
- Los archivos de una configuración deben usarse conjuntamente; mezclar configuraciones (por ejemplo, la de 32k con la de 67k) no está soportado.
- La cuantización w4a16 introduce pérdida de precisión respecto al modelo base en fp16/bf16; no se han publicado métricas que cuantifiquen esa degradación.
- La variante con KVCache int4 (67k de contexto) añade una segunda fuente de pérdida de precisión en la atención.
- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse en la model card del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingüe.
- Licencia Apache 2.0 para el modelo base, pero los términos de licencia del RKNN Toolkit y del RKNN Runtime también aplican y deben revisarse antes de uso comercial.
- Verificar la integridad de los archivos con `sha256sum -c SHA256SUMS` antes del despliegue; la model card indica desplegar solo si todas las entradas muestran `OK`.
- No se han publicado benchmarks ni datos de latencia/throughput, por lo que el rendimiento en producción no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen3.5-4B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de configuración (ingles): `Qwen3.5-4B-w4a16-8-32768/README.md` y `Qwen3.5-4B-w4a16-8-68608-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` en cada subdirectorio de configuración
- Licencia: archivo `LICENSE` en la raíz del repositorio
