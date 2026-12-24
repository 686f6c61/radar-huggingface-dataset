# TeamIDE/Qwen4-35B-A3B-Pantheon-K80

## Resumen

Qwen4-35B-A3B-Pantheon-K80 es una distribucion cuantizada en Q8_0 del modelo base Qwen/Qwen4-35B-A3B, publicada por TeamIDE para el runtime Moltra (antes Pantheon) sobre hardware NVIDIA Tesla K80. El paquete incluye dos shards GGUF codificados en el formato de compresion sin perdida propietario de Moltra (`.ingot`), disenado para desplegar el modelo en configuraciones de seis GPUs K80 repartidas en tres placas, con un tronco tensor-parallel en cuatro GPUs y un "engram" en dos.

El modelo base es un transformer MoE de 35B parametros totales y 3B parametros activos por token (segun el identificador A3B), con ventana de contexto extensible hasta 1M tokens en este build. La relevancia de esta publicacion radica en que demuestra la viabilidad de servir un modelo de razonamiento de 35B en GPUs K80, hardware ampliamente disponible en entornos academicos y de laboratorio, manteniendo una cuantizacion Q8_0 alineada byte a byte con la conversion GGUF de referencia de ggml-org.

Los pesos declarados son el modelo original sin modificaciones mas alla de la cuantizacion, por lo que las capacidades finales dependen del modelo base Qwen4-35B-A3B. El autor no publica informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (detalle interno no disponible) |
| Parametros totales | 35B |
| Parametros activos | 3B (segun identificador A3B) |
| Longitud de contexto | Hasta 1M tokens con KV en Q8 (medido en hardware K80) |
| Tipos de cuantizacion | Q8_0 (layers de attention y FFN) mas `ingot` lossless sobre los shards GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF codificado en `.ingot` (trunk y engram) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de la familia Qwen4, con 35B parametros totales y aproximadamente 3B activos por token. La publicacion de TeamIDE no aporta informacion sobre la composicion del dataset, el numero de tokens de entrenamiento ni si se aplico RLHF, DPO u otras tecnicas de alineamiento.

La innovacion destacable de esta distribucion es el pipeline de packaging. Los pesos BF16 del modelo original se convierten a Q8_0 con el conversor determinista `tools/qwen4exp_convert` de Moltra; el autor reporta coincidencia byte a byte con los tensores Q8_0 publicados por ggml-org en varias ventanas verificadas. Sobre esos shards se aplica la compresion `ingot`, que decodifica bit a bit a los GGUF originales (37.305.351.424 bytes para el trunk, 21.760.487.616 bytes para el engram, con sha256 publicados). La capa MTP (multi-token prediction) del modelo base no se incluye en este build.

## Capacidades

- Generacion de texto en base al modelo Qwen4-35B-A3B; capacidades de razonamiento y codigo no documentadas en esta distribucion.
- No se documenta soporte de tool calling ni function calling en la model card del fork.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Contexto extensible hasta 1M tokens con KV en Q8, verificado en hardware K80.
- Modo de pensamiento, vision o audio: no documentado.

## Casos de uso

- Despliegue en laboratorios academicos con hardware heredado: el build esta optimizado para tres Tesla K80 (6 GPUs) y permite servir un modelo MoE de 35B en infraestructura antigua que no soporta GPU modernas ni cuantizaciones de menor precision.
- Procesamiento de documentos largos: el contexto de hasta 1M tokens con KV en Q8 permite alimentar contratos, articulos tecnicos o expedientes completos sin troceado, aunque el tiempo hasta el primer token crece con la longitud del prompt.
- Analisis sobre corpus de investigacion: util cuando el presetup racional es priorizar capacidad de contexto sobre velocidad de respuesta.
- Evaluacion de Moltra como runtime: el paquete sirve como caso de validacion reproducible del formato `.ingot` y del pipeline de conversion contra los GGUF de referencia de ggml-org.
- Prototipos internos sin requisitos de baja latencia: la tasa de ~20 tok/s y el TTFT de ~139 s para prompts de 10k tokens lo descartan para chat interactivo pero encajan en batch nocturno o procesado offline.
- Reproducibilidad de benchmarks: los sha256 y el mapeo bit a bit a los GGUF originales permiten verificar integridad de pesos en entornos donde se exige trazabilidad de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta metricas de inferencia sobre seis K80 en tres placas: decode de ~20,4 tok/s a 8k de contexto y ~139 s de time-to-first-token para un prompt de 10.423 tokens.

## Requisitos de hardware

- VRAM: el build Q8_0 necesita ~83 GB de VRAM efectiva entre todos los shards (tronco ~37 GB + engram ~22 GB en GGUF, mas overhead de runtime).
- GPU recomendadas por el autor: 6 x NVIDIA Tesla K80 distribuidas en 3 placas (4 GPUs para tronco tensor-parallel y 2 para el engram).
- No cabe en una unica GPU consumer actual; el diseno asume tensor-parallel multi-GPU.
- Despliegue: runtime Moltra (antes Pantheon), disponible en https://github.com/dcherrera/Moltra. La model card no documenta otros runtimes compatibles con el formato `.ingot`, aunque los GGUF decodificados son compatibles con llama.cpp/ggml.
- Latencia y throughput medidos: ~20,4 tok/s en decode a 8k contexto; TTFT de ~139 s para 10.423 tokens sobre el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pantheon-K80 | 35B MoE (3B activos) | Hasta 1M (Q8 KV en K80) | ~20,4 tok/s en K80 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No documentado en el material | No publicado en el material | Apache 2.0 | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B MoE (3B activos) | No documentado | No publicado | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, alucinaciones ni limitaciones de idioma; el comportamiento se hereda del modelo base Qwen4-35B-A3B.
- El formato `.ingot` es propietario de Moltra; fuera de ese runtime es necesario decodificar los GGUF (proceso bit a bit reproducible y publicado con sha256).
- La capa MTP del modelo base no esta incluida en este build, por lo que no se obtiene el beneficio de decodificacion especulativa asociado a esa capa.
- No hay datos sobre calidad en codigo, matematicas ni razonamiento para el modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de atribucion de Qwen team y TeamIDE.
- El hardware objetivo (K80) implica throughput bajo (~20 tok/s) y TTFT elevado (139 s para 10k tokens); no es apto para chat interactivo de baja latencia ni para cargas de alta concurrencia.
- Descargas y likes actuales en Hugging Face: 0, por lo que el modelo no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TeamIDE/Qwen4-35B-A3B-Pantheon-K80
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversion GGUF de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime Moltra: https://github.com/dcherrera/Moltra
