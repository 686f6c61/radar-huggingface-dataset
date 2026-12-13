# pually1720/Swift-Qwen4-Omni-35B-A4.7B-JP-GGUF

## Resumen

Swift-Qwen4-Omni-35B-A4.7B-JP es una cuantización GGUF multimodal publicada por el usuario pually1720 sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, un derivado de la familia Qwen4 con arquitectura Mixture of Experts. El autor lo presenta como una variante "omni" que combina visión de alta resolución (ViT de 27 capas de Qwen4), vídeo con movimiento 3D real (V-JEPA 2 de 64 fotogramas) y audio (torre de audio de Qwen3-Omni para voz, música y efectos de sonido), todo integrado mediante el runtime Strata y compatible con llama.cpp estándar.

La innovación principal declarada es el enrutamiento nativo de expertos con `top_k = 16` (denominado A4.7B), entrenado de forma progresiva desde k=8, junto con una alineación específica para japonés que elimina la fuga de caracteres chinos simplificados (0,0 % según el autor) tanto en modo de razonamiento activado como desactivado. También incorpora decodificación especulativa mediante una cabeza MTP dedicada en `blk.40`, con una mejora reportada del 38,2 % al 66,2–77,8 % en la coincidencia Top-1 de tokens de borrador.

El modelo es relevante para desarrolladores que necesitan un pipeline any-to-any (texto, imagen, vídeo y audio) ejecutable en hardware de consumo mediante cuantizaciones GGUF y compartición de la tabla de embeddings por capa (PLE). La licencia es Apache-2.0 y los idiomas declarados son japonés e inglés. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal any-to-any, con ViT de 27 capas para imagen, V-JEPA 2 para vídeo y torre de audio de Qwen3-Omni |
| Parametros totales | 20.480.458.752 (según safetensors); el nombre comercial indica 35B totales y 4.7B activos |
| Parametros activos | 4.7B (top_k = 16 expertos) |
| Longitud de contexto | Hasta 32.768 tokens en los ejemplos de despliegue (`-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (single-file), IQ4_XS, Q3_K_M, IQ3_XS (trunk-only) + PLE compartido IQ4_NL; proyectores en BF16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk y PLE), safetensors para proyectores omni, mmproj GGUF BF16 para visión |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal construido sobre Qwen4, con 41 capas MoE (`blk.0` a `blk.40`) y enrutamiento nativo `top_k = 16`. Según la model card, el entrenamiento del enrutador fue progresivo (k de 8 a 16) con adaptadores `mlp_hyper_connection`, `hc_norm` y `block_inject_weight` descongelados para absorber el desplazamiento de norma del flujo residual descrito en el paper arXiv:2612.13386. Incorpora además un mecanismo de resiliencia Matryoshka con configuraciones {8, 12, 16} y regularización del enrutador por localidad de caché VRAM temporal.

La alineación incluye DPO para los modos de razonamiento activado y desactivado (etiquetas think) sobre el protocolo Jinja nativo de Qwen4, con verificación de 0 % de fuga de chino simplificado y 0 bucles de repetición en ambos modos. La cabeza MTP dedicada en `blk.40` se entrena con auto-destilación Top-64 KL para decodificación especulativa. La parte omni añade tres proyectores: visión (ViT Qwen4 de 27 capas), vídeo (V-JEPA 2 ViT-L, 64 fotogramas, 256 tokens como 16 temporales × 16 espaciales) y audio (torre de Qwen3-Omni-30B-A3B, 12,5 tokens/s). El número exacto de tokens de entrenamiento y la composición del dataset no están disponibles.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés, con modos de razonamiento activado y desactivado (etiquetas think).
- Comprensión de imagen de alta resolución mediante el proyector ViT de 27 capas de Qwen4.
- Comprensión de vídeo con movimiento 3D real: 64 fotogramas procesados como tubelets espacio-temporales con V-JEPA 2.
- Comprensión de audio: voz, música y efectos de sonido en japonés e inglés (16 kHz).
- Pipeline any-to-any: entrada de texto, imagen, vídeo y audio con salida de texto.
- Decodificación especulativa mediante cabeza MTP (`--spec-type draft-mtp`, `--spec-draft-n-max 2`).
- Soporte de tool calling y agentes según las etiquetas del repositorio (`agent`); detalles de implementación no disponibles.
- Capacidad multilingüe limitada a japonés e inglés.

## Casos de uso

- Transcripción y análisis de audio en japonés: el modelo integra la torre de audio de Qwen3-Omni a 12,5 tokens/s, lo que permite procesar reuniones o llamadas y generar resúmenes o respuestas en el mismo pipeline.
- Análisis de vídeo con movimiento: gracias al codificador V-JEPA 2 de 64 fotogramas, se puede usar para inspección de secuencias, detección de acciones o descripción de clips cortos en aplicaciones de vigilancia o medios.
- Asistente multimodal en japonés: atención al cliente o soporte técnico que recibe capturas de pantalla, audios o vídeos y responde en japonés nativo sin fuga de caracteres chinos simplificados.
- Procesamiento de documentos con imagen: OCR y razonamiento sobre documentos escaneados mediante el ViT de alta resolución, útil en digitalización de archivos o extracción de datos.
- Despliegue en hardware de consumo: las variantes trunk-only (IQ3_XS de 14,7 GiB) con PLE compartido permiten ejecutar el modelo en configuraciones de 12 GB de VRAM más 32 GB de RAM y SSD NVMe, adecuado para prototipos locales.
- Agentes automatizados con tool calling: integración en flujos de trabajo que combinan texto, imagen y audio con llamadas a herramientas, aprovechando el modo de razonamiento configurable.
- Generación de subtítulos y descripciones accesibles: combinación de audio y vídeo para producir subtítulos o audiodescripciones en japonés e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante IQ3_XS trunk-only con PLE compartido está pensada para unos 12 GB de VRAM más 32 GB de RAM y SSD NVMe; la variante Q4_K_M single-file ocupa 31,6 GiB en disco.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona soporte CUDA, HIP y SYCL en Strata. Para el trunk completo con `-ngl 99` se requiere una GPU con VRAM suficiente para el trunk cuantizado (18,6 GiB en IQ4_XS, 16,8 GiB en Q3_K_M, 14,7 GiB en IQ3_XS).
- GPU de consumo: las variantes trunk-only con offload parcial de expertos a CPU (`-ot`) permiten su uso en GPUs de 12 GB, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp estándar (>= b13016) con `llama-server`, y Strata v0.2.29+ con el worker `strata_omni_reader.py` para vídeo y audio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP con `--spec 2` está orientada a reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-Omni-35B-A4.7B-JP | 35B totales / 4.7B activos | 32.768 (en ejemplos) | Texto, imagen, vídeo, audio | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales / 3B activos | No disponible | Texto, imagen, audio | Apache-2.0 | Pesos originales |
| Qwen4 base (ukisai/Swift-Qwen4-35B-A3B) | 35B totales / 3B activos | No disponible | Texto (y visión según variante) | Apache-2.0 | Pesos originales |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo solo declara soporte de japonés e inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Es una cuantización GGUF de un modelo derivado, no un modelo oficial de Qwen; la calidad puede diferir del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- El nombre comercial indica 35B totales, pero safetensors reporta 20.480.458.752 parámetros; existe una discrepancia no aclarada.
- El despliegue requiere versiones específicas (llama.cpp >= b13016 o Strata v0.2.29+) y parches para audio y vídeo en Strata.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- No se han publicado benchmarks que permitan validar las afirmaciones de rendimiento del autor.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias externas (V-JEPA 2 con licencia MIT, Qwen3-Omni con Apache-2.0) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/pually1720/Swift-Qwen4-Omni-35B-A4.7B-JP-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Paper citado: arXiv:2612.13386
- V-JEPA 2: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Qwen3-Omni: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
