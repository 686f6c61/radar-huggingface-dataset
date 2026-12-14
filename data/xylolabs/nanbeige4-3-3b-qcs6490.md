# Xylolabs/Nanbeige4.3-3B-QCS6490

## Resumen

Nanbeige4.3-3B-QCS6490 es un paquete de despliegue precompilado del modelo Nanbeige4.3-3B (3B parametros, licencia Apache 2.0) para el acelerador NPU Hexagon HTP v68 integrado en el SoC Qualcomm QCS6490, orientado a placas de desarrollo y dispositivos edge. Lo publica Xylolabs, que ha rotado, cuantizado y compilado los binarios de contexto QNN para ejecutar el modelo completo (incluida la LM head) sobre la NPU, sin fallback a CPU, mediante ONNX Runtime con el execution provider QNN.

La particularidad del modelo base es su arquitectura de transformer con bucles (looped transformer): 22 capas fisicas que se ejecutan dos veces para dar 44 capas efectivas, reutilizando el mismo conjunto de pesos entre ambos bucles pero con bancos de cache KV separados. El paquete aprovecha esta estructura para duplicar la profundidad efectiva sin duplicar el peso en memoria, algo especialmente relevante en un dispositivo con 12 GB de RAM compartida.

El interes practico es la demostracion de inferencia LLM completamente en NPU sobre hardware de bajo consumo: 58,38 tokens/s en prefill y 2,84 tokens/s en decodificacion, con un consumo de memoria del host de 426 MB y temperaturas de 55-58 grados. Es una referencia util para quien quiera llevar modelos de 3B a dispositivos embebidos con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 22 capas fisicas ejecutadas 2 veces = 44 capas efectivas |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuracion medida (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 per-channel en la mayoria de proyecciones del decoder; W8A16 en L1, L20, L21 (down_proj) y en la LM head; KV en UINT8; embeddings en FP16 mapeados en memoria |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68, mas ficheros .npy (embeddings, matriz de transicion) y tablas RoPE en .npz |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer con bucles: 22 capas fisicas que se aplican en dos pasadas, dando 44 capas efectivas. Entre el bucle 0 y el bucle 1 se aplica una matriz ortogonal de transicion de 3072x3072 (loop_transition.fp16.npy, 18,9 MB) que transforma las activaciones antes de reutilizar los pesos. Esta compilacion distribuye las 22 capas fisicas en cuatro shards HTP (6+6+5+5) y ejecuta tanto los shards como la LM head en la NPU, con session.disable_cpu_ep_fallback=1 para garantizar cero ejecucion en CPU.

El trabajo de Xylolabs se centra en la estabilidad numerica de la cuantizacion: el modelo presenta un outlier de canal residual muy grande (magnitud pico de 30.926 entre ambos bucles). Para controlarlo aplican una rotacion ortogonal de Hadamard exacta (R_3 x H_1024) fusionada en todas las proyecciones lineales y en los pesos de RMSNorm, lo que reduce los picos de activacion entre 39x y 140x. Sobre esa base aplican cuantizacion W4A16 per-channel en el decoder, W8A16 en las tres down_proj de mayor rango (L1, L20, L21) y en la LM head, y UINT8 alineado para los tensores KV. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y coreano.
- Razonamiento aritmetico basico verificado en silicio: el modelo responde correctamente a 23 * 17 = 391.
- Respuestas de control de calidad (QA) en ingles verificadas contra BF16 en CPU.
- Razonamiento en coreano con 3 de 3 aciertos top-1 frente a BF16 en CPU QDQ.
- Inferencia completamente en NPU con dos modos compilados: AR=1 para decodificacion y AR=64 para prefill.
- Reutilizacion de pesos entre bucles con bancos KV separados (0..21 y 22..43).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos edge: el modelo corre integramente en la NPU Hexagon del QCS6490 con 426 MB de RSS en el host, lo que permite desplegar un chatbot local en placas de bajo consumo sin depender de la nube.
- Procesamiento de lenguaje natural en kioscos o terminales industriales: con contexto de 1024 tokens y latencia de 352 ms por token, es adecuado para interacciones de turnos cortos donde la privacidad de los datos es critica.
- Traduccion y atencion multilingue ingles-chino-coreano: los tres idiomas declarados cubren escenarios de soporte en mercados asiaticos sin salir del dispositivo.
- Pruebas de referencia (benchmarking) de NPUs Qualcomm: el paquete incluye un runner y comparativas de rendimiento frente a cuatro nucleos Cortex-A78 (3,14x en prefill), util para evaluar el rendimiento real de HTP v68.
- Prototipado de aplicaciones de voz o texto en robótica y automocion: el bajo consumo y las temperaturas de 55-58 grados permiten integracion en sistemas embebidos con requisitos termicos estrictos.
- Educacion e investigacion sobre cuantizacion: el uso de rotacion de Hadamard, W4A16 y W8 selectivo sirve como caso de estudio reproducible de tecnicas de cuantizacion para modelos con outliers severos.
- Validacion de pipelines ONNX Runtime QNN: el runner en Python puro (NumPy + tokenizers + onnxruntime-qnn) facilita integrar el modelo en flujos de CI para verificar paridad numerica con BF16.

## Benchmarks y rendimiento

Medidos en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel 6.18.2-3-qcom) en modo QNN burst con cero fallback a CPU y ctx_len=1024:

