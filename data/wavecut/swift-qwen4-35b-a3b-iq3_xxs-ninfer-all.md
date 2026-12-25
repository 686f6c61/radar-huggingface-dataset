# WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all

## Resumen

Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all es una conversión cuantizada a formato NInfer v3 del modelo Swift-Qwen4-35B-A3B de UkisAI, un fine-tune de Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) orientado a reducir el número de tokens de razonamiento. La conversión la publica WaveCut en Hugging Face y está pensada para ejecutarse exclusivamente con el motor de inferencia NInfer-all, que requiere soporte para Qwen4.

El artefacto empaqueta en un único archivo de 17,04 GiB el tokenizador, la plantilla de chat, el codificador de visión, el bloque MTP (multi-token prediction) y la cabeza de propuestas, además de los pesos del modelo en una mezcla de cuantizaciones IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q6_K, Q8_0 y BF16. Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en hardware con VRAM muy limitada mediante residencia selectiva de expertos en RAM o disco.

Al tratarse de una cuantización derivada de Qwen4-35B-A3B vía el fine-tune de UkisAI, hereda la arquitectura híbrida MoE con atención dispersa y Gated DeltaNet, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 256 expertos enrutados + 1 compartido por capa (8 activos por token), atención dispersa (10 capas) y Gated DeltaNet (30 capas) |
| Parámetros totales | 35B (A3B) |
| Parámetros activos | 3B |
| Longitud de contexto | Hasta 32.768 tokens configurado con `ninfer-serve --max-context 32768`; el ejemplo rápido usa 4.096 |
| Tipos de cuantización | IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q6_K, Q8_0, BF16 en una mezcla por componente (formato propietario NInfer v3) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer-all v3); el repo GGUF base de UkisAI está en GGUF |

Detalle de la mezcla de cuantización según la model card:

| Componente | Formato |
|---|---|
| Proyecciones gate/up de expertos enrutados | IQ3_XXS (24 capas), IQ3_S (8), IQ4_XS (8) |
| Proyecciones down de expertos enrutados | IQ3_S (24), IQ4_XS (8), Q4_K (8) |
| Expertos compartidos y hyper-connections de texto | Q8_0 |
| Atención dispersa (10 capas) | Q8_0 proyecciones, indexador BF16 |
| Gated DeltaNet (30 capas) | Q6_K en query/key/value/gate, Q8_0 en salida y control |
| Embeddings y cabeza de salida | IQ4_NL y Q6_K |
| Visión | `mmproj-BF16.gguf` de UkisAI |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos por token. Cada token activa 8 de los 256 expertos enrutados más 1 experto compartido por capa. La arquitectura combina 10 capas de atención dispersa con indexador BF16 y 30 capas de Gated DeltaNet (una atención lineal recurrente), lo cual da un híbrido entre atención clásica y SSM que reduce el coste computacional para contextos largos.

UkisAI ajustó el Qwen4-35B-A3B original específicamente para usar menos tokens de razonamiento, etiqueta `efficient-thinking`. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO a este fine-tune.

La conversión a NInfer v3 preserva los bloques GGUF originales de los expertos enrutados y añade un bloque MTP para decodificación especulativa de una sola petición, además de la cabeza de propuestas. Requiere una tabla de n-gram accesoria (BF16 de 38,15 GiB, Q8_0 de 20,27 GiB o IQ4_NL de 10,73 GiB) cuyas filas se leen de disco bajo demanda. Existe un modo de residencia de expertos configurable: GPU (por defecto), RAM fijada (`--expert-residency host`) o disco (`--expert-residency disk`).

## Capacidades

