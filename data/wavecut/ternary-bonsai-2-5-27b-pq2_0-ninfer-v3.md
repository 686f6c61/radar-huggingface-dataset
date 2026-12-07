# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PQ2_0 NInfer v3 es un artefacto de inferencia empaquetado por WaveCut a partir del modelo Ternary Bonsai 2.5 27B de PrismML, una variante ternaria del Qwen3.8-27B con pesos cuantizados a 2,125 bits por peso (formato PQ2_0). El paquete no contiene un modelo nuevo: es una conversión del GGUF ternario oficial al formato propietario `.ninfer` del motor NInfer, en su rama `ninfer-all` (master), que añade soporte para las etiquetas de escala `t2_g128_fp16` y los signos Hadamard que las compilaciones estándar de NInfer rechazan. Resuelve el problema de ejecutar un modelo de 27B con proyecciones ternarias en GPUs de consumo con un único fichero de 7,37 GiB.

El modelo base combina una torre de visión (la del Qwen3.8-27B), un tronco de 64 capas con proyecciones ternarias rotadas mediante Hadamard, controles GDN en BF16/FP32 y una cabeza MTP (multi-token prediction) afinada por PrismML a partir de la de Bonsai 2. El artefacto incluye además una cabeza de propuesta derivada de las filas de la cabeza de salida para los 131.072 tokens más frecuentes, usada para decodificación especulativa.

