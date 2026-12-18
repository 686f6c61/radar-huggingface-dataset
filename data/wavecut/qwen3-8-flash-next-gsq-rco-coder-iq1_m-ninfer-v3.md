# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M NInfer-v3 es un artefacto GGUF cuantizado de forma agresiva del modelo Qwen3.8-Flash-Next GSQ-RCO Coder publicado por ISTA-DASLab, preparado por el usuario WaveCut para el motor de inferencia NInfer (concretamente su fork NInfer-all). El modelo base es un transformer híbrido MoE de Qwen con poda de expertos: conserva 256 de los 512 expertos enrutados por capa (48 capas) seleccionados mediante RCO para tareas de código, uso agéntico de herramientas, visión y razonamiento espacial, y almacena el resto a unos 3,5 bits por peso.

El artefacto emplea una cuantización mixta muy agresiva: la etiqueta IQ1_M describe los 1,89 bits efectivos por parámetro del modelo original, no un tipo de bloque concreto. Los bloques ggml de cada tensor se conservan byte a byte (salvo las proyecciones de hiperconexión, requantizadas de BF16 a Q8_0) y el motor multiplica los bloques in situ. Incluye el bloque MTP y el drafter DFlash2 de incoai para decodificación especulativa, además de la torre de visión en BF16 (0,9 GB).

Su relevancia radica en que permite ejecutar un modelo MoE grande de código y visión en hardware de consumo (el autor lo etiqueta para RTX 3090) gracias a la combinación de poda de expertos, cuantización mixta extrema y decodificación especulativa. La contrapartida es que solo funciona con NInfer-all: las builds estándar de NInfer rechazan estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA); bloque MTP incluido |
| Parametros totales | No disponible (el modelo base es MoE con 512 expertos enrutados por capa; este artefacto conserva 256) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0 y BF16/FP32 según tensor; ~3,5 bits por peso en los expertos conservados, 1,89 bits efectivos por parámetro del original |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (librería ninfer); torre de visión en mmproj GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que alterna 36 capas Gated DeltaNet (atención lineal recurrente) con 12 capas de atención dispersa (QSA), lo que reduce el coste de atención en contextos largos respecto a un transformer denso clásico. Sobre esa columna vertebral se dispone una capa MoE con 512 expertos enrutados por capa en 48 capas; la variante Coder de ISTA-DASLab elimina la mitad de esos expertos (conserva 256 por capa) mediante selección con RCO contra el modelo completo, priorizando los expertos relevantes para código, uso agéntico de herramientas, visión y razonamiento espacial.

