# UGREENDEV/RK1828-MLLM-Gemma-4-E4B-it

## Resumen

`UGREENDEV/RK1828-MLLM-Gemma-4-E4B-it` es una conversión al formato RKNN del modelo multimodal `google/gemma-4-E4B-it`, orientada a ejecutarse sobre la NPU RK1828. El repositorio lo publica UGREENDEV y está etiquetado como `any-to-any`, con soporte de visión, audio y lenguaje dentro de un mismo pipeline. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización y empaquetado específico para hardware, con pesos en w4a16 para visión, audio y LLM.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de la familia Gemma 4 en un chip de borde (edge) con NPU dedicada, algo poco habitual en el ecosistema open source. El repositorio ofrece dos configuraciones: una con contexto de 12 288 tokens y KVCache en fp16, y otra con contexto de 28 672 tokens y KVCache en int4, ambas con resolución de visión 384x384 y 756 mel_frames de audio.

El modelo base es `google/gemma-4-E4B-it`, aunque en la información disponible no se detallan sus parámetros exactos ni su arquitectura interna. La licencia declarada en el repositorio es Apache 2.0, si bien la model card remite al fichero `LICENSE` del modelo fuente y a los términos del RKNN Toolkit y RKNN Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it; empaquetado RKNN para NPU RK1828) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 12 288 tokens (configuración KVCache fp16) o 28 672 tokens (configuración KVCache int4) |
| Tipos de cuantizacion | w4a16 en visión, audio y LLM; KVCache fp16 o int4 según configuración |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta además a los términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio incluye también tags gguf, aunque los ficheros descritos son RKNN |
| Chips soportados | RK1828 |
| Resolución de visión | 384x384 |
| Audio | 756 mel_frames (chunk size) |
| Núcleos NPU | 8 (visión), 8 (audio), 8 (LLM) |
| Tamaño del repositorio | 10,9 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/gemma-4-E4B-it` (tipo de transformer, número de capas, mecanismo de atención, datos de entrenamiento, uso de RLHF o DPO). Lo que sí se detalla es el proceso de conversión: el modelo se ha cuantizado a w4a16 en los tres componentes (visión, audio y LLM) y se ha empaquetado para el runtime RKNN v1.1.0 sobre la NPU RK1828.

El pipeline es multimodal `any-to-any`, con módulos separados de visión (resolución 384x384), audio (756 mel_frames) y LLM, cada uno asignado a 8 núcleos NPU. Se ofrecen dos configuraciones que difieren en la gestión de la KVCache: una en fp16 con 12 288 tokens de contexto y otra en int4 con 28 672 tokens, lo que permite intercambiar precisión de caché por longitud de contexto.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Procesamiento multimodal any-to-any: entrada de imagen (384x384) y audio (756 mel_frames) además de texto.
- Razonamiento y respuesta multi-turno dentro de la ventana de contexto configurada (12k o 28k tokens).
- Ejecución en NPU RK1828 con 8 núcleos dedicados por componente.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking ni multilingüismo explícito.

## Casos de uso

- Asistente multimodal en dispositivo de borde: el modelo puede recibir imagen, audio y texto en un mismo turno y responder de forma conversacional, lo que encaja en dispositivos con NPU RK1828 sin depender de la nube.
- Transcripción y comprensión de audio en local: con 756 mel_frames por chunk, es adecuado para procesar fragmentos de audio y responder preguntas sobre ellos en un dispositivo empotrado.
- Análisis de imágenes en cámaras o sensores: la entrada de visión a 384x384 permite clasificación, descripción o respuesta a preguntas sobre capturas en tiempo real.
- Asistente de accesibilidad: combinación de audio y visión para describir escenas o leer texto en dispositivos de asistencia con hardware RK1828.
- Chat multi-turno con contexto extendido: la configuración de 28 672 tokens con KVCache int4 permite conversaciones largas o documentos extensos en un dispositivo de borde.
- Integración en productos de consumo con NPU: el empaquetado RKNN v1.1.0 y los checksums SHA-256 facilitan el despliegue reproducible en firmware o aplicaciones embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: RK1828 exclusivamente (8 núcleos para visión, 8 para audio y 8 para LLM).
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM: no disponible; el repositorio ocupa 10,9 GB en disco, pero no se detalla el consumo en ejecución.
- GPU consumer: no aplica; el modelo está empaquetado para NPU RK1828, no para GPU.
- Opciones de despliegue: runtime RKNN sobre RK1828; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-MLLM-Gemma-4-E4B-it | no disponible | 12k / 28k tokens | NPU RK1828 | apache-2.0 | Hugging Face (695 descargas) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | GPU/CPU genérica | no disponible en esta ficha | Hugging Face |
| Otras conversiones RKNN de MLLM | no disponible | no disponible | RK1828 | variable | no disponible |

No se dispone de datos suficientes para comparar parámetros, rendimiento ni benchmarks frente a alternativas concretas.

## Limitaciones y advertencias

- El modelo solo funciona en chips RK1828; no es portable a GPU ni a otras NPU sin reconversión.
- Requiere RKNN Runtime v1.1.0 y driver compatible; versiones distintas pueden fallar.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar configuraciones (12k fp16 y 28k int4) no está soportado.
- La cuantización w4a16 introduce pérdida de precisión frente al modelo base; no se documenta su impacto en calidad.
- La licencia Apache 2.0 del repositorio convive con los términos del RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgo de alucinación específicos.
- El repositorio incluye la etiqueta `gguf` junto a `rknn`, pero los ficheros descritos son RKNN; conviene verificar el contenido real antes de asumir compatibilidad con llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-MLLM-Gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio referenciado en la model card: https://huggingface.co/UGREENDEV/MLLM-Gemma-4-E4B-it-T20
