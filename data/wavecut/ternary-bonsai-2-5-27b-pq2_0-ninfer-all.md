# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all

## Resumen

Ternary Bonsai 2.5 27B PQ2_0 NInfer-all es un artefacto de inferencia publicado por WaveCut (usuario iamwavecut) que empaqueta el modelo Ternary Bonsai 2.5 27B de PrismML en formato `.ninfer` v3, cuantizado en ternario con 2,125 bits por peso (PQ2_0). El modelo base es una variante ternaria de Qwen3.8-27B, con torre de visión, cabeza MTP (multi-token prediction) y ventana de contexto de 262.144 tokens. El artefacto está pensado exclusivamente para NInfer-all, un fork de NInfer mantenido por el autor, que añade soporte para `t2_g128_fp16` y vectores de signos Hadamard que las builds oficiales de NInfer rechazan.

La relevancia de esta ficha reside en que demuestra una ruta de despliegue multimodal (image-text-to-text) de un modelo de 27B en tarjetas de consumo como RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000, gracias a la cuantización ternaria extrema (2,125 bits/peso) y a la decodificación especulativa mediante MTP. El repositorio ocupa 7,9 GB y el archivo `.ninfer` concreto mide 7.916.473.344 bytes (7,37 GiB). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (gated delta network) y atención, 64 capas; cabeza MTP de una capa; torre de visión Qwen3.8-27B |
| Parametros totales | 27B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario PQ2_0 (2,125 bits/peso) con escalas binary16 por grupo de 128; MTP en Q4_0; torre de visión Q4/Q5/Q6/Q8; controles GDN en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (7,37 GiB), derivado de GGUF; no compatible con llama.cpp ni con NInfer upstream |

## Arquitectura y entrenamiento

El modelo base, Ternary Bonsai 2.5 27B de PrismML, es una variante ternaria de Qwen3.8-27B con 64 capas de proyecciones de texto cuantizadas en ternario PQ2_0 (códigos ternarios con escalas binary16 por cada grupo de 128 pesos) y rotación Hadamard aplicada a las proyecciones, de modo que cada proyección lleva un vector de signos asociado a su anchura de entrada. Los controles GDN (`A_log`, `dt_bias`, normas, convolución) se conservan en BF16 y FP32 para no degradar la dinámica de las capas recurrentes. La cabeza MTP procede de un ajuste fino de PrismML sobre la cabeza de Bonsai 2 y se almacena en bloques Q4_0 copiados byte a byte del GGUF `-mtp`. La torre de visión es la de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. La cabeza de propuesta (proposal head) reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza, y se usa para el borrador MTP salvo que se pase `--full-draft-head`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable del artefacto es la combinación de cuantización ternaria con rotación Hadamard y decodificación especulativa mediante MTP, que según el autor hace que PQ2_0 sea más rápido con MTP, con varias peticiones simultáneas y en prompts, mientras que la variante PTQ1_0 decodifica más rápido una sola petición sin drafter en todas las tarjetas medidas y deja más margen para ventanas más largas.

## Capacidades

