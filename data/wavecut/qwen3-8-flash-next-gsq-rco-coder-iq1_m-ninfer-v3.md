# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M NInfer v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer, derivado del modelo Qwen3.8-Flash-Next GSQ-RCO Coder de ISTA-DASLab. No se trata de un modelo entrenado desde cero, sino de una conversión al formato propietario `.ninfer` del motor NInfer v3, que empaqueta el modelo de texto, la torre de visión, el bloque MTP y un drafter especulativo DFlash2 en un único fichero de 30,76 GiB. El modelo subyacente es una variante "Coder" de Qwen3.8-Flash-Next en la que se han eliminado la mitad de los expertos enrutados de cada capa (256 de 512), seleccionados mediante el método RCO para preservar capacidades de código, uso agéntico de herramientas, visión y razonamiento espacial.

La arquitectura subyacente es un transformer híbrido con mezcla de expertos (MoE) que combina 36 capas Gated DeltaNet con 12 capas de atención dispersa (QSA), e incorpora proyecciones de hiperconexión y un bloque MTP (multi-token prediction). La cuantización es mixta: los expertos enrutados se almacenan con tipos IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL y Q2_0 según capa y proyección, mientras que el router se mantiene en BF16. La etiqueta IQ1_M hace referencia a los 1,89 bits efectivos por parámetro del modelo original, no a un tipo de bloque concreto.

El interés de esta ficha radica en que documenta un caso poco habitual: un artefacto de inferencia con requisitos de motor muy específicos (rama `master` de NInfer-all desde un commit concreto), pensado para ejecutarse en GPUs de consumo como la RTX 3090, con decodificación especulativa integrada y soporte de visión. Es relevante para desarrolladores que quieran evaluar si el ecosistema NInfer les resulta viable frente a llama.cpp u Ollama, y para investigadores interesados en técnicas de poda de expertos y cuantización mixta agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA), con proyecciones de hiperconexión y bloque MTP |
| Parametros totales | no disponible (el modelo original se etiqueta con 1,89 bits efectivos por parámetro; el recuento absoluto no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados en IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL y Q2_0; expertos compartidos en IQ4_NL, Q8_0, Q4_K, Q5_K, Q6_K e IQ4_XS; cabeza de salida y tabla de tokens en Q6_K e IQ4_XS; router en BF16; proyecciones de hiperconexión en Q8_0; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer v3); el modelo base está en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.8-Flash-Next GSQ-RCO Coder, parte de la familia Qwen3.8-Flash-Next y aplica una poda de expertos enrutados del 50 %: de los 512 expertos por capa se conservan 256, elegidos mediante RCO (presumiblemente una variante de selección por contribución o relevancia, aunque la model card no desarrolla el acrónimo) evaluando el modelo completo frente a tareas de código, uso agéntico de herramientas, visión y razonamiento espacial. Esta selección se realizó sobre el modelo sin podar, lo que sugiere un proceso de calibración con datos representativos de esos dominios. La arquitectura combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atención dispersa QSA, lo que reduce el coste computacional en contextos largos frente a un transformer denso convencional.

