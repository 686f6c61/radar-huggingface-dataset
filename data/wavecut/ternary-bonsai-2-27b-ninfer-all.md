# WaveCut/Ternary-Bonsai-2-27B-NInfer-all

## Resumen

Ternary Bonsai 2 27B NInfer-all es un artefacto empaquetado en formato `.ninfer` (versión 3) del modelo PrismML Ternary Bonsai 2 27B, publicado por WaveCut para su fork del motor de inferencia NInfer, denominado NInfer-all. El paquete integra en un único archivo de 8,87 GiB las proyecciones de texto ternarias, la torre de visión de Qwen3.8-27B, dos cabezas de decodificación especulativa (MTP y DFlash2) y una cabeza de propuesta derivada de la del modelo principal. La arquitectura subyacente combina proyecciones cuantizadas a 2 bits con escalas fp16 por cada 128 columnas y rotación de Hadamard sobre una base Qwen3.8-27B con 64 capas y GDN.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 27.000 millones de parámetros en GPUs NVIDIA de consumo (RTX 3090, 4090, 5090 y RTX Pro 6000) gracias a la cuantización ternaria extrema, que reduce el peso del modelo a menos de 9 GiB. El artefacto no es compatible con NInfer estándar: requiere NInfer-all, el fork mantenido por el propio autor, que implementa el formato `t2_g128_fp16` y la atención con signos de Hadamard (`hadamard_signs`). La licencia Apache 2.0 facilitа su uso commercial y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B modificada con linealidades GDN, 64 capas, proyecciones ternarias y cuantización de Hadamard |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria a 2 bits con escala fp16 cada 128 columnas (`t2_g128_fp16`), BF16/FP32 para controles GDN/normas/convolución, Q8 para MTP y DFlash2, Q4 con Q8 fusionado para el adaptador DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (archivo único de 8,87 GiB) |
| Libreria | ninfer (requiere NInfer-all) |
| Tamano del repositorio | 9,5 GB |
| Descargas | 11.792 |
| Likes | 22 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.8-27B, con 64 capas de atención y módulos GDN (probablemente *gated delta networks* o una variante de atención lineal/gated). Las proyecciones de texto, la cabeza de salida y los embeddings de tokens emplean representación ternaria a 2 bits con una escala fp16 por cada bloque de 128 columnas, sin redondeo adicional. Cada proyección incorpora un vector de signos de Hadamard para la rotación de entrada, y el motor restaura cada fila de token recolectada con los signos del ancho oculto. Los controles GDN (`A_log`, `dt_bias`, normas y convolución) se mantienen en BF16/FP32. Se adjunta la torre de visión original de Qwen3.8-27B (vanilla) en `mmproj`.

