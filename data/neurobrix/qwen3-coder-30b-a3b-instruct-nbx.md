# Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx

## Resumen

Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx es una adaptacion del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicada por Neurobrix bajo una libreria propia denominada "neurobrix" y orientada a inferencia local con kernels Triton. Se trata de un modelo de generacion de texto especializado en codigo, con arquitectura Mixture-of-Experts (MoE) de 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del modelo base.

El modelo resuelve el problema de ejecutar un LLM de codigo de gran tamano en hardware local sin depender de infraestructura cloud, mediante una integracion especifica de Neurobrix con Triton para acelerar la inferencia. Su relevancia actual radica en que combina la calidad del Qwen3-Coder con un stack de despliegue alternativo, aunque con un repositorio de 183,8 GB y acceso restringido (gated) que exige aceptar condiciones en Hugging Face.

La ficha se basa exclusivamente en la informacion disponible en la model card de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 183,8 GB, libreria neurobrix) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-Coder-30B-A3B-Instruct: un transformer con capas Mixture-of-Experts en las que, de los 30.000 millones de parametros totales, solo unos 3.000 millones se activan por token. Este diseno reduce el coste computacional por token frente a un modelo denso del mismo tamano, a costa de un mayor consumo de memoria para almacenar todos los pesos.

No se dispone de informacion sobre el proceso de entrenamiento especifico de esta variante: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) o innovaciones adicionales. La unica diferencia documentada respecto al modelo base es el stack de ejecucion: la libreria "neurobrix" con soporte Triton y enfoque en inferencia local, segun las etiquetas del repositorio.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento y matematicas: capacidades propias del modelo base, no verificadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE local: el modelo puede integrarse en extensiones de editor para autocompletado y generacion de funciones, ejecutandose en hardware propio mediante la libreria neurobrix con kernels Triton, lo que evita enviar codigo propietario a servicios externos.
- Generacion de codigo en pipelines de CI/CD: puede utilizarse para tareas automatizadas como generacion de tests o revisiones de codigo, siempre que el entorno de ejecucion soporte la libreria neurobrix y los pesos completos del modelo.
- Prototipado de aplicaciones con requisitos de privacidad: al ser un modelo de inferencia local con licencia Apache 2.0, es adecuado para entornos donde el codigo no puede salir de la organizacion.
- Investigacion sobre despliegue MoE con Triton: el modelo sirve como banco de pruebas para evaluar el rendimiento de kernels Triton en capas MoE de 30B con 3B activos.
- Educacion y formacion en programacion: puede desplegarse en laboratorios con GPUs locales para asistir a estudiantes en ejercicios de codigo, sujeto a la disponibilidad de hardware suficiente.
- Evaluacion comparativa de stacks de inferencia: permite comparar la libreria neurobrix frente a vLLM, llama.cpp u otras alternativas sobre el mismo modelo base Qwen3-Coder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general, un modelo MoE de 30B en precision completa requiere del orden de 60 GB solo para pesos, y el repositorio ocupa 183,8 GB, lo que sugiere multiples formatos o precisiones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio hace improbable la ejecucion en GPUs de consumo sin cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: libreria neurobrix (propia del autor) con Triton; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx | 30B totales / 3B activos | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B totales / 3B activos | no disponible | Apache 2.0 | Publico en Hugging Face |
| Alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct es la referencia directa; esta variante se diferencia por la libreria de ejecucion neurobrix y el acceso restringido.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatizacion de despliegues.
- Repositorio de 183,8 GB: el almacenamiento y la transferencia de pesos son un requisito significativo.
- Dependencia de la libreria neurobrix: no se documenta compatibilidad con ecosistemas estandar como vLLM, llama.cpp o transformers, lo que limita la portabilidad.
- Idiomas y contexto no documentados: no hay informacion sobre cobertura linguistica ni ventana de contexto en esta variante.
- Sin benchmarks publicados: no hay evidencia de rendimiento especifica de esta adaptacion frente al modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los caveats generales de los LLM de codigo del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
