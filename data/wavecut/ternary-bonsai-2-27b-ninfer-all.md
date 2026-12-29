# WaveCut/Ternary-Bonsai-2-27B-NInfer-all

## Resumen

Ternary Bonsai 2 27B NInfer-all es un artefacto de inferencia empaquetado por WaveCut (usuario iamwavecut) a partir de las variantes ternarias del modelo Ternary Bonsai 2 27B de PrismML, con cabezas auxiliares de ProCreations. El paquete incluye un único fichero `.ninfer` de 8,87 GiB con proyecciones de texto cuantizadas a ternario de 2 bits por peso (formato `t2_g128_fp16`, con una escala fp16 por cada 128 columnas y rotación Hadamard), torre de visión heredada de Qwen3.8-27B, cabeza MTP y adaptador DFlash2 para decodificación especulativa.

La relevancia del artefacto es práctica: ofrece un modelo multimodal de 27.000 millones de parámetros en un fichero de menos de 9 GiB, ejecutable en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 y la RTX Pro 6000, con una ventana de contexto completa de 262.144 tokens y decodificación especulativa integrada (MTP y DFlash2). La contrapartida es que solo funciona con el fork `ninfer-all` del motor NInfer, que posee el soporte para `t2_g128_fp16` y las señales Hadamard; los builds estándar de NInfer rechazan el fichero.

El modelo se publica bajo licencia Apache 2.0, con 9.179 descargas y 22 likes en el momento de redactar esta ficha, y se actualizó por última vez el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 64 capas de texto, capas de atención lineal GDN (gated delta net) y torre de visión Qwen3.8-27B; cabeza MTP y adaptador DFlash2 como módulos auxiliares |
| Parametros totales | 27.000 millones (denominación comercial Qwen3.8-27B); número exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario 2 bits con escala fp16 por grupo de 128 columnas (`t2_g128_fp16`) en proyecciones de texto, cabeza de salida y embeddings; Q8 en cabeza MTP y en la proyección QKV fusionada de DFlash2; Q4 en el resto del adaptador DFlash2; BF16/FP32 en normas, convolución, controles GDN, `A_log` y `dt_bias`; torre de visión en los pesos del mmproj original (precisión no especificada) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero único `.ninfer` v3 (9.520.051.456 bytes, 8,87 GiB), acompañado de informe de conversión, `SHA256SUMS` y `NOTICE` |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2 27B de PrismML, un transformer de 64 capas con mecanismos de atención lineal GDN (gated delta net) combinados con atención clásica, y con torre de visión tomada de Qwen3.8-27B. Las proyecciones de texto, la cabeza de salida y los embeddings se representan en ternario de 2 bits con rotación Hadamard: cada fila se rota mediante una matriz Hadamard definida por un vector de signos, y el motor restaura cada fila de token recolectada aplicando los signos del ancho oculto. Esta rotación permite cuantizar a ternario sin redondeo y mitigar el impacto de valores atípicos en la activación.

