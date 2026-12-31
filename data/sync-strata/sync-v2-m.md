# sync-strata/Sync-v2-M

## Resumen

Sync-v2-M es un pack de re-cuantización de tipo FITQ v2.0.0 del modelo Qwen3.8-Flash-Next (una arquitectura MoE de la familia Qwen), publicado por singulares de terceros bajo el usuario sync-strata. No es un modelo entrenado desde cero: se trata de una cuantización de expertos a 2,25 bits por peso (bpw) con s_row en FP32 y bloques A8 de tamaño 128, empaquetada para inferencia en una sola GPU de consumo mediante el motor Sync-Strata v0.3.0 o superior, un fork de Strata.

El pack ocupa 36,27 GB (33,78 GiB) en disco, de los cuales 33,97 GB corresponden a los expertos enrutados en `experts.v3.bin`. La parte densa se distribuye en `dense.bin` (1,43 GiB) y `dense_nq.bin` (720,55 MiB), y se acompaña de tablas de metadatos, códecs y rotaciones Hadamard. Su relevancia radica en que permite ejecutar un MoE grande en un equipo con 48 GB de RAM, algo imposible con los pesos BF16 originales.

No es un GGUF estándar: no carga en llama.cpp ni en Strata upstream, y requiere el repositorio compartido `sync-strata/Sync-v2-shared` (descargado una vez y reutilizable entre las variantes S / M / L / XL).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); tipo transformer no detallado en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ v2.0.0: 2,25 bpw, s_row FP32, bloque A8 de tamaño 128 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiqueta `other`) |
| Formato de pesos | Pack binario propietario de Sync-Strata (`dense.bin`, `dense_nq.bin`, `experts.v3.bin`), no compatible con GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

Sync-v2-M hereda la arquitectura MoE de Qwen3.8-Flash-Next. Los pesos se reorganizan en un formato de dos partes: pesos densos (leídos directamente por el motor desde el pack) y expertos enrutados cuantizados con el códec `fitq2-v200`. El códec usa cuantización por bloques de 128 elementos para A8, un factor de escala por fila en FP32 (`srow_dtype=fp32`) y una rotación Hadamard documentada en `hadamard.txt` para reducir la varianza y la pérdida por cuantización a 2,25 bpw.

No hay entrenamiento adicional ni ajuste por RLHF/DPO en este repositorio: es exclusivamente una re-cuantización del modelo base. La tabla `experts_k.txt` almacena anchuras de bit y códecs por experto, y `compat-bf16.json` define el layout de compatibilidad BF16 que consume el motor. El repo incluye `dense_nq.bin`, una tabla de pesos densos no cuantizados de 720,55 MiB complementaria a la parte densa principal.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Qwen3.8-Flash-Next.
- Mezcla de expertos para inferencia eficiente en memoria mediante carga selectiva de expertos.
- Capacidad multimodal potencial: la model card menciona un `mmproj` BF16 opcional en las partes compartidas (`ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`), lo que sugiere soporte de visión si se incluya ese componente.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible (depende de las capacidades del modelo base).
- Idiomas y capacidades multilingües: no disponible.
- Modo "thinking" y otras capacidades especiales: no confirmado en la información disponible.

## Casos de uso

- Inferencia local en un único equipo de consumo: el pack está dimensionado para 48 GB de RAM y 2,25 bpw, lo que permite ejecutar un MoE grande en una estación con una GPU RTX 4090 (24 GB) más RAM del sistema, usando Sync-Strata para descargar expertos a memoria.
- Servicio de chat autónomo con privacidad: al no depender de un endpoint de terceros, permite desplegar asistencia conversacional en entornos con requisitos de residencia de datos.
- Evaluación de técnicas de cuantización extrema: los metadatos `fitq_pack_meta.json`, `experts_k.txt` y `hadamard.txt` hacen de este pack un banco de pruebas para medir el impacto de 2,25 bpw en un MoE real.
- Despliegue en clúster pequeño con RAM compartida: el diseño modular de packs S / M / L / XL y las partes compartidas permiten reutilizar `Sync-v2-shared` entre variantes sin duplicar descargas.
- Integración con pipelines locales de razonamiento y generación de código: si el modelo base de Qwen mantiene su calidad en código, el pack reduce el coste de hardware para inference local en equipos de desarrollo.
- Investigación reproducible sobre cuantización: los SHA-256 y `SHA256SUMS.txt` facilitan la verificación de integridad en estudios comparativos con otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM recomendada: 48 GB (según la model card).
- VRAM estimada para inferencia: no disponible; el pack pesa 33,78 GiB solo en expertos y 2,15 GiB en partes densas, por lo que se requiere estrategia de offload a RAM.
- GPU recomendadas: no se especifican; por tamaño del pack, GPUs de consumo como RTX 4090 (24 GB) no pueden contener todos los pesos en VRAM y dependen del intercambio con RAM del sistema.
- ¿Cabe en GPU de consumo? Parcialmente; el motor Sync-Strata está diseñado expresamente para "single consumer GPU inference" con el resto en RAM.
- Opciones de despliegue: exclusivamente Sync-Strata v0.3.0 o superior. No compatible con llama.cpp, vLLM, Ollama, TGI ni Strata upstream.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sync-v2-M (FITQ v2) | no disponible (MoE Qwen3.8-Flash-Next) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face, requiere Sync-Strata |
| Qwen/Qwen3.8-Flash-Next (base BF16) | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face y ecosistema Qwen |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF compatible con llama.cpp |

## Limitaciones y advertencias

- Formato propietario: no se puede cargar en llama.cpp, vLLM, Ollama, TGI ni en Strata upstream; solo funciona con Sync-Strata v0.3.0 o superior.
- Requiere descargar aparte `sync-strata/Sync-v2-shared`, lo que añade espacio y un paso de instalación adicional.
- La cuantización a 2,25 bpw implica pérdida de calidad no documentada; no hay benchmarks publicados que cuantifiquen la degradación respecto al BF16.
- Licencia Qwen Community License 1.0: puede imponer restricciones comerciales o de uso; revisar el archivo `LICENSE`.
- Riesgo de alucinación y sesgos: no evaluados en este pack; heredados del modelo base sin documentación específica.
- Número de descargas 0 y likes 0 en el momento de la ficha; sin evidencia de uso en producción.
- No se especifican idiomas soportados ni longitud de contexto; no se puede garantizar rendimiento multilingüe ni contextos largos.
- Al ser una re-cuantización por terceros, la fiabilidad depende de la implementación del motor y del códec `fitq2-v200`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sync-strata/Sync-v2-M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Partes compartidas: https://huggingface.co/sync-strata/Sync-v2-shared
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata original: https://github.com/Niko1221/Strata
- `mmproj` BF16 opcional y cuantización GGUF de referencia: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/sync-strata/Sync-v2-M/blob/main/LICENSE