La cuantización de este artefacto es mixta y por tensor: los expertos enrutados usan IQ2_S en gate/up (20 capas), IQ3_XXS (17), IQ3_S (10) e IQ4_XS (1), y IQ4_NL (39 capas) o Q2_0 (9) en down; los expertos compartidos usan IQ4_NL/Q8_0 en down y Q4_K/Q5_K/Q6_K/IQ4_XS en gate/up; el router se mantiene en BF16; las proyecciones de hiperconexión se requantizan a Q8_0; y normas, convoluciones y controles GDN quedan en BF16/FP32. El artefacto incorpora el bloque MTP y el drafter DFlash2 para decodificación especulativa, y una torre de visión BF16 de 27 bloques de anchura 1152 que fusiona parches 2×2 sobre las 2560 dimensiones del modelo de texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con foco declarado en código, uso agéntico de herramientas, visión y razonamiento espacial.
- Soporte multimodal imagen-texto (pipeline image-text-to-text) mediante la torre de visión BF16 incluida, con preprocesadores de imagen y vídeo del checkpoint.
- Decodificación especulativa con drafter DFlash2 y bloque MTP para acelerar la generación.
- Salida estructurada y reutilización de prefijo de prompt en el motor NInfer.
- Servicio de hasta ocho peticiones concurrentes según la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre RTX 3090: el artefacto está dimensionado para caber en una GPU de consumo de 24 GB gracias a la poda de expertos y a la cuantización mixta; se usaría con NInfer-all para autocompletado y generación de funciones en un IDE o CLI.
- Agente de programación con tool calling: el modelo base fue podado con RCO priorizando uso agéntico de herramientas, y NInfer ofrece salida estructurada, lo que permite integrarlo en bucles de agente que invocan funciones y editan repositorios.
- Revisión de código y análisis de imágenes de diagramas: la torre de visión permite pasar capturas de arquitectura, errores de consola o diagramas UML junto con el código para obtener explicaciones o correcciones.
- Generación de código en pipelines de CI/CD: con salida estructurada y reutilización de prefijo, puede generar parches o tests a partir de diffs y registros de fallos en un servidor con una sola GPU.
- Prototipado de asistentes técnicos con contexto largo: las capas Gated DeltaNet y QSA del modelo base reducen el coste de atención, lo que favorece conversaciones multi-turno sobre documentación extensa (longitud de contexto exacta no disponible).
- Evaluación e investigación de cuantización extrema: el artefacto sirve para estudiar la degradación de calidad de un MoE de código a ~1,89 bits efectivos por parámetro frente al modelo sin cuantizar, con la ventaja de que el motor multiplica los bloques in situ.
- Despliegue de bajo coste con concurrencia moderada: hasta ocho peticiones simultáneas con decodificación especulativa DFlash2 lo hacen adecuado para equipos pequeños que no pueden alquilar GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 129,5 GB e incluye múltiples variantes, y el autor etiqueta el artefacto para RTX 3090 (24 GB), lo que sugiere que la variante IQ1_M cabe en ese rango.
- GPU recomendadas: RTX 3090 según el autor; no hay datos para A100, H100 u otras.
- GPU de consumo: sí, etiquetado para RTX 3090; no se especifican otros modelos.
- Motor de despliegue: exclusivamente NInfer-all (fork de iamwavecut), build master desde el commit 5395ec30b o posterior, o la imagen Docker ghcr.io/iamwavecut/ninfer-all. Las builds estándar de NInfer rechazan estos ficheros.
- Requiere descargar aparte la tabla de n-gramas WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all (o cualquier tabla equivalente con el mismo hash y geometría).
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa con DFlash2 y hasta ocho peticiones concurrentes, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ1_M NInfer-v3) | MoE con 256/512 expertos por capa, 48 capas; ~1,89 bits efectivos/parámetro | No disponible | Sin benchmarks publicados | qwen-community-license-1.0 | Solo NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (base) | Mismo modelo sin la requantización IQ1_M | No disponible | No disponible | qwen-community-license-1.0 | GGUF estándar, motores compatibles con GGUF |
| Qwen3.8-Flash-Next sin podar | 512 expertos enrutados por capa | No disponible | No disponible | qwen-community-license-1.0 | No disponible en la información |

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan.
- Cuantización extrema: ~1,89 bits efectivos por parámetro y bloques Q2_0/IQ2_S implican una degradación de calidad no cuantificada en la información disponible; no hay benchmarks que la midan.
- Poda de expertos: se han eliminado 256 de 512 expertos por capa; las capacidades fuera de código, agentes y visión pueden verse afectadas.
- La etiqueta IQ1_M no identifica un tipo de bloque, sino los bits efectivos del original; puede llevar a confusión al elegir configuración.
- Dependencia externa: la tabla de n-gramas no está en el repositorio y debe descargarse por separado.
- Licencia qwen-community-license-1.0: es necesario revisar sus términos antes de uso comercial; la model card la etiqueta como "other".
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- El autor solicita patrocinio para costear alquileres de GPU; el mantenimiento del fork NInfer-all depende de un único desarrollador.
- Fecha de creación y actualización del repositorio (octubre y diciembre de 2026) y referencias a arXiv en los tags: datos no verificables en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de la tabla de n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Referencias arXiv en tags (no verificadas): arxiv:2604.18556, arxiv:2605.00649
