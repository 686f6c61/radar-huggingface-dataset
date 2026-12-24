# sweetand/qwen4-35b-a3b-1c

## Resumen

`qwen4-35b-a3b-1c` es una adaptación LoRA de tipo continued pre-training (CPT) sobre el modelo base `Qwen/Qwen4-35B-A3B-FP8`, publicada por el usuario `sweetand` en Hugging Face. Su objetivo es especializar el modelo en el dominio de la plataforma 1C:Enterprise: código BSL, estructura de volcados BSL+XML, esquemas XML y prácticas habituales de las configuraciones 1C, incluyendo los estándares de desarrollo y la biblioteca estándar (БСП).

El repositorio está etiquetado con el pipeline `text-to-image`, pero la model card describe de forma inequívoca un caso de uso de asistencia al desarrollo en 1C (explicación y edición de código BSL, navegación por metadatos, revisión de código y generación de consultas 1C), además de publicar adaptadores y conversiones a GGUF. La etiqueta de pipeline debe considerarse un artefacto de la metadata del autor y no una descripción fiable de la tarea real del modelo.

El modelo hereda del base las capacidades de razonamiento (modos thinking y non-thinking), el soporte de tool calling y la ventana de contexto nativa, y en los archivos publicados se ofrecen conversiones Q4_K_M junto con un adaptador `DFlash2` y un componente `mmproj` en BF16, orientados a despliegue local y a motores como llama.cpp, vLLM, strata o TensorFold.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptación LoRA (CPT) sobre Qwen4-35B-A3B-FP8; arquitectura del base no detallada en la ficha |
| Parámetros totales | No disponible en la ficha; el nombre del base indica 35B |
| Parámetros activos | No disponible en la ficha; el nombre del base indica A3B (arquitectura MoE) |
| Longitud de contexto | Hereda la ventana nativa de Qwen4 (la model card indica que el rendimiento con 128K+ depende del hardware) |
| Tipos de cuantización | Q4_K_M (GGUF); BF16 para el componente mmproj; FP8 en el modelo base |
| Idiomas soportados | Ruso (principal) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen4-35b-a3b-1c-Q4_K_M.gguf`, `qwen4-35b-a3b-1c-dflash2-Q4_K_M.gguf`, `mmproj-qwen4-35b-a3b-1c-BF16.gguf`, `ple-qwen4-35b-a3b-1c.gguf`) y adaptadores LoRA comprimidos en ZIP (`qwen4-35b-a3b-1c-adapter.zip`, `qwen4-35b-a3b-1c-dflash2-adapter.zip`) |

## Arquitectura y entrenamiento

La ficha describe el proceso como una etapa de continued pre-training (CPT) sobre `Qwen/Qwen4-35B-A3B-FP8` en formato de adaptador LoRA. El dominio de entrenamiento es 1C:Enterprise: código BSL, estructura de volcados BSL+XML, esquemas XML (menciona versiones 2.21) y prácticas típicas de configuración, incluyendo los estándares de codificación de 1C y la biblioteca estándar (БСП). La model card no detalla el número de tokens empleados, la composición exacta del dataset ni si se aplicó RLHF o DPO tras el CPT.

Se publican dos adaptadores: uno estándar y otro denominado `DFlash2`, ambos en archivos ZIP, junto con conversiones a GGUF en Q4_K_M. El repositorio ocupa 3,9 GB. La ficha recomienda parámetros de muestreo específicos para código: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.3`, `repetition_penalty=1.0`, modo thinking `high` y `effort=high`. También señala que el adaptador LoRA se entrenó con rango 37 y que, si se combina con el adaptador `Qwen4-35B-A3B-Multilingual-Fix-LoRA`, conviene usar `rank=64` en la inferencia.

## Capacidades

- Generación y refactorización de código BSL siguiendo el estilo y los estándares de 1C.
- Explicación y edición de XML de volcado de configuración 1C, incluida la versión 2.21.
- Localización de objetos y módulos dentro de un volcado XML de metadatos.
- Explicación de mecanismos típicos de la plataforma 1C y de configuraciones.
- Asistencia en revisión de código (code review) y análisis de BSL de terceros.
- Generación de consultas en el lenguaje de consultas 1C (ejemplo en la ficha: serie de enteros 1..1024 mediante producto cartesiano de subconsultas).
- Desarrollo conforme a los estándares 1C y a la biblioteca estándar (БСП).
- Modos thinking y non-thinking heredados de Qwen4, con `effort=high` recomendado para codificación.
- Soporte de tool calling / function calling heredado del modelo base.
- Multilingüe limitado a ruso (principal) e inglés.