- Generación de texto y razonamiento con modo "no-thinking" disponible (`--no-thinking`).
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`, codificador de visión incluido).
- Decodificación especulativa mediante bloque MTP y cabeza de propuestas en peticiones individuales.
- Gestión de contexto largo hasta 32.768 tokens.
- Capacidades de razonamiento de Qwen4-35B-A3B (matemáticas, código, agentes) heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card; heredado de Qwen4 si el template lo incluye.
- Capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Inferencia multimodal en hardware limitado: el modelo ocupa 17,04 GiB en disco y, con `--expert-residency host` o `disk`, puede ejecutar un MoE de 35B con 3B activos en GPUs con 8-16 GB de VRAM.
- Servicio de chat con visión: `ninfer-serve --vision --max-context 32768` expone un endpoint compatible con la pipeline image-text-to-text para conversaciones multi-turno con imágenes.
- Razonamiento con bajo consumo de tokens: el fine-tune de UkisAI reduce los tokens de razonamiento, lo que rebaja coste por consulta en pipelines automatizados.
- Decodificación especulativa de baja latencia: el bloque MTP integrado acelera un único flujo de peticiones sin configuración adicional.
- Evaluación y benchmarking de motores de inferencia especializados: útil para caracterizar el throughput de NInfer-all frente a llama.cpp, vLLM o TGI con un MoE híbrido multimodal.
- Investigación en arquitecturas híbridas (atención dispersa + Gated DeltaNet): sirve como caso de estudio reproducible de cuantización mixta agresiva (IQ3_XXS con componentes Q8_0 y BF16) sobre MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Archivo de modelo: 17,04 GiB en disco (`Swift-Qwen4-35B-A3B-IQ3_XXS-ninferall-v3.ninfer`).
- Tabla de n-gram obligatoria: BF16 (38,15 GiB), Q8_0 (20,27 GiB) o IQ4_NL (10,73 GiB). Las filas se leen de disco bajo demanda, no ocupan VRAM por defecto.
- VRAM mínima con todos los expertos en GPU: aproximadamente 17-18 GiB más contexto y buffers de trabajo; no cabe en GPUs de consumo de 16 GB en modo GPU completo.
- VRAM con `--expert-residency host`: solo se mantienen en GPU pesos no-expertos, contexto, workspace y buffers de expertos; el resto queda en RAM fijada. Los requisitos exactos no están publicados en la información disponible.
- GPU recomendadas: la model card no lista GPUs específicas; la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` cubre arquitecturas modernas y `cuda12.9` está orientada a Pascal y Volta.
- Despliegue: exclusivamente NInfer-all (ninguna mención a llamacpp, vLLM, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor de inferencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all | 35B totales / 3B activos | 32K | Apache 2.0 | NInfer-all únicamente | HF, 1.914 descargas |
| Swift-Qwen4-35B-A3B (UkisAI) | 35B / 3B activos | No disponible | Apache 2.0 (heredada) | GGUF/compatible | HF |
| Qwen4-35B-A3B (Qwen) | 35B / 3B activos | No disponible | Apache 2.0 | Multimotor | HF |

Como alternativas no se dispone en la información de modelos directos del mismo tamaño y tarea con datos verificados de rendimiento.

## Limitaciones y advertencias

- El modelo solo funciona con NInfer-all v3 con soporte Qwen4; no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Debe descargarse además una tabla de n-gram de 10,73 a 38,15 GiB; sin ella no se puede ejecutar.
- La cuantización IQ3_XXS es agresiva: se espera degradación en precisión de razonamiento y matemáticas frente al modelo BF16, aunque no se han publicado datos de la magnitud.
- Si se usa una tabla de n-gram distinta de IQ4_NL, aparecerá una advertencia porque el modelo registra la tabla IQ4_NL.
- No se han documentado idiomas soportados; el castellano no está verificado.
- No hay benchmarks publicados ni tasas de alucinación ni análisis de sesgos; cualquier uso en producción requiere evaluación propia.
- El autor solicita financiación por los costes de GPU de NInfer-all; la continuidad del mantenimiento del motor no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero la cadena de derivación (UkisAI → Qwen) debe respetarse igualmente.

## Enlaces

- [WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all en Hugging Face](https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all)
- [Modelo base GGUF de UkisAI](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF)
- [Swift de UkisAI](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Qwen4-35B-A3B original](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Tabla de n-gram de WaveCut](https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all)
- [NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Documentación de Qwen4-35B-A3B en NInfer-all](https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html#the-n-gram-tables)
- [Contacto del autor para patrocinio](https://selit.ski/#contact)