La conversión a NInfer v3 preserva los bloques ggml de cada tensor byte a byte, con la excepción de las proyecciones de hiperconexión, que se recuantizan de BF16 a Q8_0. El artefacto incluye además un bloque MTP para predicción multi-token y un drafter especulativo DFlash2 de incoai (339 MB, cinco capas de ventana deslizante de anchura 2.560, cuantizado en Q4_0), que genera borradores a partir de los estados ocultos del propio modelo. La torre de visión es la misma que la de las versiones sin podar: 27 bloques de anchura 1.152, con fusión de parches 2×2 sobre las 2.560 dimensiones del modelo de texto, y configuraciones de preprocesador de imagen y vídeo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.8-Flash-Next.
- Generación de código y asistencia a la programación, dominio para el que se seleccionaron específicamente los expertos conservados.
- Uso agéntico de herramientas (tool calling / function calling), también priorizado en la poda de expertos.
- Razonamiento espacial y procesamiento de imagen y vídeo mediante la torre de visión incluida (pipeline image-text-to-text).
- Predicción multi-token (MTP) y decodificación especulativa con el drafter DFlash2, que acelera la generación.
- Soporte de salida estructurada y reutilización de prefijo de prompt en el motor NInfer.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a la programación en local: el modelo puede generar y completar código en un equipo con RTX 3090 gracias a su tamaño de 30,76 GiB y a la cuantización mixta agresiva, sin depender de servicios en la nube.
- Agentes de codificación con tool calling: al conservar los expertos orientados a uso agéntico de herramientas, puede integrarse en bucles de razonamiento multi-paso que invocan funciones externas, ejecutan tests y aplican parches.
- Revisión de código con contexto visual: la torre de visión permite adjuntar capturas de pantalla de interfaces o diagramas de arquitectura junto al código para tareas de revisión o depuración.
- Generación de documentación técnica a partir de diagramas: el pipeline image-text-to-text admite imágenes y vídeo, útil para describir flujos de UI o esquemas gráficos.
- Despliegue en estaciones de trabajo con una sola GPU: el motor NInfer sirve hasta ocho peticiones concurrentes con reutilización de prefijo, adecuado para equipos pequeños que necesitan un servidor de inferencia local.
- Evaluación de decodificación especulativa: el artefacto incluye el drafter DFlash2 y el bloque MTP, por lo que sirve para medir el impacto de la generación especulativa en latencia y throughput dentro del ecosistema NInfer.
- Prototipado de asistentes multimodales en investigación: la combinación de visión, código y contexto largo (si el modelo base lo soporta) permite experimentar con agentes que razonan sobre capturas y código en un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.ninfer` ocupa 30,76 GiB (33.024.915.968 bytes), por lo que se necesita al menos esa cantidad de VRAM para cargarlo completo en GPU; la model card menciona explícitamente la RTX 3090 como GPU objetivo, lo que sugiere que cabe en 24 GB solo si parte de los expertos se descarga a host (host experts), modo que el motor NInfer soporta.
- GPUs recomendadas: RTX 3090 (objetivo declarado); para carga completa en VRAM se requiere una GPU con 32 GB o más, como A100 40 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: sí, en RTX 3090 y probablemente en RTX 4090 (24 GB), siempre que se use el modo de expertos en host.
- Opciones de despliegue: exclusivamente el motor NInfer-all, rama `master` desde el commit `5395ec30b` o posterior; las builds estándar de NInfer rechazan estos ficheros. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la inclusión del drafter DFlash2 y del bloque MTP indica que el motor aplica decodificación especulativa por defecto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M (NInfer v3) | no disponible (1,89 bits efectivos/param.) | no disponible | `.ninfer` | qwen-community-license-1.0 | NInfer-all (rama master) |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (modelo base) | no disponible | no disponible | GGUF | qwen-community-license-1.0 | llama.cpp y derivados |
| Qwen3.8-Flash-Next (modelo sin podar) | 512 expertos por capa | no disponible | varios | qwen-community-license-1.0 | varios |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter de 339 MB | no disponible | GGUF (Q4_0) | no disponible | NInfer / llama.cpp |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos de código densos o MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor no estándar: el artefacto solo funciona con NInfer-all desde un commit concreto; las builds estándar de NInfer lo rechazan, y no hay soporte en llama.cpp, Ollama ni vLLM.
- La poda del 50 % de expertos puede degradar capacidades fuera de los dominios usados para la selección (código, herramientas, visión y razonamiento espacial); no se publican evaluaciones que cuantifiquen esa pérdida.
- La cuantización es extremadamente agresiva (1,89 bits efectivos por parámetro en el original), lo que aumenta el riesgo de degradación en tareas de razonamiento fino y de alucinación en dominios poco representados.
- La licencia qwen-community-license-1.0 impone restricciones que deben revisarse antes de un uso comercial; la model card la etiqueta como "other" y remite al fichero LICENSE.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingües o con contextos largos.
- La tabla de n-gramas no está incluida en el fichero: el modelo la referencia por SHA-256 y debe descargarse por separado desde el repositorio de tablas, lo que añade un paso de configuración y un punto de fallo.
- El proyecto depende de financiación personal del autor (menciona varios cientos de dólares mensuales en alquiler de GPU), lo que supone un riesgo de mantenimiento a medio plazo.
- No se han publicado benchmarks, por lo que no es posible verificar el rendimiento real frente al modelo sin podar ni frente a alternativas.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gramas alternativa (Edge0, FP8): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact
- Paper referenciado (arXiv:2604.18556): no disponible como enlace directo en la información proporcionada
- Paper referenciado (arXiv:2605.00649): no disponible como enlace directo en la información proporcionada