Las cabezas auxiliares provienen de ProCreations: la cabeza MTP se obtuvo afinando la cabeza de Qwen3.8-27B sobre características congeladas de Bonsai 2, y el adaptador DFlash2 es el adaptador de z-lab entrenado contra Bonsai 2. La cabeza de propuesta se construye copiando literalmente las filas `t2_g128_fp16` de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer. Los detalles sobre volumen de tokens de entrenamiento, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: la pipeline declarada es `image-text-to-text`, con torre de visión Qwen3.8-27B, por lo que acepta imágenes junto a texto.
- Decodificación especulativa con dos mecanismos: MTP (multi-token prediction) y DFlash2. Según la model card, MTP decodifica un 4 % más rápido usando la cabeza de propuesta reducida y acepta la misma proporción de borradores; DFlash2 no obtiene mejora medible con esa cabeza.
- Ventana de contexto de 262.144 tokens para documentos largos y conversaciones extensas.
- Plantilla de chat fijada a `qwen3_8.jinja` de NInfer.
- Ejecución en GPUs NVIDIA desde Pascal hasta Blackwell mediante el fork `ninfer-all`; soporte CUDA 13.4 y CUDA 12.9 para Pascal y Volta.
- No se detallan en la información proporcionada capacidades de tool calling, uso de agentes, matemáticas o cobertura multilingüe específica.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes técnicos o repositorios completos en una sola pasada sin troceado ni resúmenes intermedios.
- Despliegue de bajo coste en RTX 3090 o RTX 4090: el fichero de 8,87 GiB deja margen para el contexto KV en GPUs de 24 GB, lo que permite servir un modelo de 27B en hardware de consumo con cuantización ternaria.
- Asistentes multimodales en local: al incluir torre de visión, sirve para describir capturas, extraer datos de gráficos o responder preguntas sobre diagramas sin salida a la nube.
- Generación asistida por decodificación especulativa: en escenarios de latencia crítica (chat interactivo, copiloto de código) MTP aporta un 4 % adicional de velocidad manteniendo la tasa de aceptación de borradores.
- Inferencia reproducible con verificación de integridad: el paquete suministra `SHA256SUMS` e informe de conversión, útil en despliegues con requisitos de auditoría.
- Evaluación comparativa de cuantizaciones ternarias: permite a investigadores medir la degradación de calidad frente a GGUF estándar sin rediseñar el pipeline de inferencia.
- Backends de alta densidad en la RTX Pro 6000: con 96 GB de VRAM, la ventana completa de 262.144 tokens y el estado de la decodificación especulativa caben holgadamente, útil para servidores de un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Fichero de pesos: 8,87 GiB, más el estado KV correspondiente a una ventana de hasta 262.144 tokens, cuyo tamaño exacto no está disponible.
- GPUs objetivo declaradas en el etiquetado: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000; el motor soporta desde Pascal hasta Blackwell, con CUDA 13.4 y CUDA 12.9 específico para Pascal y Volta.
- Compatibilidad con GPU de consumo: sí, el etiquetado del proyecto incluye RTX 3090 y RTX 5090, ambas con 24 GB y 32 GB respectivamente.
- Opciones de despliegue: exclusivamente el motor NInfer-all (`github.com/iamwavecut/ninfer-all`, rama `master`), distribución como binario desde GitHub Releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (etiqueta `cuda12.9` para Pascal y Volta). Los builds estándar de NInfer no admiten el fichero por falta de soporte de `t2_g128_fp16` y Hadamard. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: único dato aportado, un 4 % de ganancia con MTP usando la cabeza de propuesta reducida respecto a la cabeza completa; no se publican medidas absolutas de tokens por segundo ni de latencia.
- Opción `--full-draft-head` disponible para usar la cabeza de salida completa en la evaluación de borradores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer-all (este) | 27B denso | 262.144 | Ternario 2 bits + Q8/Q4 auxiliares | Apache 2.0 | NInfer-all únicamente | Añade MTP, DFlash2 y torre de visión |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B denso | no disponible | GGUF ternario | no disponible | llama.cpp / ecosistema GGUF | Modelo base, sin las cabezas auxiliares |
| ProCreations/Ternary-Bonsai-2-27B-MTP | no disponible | no disponible | Q8 en cabeza MTP | no disponible | no disponible | Solo cabeza MTP, no es modelo completo |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | no disponible | no disponible | Q4 con QKV en Q8 | no disponible | no disponible | Solo adaptador de decodificación |

No hay datos de rendimiento comparado con estas alternativas en la información disponible.

## Limitaciones y advertencias

- Dependencia exclusiva de un fork mantenido por un único autor; el mantenimiento del motor está sujeto a financiación personal del desarrollador, que solicita patrocinadores en la propia model card.
- Los builds estándar de NInfer rechazan el fichero: no es intercambiable con pipelines convencionales de llama.cpp ni de otros motores.
- La cuantización ternaria de 2 bits introduce pérdida de precisión frente a pesos en fp16 o int8; no hay benchmarks publicados que cuantifiquen esa degradación.
- La torre de visión se hereda de Qwen3.8-27B sin reentrenamiento documentado junto a las proyecciones ternarias, por lo que no se conoce su comportamiento real en tareas visuales.
- La cabeza de propuesta cubre solo los 131.072 tokens más frecuentes del ranking de NInfer, no el vocabulario completo; los tokens fuera de ese conjunto dependen de la cabeza completa.
- No se especifican los idiomas soportados; no se debe asumir cobertura multilingüe sin evaluarla.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad en la documentación disponible.
- Licencia Apache 2.0 sin cláusulas documentadas de uso restringido, pero las licencias de los modelos base (PrismML, ProCreations) no se detallan y deberían verificarse antes de uso comercial.
- El fichero ha de descargarse completo (8,87 GiB) junto con `SHA256SUMS` y `NOTICE`; la reproducibilidad depende de usar la revisión exacta del motor (`2172a598` o posterior en `master`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- Contacto del autor (patrocinio): https://selit.ski/#contact
