# WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Artefacto de inferencia en formato `.ninfer` (v3) del modelo Qwen3.8-27B, preparado por el usuario WaveCut a partir del GGUF cuantizado IQ3_S de ISTA-DASLab (Qwen3.8-27B-GSQ-RCO-GGUF) y del adaptador DFlash2 de z-lab. El modelo base es un Qwen3.8-27B de 64 capas con mezcla de bloques transformer y capas GDN (gated delta network), orientado a tareas de imagen-texto-a-texto, con cabecera MTP (multi-token prediction) y torre de visión. La cuantización mixta GSQ-RCO promedia 3,5 bits por peso, lo que permite ejecutar un modelo de 27B en GPUs de consumo como RTX 3090, RTX 4090 o RTX 5090.

La relevancia de este artefacto es que empaqueta en un único fichero de 13,99 GiB el modelo de texto cuantizado, la torre de visión en BF16, la cabecera MTP en Q6_K, el adaptador de borrador DFlash2 en Q8 y una cabecera de propuesta para decodificación especulativa. La conversión preserva los bloques ggml originales byte a byte (sin recuantizar) y el motor los multiplica en su sitio. El artefacto está creado y probado exclusivamente para **NInfer-all**, el fork de WaveCut de NInfer; las builds upstream de NInfer rechazan este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + GDN (gated delta network), 64 capas, con cabecera MTP y torre de visión |
| Parametros totales | 27B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 176.128 tokens (valor de `--max-context` y `--kv-capacity` en el ejemplo de ejecución) |
| Tipos de cuantizacion | Mixta: IQ3_S, IQ3_XXS, IQ4_XS, Q4_K, IQ2_S, Q2_K, IQ2_XS, IQ2_XXS, IQ1_M (media 3,5 bits/peso); Q6_K en cabecera MTP; Q8 en adaptador DFlash2; BF16/FP32 en controles GDN y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (un único fichero de 15.017.456.896 bytes / 13,99 GiB); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B combina 64 capas transformer con capas GDN (gated delta network), un mecanismo de atención lineal recurrente. Los controles GDN (A/B, normas, convolución, `A_log`, `dt_bias`) se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp: cabeceras de valor agrupadas, `w` en lugar de `1 + w` y `A_log` derivado de `-exp(A_log)`. La proyección de salida GDN conserva el orden de columnas almacenado y lee su entrada mediante una permutación registrada en el artefacto.

El artefacto integra además tres componentes adicionales: una cabecera MTP en Q6_K para predicción multi-token, un adaptador DFlash2 (Q8) de z-lab/Qwen3.8-27B-DFlash2 para decodificación especulativa con borrador, y una cabecera de propuesta que reutiliza las filas Q4_K de la cabecera de salida para los 131.072 tokens más frecuentes del ranking de tokens de NInfer. La torre de visión usa el proyector BF16 de la release oficial, con cuantización por grupos Q4/Q5/Q6/Q8. La plantilla de chat es `qwen3_8.jinja`, fijada por NInfer. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en modalidad imagen-texto-a-texto (pipeline `image-text-to-text`), con torre de visión integrada.
- Razonamiento multi-paso y decodificación especulativa mediante MTP y borrador DFlash2.
- Contexto largo de hasta 176.128 tokens con KV cache en `rk8v4` y estado GDN en FP16.
- Soporte de plantilla de chat estilo Qwen3.8 con etiquetas think para modo de razonamiento.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío en la información).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- **Asistente multimodal de escritorio**: ejecutar el modelo en una RTX 4090 o RTX 5090 con el contenedor de NInfer-all para procesar capturas de pantalla, diagramas y texto en una única sesión, aprovechando la torre de visión BF16 y el contexto de 176k tokens.
- **Análisis de documentos largos con imágenes**: extraer información de PDFs con tablas y figuras usando el contexto extendido y el modo de razonamiento, útil para revisión técnica o auditoría documental.
- **Generación de código asistida con borrador especulativo**: desplegar con `--spec mtp --draft-tokens 3` para reducir la latencia de generación en entornos de autocompletado de código en IDE, siempre que el hardware sea una de las GPUs soportadas.
- **Agente de investigación multi-turno**: mantener conversaciones largas con memoria de contexto amplia en tareas de búsqueda y síntesis, usando el estado GDN en FP16 para estabilidad numérica en secuencias extensas.
- **Prototipado de pipelines de visión-lenguaje**: servir el modelo con `--model-id qwen3.8-27b` en un endpoint HTTP local para evaluar tareas de captioning, VQA o descripción de diagramas antes de invertir en infraestructura mayor.
- **Evaluación de cuantización mixta en producción**: comparar el rendimiento de IQ3_S/IQ4_XS/Q4_K en tareas reales sobre RTX 3090 para decidir el compromiso calidad-memoria antes de desplegar el GGUF completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB para el fichero completo; 10,95 GiB de pesos de texto residentes sin visión ni borradores. Con torre de visión y adaptador DFlash2 cargados, se aproxima al tamaño total del fichero.
- GPUs objetivo declaradas: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en RTX 3090/4090/5090 (24-32 GB de VRAM), con margen para KV cache en `rk8v4` y estado GDN en FP16.
- Opciones de despliegue: exclusivamente NInfer-all (fork de WaveCut), vía binarios de releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Requiere driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit. Las builds upstream de NInfer rechazan este fichero.
- Latencia y throughput: no disponibles. El ejemplo de ejecución usa `--spec mtp --draft-tokens 3` para decodificación especulativa en un único stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B GSQ-RCO IQ3_S (NInfer-all) | 27B | 176.128 tokens | Apache 2.0 | `.ninfer` v3, solo NInfer-all |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B | no disponible | Apache 2.0 | GGUF, ecosistema llama.cpp |
| z-lab/Qwen3.8-27B-DFlash2 | 27B | no disponible | no disponible | adaptador de borrador DFlash2 |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el artefacto solo funciona con NInfer-all (fork de WaveCut) desde el commit `8706bfc0`; las builds upstream de NInfer lo rechazan. Esto limita la portabilidad frente a un GGUF estándar.
- **Cuantización agresiva**: media de 3,5 bits por peso con bloques IQ1_M, IQ2_XXS e IQ2_XS en algunos tensores; es esperable degradación de calidad frente a cuantizaciones de 4-5 bits, aunque no se han publicado mediciones.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y los artefactos derivados pueden tener términos adicionales no detallados en la información.
- **Idiomas**: el campo de idiomas está vacío; no se garantiza cobertura multilingüe más allá de la del modelo base.
- **Riesgo de alucinación**: no cuantificado en la información disponible; como todo modelo generativo de 27B cuantizado, requiere validación en producción.
- **Dependencia de hardware específico**: requiere driver CUDA 13 (580+) y GPUs NVIDIA de la lista soportada; no hay soporte para CPU ni para GPUs fuera de esa lista.
- **Estado del proyecto**: la model card indica que el autor busca patrocinadores para mantener los alquileres de GPU de NInfer-all, lo que supone un riesgo de continuidad para despliegues a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Adaptador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de compatibilidad: https://github.com/iamwavecut/ninfer-all/commit/8706bfc078bc35bd571494f9904217e9fbe11c41
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649
