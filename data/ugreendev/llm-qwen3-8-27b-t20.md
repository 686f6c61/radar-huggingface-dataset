# UGREENDEV/LLM-Qwen3.8-27B-T20

## Resumen

LLM-Qwen3.8-27B-T20 es una conversión del modelo base Qwen/Qwen3.8-27B al formato RKNN, orientada a la ejecución en el chip NPU RK1828 del fabricante Rockchip. El repositorio lo publica el usuario UGREENDEV y contiene únicamente el componente de lenguaje texto a texto (sin torre de visión), cuantizado en w4a16 y con KVCache en int4, distribuido en cuatro segmentos que se reparten entre cuatro tarjetas.

La relevancia de esta ficha no está en el modelo lingüístico en sí, sino en el empaquetado: permite desplegar un modelo de 27B de parámetros sobre hardware embebido con NPU RK1828 usando RKNN Runtime v1.1.0, con una ventana de contexto de 51.200 tokens por segmento. Es un artefacto de despliegue, no un modelo entrenado desde cero, y su utilidad depende por completo de disponer del chip y del runtime correspondientes.

El repositorio ocupa 18,0 GB, tiene licencia Apache 2.0 heredada del modelo fuente y registra 254 descargas. No se publican idiomas soportados, benchmarks ni documentación de arquitectura interna más allá de la configuración de cuantización y segmentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el repositorio no detalla la arquitectura interna) |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 51.200 tokens por segmento (llm_seg0 a llm_seg3) |
| Tipos de cuantización | Pesos w4a16 en los cuatro segmentos; KVCache int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), con config.json y SHA256SUMS por directorio de configuración |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo fuente: no se indica si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan datos de entrenamiento, número de tokens, composición del dataset o si hubo fases de RLHF o DPO. Toda esa información correspondería a la model card de Qwen/Qwen3.8-27B, que no forma parte de la información proporcionada.

La innovación técnica de esta conversión es la segmentación en cuatro bloques (llm_seg0 a llm_seg3), cada uno con 8 núcleos NPU y 51.200 tokens de contexto, más una KVCache cuantizada a int4. La configuración se identifica como `Qwen3.8-27B-w4a16-8-51200-normal-kv-int4-4cards`, lo que sugiere un reparto del modelo en cuatro tarjetas RK1828. El runtime objetivo es RKNN v1.1.0 y la verificación de integridad se realiza con SHA256SUMS antes del despliegue.

## Capacidades

- Generación de texto y comprensión de texto en modo conversacional (pipeline text-generation, etiqueta conversational).
- Modelo solo texto: el repositorio indica explícitamente que contiene el componente de lenguaje, sin capacidades de visión.
- Ventana de contexto de 51.200 tokens por segmento, adecuada para conversaciones multi-turno y documentos largos.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en los metadatos de Hugging Face).
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede mantener diálogos multi-turno con hasta 51.200 tokens de contexto por segmento, lo que permite conservar historial extenso sin reentrenar ni recortar prompts en equipos con NPU RK1828.
- Procesamiento de documentos largos en el borde: con 50k tokens de ventana se pueden resumir informes, contratos o manuales técnicos localmente, sin enviar datos a la nube, siempre que el dispositivo integre el chip RK1828 y el runtime v1.1.0.
- Despliegue en electrónica de consumo con NPU: el formato RKNN y la cuantización w4a16 están pensados para integrarse en firmware de dispositivos UGREEN o compatibles con Rockchip, reduciendo el consumo frente a una GPU dedicada.
- Generación de texto offline en entornos sin conectividad: al ejecutarse sobre NPU local, el modelo sirve para asistentes de voz o texto en dispositivos aislados de red.
- Evaluación de pipelines RKNN: el repositorio incluye config.json, SHA256SUMS y documentación por configuración, lo que lo hace útil como referencia para validar el flujo de conversión de modelos Qwen a RKNN y comprobar el rendimiento de la KVCache int4.
- Prototipado de aplicaciones de agentes en el borde: si el modelo base conserva las capacidades de tool calling de la familia Qwen, podría integrarse en flujos de automatización local, aunque esta ficha no puede confirmarlo con los datos disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (único chip soportado según la model card).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; la versión del dispositivo se comprueba con `rknn-smi -v`.
- Núcleos NPU: 8 por segmento, con cuatro segmentos (llm_seg0 a llm_seg3) que requieren cuatro tarjetas según el nombre de la configuración.
- VRAM o memoria: no disponible; el repositorio ocupa 18,0 GB en disco.
- GPU consumer (RTX 4090, etc.): no aplica; el artefacto está empaquetado en formato RKNN y no se distribuye en safetensors ni GGUF.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LLM-Qwen3.8-27B-T20 | 27B | 51.200 tokens por segmento | RKNN (w4a16, KV int4) | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | safetensors (presumible) | Apache 2.0 | GPU o CPU |
| Otras conversiones RKNN de la familia Qwen | no disponible | no disponible | RKNN | Apache 2.0 | RK1828 u otros chips Rockchip |

El modelo base Qwen/Qwen3.8-27B es la alternativa natural si se dispone de GPU; esta conversión solo tiene sentido cuando el destino es hardware RK1828. No se dispone de datos de rendimiento comparado entre ambas variantes.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0; no es ejecutable en GPU convencional ni en formatos estándar como GGUF o safetensors.
- Modelo solo texto: no incluye torre de visión ni capacidades multimodales.
- Idiomas soportados no documentados en el repositorio; habría que consultar la model card del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en esta conversión; la cuantización w4a16 y la KVCache int4 pueden degradar la precisión respecto al modelo original.
- La segmentación en cuatro tarjetas implica que el despliegue completo requiere cuatro dispositivos RK1828; no se documenta si existe una configuración de menor número de tarjetas.
- Licencia Apache 2.0 heredada del modelo fuente; se recomienda revisar el archivo LICENSE incluido antes de uso comercial.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de desplegar; la model card indica desplegar solo si todas las entradas devuelven `OK`.
- No se publican benchmarks ni métricas de latencia, por lo que no es posible estimar el rendimiento en producción sin medirlo en el dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen3.8-27B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de la configuración (inglés): Qwen3.8-27B-w4a16-8-51200-normal-kv-int4-4cards/README.md dentro del repositorio
- Documentación de la configuración (chino): Qwen3.8-27B-w4a16-8-51200-normal-kv-int4-4cards/README_CN.md dentro del repositorio
- Licencia: LICENSE dentro del repositorio
