# vAhmedv/Hy-MT3-30B-A3B-NVFP4-Basalt

## Resumen

Hy-MT3-30B-A3B-NVFP4-Basalt es una conversión en un único archivo del modelo de traducción Hy-MT3-30B-A3B de Tencent, empaquetada en formato Basalt v2 (`hyv3`, `GGML_TYPE_NVFP4 = 40`) para inferencia local en GPU Blackwell/CUDA. El modelo subyacente es un transformer de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y alrededor de 3.000 millones de parámetros activos, especializado en traducción automática multilingüe.

El checkpoint original procede de `tencent/Hy-MT3-30B-A3B` (licencia Apache-2.0) y ha sido repaquetado por el usuario vAhmedv a partir de la cuantización NVFP4 de `alpha-x-ai/Hy-MT3-30B-A3B-NVFP4`. El resultado es un archivo de 16,80 GiB (18.043.408.812 bytes) que reduce de forma sustancial el requisito de memoria frente a los pesos BF16, permitiendo ejecutar un modelo de 30B con memoria híbrida GPU+RAM en equipos modestos.

Su relevancia radica en que demuestra la viabilidad de servir modelos MoE de traducción de gran tamaño en GPU de gama de consumo mediante cuantización NVFP4 y un runtime especializado (Basalt), aunque con la contrapartida de depender de un backend no estándar que no es compatible con llama.cpp, Ollama ni LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (47 capas MoE con 128 expertos por capa + 1 capa densa) |
| Parámetros totales | 30.000 millones (indicado en el nombre del modelo) |
| Parámetros activos | 3.000 millones (3B, MoE) |
| Longitud de contexto | No disponible en la información oficial; la configuración de referencia usa 4096 tokens (`--max-context 4096`) |
| Tipos de cuantización | NVFP4 (GPTQ) en expertos enrutados; Q8_0 en atención y expertos compartidos; BF16 en embeddings; F32 en normas y pesos del router |
| Idiomas soportados | Inglés, turco, chino, japonés, coreano y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`hyv3`, `GGML_TYPE_NVFP4 = 40`), archivo único `.basalt` |
| Tamaño del archivo | 16,80 GiB (18.043.408.812 bytes) |
| SHA-256 | `46f17129856df57eb2b16b01f867ec4bbdfee9566ddd2a9d94e4d5d1ff15fcd4` |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 47 capas MoE, cada una con 128 expertos enrutados, más una capa densa final. En el repaquetado Basalt se aplicó una distribución de precisión heterogénea: los expertos enrutados provienen de GPTQ NVFP4, la atención y los expertos compartidos se convirtieron de FP8 a `Q8_0`, los embeddings se mantienen en `BF16` y las normas y pesos del router en `F32`. Los valores de escala `1 / s2` almacenados por `compressed-tensors` se invirtieron al formato ModelOpt `s2` (rango aproximado de 5.3e-5 a 1.6e-4).

La conversión superó la comprobación de integridad `model_file.verify_all()`, que devolvió una lista vacía (todos los checksums SHA-256 de secciones y las comprobaciones de alineación pasaron). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO en el modelo original.

## Capacidades

