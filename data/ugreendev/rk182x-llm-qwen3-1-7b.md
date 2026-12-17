# UGREENDEV/RK182X-LLM-Qwen3-1.7B

## Resumen

RK182X-LLM-Qwen3-1.7B es una conversión a formato RKNN del modelo Qwen/Qwen3-1.7B de Alibaba, publicada por UGREENDEV para su ejecución en el acelerador NPU RK1828 (familia RK182X). No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para el runtime RKNN v1.1.0, pensada para desplegar un LLM de 1.700 millones de parámetros en hardware embebido con NPU.

El repositorio ofrece dos configuraciones listas para usar, ambas con cuantización de pesos w4a16 sobre 8 núcleos NPU: una con contexto de 32.256 tokens y KVCache en fp16, y otra con contexto ampliado a 70.656 tokens y KVCache en int4. Esta segunda variante es especialmente relevante porque permite ventanas de contexto de casi 70.000 tokens en un dispositivo embebido, algo poco habitual en esta clase de hardware.

Su interés actual reside en que facilita la inferencia local de un modelo de razonamiento y generación de texto de la familia Qwen3 en placas con NPU RK1828, con licencia Apache 2.0 y checksums SHA-256 para verificar la integridad de los ficheros antes del despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); empaquetado RKNN para NPU |
| Parámetros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.256 tokens (configuración KVCache fp16) o 70.656 tokens (configuración KVCache int4) |
| Tipos de cuantización | Pesos w4a16; KVCache fp16 o int4 según configuración |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (modelo base); se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0), con config.json y SHA256SUMS por configuración |
| Cómputo | 8 núcleos NPU del chip RK1828 |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros desarrollado por Alibaba. UGREENDEV no ha entrenado el modelo: ha realizado una conversión y cuantización a RKNN para el runtime v1.1.0, con cuantización de pesos w4a16 (4 bits para pesos, 16 bits para activaciones) distribuida en 8 núcleos NPU del chip RK1828.

La innovación técnica del repositorio está en las dos configuraciones de KVCache: la variante estándar mantiene la caché en fp16 y soporta 32.256 tokens de contexto, mientras que la variante con KVCache en int4 duplica con creces la ventana hasta 70.656 tokens a costa de una menor precisión en la caché. No se dispone de información sobre el dataset de entrenamiento, el proceso de alineación (RLHF/DPO) ni innovaciones del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en un modelo de la familia Qwen3-1.7B.
- Razonamiento y modo de pensamiento propios de Qwen3 (etiquetas think), aunque no se detalla su comportamiento tras la cuantización RKNN.
- Generación de código y matemáticas heredadas del modelo base Qwen3-1.7B.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto de 32k o 69k tokens.
- Ejecución en NPU RK1828 con 8 núcleos y runtime RKNN v1.1.0.
- Compatibilidad con endpoints (tag endpoints_compatible en Hugging Face).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional embebido en dispositivos con NPU RK1828: el modelo puede gestionar diálogos multi-turno con hasta 32.256 tokens de contexto (o 70.656 con KVCache int4), lo que permite mantener historiales largos sin salir del dispositivo.
- Procesamiento de documentos largos en el borde: con la configuración de 69k tokens se pueden resumir o extraer información de contratos, informes o manuales completos en local, sin enviar datos a la nube.
- Generación de código asistida en entornos aislados: al estar basado en Qwen3-1.7B, puede autocompletar y explicar fragmentos de código en un dispositivo con NPU, útil en escenarios con requisitos de privacidad.
- Automatización de atención al cliente en hardware dedicado: la ventana de contexto ampliada permite conservar el estado de conversaciones largas y el historial de tickets en un dispositivo de bajo consumo.
- Educación y tutoría offline: el modelo puede responder preguntas y resolver problemas matemáticos básicos en un dispositivo sin conexión a internet, aprovechando la ventana de contexto para incluir material de referencia.
- Prototipado de aplicaciones de IA en el borde: los ficheros RKNN con checksums SHA-256 permiten desplegar de forma reproducible en placas RK1828 para validar flujos de inferencia antes de pasar a producción.
- Análisis de registros o telemetría local: con contexto de 32k-69k tokens se pueden ingerir logs extensos y generar resúmenes o detectar anomalías en el propio dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (familia RK182X); no se soportan otras GPU o NPU según la documentación.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Núcleos NPU: 8 núcleos del RK1828.
- VRAM/RAM: no disponible en la información proporcionada; el repositorio ocupa 1,8 GB en disco.
- GPU de consumo (RTX 4090, etc.): no aplica; el modelo está empaquetado para NPU RK1828, no para CUDA.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre RK1828; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas muestran `OK`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| RK182X-LLM-Qwen3-1.7B (este) | 1.700 M | 32.256 o 70.656 tokens | RKNN para NPU RK1828 | Apache 2.0 |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible en la información proporcionada | safetensors (transformers) | Apache 2.0 |
| Otras conversiones RKNN de Qwen3 | No disponible | No disponible | RKNN | Apache 2.0 (heredada) |

La comparación directa con el modelo base Qwen3-1.7B es la más relevante: este repositorio no añade capacidades nuevas, sino que adapta el modelo a un runtime y hardware concretos (RKNN v1.1.0 y RK1828) con cuantización w4a16 y dos configuraciones de KVCache. No se dispone de datos de benchmarks que permitan comparar el rendimiento tras la cuantización frente al modelo original.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en chips RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU convencionales.
- La cuantización w4a16 y, en la variante de contexto ampliado, la KVCache int4 pueden degradar la calidad de las respuestas frente al modelo Qwen3-1.7B original; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a un modelo de 1.700 millones de parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados no documentados en la información disponible; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache 2.0 para el modelo base, pero se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse para uso comercial.
- Es obligatorio usar conjuntamente los ficheros de una misma configuración y verificar los checksums SHA-256 antes del despliegue.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse.
- El repositorio tiene pocas descargas (306) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Documentación de configuración (incluida en el repo): `Qwen3-1.7B-w4a16-8-32256/README.md` y `Qwen3-1.7B-w4a16-8-70656-kv-int4/README.md`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
