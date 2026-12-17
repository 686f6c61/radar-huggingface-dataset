# UGREENDEV/MLLM-Gemma-4-E4B-it-T20

## Resumen

MLLM-Gemma-4-E4B-it-T20 es una conversión a formato RKNN del modelo multimodal `google/gemma-4-E4B-it`, publicada por UGREENDEV para su ejecución sobre el acelerador NPU RK1828. No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para hardware de borde (edge AI) con pipeline `any-to-any`, lo que implica entrada y salida multimodal (visión, audio y texto).

El repositorio ofrece dos configuraciones con cuantización w4a16 en visión, audio y LLM, diferenciadas por la longitud de contexto y el formato de la caché KV: una de 12.288 tokens con KV en fp16 y otra de 28.672 tokens con KV en int4. El modelo se distribuye bajo licencia Apache 2.0, aunque la model card remite a la licencia del modelo base y a los términos del RKNN Toolkit y RKNN Runtime.

Su relevancia radica en que permite desplegar un modelo multimodal conversacional de la familia Gemma 4 en un chip NPU dedicado (RK1828) con cuantización agresiva (w4a16) y contexto largo, algo poco habitual en el ecosistema open source de modelos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it; empaquetado RKNN para NPU RK1828) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens (config. KV fp16) / 28.672 tokens (config. KV int4) |
| Tipos de cuantizacion | w4a16 (visión, audio y LLM); KV cache fp16 o int4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta además a la licencia del modelo base y a los términos de RKNN Toolkit/Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); el repo incluye también etiqueta gguf en los tags |

Detalles adicionales de las configuraciones publicadas:

| Configuracion | Resolucion vision | Núcleos NPU | Contexto LLM | KVCache | Audio |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-384x384-756frames-w4a16-8-12288 | 384x384 | 8 (visión/audio/LLM) | 12.288 | fp16 | 756 mel_frames |
| Gemma-4-E4B-it-384x384-756frames-w4a16-8-28672-kv-int4 | 384x384 | 8 (visión/audio/LLM) | 28.672 | int4 | 756 mel_frames |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/gemma-4-E4B-it` (tipo de transformer, número de capas, atención, etc.). Lo que sí se detalla es el proceso de conversión: el modelo se ha cuantizado a w4a16 en los tres componentes (visión, audio y LLM) y se ha compilado para el runtime RKNN v1.1.0, con soporte para el chip RK1828 y 8 núcleos NPU por componente.

El repositorio incluye dos variantes de caché KV: una en fp16 con contexto de 12.288 tokens y otra en int4 con contexto de 28.672 tokens, lo que permite intercambiar precisión de la caché por longitud de contexto. La entrada de audio se procesa en fragmentos de 756 mel frames y la visión a resolución 384x384. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `any-to-any`, etiqueta `conversational`).
- Procesamiento multimodal: entrada de visión (imágenes a 384x384) y audio (hasta 756 mel frames por fragmento).
- Salida multimodal (any-to-any), aunque no se detalla qué modalidades de salida concretas soporta.
- Contexto largo: hasta 12.288 tokens con KV fp16 o 28.672 tokens con KV int4.
- Ejecución en NPU RK1828 con 8 núcleos por componente (visión, audio, LLM).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede gestionar diálogos multi-turno con contexto de hasta 12k o 28k tokens, adecuado para dispositivos con NPU RK1828 que necesiten un asistente local sin depender de la nube.
- Descripción y análisis de imágenes en tiempo real: con entrada de visión a 384x384 y 8 núcleos NPU, es apto para tareas de captioning, VQA o moderación visual en cámaras o dispositivos IoT.
- Procesamiento de audio local: la entrada de audio en fragmentos de 756 mel frames permite transcripción, resumen de voz o comandos por voz en dispositivos integrados.
- Aplicaciones any-to-any en robótica o wearables: combinación de visión, audio y texto en un único modelo para interacción multimodal de bajo consumo.
- Despliegue en hardware embebido con requisitos de privacidad: al ejecutarse localmente en NPU, evita el envío de datos sensibles (imagen, voz) a servidores externos.
- Integración en pipelines de inferencia con endpoints compatibles: los tags indican compatibilidad con endpoints, lo que facilita su exposición como servicio interno en entornos con RK1828.
- Evaluación y prototipado de modelos multimodales en NPU: útil para investigadores que quieran medir el rendimiento de Gemma 4 cuantizado a w4a16 sobre RK1828 antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU RK1828 (único chip soportado según la model card).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar versión en dispositivo con `rknn-smi -v`.
- Núcleos NPU: 8 para visión, 8 para audio y 8 para LLM.
- VRAM/RAM: no disponible; el tamaño del repo es de 10,9 GB, pero no se detalla el consumo en ejecución.
- GPU: no aplica; el modelo está compilado para NPU RK1828, no para GPU convencional.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLLM-Gemma-4-E4B-it-T20 (este) | no disponible | 12k / 28k | RKNN / NPU RK1828 | Apache 2.0 (+ términos RKNN) | Hugging Face, 695 descargas |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Pesos originales (no RKNN) | según model card del base | Hugging Face (referenciado) |
| Alternativas de borde multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoría (multimodal de borde en NPU); se indica "no disponible".

## Limitaciones y advertencias

- Solo funciona en el chip RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU u otros aceleradores sin reconversión.
- Es obligatorio usar conjuntamente los ficheros de un mismo directorio de configuración; mezclar configuraciones puede provocar fallos.
- La cuantización w4a16 en visión, audio y LLM implica pérdida de precisión frente al modelo base; no se publican métricas de degradación.
- La caché KV en int4 (config. de 28k) puede degradar la calidad en contextos largos respecto a la variante fp16.
- No se detallan los idiomas soportados; la documentación está en inglés y chino, pero no se confirma el soporte multilingüe del modelo.
- La licencia Apache 2.0 del repositorio está supeditada a la licencia del modelo base y a los términos del RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El número de descargas (695) y likes (1) es bajo, por lo que el ecosistema de soporte y validación comunitaria es reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/MLLM-Gemma-4-E4B-it-T20
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentación de configuración (inglés): `Gemma-4-E4B-it-384x384-756frames-w4a16-8-12288/README.md` y `Gemma-4-E4B-it-384x384-756frames-w4a16-8-28672-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` dentro de cada directorio de configuración
- Licencia: `LICENSE` en la raíz del repositorio
