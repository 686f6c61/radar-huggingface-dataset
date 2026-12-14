# Xylolabs/MiniCPM5-1B-QC

## Resumen

MiniCPM5-1B-QC es una distribucion precompilada de openbmb/MiniCPM5-1B orientada a aceleracion NPU Qualcomm Hexagon HTP v68. Incluye binarios de contexto QNN compilados, un runner en Python puro basado en NumPy, tokenizers y ONNX Runtime QNN, ademas de las tablas de embeddings y RoPE. El modelo base es un transformer de 24 capas con atencion GQA (16 cabezas de consulta y 2 de clave/valor, head_dim=128) de aproximadamente 1.000 millones de parametros.

La relevancia de esta publicacion radica en que demuestra ejecucion integra en NPU de borde sin fallback a CPU: todos los shards del transformer y la cabeza LM se ejecutan en Hexagon HTP v68 mediante ONNX Runtime QNN. Se distribuye cuantizado con QuaRot + W4A16 (INT4 por canal, con la proyeccion down_proj de la capa 4 en INT8), caches KV en UINT8 y cabeza LM en W8A16, lo que reduce la huella del contexto compilado a 549,6 MB (AR=1) o 350,4 MB (AR=64).

El modelo esta pensado para despliegue en dispositivos con NPU Qualcomm (por ejemplo, QCS6490 DragonWing) y ofrece metricas publicadas de prefill de 611,27 tokens/s y decodificacion de 22,04 tokens/s con contexto de 1024 tokens. Su licencia Apache 2.0 y su soporte para ingles, chino y coreano lo hacen apto para integracion comercial en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA: 24 capas, 16 cabezas de consulta, 2 cabezas KV, head_dim=128 |
| Parametros totales | Aproximadamente 1.000 millones (modelo base MiniCPM5-1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens en las mediciones publicadas (ctx_len=1024) |
| Tipos de cuantizacion | QuaRot + W4A16 (INT4 por canal, down_proj de capa 4 en INT8), KV en UINT8, LM head W8A16 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN HTP v68, embeddings FP16 en .npy, tablas RoPE en .npz, tokenizer.json y config.json |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 24 capas con atencion de consulta agrupada (GQA) de 16 cabezas de consulta y 2 cabezas de clave/valor, con dimension de cabeza de 128. La distribucion QC no reentrena el modelo: parte de openbmb/MiniCPM5-1B (commit ac83f813ba7d) y aplica un pipeline de cuantizacion y compilacion para Hexagon HTP v68.

El proceso de cuantizacion combina una rotacion ortogonal de Hadamard para suprimir valores atipicos en el residual, plegado AWQ en las proyecciones lineales y GPTQ INT4 por canal ponderado por Hessiano, manteniendo la proyeccion down_proj de la capa 4 en INT8 por canal. Las caches KV usan E/S nativas en UINT8 y la cabeza LM emplea W8A16 por canal. El transformer se divide en dos shards HTP v68, con variantes de contexto compiladas para AR=1 (decodificacion) y AR=64 (prefill). La paridad frente a PyTorch BF16 reportada es de 3/3 coincidencias exactas en top-1, con coseno de 0,9665 en ingles, 0,9929 en matematicas y 0,8942 en coreano.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento basico y respuesta a preguntas factuales (por ejemplo, capitales de paises en ingles y coreano).
- Ejecucion integra en NPU Hexagon HTP v68 sin fallback a CPU (session.disable_cpu_ep_fallback=1).
- Prefill y decodificacion acelerados mediante contextos QNN compilados para AR=64 y AR=1.
- Soporte de inferencia por lotes de prompt (pp128) y generacion (tg32) segun los benchmarks publicados.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde con NPU Qualcomm: el modelo se ejecuta integramente en Hexagon HTP v68 con 176 MB de RSS en host, lo que permite desplegar generacion de texto en equipos con 12 GB de RAM y sin GPU dedicada.
- Clasificacion y resumen de texto en ingles, chino y coreano en entornos industriales o IoT: la ventana de 1024 tokens cubre documentos cortos y mensajes de usuario, con prefill de 611,27 tokens/s que reduce la latencia inicial.
- Traduccion y asistencia multilingue en kioscos o terminales de atencion: el soporte de los tres idiomas y la paridad de salida verificada en ingles y coreano permiten respuestas consistentes en escenarios de atencion al cliente.
- Generacion de respuestas en aplicaciones de accesibilidad sin conexion: el bajo consumo (176 MB de RSS, 59,8 grados C de temperatura pico) y la ausencia de dependencia de la nube facilitan el despliegue en dispositivos portatiles.
- Prototipado de pipelines de IA en el borde con ONNX Runtime QNN: el runner run_qnn_llm.py y el manifiesto con digests SHA-256 simplifican la validacion y la integracion en sistemas embebidos.
- Evaluacion comparativa de cuantizacion en NPU: las variantes AR=1 y AR=64 y los datos de paridad frente a BF16 permiten medir el impacto de la cuantizacion W4A16 en tareas de matematicas y multilingues.
- Automatizacion de tareas de generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente en la NPU, los datos no salen del dispositivo.

## Benchmarks y rendimiento

Mediciones publicadas en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel 6.18.2-3-qcom), modo QNN burst, sin fallback a CPU, ctx_len=1024, 2026-12-14:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 (INT4 por canal, down_proj capa 4 en W8) + KV UINT8 + LM head W8A16 |
| Huella del contexto compilado | 549,6 MB (AR=1 + head) / 350,4 MB (AR=64) |
| Tiempo de carga | 1,22 s |
| Prefill (pp128) | 611,27 tokens/s (209,4 ms); 6,31x frente a 4 x Cortex-A78 (96,83 tokens/s) |
| Decode (tg32) | 22,04 tokens/s (45,38 ms por token) |
| RSS en host / temperatura pico | 176 MB / 59,8 grados C |
| Paridad frente a PyTorch BF16 | 3/3 coincidencias exactas top-1; coseno 0,9665 EN, 0,9929 math, 0,8942 KO |

