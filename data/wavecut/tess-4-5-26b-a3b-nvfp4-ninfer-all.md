# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-all es un artefacto de inferencia en formato `.ninfer` (NInfer v3) publicado por WaveCut a partir de Tess-4.5-26B-A3B de Migel Tissera, un fine-tune orientado a tareas agénticas y de programación sobre el modelo base Inkling 2 Mini de Thinking Machines. El modelo cuenta con 26,4B parámetros totales y 3,4B activos por token, con arquitectura de mezcla de expertos (MoE) y un diseño de transformer con bucles (*looped transformer*): 24 capas almacenadas que se ejecutan como 48 visitas, repitiendo tres veces las capas centrales 6 a 17.

El artefacto empaqueta en un único archivo el modelo cuantizado a NVFP4, la torre de visión (Q8_0, basada en la del modelo base), un borrador especulativo DSpark re-cuantizado a IQ4_NL y el borrador DFlash2 de incoai. El archivo ocupa 18.995.885.056 bytes (17,7 GiB) y se distribuye bajo licencia Apache 2.0, con soporte para entrada de texto e imagen, tool calling y razonamiento.

La relevancia práctica de esta publicación es acotada pero concreta: es un empaquetado de un solo archivo con cuantización NVFP4 pensada para GPUs NVIDIA recientes, con decodificación especulativa integrada (DSpark o DFlash2) y soporte de contexto de hasta 65.536 tokens en el servidor NInfer-all. Requiere forzosamente el fork NInfer-all de WaveCut; las compilaciones estándar de NInfer rechazan el archivo. En el momento de la ficha registra 1.058 descargas y 1 like.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle (*looped transformer*): 24 capas almacenadas, 48 visitas (capas 6-17 tres veces) |
| Parámetros totales | 26,4B |
| Parámetros activos | 3,4B por token |
| Longitud de contexto | Hasta 65.536 tokens (configurable con `--max-context`) |
| Tipos de cuantización | NVFP4 (expertos enrutados en capas 0-19), Q8_0 (atención, head, tabla de tokens, expertos en capas 20-23, torre de visión), Q8_G32, IQ4_NL (borrador DSpark), FP32 (router, convoluciones, controladores de bucle, normas), BF16 (tablas de Markov, convoluciones y codebooks) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (archivo único de 17,7 GiB, SHA-256 `244f32d55a02407dbcf55857e99df8c9383267968ac37d28196b94cdd3214b28`, 1.246 objetos) |
| Tamaño del repo | 19,0 GB |
| Librería | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 26,4B parámetros con 3,4B activos por token. La innovación estructural más destacable es el esquema en bucle: 24 capas almacenadas se recorren como 48 visitas, con las capas centrales (6 a 17) ejecutadas tres veces. Los expertos enrutados de las capas 0 a 19 se almacenan en NVFP4, mientras que la atención, la head, la tabla de tokens y los expertos de las capas 20 a 23 usan Q8_0; el router, las convoluciones, los controladores de bucle y las normas permanecen en FP32. La torre de visión es idéntica tensor a tensor a la del modelo base Inkling 2 Mini, con matrices Q8_0, vectores FP32 y proyección de parches en BF16 (346 MB frente a 642 MB en BF16).

No se dispone en la información proporcionada de detalles sobre el conjunto de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Sí se menciona el uso de decodificación especulativa con dos borradores alternativos: DSpark (re-cuantizado de BF16 a IQ4_NL con cuantización ponderada por entrada) y DFlash2 de incoai, entrenado para el modelo base con proyecciones Q8_G32. NInfer-all también expone un parámetro `--expert-r`, orientado a reducir memoria de GPU.

## Capacidades

- Generación de texto en inglés con modo de razonamiento.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text, torre de visión Q8_0).
- Generación de código y tareas de programación, según los tags del artefacto.
- Soporte de tool calling y function calling.
- Capacidades agénticas y de razonamiento multi-paso.
- Decodificación especulativa integrada: DSpark por defecto, DFlash2 opcional (`--spec dflash2 --draft-min-p 0.5`) o desactivada (`--spec none`).
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080.

## Casos de uso

