# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3 es un artefacto de inferencia empaquetado por WaveCut para el motor NInfer, derivado del modelo Qwen3.8-Flash-Next GSQ-RCO Coder publicado por ISTA-DASLab. No es un modelo entrenado desde cero, sino una conversión de pesos a un formato propietario (`.ninfer`) que preserva los bloques GGUF originales y añade componentes auxiliares: un bloque MTP, un drafter especulativo DFlash2 y la torre de visión en BF16. El resultado es un único fichero de 30,76 GiB que cabe en una RTX 3090 y sirve para generación de código, uso agéntico de herramientas, visión y razonamiento espacial.

El modelo subyacente es una variante "Coder" de la familia Qwen3.8-Flash-Next, una arquitectura MoE que conserva 256 de los 512 expertos enrutados por capa (48 capas), seleccionados mediante el método RCO contra el modelo completo para retener las capacidades de código y uso de herramientas. Los expertos conservados se almacenan con cuantización mixta (IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0 según capa y proyección), con un promedio efectivo de aproximadamente 1,89 bits por parámetro. El nombre IQ1_M hace referencia a ese promedio efectivo del modelo original, no a un tipo de bloque ggml concreto.

La relevancia de este artefacto es doble: por un lado, demuestra que un MoE de gran tamaño puede comprimirse hasta caber en una GPU de consumo manteniendo visión y decodificación especulativa; por otro, introduce dependencias fuertes de un fork concreto del motor (NInfer-all, rama `master` desde el commit `5395ec30b`), lo que limita su portabilidad. Las builds estándar de NInfer rechazan estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA), con bloque MTP |
| Parametros totales | no disponible (repo de 129,5 GB; artefacto final de 30,76 GiB) |
| Parametros activos | no disponible (MoE con 256 de 512 expertos enrutados por capa tras poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0, BF16/FP32 en normas y controles; ~1,89 bits por parámetro efectivos |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer v3); bloques ggml internos compatibles byte a byte con el GGUF de origen |

## Arquitectura y entrenamiento

La arquitectura combina 36 capas Gated DeltaNet (atención lineal con estado recurrente) y 12 capas de atención dispersa QSA, sobre un backbone MoE de 48 capas con 512 expertos enrutados por capa en el modelo original. La variante Coder elimina la mitad de esos expertos (256 por capa), seleccionados con RCO evaluando contra el modelo completo para preservar código, uso agéntico de herramientas, visión y razonamiento espacial. Los expertos se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes, lo que facilita la multiplicación en sitio por parte del motor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable está en el empaquetado: se conservan los bloques ggml del GGUF original byte a byte (salvo las proyecciones de hiperconexión, requantizadas de BF16 a Q8_0), se incluye un bloque MTP para decodificación multi-token y se adjunta el drafter DFlash2 de incoai en Q4_0 (339 MB), con cinco capas de ventana deslizante de anchura 2.560 que redactan borradores a partir de los estados ocultos del propio modelo. La torre de visión es la misma de las releases sin podar: 27 bloques de anchura 1.152 que fusionan parches 2×2 sobre las 2.560 dimensiones del modelo de texto.

## Capacidades

- Generación de texto y razonamiento general en el dominio del modelo base Qwen3.8-Flash-Next.
- Generación de código y uso agéntico de herramientas, reforzado por la selección de expertos orientada a código.
- Visión: pipeline `image-text-to-text`, con torre de visión BF16 y preprocesadores de imagen y vídeo del checkpoint.
- Razonamiento espacial y comprensión de imágenes, según la selección de expertos declarada por el autor.
- Decodificación especulativa mediante DFlash2 (activa por defecto con expertos en host salvo que `--spec` indique lo contrario).
- Decodificación multi-token mediante el bloque MTP incluido.
- Salida estructurada y reutilización de prefijo de prompt a nivel de servidor NInfer.
- Hasta ocho peticiones concurrentes en NInfer.
- Tabla de n-gramas externa referenciada por SHA-256 (no incluida en el fichero).

## Casos de uso