- Traducción automática multilingüe entre inglés, turco, chino, japonés y coreano, con soporte adicional multilingüe.
- Generación de texto condicionada por instrucciones de traducción mediante la plantilla de prompt de Hy-MT3.
- Procesamiento por lotes de diálogos: el autor recomienda prefijar cada línea con `[1]`, `[2]`, ... y mantener fija la cabecera de instrucción para preservar el registro y mejorar la reutilización de la caché KV.
- Servicio mediante API compatible con OpenAI y Anthropic en el endpoint `/v1`.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica a turco, chino, japonés o coreano: el modelo recibe un prompt de instrucción de traducción y devuelve únicamente el texto traducido, lo que facilita integrarlo en pipelines de localización automatizados.
- Localización de subtítulos y guiones: el procesamiento por lotes con prefijos `[1]`, `[2]`, ... permite traducir diálogos completos manteniendo un registro consistente entre líneas.
- Atención al cliente multilingüe: el modelo puede servir de motor de traducción dentro de un sistema de soporte que normalice conversaciones en varios idiomas hacia inglés o español interno.
- Traducción de contenido de comercio electrónico: descripciones de producto, fichas y reseñas de los idiomas soportados, con despliegue en GPU Blackwell/CUDA del equipo local.
- Investigación en traducción automática: evaluación y comparación de la calidad de la cuantización NVFP4 frente a los pesos originales en tareas concretas de traducción.
- Servicio self-hosted de traducción mediante la API compatible con OpenAI/Anthropic que expone Basalt en `/v1`, integrable en flujos existentes que ya consuman esas interfaces.
- Procesamiento de lotes de documentos en entornos con VRAM limitada: la combinación de expertos en caché de GPU y RAM permite ejecutar el modelo en equipos con GPU de 12 GB y 32 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 16,80 GiB; en la prueba del autor con `expert-cache=auto` se colocaron solo 1,4 GiB en VRAM y 14,9 GiB en RAM.
- GPU recomendadas: Blackwell/CUDA por el soporte NVFP4 y `GGML_TYPE_NVFP4 = 40`. El autor ha medido el funcionamiento en una RTX 5070 de 12 GB de VRAM.
- Memoria del sistema: 32 GB de RAM son el entorno de referencia; conviene dejar varios GB libres, ya que Basalt aborta las peticiones activas si la RAM libre cae por debajo de un mínimo estricto de 1024 MiB. En Windows, entre 14 y 15 de las 48 capas de expertos quedan paginables cuando la RAM libre escasea.
- Opciones de despliegue: Basalt compilado con `-DBASALT_MODELS=hyv3`, en la rama `nuspy/basalt` (`pr/nemotronh`), todavía no fusionada en `jesdga95/basalt`. llama.cpp, Ollama y LM Studio no pueden cargar archivos `.basalt`.
- Latencia y throughput medidos en RTX 5070 (12 GB) + 32 GB RAM, con `ctx=4096` y `expert-cache=auto`: tiempo de carga de aproximadamente 8,4 s; generación de 52 a 57,6 tok/s; evaluación de prompt de 1,5 a 1,7 s para lotes de 250 a 285 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-NVFP4-Basalt | 30B totales / 3B activos (MoE) | No disponible (pruebas con 4096) | NVFP4, Q8_0, BF16, F32; archivo `.basalt` | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| tencent/Hy-MT3-30B-A3B | 30B totales / 3B activos (MoE) | No disponible | Pesos originales de Tencent | Apache-2.0 | Hugging Face |
| alpha-x-ai/Hy-MT3-30B-A3B-NVFP4 | 30B totales / 3B activos (MoE) | No disponible | NVFP4 (checkpoint fuente) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime no estándar: requiere una compilación de Basalt con `hyv3` y `GGML_TYPE_NVFP4=40` desde la rama `pr/nemotronh` de `nuspy/basalt`, no fusionada en el repositorio principal. No es compatible con llama.cpp, Ollama ni LM Studio.
- Riesgo de alucinación en traducción: no se han documentado métricas de calidad (BLEU, COMET u otras) en la información disponible; la cuantización NVFP4 puede introducir degradación frente a los pesos originales.
- Cobertura de idiomas limitada a los idiomas declarados (inglés, turco, chino, japonés, coreano y multilingüe); el comportamiento en otros idiomas no está documentado.
- Longitud de contexto: la información no especifica la ventana máxima real del modelo; la configuración de referencia limita a 4096 tokens y las pruebas de memoria se realizaron con ese valor.
- Memoria: con 32 GB de RAM, la ejecución depende de mantener varios GB libres; si la RAM libre baja de 1024 MiB, Basalt aborta las peticiones activas. En Windows, entre 14 y 15 de las 48 capas de expertos pueden quedar paginables.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de atribución del modelo base y del checkpoint NVFP4 fuente.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica que la validación comunitaria es nula.

## Enlaces

- [vAhmedv/Hy-MT3-30B-A3B-NVFP4-Basalt](https://huggingface.co/vAhmedv/Hy-MT3-30B-A3B-NVFP4-Basalt)
- [tencent/Hy-MT3-30B-A3B](https://huggingface.co/tencent/Hy-MT3-30B-A3B)
- [alpha-x-ai/Hy-MT3-30B-A3B-NVFP4](https://huggingface.co/alpha-x-ai/Hy-MT3-30B-A3B-NVFP4)
- [nuspy/basalt (rama pr/nemotronh)](https://github.com/nuspy/basalt/tree/pr/nemotronh)
- [jesdga95/basalt](https://github.com/jesdga95/basalt)