- Asistencia de código en local: el modelo está orientado a programación y soporta tool calling, por lo que puede integrarse en un IDE o pipeline de CI/CD con un servidor OpenAI-compatible expuesto en el puerto 8080.
- Agentes multi-paso: sus capacidades agénticas y el contexto de hasta 65.536 tokens permiten cadenas de llamadas a herramientas con estado persistente y razonamiento intermedio.
- Tareas sobre capturas o documentos escaneados: la torre de visión permite describir imágenes, extraer texto o razonar sobre previsualizaciones de UI junto con el contexto textual.
- Generación acelerada desplegada en NVIDIA: con solo 3,4B parámetros activos por token y decodificación especulativa DSpark/DFlash2, encaja en escenarios donde la latencia por token es crítica.
- Evaluación y benchmark de artefactos NVFP4: útil para quienes comparan la calidad de la cuantización FP4 frente al original del modelo base o frente a la cuantización GGUF del autor.
- Servidores internos con protocolo Anthropic o OpenAI: al hablar ambos protocolos, puede sustituir a endpoints comerciales en herramientas que esperan esas APIs sin modificar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El archivo único pesa 17,7 GiB, de modo que la inferencia completa requiere GPUs con al menos ese margen de VRAM más el estado de contexto; con `--max-context 65536` la memoria adicional será apreciable.
- La cuantización NVFP4 está soportada por GPUs NVIDIA con aceleración FP4 (arquitecturas Blackwell y posteriores). Se recomienda comprobar compatibilidad antes de desplegar.
- Imágenes Docker disponibles: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` (esta última para Pascal y Volta).
- Requiere exclusivamente el fork NInfer-all (rama `master`, release `2026-11-27.5` o posterior). Stock NInfer rechaza el archivo.
- Despliegue: `ninfer-serve` en Linux y Windows con GPU NVIDIA, con imagen Docker opcional (`--gpus all -p 8080:8080`).
- Opciones de ahorro: parámetro `--expert-r` para reducción de memoria y desactivación de borradores con `--spec none`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B | 3,4B | 65.536 | Apache 2.0 | `.ninfer` v3 | Este artefacto; requiere NInfer-all |
| migtissera/Tess-4.5-26B-A3B | 26,4B | 3,4B | no disponible | Apache 2.0 | safetensors/GGUF (original) | Modelo base del artefacto |
| migtissera/Tess-4.5-26B-A3B-GGUF | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF (NVFP4) | Origen de los pesos y torre de visión |
| thinkingmachines/Inkling-2-Mini | 26,4B | 3,4B | no disponible | no disponible | safetensors/GGUF | Modelo base original del fine-tune |
| incoai/Inkling-2-Mini-DFlash2 | — | — | — | no disponible | no disponible | Borrador DFlash2 incluido en el paquete |

## Limitaciones y advertencias

- Soportado únicamente en inglés (`language: en`); no se declara cobertura multilingüe.
- Requiere NInfer-all, un fork mantenido por una sola persona; las builds oficiales de NInfer no cargan el archivo. Dependencia fuerte de un mantenedor individual con petición explícita de patrocinio para sus costes de GPU.
- La cuantización NVFP4 puede degradar ligeramente la calidad respecto al modelo base; no hay benchmarks publicados que permitan verificar el impacto.
- La decodificación especulativa y el borrador DSpark han sido re-cuantizados por el autor del artefacto; cambios en los borradores respecto al GGUF original no están avalados por los autores originales.
- Riesgo de alucinación habitual en modelos de 26B densos/MoE pequeños, especialmente en contexto largo (>32K tokens) cuando la información relevante cae en la mitad intermedia.
- Aunque la licencia es Apache 2.0, el modelo base y los borradores provienen de repositorios cuyos términos adicionales no se detallan en la model card; revisar antes de uso comercial.
- El tamaño de 17,7 GiB hace inviable su uso en GPUs de consumo con menos de 24 GB de VRAM salvo reduciendo contexto y usando `--expert-r`.
- No se han publicado resultados de benchmarks que permitan comparar con alternativas de la misma categoría.

## Enlaces

- [Hugging Face: WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all](https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all)
- [Modelo base: migtissera/Tess-4.5-26B-A3B](https://huggingface.co/migtissera/Tess-4.5-26B-A3B)
- [GGUF de origen: migtissera/Tess-4.5-26B-A3B-GGUF](https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF)
- [Modelo original: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Borrador DFlash2: incoai/Inkling-2-Mini-DFlash2](https://huggingface.co/incoai/Inkling-2-Mini-DFlash2)
- [Repositorio NInfer-all](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Contacto del mantenedor](https://selit.ski/#contact)
