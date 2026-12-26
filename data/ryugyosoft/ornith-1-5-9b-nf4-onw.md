# ryugyosoft/Ornith-1.5-9B-nf4-onw

## Resumen

Ornith-1.5-9B-nf4-onw es una variante cuantizada en NF4 (NormalFloat4) del modelo multimodal Ornith-1.5-9B de ornith-ai, convertida por el usuario ryugyosoft para su ejecución en el motor `onw` sobre las NPU de Intel. El objetivo es permitir la inferencia local de un modelo de 9.000 millones de parámetros en PC con NPU de cuarta generación o posterior (Lunar Lake / Core Ultra serie 2 y siguientes), donde la arquitectura de cálculo solo soporta la representación NF4.

La relevancia de esta conversión radica en que el operador de cuantización por canal es el recomendado por Intel para NPU, lo que reduce el coste de cómputo de las multiplicaciones. Según la model card, frente a la versión INT4 grupo 128 del mismo modelo la velocidad de generación pasa de 7,1-7,2 tok/s a unos 15 tok/s con decodificación especulativa MTP, el procesamiento de prompt de 28 tokens baja de ~980 ms a ~420 ms y el uso de memoria se reduce alrededor de un 15% (~5,4 GB frente a ~6,5 GB).

El modelo conserva las capacidades del original: generación de texto y razonamiento, uso de herramientas, conversación multi-turno y entrada de imagen más texto. No se ha entrenado: los pesos proceden de una recuantización y reconstrucción del modelo base en bf16 mediante GPTQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto) con capas MTP (multi-token prediction) para decodificación especulativa; arquitectura base etiquetada como `qwen3_5` en los tags del repo |
| Parametros totales | 9B (según nombre y modelo base; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 por canal para los pesos de las capas (formato `nf4` de OpenVINO, Constant → Convert → Multiply); INT8 para la capa de salida; INT4 para el embedding; INT8 para el codificador de imagen; capa MTP en INT8 (~0,25 GB) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO / onw (`library_name: onw`); repo de 12,9 GB; descarga indicada de 5,6 GB para la variante NF4 |
| Pipeline | `image-text-to-text` |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Hardware requerido | NPU 4000 (Lunar Lake) o posterior; no funciona en Meteor Lake ni Arrow Lake (NPU 3720) |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.5-9B y hereda su arquitectura de transformer multimodal con entrada de imagen y texto. La conversión no implica entrenamiento: los pesos bf16 del modelo base se recuantizan a NF4 por canal para su ejecución en NPU, manteniendo el codificador de imagen en INT8 y el embedding en INT4. Se conserva además la capa MTP (predicción del siguiente-siguiente token) del modelo original, cuantizada en INT8, que actúa como modelo borrador para la decodificación especulativa.

Según la model card, la versión actual (actualizada el 2026-12-26) se recalibró con GPTQ para minimizar el error de redondeo, usando un conjunto de calibración de texto. No se detallan datos de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. El motor `onw` incluye grafos precompilados para verificación en bloques de 4 tokens (borrador) y procesamiento de prompt en bloques de 64 tokens.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de imagen y texto (`image-text-to-text`).
- Soporte de tool calling / function calling.
- Uso orientado a agentes y razonamiento multi-paso (tags `agent`, `tool-use`).
- Modo de pensamiento (*thinking*) configurable, con etiquetas *think*, según la model card (se menciona "思考" / pensamiento).
- Capacidades multilingües limitadas a japonés e inglés.
- Decodificación especulativa mediante capa MTP con verificación en bloques de 4 tokens y procesamiento de prompt en bloques de 64 tokens (con `onw` 1.4.0 o superior).
- No se documentan capacidades de audio, vídeo ni visión avanzada más allá de la entrada de imagen.

## Casos de uso

- **Asistentes locales en portátiles con NPU Intel**: el modelo se ejecuta en la NPU de un Core Ultra (Lunar Lake o posterior) con ~5,4 GB de memoria incrementada, lo que permite tener un asistente multimodal privado sin GPU dedicada ni conexión a la nube.
- **Automatización de tareas con herramientas en el dispositivo**: gracias al soporte de *tool calling*, puede encadenar llamadas a APIs locales (calendario, ficheros, búsqueda) en flujos de agentes de varios pasos, con el modelo ejecutándose íntegramente en el equipo.
- **Procesamiento de documentos e imágenes en local**: la entrada de imagen-texto permite extraer información de capturas, diagramas o fotos sin enviar datos a servidores externos, relevante en entornos con requisitos de privacidad.
- **Generación de código asistida en el IDE**: útil para autocompletado y explicación de fragmentos en japonés o inglés; la model card reporta coincidencia en 61/64 tokens en pruebas de código frente a bf16.
- **Chatbot multilingüe japonés-inglés**: conversación multi-turno con prompts largos (la model card reporta ~212 tok/s en prompts de ~2.000 tokens y ~15 tok/s de generación), adecuado para atención en japonés e inglés.
- **Prototipado de agentes en investigación**: banco de pruebas para estudiar cuantización NF4 en NPU, decodificación especulativa MTP y comportamiento de modelos multimodales de 9B en hardware de bajo consumo.
- **Sistemas embebidos y edge computing**: despliegue en equipos con NPU Intel donde no es posible usar GPU; el formato OpenVINO `nf4` y los grafos precompilados reducen la latencia de arranque a ~9 s tras la primera compilación (~1 min la primera vez).

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Incluye métricas de fidelidad frente al modelo base bf16 y de rendimiento en hardware:

| Metrica | Normal (INT4 grupo 128) | NF4 (esta version) |
|---|---|---|
| Velocidad de generacion (Lunar Lake, NPU 4000, 16 GB) | 7,1-7,2 tok/s | ~15 tok/s (con MTP, ~2x) |
| Procesamiento de prompt (~28 tokens) | ~980 ms | ~420 ms (~2,3x) |
| Prompt largo (~2.000 tokens, 64 tokens procesados) | — | ~212 tok/s |
| Memoria incrementada (carga + respuesta) | ~6,5 GB | ~5,4 GB (~15% menos) |
| Tamano de descarga | 5,3 GB | 5,6 GB |
| Primera carga / cargas posteriores | — | ~1 min / ~9 s |

Fidelidad de cuantización frente a bf16 (medida en NPU Panther Lake, 10 textos, 400 posiciones):

| Version | Coincidencia de token mas probable | KL media | KL mediana |
|---|---|---|---|
| Rounding simple (antes) | 81,5% | 0,203 | 0,0699 |
| GPTQ (actual) | 92,0% | 0,090 | 0,0233 |

Comparación adicional (versión previa, teacher forcing en CPU con bf16): coincidencia en 400 tokens de japonés 326/400 (NF4) frente a 337/400 (normal); diferencia media de logit en top-5 de 1,56 (NF4) frente a 1,68 (normal); coincidencia en 64 tokens en japonés/inglés/código de 60/59/61 (NF4) frente a 59/54/61 (normal).

## Requisitos de hardware

- **VRAM/memoria estimada**: ~5,4 GB de memoria incremental del sistema durante carga y respuesta (frente a ~6,5 GB en la versión INT4 grupo 128); tamaño de descarga de 5,6 GB.
- **Hardware NPU**: exclusivo para NPU 4000 (Lunar Lake / Core Ultra serie 2) o posterior. No es compatible con Meteor Lake ni Arrow Lake (NPU 3720), donde NF4 no se puede calcular. La model card mide en Panther Lake.
- **Memoria del sistema**: el ejemplo de rendimiento usa un equipo Lunar Lake con 16 GB de memoria.
- **GPU**: no se documenta soporte para GPU dedicada (A100, H100, RTX 4090, etc.); el formato `onw` está orientado a NPU Intel.
- **Despliegue**: mediante el motor `onw` (versión 1.4.0 o superior para MTP y procesamiento en bloques de 64 tokens; funciona desde versiones anteriores con menor rendimiento), opción GUI o `onw serve <carpeta>` previa descarga con `hf download ryugyosoft/Ornith-1.5-9B-nf4-onw`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ~15 tok/s de generación con MTP; ~420 ms para un prompt de ~28 tokens; ~212 tok/s en procesamiento de prompt largo (~2.000 tokens); ~9 s de carga tras la compilación inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-nf4-onw (este) | 9B | Multimodal, NPU Intel (NF4) | No disponible | ~15 tok/s en Lunar Lake; KL 0,090 vs bf16 | MIT | Hugging Face (24 descargas) |
| ryugyosoft/Ornith-1.5-9B-onw | 9B | Multimodal, NPU Intel (INT4 grupo 128) | No disponible | 7,1-7,2 tok/s en Lunar Lake; coincidencia 337/400 vs bf16 | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B | 9B | Multimodal, bf16 (modelo base) | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (9B multimodal para NPU) en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad de hardware restringida**: solo funciona en NPU 4000 (Lunar Lake) o posterior; en Meteor Lake y Arrow Lake (NPU 3720) NF4 no es calculable. El motor `onw` solo muestra el modelo en la lista en PC con Lunar Lake o superior.
- **Contexto e idiomas**: el modelo soporta japonés e inglés; no se documentan otros idiomas ni la longitud de contexto.
- **Calidad de la cuantización**: la coincidencia de token frente a bf16 es del 92,0% con GPTQ y KL media de 0,090; puede haber divergencias en generaciones largas o tareas sensibles.
- **Dependencia del motor**: requiere `onw` 1.4.0+ para aprovechar MTP y el procesamiento de 64 tokens; con versiones anteriores el rendimiento cae a 9,2-9,5 tok/s.
- **Actualización de pesos**: los archivos se actualizaron el 2026-12-26; si ya tenías el modelo descargado es necesario redescargar ~3,5 GB y recompilar para NPU.
- **Riesgo de alucinación**: no se documenta evaluación de alucinación; al ser un modelo conversacional multimodal sin benchmarks publicados, conviene validar en producción.
- **Sin entrenamiento adicional**: la conversión no añade capacidades; las limitaciones del modelo base Ornith-1.5-9B se heredan íntegramente.
- **Uso comercial**: licencia MIT, permite uso comercial siempre que se cumplan las condiciones de atribución de la licencia MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Ornith-1.5-9B-nf4-onw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Versión INT4 sin NF4: https://huggingface.co/ryugyosoft/Ornith-1.5-9B-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- README en inglés: https://huggingface.co/ryugyosoft/Ornith-1.5-9B-nf4-onw/README_en.md (referenciado en la model card)