Es relevante porque demuestra que un modelo multimodal de 27B con ventana de 262.144 tokens puede servirse en tarjetas como RTX 3090, 4090, 5090 o RTX Pro 6000 gracias a la cuantización ternaria extrema, a costa de depender de un motor no estándar (NInfer-all) y de un formato de fichero cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con proyecciones ternarias, controles GDN (atención lineal de tipo gated delta net), torre de visión y cabeza MTP |
| Parametros totales | 27B (heredados del base Qwen3.8-27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PQ2_0 (2,125 bits por peso) en proyecciones de texto; BF16/FP32 en controles GDN, normas y sesgos; Q4_0 en la cabeza MTP; Q4/Q5/Q6/Q8 en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (un único fichero de 7.916.473.344 bytes, 7,37 GiB) |

## Arquitectura y entrenamiento

El tronco es un transformer de 64 capas con proyecciones de texto cuantizadas a códigos ternarios PQ2_0 con escalas binarias float16 por grupo de 128 pesos, importadas sin redondeo desde el GGUF de PrismML. Cada proyección se almacena rotada con Hadamard y su vector de signos asociado, que el motor restaura al reunir cada fila de token con los signos del ancho oculto. Los controles de la GDN (parámetros A/B, normas, convolución, `A_log`, `dt_bias`) se guardan en BF16 y FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` desde `-exp(A_log)`).

La cabeza MTP proviene del bloque 64 del GGUF `-mtp` de PrismML, con matrices en bloques Q4_0 copiadas byte a byte; PrismML la afinó a partir de la cabeza de Bonsai 2. La cabeza de propuesta reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza, y es la que usa el borrador MTP salvo que se pase `--full-draft-head`. La torre de visión es el `mmproj` del release (torre del Qwen3.8-27B) en formatos Q4/Q5/Q6/Q8. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con ventana de 262.144 tokens.
- Procesamiento de imagen y vídeo mediante la torre de visión del Qwen3.8-27B (pipeline `image-text-to-text`); requiere el flag `--vision` en el servidor.
- Decodificación especulativa con cabeza MTP y hasta 3 tokens de borrador (`--spec mtp --draft-tokens 3`).
- Servidor compatible con las APIs de OpenAI y Anthropic en `/v1`, lo que habilita tool calling y function calling a través de la capa de servidor.
- Soporte de adaptadores de bucle (`--loop-adapter`) para repetir las capas 24-39 tres veces por token, aumentando el cómputo efectivo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no confirmado en la información disponible; la plantilla de chat es `qwen3_8.jinja`, la del Qwen3.8-27B.

## Casos de uso

- Asistente documental de contexto largo: con 262.144 tokens de ventana puede ingerir contratos, informes o bases de código completas en una sola petición y responder preguntas sobre ellos sin recuperación externa.
- Análisis de imágenes y vídeo en local: la torre de visión integrada permite describir capturas, extraer texto de documentos escaneados o resumir fotogramas en un flujo `image-text-to-text` sobre una única GPU de consumo.
- Atención al cliente automatizada: el servidor expone endpoints compatibles con OpenAI y Anthropic, de modo que se integra en pilas existentes y mantiene conversaciones multi-turno con historial largo.
- Generación de código en producción: al servir API compatible con OpenAI, puede conectarse a pipelines de CI/CD y a herramientas de agente que requieran function calling, con la ventaja de correr en una RTX 4090 o 5090.
- Investigación sobre cuantización extrema: sirve como banco de pruebas para medir la degradación de un modelo de 27B a 2,125 bits por peso frente al original en BF16, comparando PQ2_0 con PTQ1_0.
- Despliegue en estaciones de trabajo con RTX Pro 6000: el fichero de 7,37 GiB deja margen para caché KV grande (`--kv-capacity 262144`, `--kv-dtype rk8v4`) y estado GDN en FP16 en entornos de un solo nodo.
- Prototipado de decodificación especulativa: la cabeza de propuesta y la MTP permiten evaluar ganancias de throughput con y sin borrador (`--spec mtp` frente a decodificación sin drafter).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica comparaciones cualitativas entre las variantes PQ2_0 y PTQ1_0: PQ2_0 es más rápida con MTP, con varias peticiones simultáneas y en el procesamiento de prompts, mientras que PTQ1_0 decodifica una sola petición más rápido sin drafter en todas las tarjetas medidas y deja más espacio para ventanas largas. No se aportan cifras de tokens por segundo ni latencias.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 7,37 GiB; a ello se suma la caché KV (`--kv-dtype rk8v4`), el estado GDN en FP16 (`--gdn-state-fp16`) y, si se activa, la torre de visión. El consumo total no está cuantificado en la información disponible.
- GPUs mencionadas explícitamente por el autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: sí, según los tags y la model card, en las tarjetas anteriores; se requiere driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker.
- Opciones de despliegue: motor NInfer en su rama `ninfer-all` (master), mediante binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan este fichero. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles; la model card solo afirma que PQ2_0 es más rápida que PTQ1_0 con MTP, concurrencia y prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (este artefacto) | 27B | 262.144 | 2,125 bits/peso | Apache 2.0 | `.ninfer`, NInfer-all |
| Ternary Bonsai 2.5 27B PTQ1_0 (NInfer v3) | 27B | 262.144 | ternario PTQ1_0 | Apache 2.0 | `.ninfer`, NInfer-all |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | 262.144 | ternario PQ2_0 / PTQ1_0 | Apache 2.0 | GGUF, llama.cpp |
| Qwen3.8-27B (modelo de origen) | 27B | 262.144 | BF16 y cuantizaciones estándar | no disponible | safetensors / GGUF |

La comparación con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor no estándar: el fichero solo lo carga la rama `ninfer-all` de NInfer; las compilaciones estándar fallan por las etiquetas `t2_g128_fp16` y `hadamard_signs`. Esto limita la portabilidad y ata el despliegue al mantenimiento de un proyecto personal.
- Formato cerrado: no es convertible a GGUF, safetensors ni otros formatos con las herramientas indicadas, lo que complica la auditoría y la migración.
- Cuantización a 2,125 bits por peso: es esperable una degradación de calidad frente al modelo en BF16, aunque la model card no publica métricas que la cuantifiquen.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a los modelos generativos de este tamaño.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no se especifica la cobertura lingüística; no debe asumirse un rendimiento multilingüe sin verificación.
- La torre de visión requiere el flag `--vision`; con `--vision-residency overlay` la torre reside en memoria de host fijada y toma memoria de dispositivo por cada codificación, lo que puede degradar la latencia.
- El adaptador de bucle requiere la versión 2026-11-30.2 o superior del motor; versiones anteriores no lo cargan.
- Bonsai 2.5 no tiene adaptador DFlash2, según la model card.
- Licencia Apache 2.0: permite uso comercial, pero el autor del artefacto solicita patrocinio para costear las GPUs; no hay restricción legal adicional indicada.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Variante PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Instrucciones Docker: https://github.com/iamwavecut/ninfer-all#docker
- Instrucciones de compilación: https://github.com/iamwavecut/ninfer-all#building
- Documentación del adaptador de bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Adaptador de bucle: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