- Generación de texto y razonamiento en un modelo de 27B con 64 capas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión de Qwen3.8-27B.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Decodificación especulativa con cabeza MTP de una capa en Q4_0, que acelera la generación con múltiples peticiones y en prompts.
- Plantilla de chat `qwen3_8.jinja` fijada por NInfer (el release original incluye la plantilla de Qwen3.8-27B).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, facturas, fotos de producto) gracias a la torre de visión y a los 262.144 tokens de contexto, manteniendo el historial completo sin truncar.
- Análisis de documentos largos con imágenes: informes escaneados, contratos con anexos gráficos o manuales técnicos de cientos de páginas caben en la ventana de contexto y se procesan en una sola pasada.
- Despliegue en estación de trabajo con GPU de consumo: al ocupar 7,37 GiB en disco y usar cuantización ternaria de 2,125 bits/peso, el modelo cabe en RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000, lo que permite prototipar un modelo de 27B multimodal sin infraestructura de centro de datos.
- Servicio de inferencia con varias peticiones concurrentes: la cabeza MTP y la variante PQ2_0 están optimizadas para cargas con múltiples solicitudes simultáneas, por lo que es adecuado para un servidor pequeño que atienda a varios usuarios a la vez.
- Generación de descripciones y etiquetado de imágenes a escala: el pipeline image-text-to-text permite clasificar, describir o extraer información de lotes de imágenes en un flujo automatizado.
- Evaluación e investigación de cuantización ternaria: el artefacto sirve como banco de pruebas para medir la pérdida de calidad de PQ2_0 frente a PTQ1_0 y frente al modelo Qwen3.8-27B original en tareas de visión y texto.
- Asistente local con contexto largo para desarrollo: con 262.144 tokens se puede cargar un repositorio o una base de documentación completa y consultarla con preguntas en lenguaje natural, siempre que se acepte la dependencia de NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `.ninfer` ocupa 7,37 GiB, por lo que la VRAM mínima ronda los 8 GB para los pesos; hay que añadir la caché KV para 262.144 tokens, que no está cuantificada en la información disponible y crecerá de forma proporcional a la longitud de contexto usada.
- GPU recomendadas por el autor (etiquetas del repositorio): RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000.
- Cabe en GPU de consumo: sí, en las tarjetas citadas; no se mencionan otras.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds oficiales de NInfer rechazan el archivo porque `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en ese fork. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Requisitos de entorno: driver NVIDIA de la rama CUDA 13, versión 580 o superior, según la sección de ejecución de la model card.
- Latencia y throughput estimados: no disponible. El autor indica cualitativamente que PQ2_0 es más rápido con MTP, con varias peticiones a la vez y en prompts, y que PTQ1_0 decodifica más rápido una sola petición sin drafter en todas las tarjetas medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (NInfer-all) | 27B | 262.144 | Ternario 2,125 bits/peso | Apache 2.0 | Solo NInfer-all |
| Ternary Bonsai 2.5 27B PTQ1_0 (NInfer-all) | 27B | 262.144 | Ternario PTQ1_0 | Apache 2.0 | Solo NInfer-all; decodificación de una petición más rápida sin drafter y más margen para ventanas largas |
| PrismML Ternary Bonsai 2.5 27B GGUF | 27B | no disponible | GGUF ternario | no disponible | GGUF estándar, base de este artefacto |
| Qwen3.8-27B | 27B | no disponible | BF16/FP16 y Q4/Q5/Q6/Q8 | no disponible | Checkpoint original del que derivan el modelo y la torre de visión |

## Limitaciones y advertencias

- Dependencia crítica de un fork: el artefacto solo funciona con NInfer-all; las builds oficiales de NInfer lo rechazan. Esto implica un riesgo de mantenimiento si el fork deja de actualizarse o cambia de formato.
- Requisito de driver: se necesita un driver NVIDIA de la rama CUDA 13 (580 o superior), lo que excluye entornos con drivers más antiguos.
- Cuantización extrema: con 2,125 bits por peso es esperable cierta degradación de calidad frente al modelo Qwen3.8-27B original; no se han publicado benchmarks que la cuantifiquen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplican los riesgos habituales de un modelo de 27B cuantizado en ternario.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe más allá de lo que herede de Qwen3.8-27B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la torre de visión provienen de Qwen3.8-27B, cuyas condiciones no se detallan en la información disponible y conviene verificar antes de producción.
- Cabeza de propuesta reducida: por defecto el borrador MTP usa solo las filas de los 131.072 tokens más frecuentes; si se necesita el vocabulario completo hay que pasar `--full-draft-head`.
- Sin adaptador DFlash2: Bonsai 2.5 no dispone de adaptador DFlash2, por lo que no se puede usar esa vía de aceleración.
- Proyecto con financiación precaria: el autor solicita patrocinadores para costear las GPU de desarrollo, lo que supone un riesgo de continuidad del proyecto.
- Caché KV para 262.144 tokens: no se documenta su tamaño ni su cuantización, por lo que el uso real de VRAM con contextos muy largos puede superar ampliamente los 8 GB de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Variante PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Contacto del autor: https://selit.ski/#contact
