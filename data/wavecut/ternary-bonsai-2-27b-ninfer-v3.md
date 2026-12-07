# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia empaquetado por WaveCut para el motor NInfer, derivado del modelo Ternary Bonsai 2 27B de PrismML. No se trata de un entrenamiento nuevo, sino de una conversión y fusión de pesos que adapta el modelo ternario original al formato propietario `.ninfer`, añadiendo componentes de decodificación especulativa (MTP y DFlash2) y una torre de visión. El resultado es un único archivo de 8,87 GiB que sirve un modelo de 27B con ventana de contexto de 262.144 tokens sobre GPUs de consumo y profesionales.

La relevancia del artefacto está en su propuesta de eficiencia: los pesos de las proyecciones de texto se almacenan en formato ternario (`t2_g128_fp16`, códigos de 2 bits con una escala fp16 por cada 128 columnas) y rotados con Hadamard, lo que reduce drásticamente el peso en memoria frente a un modelo de 27B en BF16. Sin embargo, el artefacto depende de una rama específica del motor (`iamwavecut/ninfer-all`, rama `master`), y las compilaciones estándar de NInfer rechazan el archivo porque los tipos `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en esa línea de desarrollo.

El modelo es multimodal (pipeline `image-text-to-text`), con licencia Apache 2.0, y está orientado a despliegue en RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell. La información disponible no detalla el número de parámetros activos ni la composición del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (gated delta network), basado en Qwen3.8-27B; proyecciones de texto en ternario con rotación Hadamard |
| Parametros totales | 27B (según denominación del modelo base); no disponible el desglose exacto |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario `t2_g128_fp16` (2 bits + escala fp16 por 128 columnas) en proyecciones de texto, cabeza de salida y embeddings; BF16/FP32 en controles GDN, normas, convolución, `A_log` y `dt_bias`; Q8 en cabeza MTP y proyección QKV de DFlash2; Q4 en adaptador DFlash2; KV cache en `rk8v4`; estado GDN en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (archivo único de 9.520.051.456 bytes, 8,87 GiB) |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2 27B de PrismML, construido sobre Qwen3.8-27B con proyecciones de texto ternarias. El artefacto NInfer v3 importa esas filas ternarias sin redondeo (códigos de 2 bits, una escala fp16 por cada 128 columnas) y las rota con Hadamard; cada proyección lleva el vector de signos de su ancho de entrada, y el motor restaura cada fila de token recolectada con los signos del ancho oculto. Los controles GDN (`A/B`), normas, convolución, `A_log` y `dt_bias` se conservan en BF16/FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` derivado de `-exp(A_log)`).