Salidas en silicio verificadas: "The capital of France is Paris." y "대한민국의 수도는 서울입니다.". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 con /dev/fastrpc-cdsp habilitado (plataforma de referencia QCS6490 DragonWing, Radxa Dragon Q6A).
- RAM: 12 GB en la plataforma medida; RSS en host de 176 MB durante la inferencia.
- Almacenamiento: repositorio de 1,3 GB; contextos compilados de 549,6 MB (AR=1) y 350,4 MB (AR=64).
- No cabe en GPU consumer convencional: los binarios QNN HTP v68 estan compilados especificamente para la NPU Hexagon y no se ejecutan en CUDA, ROCm ni CPU generica.
- Despliegue: ONNX Runtime 1.27.0 con onnxruntime-qnn 2.9.0, NumPy, tokenizers y huggingface-hub; runner run_qnn_llm.py.
- Latencia y throughput: prefill pp128 de 611,27 tokens/s (209,4 ms); decode tg32 de 22,04 tokens/s (45,38 ms por token).
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI para estos binarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-QC (Xylolabs) | ~1B | 1024 tokens (medido) | QNN HTP v68, W4A16 | Apache 2.0 | Ejecucion 100% en NPU Hexagon; prefill 611,27 tok/s, decode 22,04 tok/s |
| openbmb/MiniCPM5-1B | ~1B | No disponible | PyTorch BF16 (modelo base) | Apache 2.0 | Referencia de paridad; no incluye binarios QNN |
| Alternativas de ~1B en NPU | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta compilado exclusivamente para Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin recompilacion.
- La ventana de contexto medida es de 1024 tokens; no se documenta soporte para contextos mayores.
- La cuantizacion W4A16 introduce perdida de precision: el coseno frente a BF16 baja a 0,8942 en coreano, frente a 0,9929 en matematicas.
- Solo se soportan ingles, chino y coreano; no hay cobertura documentada de espanol.
- Riesgo de alucinacion inherente a modelos de ~1B, especialmente en tareas de conocimiento factual fuera de los idiomas entrenados.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE con la atribucion a openbmb/MiniCPM5-1B y a Xylolabs Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.
- Requiere ONNX Runtime 1.27.0 y onnxruntime-qnn 2.9.0 exactos; versiones distintas pueden romper la compatibilidad de los contextos compilados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Manifiesto de integridad: MANIFEST (referenciado en la model card)
- Datos comparativos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE (Apache 2.0) y NOTICE en el repositorio
