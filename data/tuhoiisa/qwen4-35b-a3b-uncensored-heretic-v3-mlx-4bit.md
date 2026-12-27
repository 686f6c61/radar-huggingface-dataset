# tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, una variante "uncensored" derivada de la familia Qwen4-35B-A3B de Alibaba. La conversion la firma el usuario tuhoiisa con la libreria mlx-vlm, y esta pensada para ejecutar un modelo multimodal MoE de gran tamano en Macs con memoria unificada.

El modelo resuelve el problema de desplegar localmente un modelo de vision-lenguaje con arquitectura Mixture of Experts en hardware Apple: el checkpoint empaqueta el encoder de vision y el proyector en BF16 completo y cuantiza solo el modelo de lenguaje a 4 bits con cuantizacion afin por grupos (group_size=64), resultando en unos 30 GiB en 7 shards safetensors. La variante "Heretic" elimina deliberadamente las capas de rechazo del modelo base, lo que orienta el caso de uso a entornos de investigacion sin filtros de contenido.

La relevancia actual radica en la combinacion de capacidades: soporte declarado de imagen, video, razonamiento, codigo y flujos agenticos, con un checkpoint listo para consumir en mlx-vlm, LM Studio y oMLX. Con 132 descargas y 0 likes desde su publicacion el 23 de diciembre de 2026, es un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe) con encoder de vision y proyector; cuantizacion MLX |
| Parametros totales | 35B totales y 3B activos segun la nomenclatura A3B (sin verificar) |
| Parametros activos | A3B (activos segun nomenclatura, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) para el LM; BF16 para vision y proyector; existen versiones 6-bit (~42.9 GiB) y 8-bit (~55.8 GiB) |
| Idiomas soportados | ingles, japones (tags: en, multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, ~30.0 GiB), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos, segun la nomenclatura "A3B". Sobre ese base se aplico un proceso de fine-tuning publicado por OS-Software bajo el nombre "Uncensored-Heretic-v3", que segun la denominacion suprime los comportamientos de rechazo del modelo original. El checkpoint conviene ademas un encoder de vision y un proyector multimodal, lo que habilita la entrada de imagen y video.

La innovacion tecnica de este checkpoint concreto es la estrategia de cuantizacion mixta de tuhoiisa: aplica cuantizacion afin de 4 bits con group_size=64 al modelo de lenguaje mientras mantiene el encoder de vision y el proyector en BF16 completo, todo dentro del mismo checkpoint safetensors sin fichero mmproj separado. No se dispone de datos sobre volumen de tokens, composicion del dataset de entrenamiento ni uso de RLHF o DPO. Tampoco se detallan mecanismos como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) con soporte declarado de vision.
- Soporte declarado de video en los tags del modelo.
- Razonamiento y resolucion de problemas ("reasoning").
- Generacion de codigo ("coding").
- Flujos agenticos ("agentic").
- Multilingue en ingles, japones y otros idiomas sin especificar, segun los tags.
- Comportamiento "uncensored": aminora los rechazos del modelo base, orientado a investigacion.

## Casos de uso

- Analisis de documentos escaneados en local: usar la entrada image-text-to-text para transcribir y resumir facturas, informes o articulos sin salir de un Mac, aprovechando que el encoder de vision se conserva en BF16 sin perdida de calidad.
- Prototipado agentico en Apple Silicon: el tag agentic y la naturaleza MoE de 3B activos permiten construir agentes multi-paso con un modelo local de alto rendimiento y menor coste de computo por token que un denso de 35B.
- Investigacion de seguridad y red-teaming: la variante Heretic sin filtros de rechazo es adecuada para estudios de sesgo y comportamiento de modelos en laboratorio, siempre con controles legales y eticos.
- Asistencia de codigo en entornos aislados: ejecutar generacion de codigo offline con MLX, util en entornos sin acceso a la nube o por politica de privacidad.
- Analisis de video en local: los tags declaran soporte de video, apropiado para revision de material grabado en proyectos de investigacion en Mac con 64 GB de memoria unificada.
- Bot conversacional multilingue en ingles/japones para uso interno, con despliegue via LM Studio o oMLX sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: ~30.0 GiB de peso en disco; el autor recomienda 48 GB o mas de memoria unificada, y 64 GB o mas para contextos largos.
- Hardware objetivo: Apple Silicon (MLX requiere chip Apple, con M-series Pro/Max/Ultra adecuados; no se detallan modelos concretos).
- GPUs NVIDIA (A100, H100, RTX 4090): no aplicables directamente, ya que el formato MLX esta disenado para Apple Silicon. Nvidia GPU no es el objetivo de este checkpoint.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate`), LM Studio (MLX), oMLX.
- Latencia y throughput estimados: no disponible.
- Alternativas de cuantizacion en la misma familia: 6-bit (~42.9 GiB) y 8-bit (~55.8 GiB) del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit | 35B totales / 3B activos (s/ verificar) | no disponible | 4-bit MLX | Apache 2.0 | HF (132 descargas) |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit | 35B totales / 3B activos | no disponible | 6-bit MLX (~42.9 GiB) | Apache 2.0 | HF (mismo autor) |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit | 35B totales / 3B activos | no disponible | 8-bit MLX (~55.8 GiB) | Apache 2.0 | HF (mismo autor) |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B totales / 3B activos | no disponible | BF16 original | Apache 2.0 | HF (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | HF (modelo original) |

## Limitaciones y advertencias

- Variante "uncensored" / "Heretic": elimina filtros de rechazo, con riesgo de generar contenido ofensivo, ilegal o inseguro. No apta para produccion orientada al publico sin capas de moderacion propias.
- Riesgo de alucinacion: al ser una modificacion del base sin benchmarks publicados, no hay evidencia de la degradacion que el fine-tuning de eliminacion de rechazos pueda causar en tareas factuales.
- Sesgos: no se han documentado evaluaciones de sesgo del base ni de la variante; el modelo "uncensored" amplifica la exposicion a sesgos del corpus.
- Idiomas: los tags declaran en y ja, con "multilingual" generico. Pese a la etiqueta de idiomas, la calidad en espanol u otras lenguas no esta documentada.
- Contexto: la longitud de contexto del modelo no esta disponible en la informacion proporcionada, lo que limita la planificacion de casos de uso con contexto largo.
- Requiere Apple Silicon: no se puede ejecutar en GPU NVIDIA con el formato MLX; es necesario un Mac con 48-64 GB de memoria unificada.
- Licencia: Apache 2.0 en el checkpoint y en el modelo base, pero al ser una variante sin censura conviene revisar la compliance etica/legal del caso de uso concreto.
- Disponibilidad limitada: 132 descargas y 0 likes; sin validacion comunitaria conocida y sin benchmarks publicados para este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 6-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit
- Version 8-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit
- mlx-vlm en GitHub: https://github.com/Neywa-Labs/mlx-vlm
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
