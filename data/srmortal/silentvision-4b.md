# srmortal/SilentVision-4B

## Resumen

SilentVision-4B es un modelo conversacional bilingüe (inglés-árabe) publicado por el desarrollador independiente Youssef Mohamed Aly (usuario `srmortal`) y orientado a entornos de borde con memoria extremadamente limitada, en particular la Raspberry Pi Zero 2 W con 512 MiB de RAM física. Su propuesta no es un modelo nuevo entrenado desde cero, sino un sistema de inferencia por segmentos construido a partir de Qwen3-4B: los pesos se cortan por capa en ficheros `.seg` de unos 64 MB y se transmiten desde disco, de modo que solo una capa reside en RAM en cada momento.

El repositorio de Hugging Face, sin embargo, expone un checkpoint de safetensors con 52.078.080 parámetros (aproximadamente 0,5B) cuyo modelo base declarado en los metadatos es Qwen/Qwen2.5-0.5B, lo que contrasta con la model card, que describe un sistema derivado de Qwen3-4B (36 capas, dimensión oculta 2560, 32 cabezas de atención, 8 KV heads). Esta discrepancia entre el nombre comercial, la model card y los pesos reales es el dato más relevante para cualquiera que evalúe el modelo.

El interés actual del proyecto reside en su enfoque de ingeniería: cuantización GGUF Q4_K_M, motor híbrido GGML/NumPy, enrutado simbólico determinista para aritmética, recuperación factual desde SQLite en disco y adaptadores LoRA opcionales por dominio. Es, en la práctica, una demostración de técnicas de streaming de pesos para hardware con menos de 512 MiB de RAM, con un coste de rendimiento muy alto que el propio autor documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen (según model card, Qwen3-4B; según metadatos del repo, Qwen2.5-0.5B) |
| Parametros totales | 52.078.080 (safetensors del repo); el sistema segmentado descrito corresponde a 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len` en el ejemplo de uso); entrenamiento con seguimiento de entidades limitado a 384 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M; pesos originales en safetensors; ONNX |
| Idiomas soportados | inglés (en) y árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX, formato propietario `.seg` por capa |

## Arquitectura y entrenamiento

La model card describe una arquitectura Qwen3-4B con 36 capas, dimensión oculta 2560, dimensión FFN 9728, 32 cabezas de atención, 8 KV heads con GQA, dimensión de cabeza 128 y vocabulario de 151.936 tokens. El sistema se cuantiza a GGUF Q4_K_M y se segmenta en 36 ficheros de capa (~64 MB cada uno) más un fichero compartido de 319 MB con embeddings de tokens, normalización de salida y proyección de salida. La inferencia usa un motor híbrido: NumPy BLAS para el procesamiento por lotes del prompt y GGML cuantizado para el decodificado token a token, evitando la descompresión repetida de pesos. El vocabulario y la proyección de salida se transmiten en bloques de 64 filas.

El alineamiento se realizó mediante un currículo de cinco fases (la model card omite la fase 3): núcleo de correferencia multi-turno con enmascaramiento de pérdida en turnos de usuario, seguridad epistémica y rechazo ante consultas no fundamentadas o privadas, seguimiento estricto de restricciones negativas y estructurales, y estabilidad de cambio de código entre árabe e inglés. No se especifican el número de tokens de entrenamiento ni la composición del dataset. Se mencionan adaptadores LoRA de rango 32 opcionales para matemáticas, física e historia, compatibles con la base Qwen3-4B cuantizada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y árabe, con seguimiento de entidades entre turnos acotado a 384 tokens.
- Cambio de código (code-switching) estable entre árabe e inglés sin colapso de idioma, según la fase 5 de alineamiento.
- Enrutado automático de expresiones aritméticas a un motor simbólico AST determinista, con latencia inferior a 0,7 ms y coincidencia exacta del 100 % en las pruebas del autor.
- Recuperación factual desde una base SQLite en disco (entidades del mundo, monedas, geografía) sin consumo de RAM.
- Rechazo calibrado ante consultas fuera de dominio o que solicitan información privada (fase 2).
- Seguimiento de restricciones negativas y estructurales en las respuestas (fase 4).
- Adaptadores LoRA opcionales por dominio (matemáticas, física, historia).
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido.

## Casos de uso

- Demostración educativa de streaming de pesos en hardware mínimo: ejecutar un modelo de 4B en una Raspberry Pi Zero 2 W con 512 MiB de RAM sin OOM ni paginación sostenida, útil para enseñar técnicas de segmentación por capas y mmap.
- Asistente conversacional bilingüe árabe-inglés en dispositivos empotrados: la ventana de 512 tokens y el currículo de code-switching permiten conversaciones cortas en ambos idiomas en placas ARM de bajo consumo.
- Aritmética fiable en el borde: el enrutado simbólico AST ofrece resultados exactos en menos de 1 ms, adecuado para calculadoras o validación de expresiones en dispositivos sin GPU.
- Consultas factuales de geografía y monedas: la recuperación desde SQLite en disco permite responder sin cargar el modelo completo en RAM, útil en terminales de consulta con memoria restringida.
- Investigación sobre cuantización y motores híbridos GGML/NumPy: el código de inferencia sirve como banco de pruebas para medir el impacto del I/O de tarjeta SD en el throughput de decodificado.
- Prototipado de adaptadores LoRA por dominio: los manifiestos de compatibilidad con la base Qwen3-4B cuantizada permiten experimentar con especialización en matemáticas, física o historia sin reentrenar el modelo completo.
- No es adecuado para atención al cliente en producción ni para generación de código en pipelines de CI/CD: a ~0,008 tok/s, una respuesta de 100 tokens tardaría más de tres horas.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones físicas en Raspberry Pi Zero 2 W (Debian 13, 415 MiB de RAM útil), no benchmarks de calidad tipo MMLU o HumanEval.

| Configuracion | RAM activa | RAM libre | Velocidad | Paginacion |
|---|---|---|---|---|
| SilentVision-4B streaming (Q4_K_M, 4 hilos GGML) | ~184 MB | ~230 MB | ~0,008 tok/s (limitado por I/O de SD) | cero (0 páginas/s) |
| SilentVision-4B streaming (Q4_K_M, 1 hilo) | ~184 MB | ~230 MB | ~0,005 tok/s | cero |
| Baseline llama.cpp Q4_K_M (modelo de 52M) | ~95 MB | ~320 MB | 14,28 tok/s | cero |

El autor documenta una lectura secuencial de 21,7 MB/s y unos 2,15 GB transmitidos por token generado, lo que explica la diferencia de aproximadamente 1.800 veces en velocidad frente al baseline de 52M. Con GGML a 4 hilos se alcanzan 1.717 MB/s frente a 503 MB/s a un hilo en la fase de decodificado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: el sistema segmentado requiere ~184 MB de RAM activa y deja ~230 MB libres en una Pi Zero 2 W con 415 MiB útiles; el checkpoint de 52M en safetensors ocupa ~95 MB.
- Almacenamiento: el repositorio pesa 1,8 GB; el streaming necesita una tarjeta SD con lectura secuencial sostenida de al menos 21,7 MB/s para el rendimiento declarado.
- GPU recomendadas: no disponibles; el diseño está pensado para CPU ARM Cortex-A53 a 1,0 GHz. Para el checkpoint de 0,5B en safetensors, cualquier GPU consumer con 2-4 GB de VRAM es suficiente, aunque no se documentan pruebas.
- GPU consumer: el checkpoint de 52M cabe en cualquier GPU integrada o dedicada; el sistema de 4B segmentado no está pensado para GPU.
- Despliegue: runtime propio `silentvision` (instalación vía `install.sh`), backend `llama_cpp` alternativo, y uso en Python con `numpy`, `gguf` y `transformers`. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: ~0,008 tok/s en Pi Zero 2 W con 4 hilos; 14,28 tok/s para el baseline de 52M con llama.cpp. La latencia del motor aritmético es inferior a 0,7 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SilentVision-4B | 52M en repo; 4B en sistema segmentado | 512 tokens | Apache 2.0 | Streaming por capas para 512 MiB de RAM | Hugging Face (safetensors, GGUF, ONNX) |
| Qwen2.5-0.5B (base declarada en metadatos) | 0,5B | 32.768 tokens | Apache 2.0 | Modelo denso estándar | Hugging Face, ampliamente soportado |
| Qwen3-4B (base declarada en model card) | 4B | 32.768 tokens | Apache 2.0 | Modelo denso con modo de razonamiento | Hugging Face, vLLM, llama.cpp |
| Llama 3.2 1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Modelo denso para borde | Hugging Face, llama.cpp, Ollama |

La comparación directa es difícil porque SilentVision no compite en calidad sino en huella de memoria: ofrece un contexto de 512 tokens frente a los 32.768 de sus bases Qwen y no publica métricas de calidad. Para despliegues en dispositivos con más de 1 GB de RAM, Qwen2.5-0.5B o Llama 3.2 1B con llama.cpp son alternativas mucho más rápidas y mejor documentadas.

## Limitaciones y advertencias

- Discrepancia de identidad del modelo: el nombre indica 4B, la model card describe Qwen3-4B, pero los safetensors del repositorio contienen 52.078.080 parámetros y los metadatos declaran Qwen2.5-0.5B como base. Verificar los pesos antes de cualquier uso en producción.
- Rendimiento práctico muy bajo: ~0,008 tok/s en Pi Zero 2 W implica más de dos minutos por token; no es viable para interacción en tiempo real.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos, conversaciones extensas o generación de código con contexto amplio.
- Solo inglés y árabe; no hay evaluación de calidad en otros idiomas ni datos de sesgos lingüísticos.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad, y la recuperación factual depende de una base SQLite cuyo contenido y cobertura no se detallan.
- El alineamiento descrito (fases 1, 2, 4 y 5, sin fase 3) no va acompañado de métricas de seguridad ni de tasas de rechazo medidas.
- Dependencia de la tarjeta SD: el throughput está limitado por el I/O; tarjetas lentas degradan aún más la velocidad y pueden provocar fallos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks de calidad hace arriesgado desplegarlo sin evaluación propia.
- El runtime se instala mediante un script descargado con `curl` desde el repositorio; conviene auditar `install.sh` antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srmortal/SilentVision-4B
- Modelo base declarado en metadatos: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base declarado en la model card: https://huggingface.co/Qwen/Qwen3-4B
- Script de instalación: https://huggingface.co/srmortal/SilentVision-4B/resolve/main/install.sh
- Repositorio GGML: https://github.com/ggerganov/ggml
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
