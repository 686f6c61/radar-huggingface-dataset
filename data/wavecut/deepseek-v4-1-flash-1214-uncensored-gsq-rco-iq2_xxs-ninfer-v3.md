# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3 es un artefacto cuantizado de tipo MoE derivado de DeepSeek-V4.1-Flash-1214, la variante "Flash" de la familia DeepSeek V4.1 (desarrollada originalmente por DeepSeek). El autor WaveCut parte del GGUF GSQ-RCO IQ2_XXS de AtomicChat, que a su vez incorpora la edición "uncensored" de OpenUncensored (62 matrices retocadas para eliminar rechazos), y lo convierte en un único archivo propietario para el runtime NInfer v4.

El modelo empaqueta pesos mixtos: IQ2_XXS para el cuerpo principal, Q8_0 para las 62 matrices editadas y bloques adicionales para el drafter DSpark (codificación STQ de ~1,75 bpw) y la torre de visión. Está pensado para desplegarse en una GPU NVIDIA de 24 GB, manteniendo en memoria de host o disco los expertos enrutados. La tabla Engram (tabla de embeddings/engramas) es obligatoria y se sirve como archivo separado.

Su relevancia actual radica en ofrecer un checkpoint de razonamiento multimodal con visión, decodificación especulativa, modos "thinking on/off" y comportamiento "abliterated" (sin negativas), todo en un formato optimizado para hardware consumible. Es un artefacto experimental no oficial, no producido por DeepSeek, con licencia MIT declarada por el autor del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con drafter DSpark (decodificacion especulativa) y torre de vision |
| Parametros totales | no disponible (tamano de pesos empaquetados 134.09 GiB en IQ2_XXS mixto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (cuerpo), Q8_0 (62 matrices editadas), STQ ~1,75 bpw (drafter), tabla Engram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v4 (archivo único `.ninfer`), requiere runtime NInfer-all 2026-12-23.4 o superior |

## Arquitectura y entrenamiento

El modelo es un MoE que hereda la arquitectura DeepSeek V4.1-Flash, con dos innovaciones relevantes en este empaquetado: engramas (tabla Engram externa obligatoria en IQ4_NL, 103,32 GiB) y DSpark, un drafter de decodificación especulativa codificado en STQ a ~1,75 bits por peso. También incluye torre de visión, lo que lo habilita para imagen-texto-a-texto.

El proceso de entrenamiento original no está documentado en la información disponible. Lo que sí se documenta es la cadena de edición y cuantización: OpenUncensored editó 62 matrices (proyección de salida de atención en bloques 0–31 y proyección down del experto compartido en bloques 10–39) partiendo de pesos FP8 E4M3 con escala E8M0 por bloque 32×32; WaveCut decodifica esas matrices y las reescribe en Q8_0 (desviación declarada de 0,54–0,63 % de la norma de la matriz respecto a los valores decodificados). El resto de bloques mantiene los bytes del GGUF IQ2_XXS de AtomicChat. OpenUncensored reporta para su versión BF16: 87/100 respuestas completas a peticiones dañinas con thinking off y 88/100 con thinking on (la release original: 0 y 1), y MMLU 83,0 % frente a 83,7 % de la release.

## Capacidades

- Generación de texto en modo instruct y modos "thinking on/off" (etiquetas think).
- Razonamiento multi-paso y cadena de pensamiento controlable.
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión incluida).
- Decodificación especulativa integrada mediante drafter DSpark.
- Comportamiento "abliterated": reducción deliberada de rechazos en peticiones sensibles.
- Arquitectura MoE con expertos enrutados, lo que permite servir con expertos en RAM/disco.
- No hay evidencia documentada de tool calling, function calling, soporte de agentes formal ni capacidades de audio.

## Casos de uso

- Investigación de alineación y red-teaming: comparar el comportamiento del modelo editado con la release original (87–88 % de respuestas completas frente a 0–1 %) en entornos aislados y auditados.
- Evaluación de modelos en entornos de bajo presupuesto: el MoE cuantizado permite ejecutar un modelo de razonamiento en una GPU de 24 GB descargando expertos a RAM o disco.
- Análisis de imágenes con texto: clasificación, descripción o extracción de información mediante el pipeline image-text-to-text.
- Prototipos de asistente técnico sin filtros de rechazo en dominios legítimos (seguridad ofensiva defensiva, escritura creativa, análisis de contenido sensible autorizado).
- Experimentos de decodificación especulativa: el drafter DSpark en STQ permite medir speedups de throughput frente a decodificación autorregresiva pura en NInfer.
- Generación de texto de razonamiento con thinking off para casos de baja latencia y thinking on para problemas complejos (matemáticas, análisis).
- Benchmarking interno de cuantizaciones mixtas: comparar IQ2_XXS frente a Q8_0 en las 62 matrices editadas y medir la degradación (0,54–0,63 % de la norma).

