# UGREENDEV/LLM-Meta-Llama-3-8B-Instruct-T20

## Resumen

LLM-Meta-Llama-3-8B-Instruct-T20 es una conversión a formato RKNN del modelo Meta-Llama-3-8B-Instruct, publicada por UGREENDEV para su ejecución sobre el chip NPU RK1828. No es un modelo entrenado desde cero, sino un artefacto de despliegue: pesos cuantizados en w4a16 y empaquetados para el runtime RKNN v1.1.0, con una longitud de contexto configurada de 4096 tokens y KVCache en fp16.

El interés de esta ficha radica en que permite ejecutar un LLM de 8B parámetros en hardware de borde con NPU dedicada (RK1828), fuera de las GPU convencionales. La configuración disponible utiliza 8 núcleos NPU y cuantización de pesos a 4 bits con activaciones a 16 bits, lo que reduce el tamaño del repositorio a 5,6 GB.

Al estar orientado a un chip concreto, su portabilidad es muy limitada: solo funciona en RK1828 con el runtime y driver correspondientes. La licencia del modelo fuente es la Meta Llama 3 Community License Agreement, con requisitos adicionales derivados del RKNN Toolkit y RKNN Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Meta-Llama-3-8B-Instruct) |
| Parametros totales | 8B (modelo fuente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (4k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | other (Meta Llama 3 Community License Agreement + términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (tags: gguf, rknn); runtime RKNN v1.1.0 |
| Chip objetivo | RK1828 |
| Nucleos NPU | 8 |
| KVCache | fp16 |
| Tamano del repositorio | 5,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8B parámetros con atención causal estándar y 4096 tokens de contexto en esta configuración. UGREENDEV no ha entrenado ni ajustado el modelo: la model card indica explícitamente que se trata de una conversión RKNN desde `LLM-Research/Meta-Llama-3-8B-Instruct` (ModelScope), orientada al chip RK1828.

La innovación técnica de este repositorio no está en la arquitectura del LLM, sino en el pipeline de cuantización y compilación para NPU: cuantización w4a16, reparto en 8 núcleos NPU, KVCache en fp16 y verificación de integridad mediante SHA256SUMS. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO adicionales; esos detalles corresponden al modelo fuente y no se reproducen en esta model card.

## Capacidades

- Generación de texto conversacional, heredada de Llama-3-8B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline `text-generation`, tag `conversational`).
- Generación de código y matemáticas básicas propias de un modelo instruct de 8B, sin datos específicos publicados en esta ficha.
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo puede atender diálogos multi-turno con hasta 4096 tokens de contexto ejecutándose íntegramente en la NPU RK1828, sin depender de la nube.
- Chat local en hardware embebido con RK1828: útil en equipos o dispositivos con este SoC donde no hay GPU dedicada y se requiere un LLM instruct de 8B con cuantización w4a16.
- Generación de texto y resúmenes offline: al caber en 5,6 GB de repositorio y ejecutarse en NPU, permite procesar documentos localmente en entornos sin conectividad.
- Prototipado de aplicaciones de IA en borde: desarrolladores que trabajan con el SDK RKNN pueden validar flujos de inferencia LLM antes de portar a producción.
- Integración en pipelines con API compatible con endpoints: el tag `endpoints_compatible` facilita exponer el modelo tras una interfaz HTTP estándar para pruebas internas.
- Evaluación comparativa de cuantización w4a16 en NPU: sirve como referencia para medir calidad y latencia de Llama-3-8B cuantizado en RK1828 frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (único chip soportado según la model card).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar con `rknn-smi -v` antes de ejecutar.
- Núcleos NPU utilizados: 8.
- Tamaño en disco del repositorio: 5,6 GB (configuración w4a16-8-4096).
- VRAM/RAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas (A100, H100, RTX 4090): no aplica; el artefacto está compilado para NPU RK1828, no para GPU.
- Despliegue con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato RKNN requiere el runtime RKNN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/LLM-Meta-Llama-3-8B-Instruct-T20 | 8B | 4096 | RKNN (w4a16) | other (Llama 3 Community + RKNN) | Hugging Face, solo RK1828 |
| Meta-Llama-3-8B-Instruct (original) | 8B | 8192 | safetensors | Llama 3 Community License | Hugging Face / ModelScope |
| LLM-Research/Meta-Llama-3-8B-Instruct | 8B | 8192 | safetensors | Llama 3 Community License | ModelScope |

La diferencia clave frente al modelo original es el formato y el hardware objetivo: el original ofrece 8192 tokens de contexto y pesos safetensors para GPU, mientras que esta conversión reduce el contexto a 4096 y empaqueta en RKNN para NPU RK1828. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo compatible con el chip RK1828; no se puede ejecutar en GPU ni en otros SoC.
- Requiere RKNN Runtime v1.1.0 y driver coincidente; versiones distintas pueden fallar.
- Contexto reducido a 4096 tokens frente a los 8192 del modelo original.
- Licencia "other": se aplican simultáneamente la Meta Llama 3 Community License Agreement y los términos del RKNN Toolkit y RKNN Runtime; revisar `LICENSE`, `Notice` y `USE_POLICY.md` antes de uso comercial.
- Idiomas soportados no documentados en esta ficha.
- Riesgo de alucinación y sesgos propios de Llama-3-8B-Instruct, sin evaluaciones publicadas específicas para esta conversión.
- Verificar integridad con `sha256sum -c SHA256SUMS` antes del despliegue.
- Usar conjuntamente todos los archivos de la configuración seleccionada; mezclar versiones puede provocar errores.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/LLM-Meta-Llama-3-8B-Instruct-T20
- Modelo fuente en ModelScope: https://modelscope.cn/models/LLM-Research/Meta-Llama-3-8B-Instruct