- Asistencia de código en local sobre RTX 3090: el artefacto cabe en 24 GB de VRAM y permite autocompletado, refactorización y explicación de código sin depender de la nube, gracias a la poda de expertos orientada a código.
- Agentes de herramienta en pipelines de CI/CD: el soporte de tool calling y de salida estructurada del motor NInfer permite encadenar llamadas a APIs y validar respuestas con esquemas en pasos automatizados.
- Revisión de capturas y diagramas: la torre de visión en BF16 permite pasar imágenes de errores, diagramas de arquitectura o capturas de UI junto con el código para obtener diagnósticos contextualizados.
- Servidor de inferencia multiusuario ligero: NInfer sirve hasta ocho peticiones concurrentes con reutilización de prefijo, adecuado para un equipo pequeño que comparte una única GPU.
- Generación de documentación técnica a partir de repositorios: la ventana de contexto del modelo base (no disponible en la ficha) y la capacidad de código permiten resumir módulos y generar guías.
- Prototipado de asistentes con decodificación especulativa: el drafter DFlash2 acelera la generación en escenarios de baja concurrencia, útil para demos interactivas donde la latencia percibida importa.
- Experimentación académica con cuantización extrema: el artefacto sirve como referencia reproducible de un MoE podado a ~1,89 bits por parámetro con visión y MTP intactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 30,76 GiB, por lo que la inferencia completa requiere al menos ~31-33 GiB contando cachés y estados; el tag `rtx-3090` sugiere que el motor descarga parte de los expertos a host (host experts) para encajar en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) con expertos en host; A100 40/80 GB, H100 o RTX 6000 Ada para mantener todo el modelo en VRAM.
- Cabe en GPU de consumo: sí, en RTX 3090 y probablemente en RTX 4090 (24 GB), con descarga parcial de expertos a RAM del sistema.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` desde el commit `5395ec30b`); las builds estándar de NInfer rechazan estos ficheros. No es compatible con llama.cpp, vLLM, TGI ni Ollama en su formato actual.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash2 y el bloque MTP están pensados para reducir la latencia en regímenes de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M (NInfer v3) | MoE podado, 256/512 expertos por capa | no disponible | `.ninfer` | qwen-community-license-1.0 | Solo NInfer-all master |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (base) | mismo MoE podado | no disponible | GGUF | qwen-community-license-1.0 | llama.cpp y derivados compatibles con GGUF |
| Qwen3.8-Flash-Next (original, sin podar) | MoE 512 expertos por capa | no disponible | safetensors/GGUF | qwen-community-license-1.0 | Amplia variedad de motores |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter especulativo (5 capas, anchura 2.560) | no disponible | safetensors/GGUF | no disponible | NInfer y motores con soporte de drafter |

La diferencia clave frente al GGUF base es el contenedor y las dependencias del motor; frente al modelo sin podar, la reducción de tamaño a costa de eliminar la mitad de los expertos.

## Limitaciones y advertencias

- Dependencia dura de un fork concreto: solo funciona con NInfer-all `master` desde `5395ec30b`; las builds estándar de NInfer rechazan el fichero.
- La poda de la mitad de los expertos puede degradar capacidades fuera del dominio de código, herramientas, visión y razonamiento espacial.
- La cuantización extrema (~1,89 bits por parámetro efectivos) implica pérdida de precisión frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- La tabla de n-gramas no está incluida en el repositorio: hay que descargarla por separado desde `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3` y verificar el SHA-256.
- Licencia qwen-community-license-1.0: revisar las condiciones de uso comercial antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos publicados sobre tasas de error en este artefacto concreto.
- Idiomas soportados no documentados en la ficha; no asumir cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto no disponible; conviene verificarla en la documentación del modelo original antes de diseñar aplicaciones con prompts largos.
- El repositorio pesa 129,5 GB aunque el artefacto final sea de 30,76 GiB; prever espacio en disco para la descarga completa.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo del fork: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla FP8 alternativa: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Paper referenciado: arXiv:2604.18556
- Paper referenciado: arXiv:2605.00649
