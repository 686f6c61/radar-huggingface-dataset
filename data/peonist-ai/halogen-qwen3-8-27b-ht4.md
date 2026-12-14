# peonist-ai/halogen-qwen3.8-27b-ht4

## Resumen

halogen-qwen3.8-27b-ht4 es una cuantización de 4 bits del modelo Qwen3.8-27B, publicada por peonist-ai. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales en BF16 a un formato propietario denominado `.hgn`, diseñado específicamente para el motor de inferencia halogen, que funciona sobre GPUs integradas AMD Strix Halo (arquitectura gfx1151, familia Ryzen AI). El repositorio incluye el checkpoint del modelo de lenguaje (12,84 GiB) y, de forma opcional, la torre de visión en BF16 (0,86 GiB).

El problema que resuelve es el de ejecutar un modelo de 27.000 millones de parámetros con capacidades multimodales en hardware de consumo con memoria unificada, sin depender de GPUs discretas de datacenter. La cuantización a ~4 bits por peso reduce el espacio ocupado de 52 GiB en BF16 a 12,84 GiB, lo que deja margen en la memoria del sistema para contextos largos y para el propio motor.

Es relevante ahora porque el ecosistema de inferencia local en AMD Strix Halo está emergiendo y este repositorio es un ejemplo de formato cerrado y específico de hardware: los pesos no cargan en transformers, vLLM ni llama.cpp, y requieren el servidor halogen 0.21.0 o superior. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); pesos en formato halogen `.hgn` |
| Parametros totales | 27 mil millones (según el nombre y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (~4 bits/weight); torre de visión en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base Qwen3.8-27B) |
| Formato de pesos | `.hgn` (propietario de halogen); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer de 27.000 millones de parámetros desarrollado por Qwen. Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La contribución de peonist-ai es exclusivamente de cuantización e ingeniería de despliegue. Según la model card, todos los valores cuantizados fueron producidos por ellos a partir de los originales en BF16, sin importar cuantizaciones de terceros. El checkpoint incluye además una "draft head" (cabeza de borrador), lo que sugiere soporte de decodificación especulativa dentro del motor halogen. La torre de visión se mantiene en BF16 bit a bit y se distribuye como archivo separado para que el motor pueda operar en modo solo texto si no se carga.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Procesamiento de imágenes mediante la torre de visión opcional (`qwen38-27b-vision.hgn`), activada con la variable `HALOGEN_VISION_TOWER=1`.
- Decodificación especulativa: el checkpoint incluye una draft head que el motor puede aprovechar para acelerar la generación.
- Soporte de adaptadores LoRA en formato PEFT: hasta 8 adaptadores, invocados como `halogen-qwen3.8-27b:<nombre>` y listados en `/v1/models`.
- API compatible con OpenAI y Anthropic en el puerto 8731, lo que facilita la integración con clientes existentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con AMD Strix Halo: el modelo se sirve mediante el contenedor halogen en un equipo con memoria unificada, aprovechando que los 12,84 GiB del checkpoint dejan espacio para contexto y otros procesos. Es adecuado porque el formato está optimizado para gfx1151.
- Asistente de código en local: con 27.000 millones de parámetros y una API compatible con OpenAI, puede integrarse en editores y pipelines de desarrollo sin enviar código a servicios externos.
- Análisis de documentos con imágenes: cargando la torre de visión, el modelo puede describir capturas, diagramas o documentos escaneados en un flujo de trabajo local, útil en entornos con requisitos de privacidad.
- Personalización por dominio con LoRA: hasta 8 adaptadores permiten mantener variantes especializadas (por ejemplo, atención al cliente y documentación técnica) sobre un mismo checkpoint base, cambiando de adaptador por petición.
- Prototipado de agentes con API dual: al exponer endpoints compatibles con OpenAI y Anthropic, se pueden conectar frameworks de agentes existentes sin adaptadores adicionales.
- Sustitución de servicios en la nube en entornos con restricciones de soberanía de datos: al ejecutarse íntegramente en hardware local, evita la salida de información a terceros.
- Evaluación de modelos Qwen3.8-27B en hardware AMD: útil para investigadores que quieran comparar el comportamiento del modelo en esta plataforma frente a despliegues en GPU discretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 12,84 GiB para el checkpoint de lenguaje; 0,86 GiB adicionales si se carga la torre de visión; el total del repositorio es de 15,6 GB.
- GPU compatible: exclusivamente AMD Strix Halo (gfx1151), con drivers ROCm configurados según la guía de host del proyecto.
- No cabe en GPUs de consumo convencionales (NVIDIA RTX, etc.) porque el formato `.hgn` y el motor halogen están ligados a la arquitectura AMD Strix Halo.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.23.4` (o halogen 0.21.0 o superior) mediante Podman o Docker, con acceso a `/dev/kfd` y `/dev/dri`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halogen-qwen3.8-27b-ht4 | 27B | no disponible | `.hgn` (halogen) | apache-2.0 | Solo Strix Halo con halogen |
| Qwen3.8-27B (base) | 27B | no disponible | safetensors (BF16) | apache-2.0 | Hub, transformers, vLLM |
| halogen-qwen3.8-27b | 27B | no disponible | `.hgn` (formato anterior) | apache-2.0 | Solo halogen-server 0.1.4 |

La comparación con otras cuantizaciones estándar (GGUF, AWQ, GPTQ) no está disponible en la información proporcionada, ya que este repositorio emplea un formato propietario sin equivalencias publicadas.

## Limitaciones y advertencias

- Los pesos en formato `.hgn` no cargan en transformers, vLLM ni llama.cpp; el uso está restringido al motor halogen, que es de código cerrado.
- El motor halogen se distribuye bajo sus propios términos, separados de la licencia Apache 2.0 de los pesos.
- La licencia Apache 2.0 se hereda del modelo base; el autor recomienda verificar los términos upstream antes de un uso comercial, ya que nada en este repositorio concede derechos que la licencia original no otorgue.
- La torre de visión es opcional; sin ella, el modelo funciona en modo solo texto.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni longitud de contexto.
- El hardware objetivo es exclusivamente AMD Strix Halo (gfx1151); no hay soporte para otras plataformas.
- "halogen" es una marca registrada de Peonist, LLC, con restricciones de uso descritas en `TRADEMARKS.md`.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b-ht4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Guía de configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Producto anterior halogen-server: https://github.com/peonist-ai/halogen-server
- Checkpoint anterior: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b
- Tokenizer: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b/tree/main/tokenizer
