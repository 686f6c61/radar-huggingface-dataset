# YoozLabs/parakeet-tdt-0.6b-v3

## Resumen

YoozLabs/parakeet-tdt-0.6b-v3 es un espejo del modelo de reconocimiento automático del habla (ASR) `mlx-community/parakeet-tdt-0.6b-v3`, a su vez convertido desde el modelo original de NVIDIA `nvidia/parakeet-tdt-0.6b-v3`. Se distribuye empaquetado con un encoder de audio FastConformer en formato Core ML FP16 optimizado para la Apple Neural Engine (ANE), pensado para su uso dentro de Nava y Yooz Engine.

El modelo resuelve la transcripción de voz a texto en dispositivos Apple con aceleración por hardware específica. Su relevancia radica en que combina un modelo ASR de 627 millones de parámetros con un encoder Core ML que cubre el 99,13 % de las operaciones en la Neural Engine (2043 de 2061 operaciones, 0 en GPU), lo que permite inferencia de alta velocidad sin consumo de memoria GPU Metal.

La arquitectura subyacente es FastConformer con decodificación TDT (Token-and-Duration Transducer), una variante de transducer que predice de forma conjunta tokens y duraciones, lo que reduce el número de pasos de decodificación frente a transducers clásicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoder Core ML); BF16 en la variante MLX de referencia |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (MLX) y Core ML (`ParakeetEncoder.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo emplea FastConformer, una variante de Conformer con downsampling de secuencias que reduce la longitud de la entrada antes del encoder, combinada con un decodificador TDT. La decodificación TDT predice simultáneamente el token emitido y su duración, lo que permite saltar frames en lugar de emitir un token por frame, reduciendo el coste computacional de la decodificación.

El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La ficha del autor indica únicamente que los pesos provienen de `nvidia/parakeet-tdt-0.6b-v3` vía `mlx-community/parakeet-tdt-0.6b-v3`. La innovación técnica destacable de esta versión es el encoder Core ML FP16 en formato `MLProgram` con destino `.cpuAndNeuralEngine`, que alcanza una cobertura de operaciones en la Neural Engine del 99,13 % (2043/2061 operaciones según `MLComputePlan`, con 0 operaciones en GPU).

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante pipeline `automatic-speech-recognition`.
- Decodificación TDT con predicción conjunta de token y duración, orientada a reducir pasos de decodificación.
- Ejecución acelerada en Apple Neural Engine mediante el encoder Core ML incluido.
- Inferencia con MLX (librería declarada en los metadatos del Hub).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción local en macOS/iOS: el encoder Core ML se ejecuta en la Neural Engine con 0 B de memoria GPU Metal adicional, lo que permite transcribir audio en dispositivos Apple sin competir por la GPU.
- Aplicaciones de dictado y notas de voz: con un throughput medido de 184,96× RTFx en caliente sobre Apple M4 Pro, un clip de 15 s se procesa en 34,8 ms, adecuado para transcripción cuasi interactiva.
- Subtitulado y actas de reuniones: la ventana de audio se procesa por buckets (5 s, 10 s, 15 s con latencias de 13,5 ms, 20,9 ms y 34,8 ms respectivamente), lo que facilita el troceado en streaming por segmentos.
- Integración en pipelines de Nava / Yooz Engine: el paquete incluye el encoder ANE listo para su carga en aplicaciones que ya usan el runtime de Yooz.
- Procesamiento por lotes de archivos de audio en servidores Apple Silicon: la alta cobertura ANE y la ausencia de uso de GPU permiten paralelizar la transcripción con otras cargas gráficas.
- Evaluación y reproducción de resultados: la paridad de precisión frente a MLX BF16 está documentada (delta WER no sesgado de -0,0706 pp, IC 95 % [-0,2306, 0,0000] pp; similitud coseno por frame de 0,999861 de media y 0,999329 mínima), lo que permite validar la sustitución del encoder MLX por el Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER sobre datasets públicos, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas internas de paridad y throughput:

| Metrica | Valor |
|---|---|
| Cobertura de operaciones en Neural Engine | 99,13 % (2043/2061, 0 en GPU) |
| Delta WER no sesgado vs MLX BF16 (75 clips EN, 1.000 remuestreos bootstrap) | -0,0706 pp (IC 95 % [-0,2306, 0,0000] pp) |
| Similitud coseno por frame vs MLX BF16 | 0,999861 media / 0,999329 mínima |
| Throughput en caliente (Apple M4 Pro) | 184,96× RTFx |
| Latencia por bucket de audio (M4 Pro) | 13,5 ms (5 s) / 20,9 ms (10 s) / 34,8 ms (15 s) |
| Delta de memoria GPU Metal | 0 B |

## Requisitos de hardware

- VRAM estimada: el encoder Core ML se ejecuta en la Neural Engine con 0 B de memoria GPU Metal adicional; el tamaño del repositorio es de 3,7 GB, lo que da una cota superior del espacio en disco necesario para pesos safetensors y Core ML.
- GPU recomendadas: no aplica para el encoder ANE; la variante MLX de referencia requiere Apple Silicon con Metal.
- Cabe en hardware consumer Apple: sí, en chips Apple Silicon con Neural Engine; el throughput publicado corresponde a un Apple M4 Pro.
- Opciones de despliegue: MLX (librería declarada), Core ML con `MLProgram` y destino `.cpuAndNeuralEngine`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 184,96× RTFx en caliente en M4 Pro; 13,5 / 20,9 / 34,8 ms para buckets de 5 / 10 / 15 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoozLabs/parakeet-tdt-0.6b-v3 | 627 M | no disponible | 184,96× RTFx en M4 Pro (encoder ANE) | CC-BY-4.0 | Hugging Face (espejo) |
| mlx-community/parakeet-tdt-0.6b-v3 | 627 M (mismo modelo) | no disponible | Referencia BF16 MLX | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M (mismo modelo) | no disponible | no disponible en esta ficha | CC-BY-4.0 | Hugging Face |

Los tres modelos comparten pesos base; la diferencia es el formato de empaquetado y el runtime objetivo (Core ML ANE frente a MLX o PyTorch/NVIDIA). No se dispone de datos de benchmarks de terceros para comparar con otros modelos ASR de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; al ser un modelo ASR, el riesgo se manifiesta como inserciones o sustituciones en la transcripción, pero no hay datos publicados.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles en los metadatos; la evaluación de paridad se realizó sobre un holdout de 75 clips en inglés, por lo que no hay evidencia publicada para otros idiomas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio citar la autoría y mantener el aviso de licencia.
- Caveats para producción: el encoder Core ML está orientado a Apple Neural Engine y `.cpuAndNeuralEngine`; no hay datos de rendimiento fuera de Apple Silicon. El repositorio es un espejo de terceros (YoozLabs) y no el repositorio oficial de NVIDIA. La fecha de creación del repositorio en el Hub es 2026-12-19 y no registra descargas ni likes, por lo que su mantenimiento y soporte no están verificados.

## Enlaces

- Hugging Face: https://huggingface.co/YoozLabs/parakeet-tdt-0.6b-v3
- Modelo MLX de referencia: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v3
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