El paquete incluye dos drafter de decodificación especulativa: (1) una cabeza MTP de ProCreations (`Ternary-Bonsai-2-27B-MTP`), que es la cabeza de Qwen3.8-27B ajustada sobre características congeladas de Bonsai 2 en formato Q8, y (2) un adaptador DFlash2 de ProCreations (`Ternary-Bonsai-2-27B-DFlash2`) entrenado contra Bonsai 2 en Q4 con proyección query/key/value fusionada en Q8. La cabeza de propuesta se copia byte a byte de las filas ternarias de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de tokens de NInfer. La plantilla de chat es `qwen3_8.jinja` fijada por NInfer. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas no especificados).
- Procesamiento de imagen y texto conjuntamente (`image-text-to-text`), gracias a la torre de visión heredada de Qwen3.8-27B.
- Generación de código y matemáticas (capacidades inferidas de la base Qwen3.8-27B, sin datos de benchmarks en la card).
- Decodificación especulativa integrada con MTP y DFlash2, con cabeza de propuesta para los 131.072 tokens más frecuentes (MTP acelera la decodificación un 4 % con la cabeza de propuesta; DFlash2 no muestra mejora medible).
- Ventana de contexto de 262.144 tokens en un único stream.
- Capacidad de imagen y texto simultáneos.
- Soporte de tool calling/function calling: no disponible explícitamente en la información proporcionada (la plantilla `qwen3_8.jinja` sugiere compatibilidad, pero no se confirma).
- Capacidad de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con hasta 262.144 tokens de contexto permiten gestionar historiales extensos y documentación de producto sin fragmentar, reduciendo pérdida de información en hilos largos.
- Análisis de imágenes y documentos en producción: la torre de visión integrada permite procesar capturas, diagramas y documentos en el mismo flujo que el texto, sin un servicio de visión separado.
- Generación asistida de código en pipelines CI/CD: el modelo puede generar y revisar código; la decodificación especulativa (MTP con mejora del 4 %) reduce la latencia en entornos donde la latencia importa.
- Investigación sobre cuantización ternary: el paquete expone un modelo de 27B en menos de 9 GiB, útil para estudiar el impacto de la cuantización ternaria con rotación de Hadamard frente a pesos fp16/BF16.
- Asistentes locales en estaciones de trabajo con GPUs de consumo: al caber en RTX 3090/4090/5090 con 24 GB, permite desplegar un 27B local para tareas de resumen, redacción técnica y extracción estructurada sin depender de la nube.
- Razonamiento largo con contexto extendido: la ventana de 262.144 tokens permite tareas de análisis de repositorios completos, transcripciones extensas o libros, manteniendo coherencia global.
- Evaluación de motores de inferencia alternativos: NInfer-all frente a NInfer estándar; este artefacto sirve como banco de pruebas para medir `t2_g128_fp16` y `hadamard_signs` sobre GPUs desde Pascal hasta Blackwell.
- Generación multimodal con imagen y texto: descripciones técnicas de imágenes, OCR-assisted QA, o evaluación de interfaces de usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8,87 GiB para los pesos en `.ninfer` v3 (tamaño del archivo único), más overhead de activaciones y KV cache; con contexto de 262.144 tokens, el KV cache puede dominar el consumo y requiere planificación.
- GPUs objetivo declaradas: RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 5090 (32 GB), RTX Pro 6000 (Blackwell, 96 GB).
- Compatibilidad NVIDIA: desde Pascal hasta Blackwell, según la card; el motor NInfer-all soporta ambos rangos (Docker con CUDA 12.9 para Pascal/Volta y CUDA 13.4 para el resto).
- Caber en GPU de consumo: sí, en RTX 3090, 4090, 5090 y RTX Pro 6000; en GPUs con menos de ~12 GB no hay margen garantizado para activaciones y KV cache.
- Perfil de ruta de dispositivo: cada tarjeta ejecuta el perfil de ruta incorporado en el artefacto; todos los perfiles de la revisión `2172a598` (septiembre 2026) funcionan.
- Opciones de despliegue: NInfer-all (fork de `iamwavecut`), imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal/Volta). NInfer estándar no soporta este archivo.
- Latencia y throughput: no disponible en cifras absolutas; el único dato es la mejora de decodificación del 4 % con la cabeza de propuesta para MTP (DFlash2 sin mejora medible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad / motor |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer-all (este) | 27B | 262.144 tokens | Ternaria 2 bits + escalas fp16, `.ninfer` v3, 8,87 GiB | Apache 2.0 | Solo NInfer-all (fork WaveCut) |
| PrismML Ternary Bonsai 2 27B (GGUF) | 27B | no disponible en esta ficha | Ternaria (GGUF), con torre de visión `mmproj` | según repo `prism-ml` (no disponible en la info) | llama.cpp/GGUF (base del artefacto) |
| ProCreations Ternary Bonsai 2 27B MTP | 27B + cabeza MTP | no disponible | MTP en Q8 (componente de este paquete) | según repo | Componente de inferencia, no modelo completo |
| ProCreations Ternary Bonsai 2 27B DFlash2 | 27B + adaptador DFlash2 | no disponible | DFlash2 Q4 + Q8 fusionado | según repo | Componente de inferencia, no modelo completo |

La comparativa de rendimiento (MLU, HumanEval, GSM8K, etc.) no está disponible en la información proporcionada; los repositorios base no exponen cifras aquí.

## Limitaciones y advertencias

- Requiere NInfer-all: NInfer estándar rechaza el archivo (`t2_g128_fp16` y `hadamard_signs` solo existen en el fork de `iamwavecut`). Instalar el fork es obligatorio.
- Licencia Apache 2.0: aunque permite uso comercial, existen patentes (marcas, modelo base Qwen3.8-27B) y componentes de terceros; la card incluye un `NOTICE` que debe revisarse.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; la cuantización ternaria a 2 bits introduce un error de representación que debe validarse en la tarea concreta.
- Sesgos: al no indicarse composición del dataset ni idiomas soportados, no se puede cuantificar el sesgo lingüístico ni cultural; se desaconseja el uso en idiomas no verificados.
- Longitud de contexto: los 262.144 tokens son nominales; el consumo de KV cache puede exceder la VRAM en GPUs de 24 GB con entradas muy largas, por lo que hay que dimensionar el contexto efectivo.
- Sesgo del motor: el rendimiento depende del perfil de ruta de cada GPU; los resultados no son transferibles entre arquitecturas.
- Cabeza de propuesta limitada a 131.072 tokens; con `--full-draft-head` se usa la cabeza completa, a costa de memoria/velocidad.
- Mantenimiento: el autor del fork solicita patrocinio (varios cientos de dólares al mes en rentals de GPU) y declara que no podrá mantener el ritmo indefinidamente, lo que introduce riesgo de continuidad.
- Idiomas no declarados: la card no especifica idiomas soportados; cualquier afirmación de multilingüismo es una inferencia no verificada.
- Tool calling/agentes: no están documentados en la card; no asumir su disponibilidad sin prueba empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Modelo base PrismML (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- Motores:
  - NInfer (original): https://github.com/Neroued/ninfer
  - NInfer-all (fork usado): https://github.com/iamwavecut/ninfer-all
  - Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
  - Commit de la revisión medidas (`2172a598`): https://github.com/iamwavecut/ninfer-all/commit/2172a598
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal/Volta)
- Contacto y patrocinio del autor: https://selit.ski/#contact
- Nota: no se han encontrado en la información proporcionada papers, blogs ni demos adicionales del modelo base.
