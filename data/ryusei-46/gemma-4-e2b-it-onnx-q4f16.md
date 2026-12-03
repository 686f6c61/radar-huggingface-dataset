# ryusei-46/gemma-4-E2B-it-ONNX-q4f16

## Resumen

`ryusei-46/gemma-4-E2B-it-ONNX-q4f16` es una copia sin modificaciones de los pesos ONNX en cuantizacion q4f16 del modelo Gemma 4 E2B instruction-tuned de Google DeepMind, preparados para su uso con transformers.js en el navegador mediante WebGPU. El repositorio no entrena ni modifica el modelo: replica los ficheros `embed_tokens` y `decoder_model_merged` del repositorio `onnx-community/gemma-4-E2B-it-ONNX` en un commit concreto, junto con la configuracion y el tokenizador, para fijar una fuente de descarga estable en una herramienta de texto a voz basada en navegador.

El modelo subyacente, Gemma 4 E2B, es la variante instruction-tuned de la familia Gemma 4 de Google. Segun la informacion disponible, el modelo original es multimodal (image-text-to-text), con codificadores de vision y audio que este repositorio no incluye. La licencia declarada es Apache 2.0, lo que facilita su integracion en productos comerciales.

La relevancia de esta publicacion es practica: permite ejecutar un modelo Gemma 4 de 2B parametros en el navegador con cuantizacion de 4 bits y activaciones en float16, sin necesidad de infraestructura de servidor. El tamano del repositorio (3,1 GB) refleja los dos ficheros de pesos ONNX incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B), exportado a ONNX |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B, sin confirmar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (pesos en 4 bits, activaciones en float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ficheros `.onnx` y `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B instruction-tuned de Google DeepMind, un transformer decoder-only. El repositorio contiene unicamente la exportacion ONNX de los componentes necesarios para entrada y salida de texto: `embed_tokens_q4f16.onnx` y `decoder_model_merged_q4f16.onnx`. Los codificadores de vision y audio del modelo original no estan incluidos, por lo que esta copia solo admite texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) aplicadas al modelo base en la informacion proporcionada. La unica innovacion tecnica documentada es la exportacion a ONNX con cuantizacion q4f16 para ejecucion en navegador mediante WebGPU con transformers.js. Los ficheros de pesos, configuracion y tokenizador son copias byte a byte del commit `6f21c99d7e18237f8d2ce92aadfdbfeba877f63a` de `onnx-community/gemma-4-E2B-it-ONNX`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Instrucciones y conversacion multi-turno mediante la plantilla de chat incluida (`chat_template.jinja`).
- Ejecucion en navegador con WebGPU a traves de transformers.js.
- Capacidades multimodales del modelo base (vision y audio) no disponibles en esta copia, al no incluirse los codificadores correspondientes.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Texto a voz asistido por IA en el navegador: es el caso de uso original del repositorio; el modelo genera o asiste la preparacion de texto que luego se lee en voz alta en la herramienta Media Tools, sin enviar datos a un servidor.
- Chat conversacional embebido en aplicaciones web: el modelo puede cargarse con transformers.js y ejecutarse en el cliente, eliminando la necesidad de backend y reduciendo la latencia de red.
- Demos y prototipos sin infraestructura: gracias a la cuantizacion q4f16 y al formato ONNX, permite probar un modelo Gemma 4 de ~2B en un portatil con GPU integrada compatible con WebGPU.
- Procesamiento de texto en entornos con restricciones de privacidad: al ejecutarse localmente en el navegador, los datos del usuario no salen del dispositivo, lo que encaja en aplicaciones sanitarias o legales con requisitos estrictos.
- Asistente de redaccion en herramientas ofimaticas web: generacion de borradores, resumenes y reescritura de texto dentro de un editor en linea.
- Educacion y experimentacion: permite a estudiantes e investigadores inspeccionar y ejecutar un modelo Gemma 4 cuantizado en un entorno controlado y reproducible, con pesos fijados por hash SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos ficheros de pesos suman aproximadamente 3,1 GB en disco (`decoder_model_merged_q4f16.onnx_data` 1,52 GB y `embed_tokens_q4f16.onnx_data` 1,59 GB); la memoria necesaria en ejecucion es superior por los buffers intermedios y el contexto.
- GPU recomendadas: cualquier GPU compatible con WebGPU (integrada o dedicada); para rendimiento fluido se recomienda una GPU dedicada reciente.
- Cabe en GPU de consumo: si, al tratarse de una cuantizacion de 4 bits de un modelo de ~2B; el limite practico lo marca el soporte de WebGPU del navegador.
- Opciones de despliegue: transformers.js con backend WebGPU (documentado en la model card); otros runtimes ONNX no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ryusei-46/gemma-4-E2B-it-ONNX-q4f16 | no disponible (~2B por nomenclatura) | no disponible | ONNX q4f16 | Apache 2.0 | Copia de solo texto para navegador |
| onnx-community/gemma-4-E2B-it-ONNX | no disponible | no disponible | ONNX (varias precisiones) | Apache 2.0 | Repositorio original, incluye vision y audio |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors (previsible) | Apache 2.0 | Modelo base oficial de Google DeepMind |

## Limitaciones y advertencias

- Copia sin modificaciones: no aporta mejoras ni correcciones sobre el modelo original; cualquier sesgo o error del modelo base se hereda.
- Solo texto: los codificadores de vision y audio no estan incluidos, por lo que no se pueden usar las capacidades multimodales del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Licencia: Apache 2.0, con enlace a la licencia de Gemma 4 de Google; revisar los terminos adicionales de uso de Gemma antes de un despliegue comercial.
- Repositorio de un tercero: la trazabilidad depende del commit fijado; si el autor elimina el repositorio, la fuente de descarga deja de estar disponible.
- Contexto maximo: no disponible; planificar la longitud de las conversaciones con margen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/gemma-4-E2B-it-ONNX-q4f16
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio ONNX original: https://huggingface.co/onnx-community/gemma-4-E2B-it-ONNX
- transformers.js: https://github.com/huggingface/transformers.js
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta de texto a voz del autor: https://media.tools.ryusei.io/audio/text-to-speech
