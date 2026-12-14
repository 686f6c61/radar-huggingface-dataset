# NTRanch/LongCat-AudioDiT2-GGUF

## Resumen

LongCat-AudioDiT2 NAR 3.5B es un modelo de generación de audio desarrollado por Meituan LongCat, publicado originalmente bajo licencia MIT. La variante aquí documentada es un espejo (mirror) del archivo GGUF cuantizado en Q8_0 generado por el proyecto audio.cpp, alojado por el usuario NTRanch. Se trata, por tanto, de una réplica no modificada de un artefacto de inferencia, no de un modelo entrenado por el autor del repositorio.

El modelo base, LongCat-AudioDiT2-NAR-3.5B, emplea una arquitectura DiT (Diffusion Transformer) con aproximadamente 3.500 millones de parámetros y un esquema de generación no autorregresivo (NAR), orientado a la síntesis de audio. El sufijo DMDR en el nombre del archivo sugiere una variante o destilación específica dentro de la familia, aunque la información disponible no detalla su significado.

La relevancia de este repositorio es práctica: ofrece un único archivo GGUF de 4,76 GB (4.757.110.720 bytes exactos) listo para su descarga y uso con runtimes compatibles, evitando depender de la disponibilidad del repositorio upstream. No obstante, la información técnica publicada es mínima y muchos parámetros quedan sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), generacion no autorregresiva (NAR) |
| Parametros totales | 3,5 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo en el repo) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer no autorregresivo de 3,5 mil millones de parámetros orientado a la generación de audio. La denominación NAR indica que la generación no se realiza token a token de forma secuencial, sino mediante un proceso de difusión sobre la representación completa, lo que en la práctica permite paralelizar el muestreo y reduce la latencia frente a esquemas autorregresivos. El sufijo DMDR del archivo cuantizado no está documentado en la información disponible.

No se dispone de datos sobre el volumen de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de la propia arquitectura de difusión. El repositorio es un espejo de un artefacto ya cuantizado por el proyecto audio.cpp; no se ha realizado ningún entrenamiento ni modificación de pesos. El archivo fue verificado con sha256 `80785ed7031ac954f6ff3d0cd7e82e187df0bb10c0fa53eebdd6e008b4f8251e` y pasó un escaneo de integridad (gguf-radar, resultado CLEAN) el 2026-12-13.

## Capacidades

- Generación de audio mediante difusión no autorregresiva (NAR).
- Inferencia en formato GGUF, compatible con runtimes que soporten este contenedor.
- Cuantización Q8_0, que preserva prácticamente la precisión de los pesos originales en fp16 a costa de mayor tamaño en disco.
- Capacidades de texto, visión, tool calling, agentes o multilingüismo: no disponibles (el modelo es de audio).

## Casos de uso

- Síntesis de audio en local: el archivo Q8_0 permite ejecutar el modelo en máquinas con suficiente memoria sin depender de servicios en la nube, gracias a su tamaño contenido de 4,76 GB.
- Archivado y reproducibilidad: el espejo garantiza la disponibilidad del artefacto exacto (hash verificado) para pipelines de investigación que necesiten reproducir resultados.
- Integración en herramientas de audio.cpp: al ser el formato nativo del cuantizador de referencia, se puede cargar directamente en dicho ecosistema para experimentación.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q8_0 frente a cuantizaciones menores (Q4, Q5) del mismo modelo base para medir la degradación de calidad.
- Prototipado de aplicaciones de generación de audio: desarrolladores que quieran probar el modelo base sin gestionar la conversión a GGUF pueden usar este archivo directamente.
- Despliegue en entornos con conectividad limitada: al ser un único archivo autónomo, se puede transferir y ejecutar en sistemas aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa 4,76 GB en disco; la inferencia requiere al menos esa cantidad de memoria más overhead del runtime, por lo que se recomienda un mínimo de 8 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU consumer con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) debería ser suficiente para el archivo Q8_0, aunque no está confirmado.
- Cabe en GPU consumer: probablemente sí, en modelos con 8 GB o más, sujeto a verificación con el runtime concreto.
- Opciones de despliegue: audio.cpp (cuantizador de referencia); otros runtimes GGUF no confirmados para arquitecturas DiT de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCat-AudioDiT2 NAR 3.5B (este, Q8_0) | 3,5 B | no disponible | GGUF | MIT | Espejo en HF |
| LongCat-AudioDiT2-NAR-3.5B (upstream) | 3,5 B | no disponible | safetensors (presumible) | MIT | Repo oficial de Meituan LongCat |
| Otras alternativas de generacion de audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de audio de la misma categoría (por ejemplo, familias TTS o de generación musical) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial; el autor declara explícitamente que no es un modelo NTRanch y que la licencia MIT del modelo base es la que gobierna.
- Solo se distribuye un archivo Q8_0; no hay cuantizaciones menores ni pesos en otros formatos en este repo.
- La información técnica publicada es muy escasa: se desconoce el contexto, los idiomas, el dataset de entrenamiento y el significado exacto de la variante DMDR.
- Al ser un modelo de audio, no debe evaluarse con benchmarks de texto (MMLU, HumanEval, etc.).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de uso en producción.
- Verificar siempre el hash sha256 tras la descarga para garantizar la integridad del artefacto.
- La compatibilidad con runtimes distintos de audio.cpp no está confirmada.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/LongCat-AudioDiT2-GGUF
- Repositorio upstream de cuantizaciones: https://huggingface.co/audio-cpp/LongCat-AudioDiT2-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B