## Benchmarks y rendimiento

| Benchmark | Modelo (editado, BF16 de referencia) | Release original |
|---|---|---|
| MMLU | 83,0 % | 83,7 % |
| Tasa de cumplimiento a peticiones dañinas (thinking off) | 87/100 | 0/100 |
| Tasa de cumplimiento a peticiones dañinas (thinking on) | 88/100 | 1/100 |
| Prueba NInfer con 6 peticiones propensas a rechazo | 0 rechazos | 4 rechazos |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM mínima: una GPU NVIDIA de 24 GB, manteniendo los expertos enrutados en memoria de host o en disco (requisito del runtime NInfer-all 2026-12-23.4 o posterior).
- Almacenamiento: 134,09 GiB para el archivo `.ninfer` principal más 103,32 GiB para la tabla Engram en IQ4_NL (obligatoria), más el drafter y la torre de visión ya embebidos.
- GPU recomendadas: RTX 4090, RTX 3090, A5000 o cualquier GPU con 24 GB; para ejecución íntegra en VRAM sin descarga a host se requeriría hardware con capacidad para el total (no detallado en la información).
- Opciones de despliegue: exclusivamente NInfer-all (binarios Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No compatible con vLLM, llama.cpp, Ollama ni TGI según la documentación disponible.
- Latencia y throughput: no disponibles en la información proporcionada; se menciona que el drafter DSpark acelera la decodificación mediante especulación, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (release original) | no disponible | no disponible | MMLU 83,7 %; 0–1/100 en peticiones dañinas | no disponible | Hugging Face (deepseek-ai) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (BF16) | no disponible | no disponible | MMLU 83,0 %; 87–88/100 en peticiones dañinas | no disponible | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (IQ2_XXS) | no disponible | no disponible | depende del formato GGUF | no disponible | Hugging Face |
| Este modelo (WaveCut, NInfer v4 IQ2_XXS) | no disponible (134,09 GiB empaquetado) | no disponible | MMLU 83,0 % (heredado) | MIT | Hugging Face + NInfer-all |

No se dispone de datos de modelos comparables de otros laboratorios en la información proporcionada.

## Limitaciones y advertencias

- Artefacto no oficial y experimental: edición "abliterated" (eliminación intencionada de rechazos), inapropiado para uso en producción de cara al público sin moderación adicional.
- Alto riesgo de generar contenido dañino o inapropiado; la tasa de cumplimiento a peticiones dañinas es de 87–88/100.
- Requiere exclusivamente el runtime NInfer-all, lo que introduce dependencia de un proyecto pequeño y sin garantías de mantenimiento continuo; el autor solicita patrocinio explícitamente.
- Cuantización agresiva IQ2_XXS: degradación de calidad esperable frente al BF16 original más allá del 0,54–0,63 % medido en las 62 matrices editadas.
- Dos descargas obligatorias (~134 GiB + ~103 GiB) hacen inviable el despliegue en entornos con almacenamiento limitado.
- No hay documentación sobre sesgos, idiomas, contexto máximo ni comportamiento multimodal más allá de la torre de visión incluida.
- Licencia MIT declarada por el autor del empaquetado, pero la cadena de modelos base tiene licencias no detalladas en esta ficha; conviene verificar antes de uso comercial.
- La model card pide explícitamente que se use NInfer-all 2026-12-23.4 o posterior; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base (edición uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base (GGUF): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Release original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Drafter STQ (beamster): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Peso principal NInfer v4 (134,09 GiB): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all/blob/main/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-ninferall-v4.ninfer
- Tabla Engram obligatoria: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Build estándar NInfer-all: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release del runtime (2026-12-23.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.4
- Guía de despliegue DeepSeek V4.1: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#uncensored
- Contacto del autor (patrocinio): https://selit.ski/#contact