Sobre esa base se fusionan tres componentes adicionales. La cabeza MTP proviene de `ProCreations/Ternary-Bonsai-2-27B-MTP`: es la cabeza de Qwen3.8-27B afinada sobre las características congeladas de Bonsai 2, en Q8. El adaptador DFlash2 proviene de `ProCreations/Ternary-Bonsai-2-27B-DFlash2`, entrenado por z-lab contra Bonsai 2, en Q4 con su proyección QKV fusionada en Q8. La cabeza de propuesta reutiliza las filas ternarias de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, copiadas byte a byte con la rotación de la cabeza. La torre de visión es la de Qwen3.8-27B sin modificar. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento sobre una ventana de contexto de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión de Qwen3.8-27B.
- Decodificación especulativa con dos drafters: MTP (4% más rápida con `--lm-head-draft`, misma tasa de aceptación) y DFlash2 (sin ganancia medible con esa bandera, por lo que sus perfiles la dejan desactivada).
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`.
- Soporte de plantilla de chat fijada `qwen3_8.jinja`.
- Adaptador de bucle opcional (`WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3`, release 2026-11-30.2 o posterior) que ejecuta las capas 24-39 tres veces por token.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada sin fragmentación, lo que resulta adecuado para tareas de resumen y extracción sobre corpus extensos.
- Análisis de documentación técnica con imágenes: al combinar torre de visión y contexto largo, permite consultar diagramas de arquitectura, capturas de interfaz o tablas escaneadas junto al texto que las referencia.
- Asistencia conversacional multi-turno: el servidor expone endpoints compatibles con OpenAI y Anthropic, de modo que se integra directamente en aplicaciones existentes sin adaptar el cliente.
- Despliegue en estación de trabajo con GPU de consumo: el archivo de 8,87 GiB y el perfil de dispositivo integrado permiten servir el modelo en RTX 3090, 4090 o 5090, útil para prototipado local y entornos de investigación con presupuesto de hardware limitado.
- Generación asistida con decodificación especulativa: en respuestas cortas, siete drafts resultan más rápidos; tras documentos largos, el óptimo se sitúa entre tres y siete, lo que permite ajustar la latencia según el patrón de carga.
- Evaluación de técnicas de cuantización extrema: el artefacto sirve como banco de pruebas reproducible para medir el impacto del ternario con rotación Hadamard frente a BF16 en tareas de razonamiento y visión.
- Investigación sobre adaptadores de bucle: la integración del adaptador de Jason Titus permite experimentar con reutilización de capas (24-39 tres veces por token) sobre un modelo ya servido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas relativas de decodificación especulativa: MTP decodifica un 4% más rápido con `--lm-head-draft` manteniendo la misma tasa de aceptación de drafts, mientras que DFlash2 no muestra ganancia medible con esa bandera.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 8,87 GiB; a ello hay que sumar la caché KV (`rk8v4`) y el estado GDN en fp16, cuyo consumo escala con la ventana de contexto configurada. Para 262.144 tokens de contexto no se dispone de cifra exacta en la información proporcionada.
- GPU soportadas explícitamente: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en las RTX 3090, 4090 y 5090 según los perfiles de dispositivo integrados en el artefacto.
- Arquitecturas CUDA de compilación: `86`, `89` o `120a`; esta última requiere CUDA 13.1 o superior.
- Driver NVIDIA: rama CUDA 13, versión 580 o superior, con NVIDIA Container Toolkit para el despliegue en Docker.
- Opciones de despliegue: motor NInfer (rama `master` de `iamwavecut/ninfer-all`), mediante binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles; solo se documenta la mejora relativa del 4% con MTP y `--lm-head-draft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer v3 (este) | 27B | 262.144 | Ternario + Q4/Q8 parcial | Apache 2.0 | Requiere rama `master` de ninfer-all |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF ternario | no disponible | Motor llama.cpp/NInfer estándar |
| ProCreations/Ternary-Bonsai-2-27B-MTP | 27B | no disponible | Q8 en cabeza MTP | no disponible | Componente de este artefacto |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | 27B | no disponible | Q4 + Q8 en QKV | no disponible | Componente de este artefacto |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Dependencia de una rama no estándar: el archivo solo es aceptado por la rama `master` de `iamwavecut/ninfer-all`; las compilaciones estándar de NInfer lo rechazan por los tipos `t2_g128_fp16` y `hadamard_signs`.
- El artefacto está fijado a un commit concreto (`2172a598`, septiembre de 2026) y a perfiles de dispositivo integrados; cambios en el motor pueden romper la compatibilidad.
- Requiere driver NVIDIA de la rama CUDA 13 (580 o superior) y, para la arquitectura `120a`, CUDA 13.1 o superior.
- El mantenimiento del proyecto depende de financiación personal del autor, que solicita patrocinadores para costear las GPU; existe riesgo de discontinuidad.
- La cuantización ternaria de las proyecciones de texto puede degradar la precisión frente al modelo en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero los componentes fusionados (MTP, DFlash2) provienen de repositorios de terceros cuya licencia no se detalla en la información disponible.
- El uso de `--lm-head-draft` carga la cabeza de propuesta en memoria adicional; solo debe activarse cuando se justifique por latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- Adaptador de bucle: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
