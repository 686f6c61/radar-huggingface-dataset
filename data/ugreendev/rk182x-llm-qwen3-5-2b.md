# UGREENDEV/RK182X-LLM-Qwen3.5-2B

## Resumen
UGREENDEV/RK182X-LLM-Qwen3.5-2B es una conversión del modelo Qwen/Qwen3.5-2B al formato RKNN para su ejecución en el acelerador NPU RK1828, dentro de la familia de chips RK182X. Lo publica el desarrollador UGREENDEV en Hugging Face, con licencia Apache 2.0 y un total de 538 descargas en el momento de redactar esta ficha.

El modelo no es un entrenamiento nuevo, sino una cuantización y compilación del modelo base Qwen3.5-2B para inferencia en hardware específico de Rockchip. Se ofrecen dos configuraciones de cuantización w4a16 con 8 núcleos NPU: una con contexto de 128 000 tokens y KVCache int4, y otra con contexto de 64 512 tokens y KVCache fp16. La relevancia actual radica en que permite desplegar un LLM de 2B parámetros en dispositivos embebidos con NPU RK1828, manteniendo ventanas de contexto muy grandes para un dispositivo de ese tipo.

El repositorio ocupa 2,4 GB e incluye los ficheros RKNN, configuraciones, sumas SHA-256 y documentación en inglés y chino. No se publican datos de arquitectura interna, composición del dataset ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; conversión RKNN) |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 128 000 tokens (configuración kv-int4) o 64 512 tokens (configuración fp16) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache int4 o fp16 según configuración |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el repo incluye también config.json y SHA256SUMS |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.5-2B, un transformer de 2B parámetros. La conversión publicada por UGREENDEV no modifica la arquitectura del modelo original: aplica cuantización w4a16 (pesos a 4 bits, activaciones a 16 bits) y compila el grafo para el runtime RKNN v1.1.0 sobre el chip RK1828, usando 8 núcleos NPU.

Se ofrecen dos configuraciones: `Qwen3.5-2B-w4a16-8-128000-kv-int4`, con contexto de 128 000 tokens y KVCache en int4, y `Qwen3.5-2B-w4a16-8-64512`, con contexto de 64 512 tokens y KVCache en fp16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Conversaciones multi-turno con ventanas de contexto muy amplias (hasta 128 000 tokens en la configuración kv-int4).
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0, con 8 núcleos NPU.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes conversacionales en dispositivos embebidos con NPU RK1828: el modelo puede gestionar diálogos multi-turno con hasta 128 000 tokens de contexto en la configuración kv-int4, lo que permite mantener historiales largos sin salir del dispositivo.
- Procesamiento de documentos largos en el borde: con 128 000 tokens de ventana, el modelo puede resumir o responder preguntas sobre informes extensos directamente en hardware RK1828, sin depender de la nube.
- Automatización de tareas de texto en electrodomésticos o equipos de consumo con chip RK1828: generación de respuestas, clasificación de texto o redacción asistida con un modelo de 2B parámetros cuantizado a w4a16.
- Integración en pipelines con API compatible con endpoints: el tag endpoints_compatible facilita exponer el modelo tras una interfaz tipo servidor de inferencia.
- Prototipado de aplicaciones de IA en el borde: el repositorio incluye configuraciones listas para dos ventanas de contexto distintas, lo que permite elegir entre mayor contexto (kv-int4) o mayor fidelidad de KVCache (fp16).
- Verificación de integridad en despliegues: el repositorio incluye ficheros SHA256SUMS por configuración, lo que permite validar los artefactos antes de desplegarlos en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Hardware objetivo: chip RK1828 (familia RK182X), con 8 núcleos NPU.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; se recomienda verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM o memoria: no disponible en la información proporcionada; el repositorio ocupa 2,4 GB en total, incluyendo ambas configuraciones.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato RKNN está orientado a NPU RK1828, no a GPU.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-Qwen3.5-2B | 2B | 128 000 (kv-int4) / 64 512 (fp16) | RKNN (w4a16) | apache-2.0 | NPU RK1828 |
| Qwen/Qwen3.5-2B (modelo base) | 2B | no disponible | safetensors (original) | no disponible | GPU/CPU genéricos |
| Otros modelos de 2B en formato GGUF | ~2B | variable | GGUF | variable | CPU/GPU genéricos |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas; la comparativa se limita a parámetros, contexto, formato, licencia y hardware objetivo.

## Limitaciones y advertencias
- El modelo solo es compatible con el chip RK1828 y requiere RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU o CPU genéricas sin reconversión.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar ficheros de configuraciones distintas puede provocar fallos.
- Se recomienda verificar la integridad con `sha256sum -c SHA256SUMS` y comprobar la versión del runtime con `rknn-smi -v` antes de desplegar.
- La cuantización w4a16 y la KVCache int4 pueden degradar la calidad de las respuestas frente al modelo base en fp16; no se publican evaluaciones que cuantifiquen esa pérdida.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 del modelo base se aplica al repositorio, pero también aplican los términos de licencia de RKNN Toolkit y RKNN Runtime; conviene revisarlos antes de uso comercial.
- No se publican benchmarks ni métricas de latencia, por lo que no es posible estimar el rendimiento real en producción a partir de la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentación de configuración kv-int4: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3.5-2B/tree/main/Qwen3.5-2B-w4a16-8-128000-kv-int4
- Documentación de configuración fp16: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3.5-2B/tree/main/Qwen3.5-2B-w4a16-8-64512
