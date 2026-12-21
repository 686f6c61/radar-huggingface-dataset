# Neurobrix/CogVideoX-2b-nbx

## Resumen

CogVideoX-2b-nbx es una adaptación del modelo de generación de vídeo texto-a-vídeo CogVideoX-2b de Zhipu AI (zai-org), publicada por Neurobrix bajo el identificador `Neurobrix/CogVideoX-2b-nbx`. Se trata de un finetune del modelo base orientado a inferencia local mediante el runtime propietario `neurobrix`, que emplea kernels Triton para acelerar la ejecución en GPU. El pipeline declarado en Hugging Face es `text-to-video` y el repositorio ocupa 41,9 GB.

El modelo hereda la arquitectura de CogVideoX-2b, un transformer de difusión con atención espacial y temporal para generar clips de vídeo a partir de una descripción textual. La propuesta de Neurobrix es ofrecer una vía de despliegue local con optimizaciones de bajo nivel (Triton) frente a las implementaciones estándar basadas en PyTorch y Diffusers, reduciendo la dependencia de servicios en la nube.

Su relevancia actual radica en la combinación de licencia Apache 2.0, tamaño moderado (2 mil millones de parámetros) y soporte para ejecución en hardware local, lo que lo sitúa como una opción práctica para prototipado de generación de vídeo sin infraestructura de gran escala. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (texto-a-vídeo), basado en CogVideoX-2b |
| Parametros totales | 2 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 41,9 GB, librería `neurobrix`) |

## Arquitectura y entrenamiento

El modelo es un finetune de `zai-org/CogVideoX-2b`, un modelo de difusión para generación de vídeo que combina atención espacial y temporal sobre un transformer. CogVideoX-2b emplea un VAE 3D para comprimir el vídeo a un espacio latente y un transformer de difusión que denoisa esos latentes condicionados por el prompt textual. El modelo base fue entrenado por Zhipu AI con datos de vídeo y texto a escala, aunque los detalles concretos del dataset y del proceso de entrenamiento (número de tokens, composición, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La contribución específica de Neurobrix es la integración con su runtime `neurobrix` y el uso de kernels Triton para inferencia local. No se dispone de información sobre el volumen de datos de finetune, la composición del dataset de ajuste ni innovaciones técnicas adicionales más allá del soporte Triton. Tampoco se documentan técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`).
- Condicionamiento por prompt textual en lenguaje natural.
- Inferencia local acelerada mediante kernels Triton a través del runtime `neurobrix`.
- Soporte de ejecución en GPU local, orientado a despliegues sin dependencia de la nube.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingües específicas ni soporte de audio o visión como entrada.

## Casos de uso

- Prototipado de generación de vídeo a partir de texto en estaciones de trabajo locales: el modelo permite generar clips cortos sin enviar prompts a servicios externos, útil para equipos que necesitan privacidad o evitar costes de API.
- Investigación en modelos de difusión de vídeo: al ser un finetune con licencia Apache 2.0 y runtime propio, sirve como base para experimentar con kernels Triton y comparar rendimiento frente a implementaciones estándar de Diffusers.
- Generación de material audiovisual para pruebas internas: creación de clips de demostración para validar pipelines de edición, montaje o interfaces de usuario sin depender de proveedores comerciales.
- Evaluación de infraestructura de inferencia: el soporte Triton y el tamaño de 2B permiten medir throughput y latencia en GPUs consumer o de gama media como parte de benchmarks internos de despliegue.
- Educación y formación técnica: permite demostrar el funcionamiento de un pipeline texto-a-vídeo completo en un entorno controlado, con pesos descargables y ejecución local.
- Integración en flujos de previsualización creativa: generación rápida de clips preliminares para storyboards o conceptos visuales antes de producir contenido final con herramientas de mayor coste.
- Desarrollo de aplicaciones con requisitos de soberanía de datos: al ejecutarse localmente y con licencia permisiva, encaja en entornos donde los prompts y el contenido generado no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base CogVideoX-2b (2B parámetros), la inferencia en precisión completa suele requerir del orden de 8-16 GB de VRAM, pero este dato no está confirmado para este finetune ni para el runtime `neurobrix`.
- GPU recomendadas: no disponible. El uso de kernels Triton sugiere compatibilidad con GPUs NVIDIA, pero no se especifican modelos concretos.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: runtime `neurobrix` (librería declarada en Hugging Face). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para modelos de difusión de vídeo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogVideoX-2b-nbx | 2B (heredados) | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| CogVideoX-2b (zai-org) | 2B | No disponible | No disponible | Apache 2.0 | Público en Hugging Face |
| CogVideoX-5b (zai-org) | 5B | No disponible | No disponible | Apache 2.0 | Público en Hugging Face |
| Modelos texto-a-vídeo de código abierto comparables (p. ej. variantes de difusión de vídeo de 2B-5B) | 2B-5B | No disponible | No disponible | Variable | Variable |

La comparativa se limita a los datos disponibles; no se han publicado métricas de rendimiento en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Dependencia del runtime `neurobrix`: la librería es específica del autor y no se documenta su madurez, soporte ni compatibilidad con ecosistemas estándar como Diffusers.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base, es razonable esperar sesgos similares a los de CogVideoX-2b, pero no están documentados aquí.
- Riesgo de alucinación visual: no documentado; los modelos de difusión de vídeo pueden generar contenido incoherente o artefactos, pero no hay datos específicos para este finetune.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de prompt máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de acceso gated y las del modelo base.
- Caveats para producción: no se documentan métricas de latencia, throughput ni estabilidad; el tamaño del repositorio (41,9 GB) implica requisitos de almacenamiento considerables y tiempos de descarga elevados.
- No se documenta soporte para cuantización, lo que limita las opciones de reducción de huella de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/CogVideoX-2b-nbx
- Modelo base: https://huggingface.co/zai-org/CogVideoX-2b