| Metrica | Valor |
|---|---|
| Profundidad efectiva / reutilizacion de pesos | 44 capas efectivas desde 22 fisicas (2 bucles, 2x reutilizacion) |
| Huella del binario de contexto | 2.097 MB (AR=1 + head) / 1.598 MB (AR=64) |
| Carga inicial / swap prefill-to-decode | 0,69 s / 1,88 s |
| Prefill (pp128) | 58,38 tokens/s (2.193 ms; 3,14x frente a 4 nucleos Cortex-A78) |
| Decodificacion (tg32) | 2,84 tokens/s (352,2 ms por token) |
| RSS del host / temperatura pico | 426 MB / 55,1 a 58,3 grados |
| Paridad en silicio | Aritmetica exacta (23 * 17 = 391), QA en ingles y razonamiento en coreano (3/3 top-1 frente a BF16 en CPU QDQ) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP v68 integrada en el SoC QCS6490 (obligatoria; el paquete no funciona sin ella).
- RAM: 12 GB en la placa de referencia; el host usa 426 MB de RSS y los binarios de contexto ocupan entre 1.598 y 2.097 MB.
- Almacenamiento: repositorio de 4,9 GB.
- Sistema operativo: Linux con /dev/fastrpc-cdsp habilitado (probado en Radxa OS R2, kernel 6.18.2-3-qcom).
- Software: onnxruntime 1.27.0, onnxruntime-qnn 2.9.0, numpy, tokenizers y huggingface-hub.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; este paquete esta compilado exclusivamente para HTP v68.
- Cabe en GPU de consumo: no aplica; para ejecucion en GPU habria que usar el modelo base Nanbeige4.3-3B en otro formato.
- Opciones de despliegue: runner propio run_qnn_llm.py con ONNX Runtime QNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 352,2 ms por token en decodificacion y 2.193 ms para 128 tokens de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QCS6490 | 3B (22 fisicas, 44 efectivas) | 1024 tokens (medido) | NPU Hexagon HTP v68 (QCS6490) | Apache 2.0 | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B (base) | 3B | no disponible en la informacion proporcionada | GPU/CPU en safetensors | Apache 2.0 | Hugging Face (Nanbeige) |
| Alternativas de 3B en edge (p. ej. Qwen2.5-3B, Llama-3.2-3B) | 3B | 32K-128K segun modelo | Requiere compilacion propia para HTP | Apache 2.0 / licencia Llama | Hugging Face |

La comparativa directa con otros modelos de 3B en NPU Qualcomm no esta disponible en la informacion proporcionada; el repositorio npu-benchmarks de Xylolabs se cita como fuente de datos cruzados entre NPUs.

## Limitaciones y advertencias

- Dependencia total del hardware: el paquete solo funciona en SoCs con Hexagon HTP v68 (QCS6490); no es portable a otras NPUs ni a GPU sin recompilar.
- Contexto limitado: la configuracion medida usa ctx_len=1024, insuficiente para documentos largos o conversaciones extensas.
- Rendimiento de decodificacion bajo: 2,84 tokens/s implica esperas perceptibles en respuestas largas; el prefill es mucho mas rapido que la generacion.
- Idiomas limitados a ingles, chino y coreano; no se declara soporte de castellano.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como modelo de 3B, es esperable una fiabilidad limitada en conocimiento factual.
- La cuantizacion W4A16 puede degradar la calidad frente a BF16; solo se verifica paridad en pruebas puntuales (aritmetica, QA y razonamiento en coreano), no en benchmarks completos.
- Requiere habilitar /dev/fastrpc-cdsp y versiones especificas de onnxruntime y onnxruntime-qnn; incompatibilidades de version pueden impedir la ejecucion.
- Uso comercial permitido por la licencia Apache 2.0, pero la responsabilidad de validar el rendimiento en produccion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Benchmarks del paquete: BENCHMARKS.md (incluido en el repositorio)
- Manifiesto de ficheros: MANIFEST (incluido en el repositorio)
- Datos cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