## Casos de uso

- Asistente de desarrollo en 1C:Enterprise: el modelo puede responder consultas sobre el código BSL de una configuración, proponer refactorizaciones y explicar módulos concretos, aprovechando el CPT específico sobre BSL y BSL+XML.
- Navegación por volcados XML de configuración: localizar objetos, módulos y metadatos dentro de un volcado XML y editar entradas XML (por ejemplo, en la versión 2.21) sin salir del editor.
- Generación de consultas 1C complejas: construir consultas en el lenguaje de consultas de 1C con restricciones específicas (sin tablas auxiliares, sin post-procesado en módulo), como ilustra el ejemplo de la model card.
- Revisión de código (code review) de BSL de terceros: analizar módulos heredados y señalar desviaciones respecto a los estándares de 1C y a la БСП.
- Integración en pipelines de análisis estático: usar el modelo como paso previo a la validación con tests (por ejemplo, Vanessa) para proponer correcciones sobre BSL.
- Formación y documentación interna: explicar mecanismos de plataforma y patrones de configuraciones a partir de los volcados XML y del código del repositorio.
- Despliegue local en máquinas con GPU de consumo: gracias a la conversión Q4_K_M en GGUF, puede ejecutarse en llama.cpp con requisitos de VRAM reducidos frente al modelo base en FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente un ejemplo de prompt y respuesta cualitativa (generación de una consulta 1C para obtener la serie 1..1024), sin métricas agregadas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- No se proporcionan cifras de VRAM en la ficha. Como referencia a partir del nombre del modelo base (35B totales en FP8), la versión GGUF Q4_K_M reduce sustancialmente el peso en memoria frente al FP8 original.
- Para cada archivo publicado (adaptadores LoRA en ZIP, GGUF Q4_K_M, `mmproj` BF16, `ple.gguf`, `dflash2-Q4_K_M.gguf`) no se indica VRAM mínima ni recomendada.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se confirma si cabe en GPU de consumo; la model card solo advierte de que el contexto largo (128K+) depende fuertemente del hardware.
- Motores de despliegue mencionados: vLLM, strata, TensorFold y llama.cpp (este último por la conversión GGUF publicada). No se detallan comandos ni configuraciones concretas.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `sweetand/qwen4-35b-a3b-1c` | LoRA CPT de Qwen4-35B-A3B-FP8 para 1C/BSL | Base 35B (A3B), LoRA | Heredada de Qwen4 | Apache-2.0 | Hugging Face | Adaptadores LoRA y GGUF Q4_K_M publicados |
| `Qwen/Qwen4-35B-A3B-FP8` | Modelo base | 35B | Ventana nativa de Qwen4 | Apache-2.0 | Hugging Face | Sin especialización en 1C |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | LoRA correctivo multilingüe | Adaptador sobre Qwen4-35B-A3B | Heredada de Qwen4 | No disponible en la ficha | Hugging Face | La model card indica que se entrene con LoRA rank=37 y debe inferirse con rank=64 |

No se dispone de otros modelos comparables específicos de 1C/BSL en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la ficha avisa de posibles errores en nombres de objetos de metadatos, rutas XML y APIs "típicas" de la plataforma.
- Fuera del dominio 1C, el comportamiento puede degradarse respecto al modelo base.
- El rendimiento con contexto largo (128K+) depende significativamente del hardware; no hay cifras de calidad en ese régimen.
- Las respuestas deben verificarse en el configurador de 1C y mediante pruebas (incluyendo Vanessa) antes de llevarlas a producción.
- Idiomas limitados a ruso (principal) e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- El adaptador se entrenó con LoRA rank=37; si se combina con otros adaptadores (por ejemplo, el correctivo multilingüe), debe ajustarse el rango en la inferencia (la ficha recomienda 64 en ese caso).
- Licencia Apache-2.0 para la base y para la derivada, pero deben respetarse las licencias de los proyectos open source de 1C incluidos en el conjunto de entrenamiento.
- La etiqueta `text-to-image` del repositorio no se corresponde con el caso de uso real descrito en la model card (asistencia al desarrollo en 1C con BSL y XML); el pipeline debe tratarse con cautela.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sweetand/qwen4-35b-a3b-1c
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador multilingüe recomendado en la ficha: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Archivos y versiones: https://huggingface.co/sweetand/qwen4-35b-a3b-1c/tree/main
