# V3sr/GLM-5.4-chonk-GGUF

## Resumen

V3sr/GLM-5.4-chonk-GGUF es un repositorio de cuantizaciones GGUF del modelo zai-org/GLM-5.4, un transformer MoE de 753.329.952.770 parámetros totales (754B) con 78 capas transformer más una capa NextN MTP (capa 78) y 256 expertos enrutados por capa MoE. Lo publica el usuario V3sr para su runtime propio chonk.cpp y para builds compatibles de llama.cpp, convirtiendo directamente desde los pesos MXFP8 del modelo original con una política de protección BF16p: el tronco y las proyecciones sensibles se mantienen en BF16 o F32 nativos, y solo los expertos enrutados se cuantizan.

El problema que resuelve es práctico: un modelo de 754B parámetros en BF16 ocuparía más de 1,5 TB, así que el repositorio ofrece versiones de baja precisión (IQ1_S, IQ2_XS, IQ3_XS y Q4_K_M) que reducen el tamaño a entre 169 GiB y 449 GiB manteniendo el 100% de los 256 expertos enrutados sin poda ciega. En el momento de la consulta solo IQ1_S (5/5 splits, 169.022 GiB) e IQ2_XS (7/7 splits, 233.147 GiB) están completos; IQ3_XS está en progreso (1/10) y Q4_K_M en cola (0/14).

Es relevante porque permite ejecutar un MoE de 754B en infraestructura razonablemente doméstica: el SKU IQ1_S está pensado para una GPU de 24 GB con 64 GB de RAM y NVMe mediante IOCP/io_uring en chonk.cpp. Es, sin embargo, un artefacto de cuantización de un tercero, no oficial, con licencia sujeta a la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo glm-loop, con 78 capas transformer más capa NextN MTP (capa 78), atención MLA y DSA indexer, 256 expertos enrutados por capa MoE y expertos compartidos |
| Parámetros totales | 753.329.952.770 (754B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ2_XS, IQ3_XXS (gate/up) + IQ3_S (down), Q4_K (gate/up) + Q5_K (down); tronco en BF16/F32 nativos (política BF16p) |
| Idiomas soportados | no disponibles |
| Licencia | other (sujeta a la licencia del modelo base zai-org/GLM-5.4) |
| Formato de pesos | GGUF, dividido en splits (5, 7, 10 o 14 ficheros según SKU), alineación verificada a 32 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 78 capas transformer más una capa NextN de multi-token prediction (capa 78) y 256 expertos enrutados por cada capa MoE. Emplea Multi-head Latent Attention (proyecciones `attn_q_a`, `attn_q_b`, `attn_kv_a_mqa`, `attn_k_b`, `attn_v_b`, `attn_output`) y un mecanismo de indexación DSA (`indexer.attn_k`, `indexer.attn_q_b`, `indexer.proj`) y gates de bucle `loop_gate_0` / `loop_gate_1`, lo que encaja con la denominación `glm-loop` del repositorio. Las tres primeras capas densas (0 a 2) y los expertos compartidos (`ffn_*_shexp`) complementan los expertos enrutados.

La cuantización se realiza en dos niveles. Los tensores sensibles se preservan a precisión nativa: en BF16 el embedding de tokens, la salida (`lm_head`), todas las proyecciones MLA, los pesos del indexador DSA, las capas densas 0-2, los expertos compartidos y la capa MTP 78; en F32 todas las normas 1D, los routers MoE (`ffn_gate_inp`), los sesgos de corrección de puntuación de expertos (`exp_probs_b`), `indexer.proj` y los gates de bucle. Solo los expertos enrutados (`ffn_{gate,up,down}_exps`) se cuantizan, y cada split se valida con GGUFReader, 58 campos KV `glm-loop` y alineación de 32 bytes antes de subirse. El autor indica que los expertos se cuantizan con pesos de importancia por capa basados en Hessiana analítica (`ffn_norm^2` para las proyecciones gate y up y varianza de activación SwiGLU intermedia por experto para las proyecciones down). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el repo está etiquetado como `conversational` y `endpoints_compatible`.
- Conversión implícita a modelos GGUF ejecutables en llama.cpp y chonk.cpp, con decodificación de capa MTP (multi-token prediction) disponible en la capa 78.
- Capacidad de ejecución parcial en GPU y parcial en RAM/NVMe: el repositorio prescribe `-ngl 99`, es decir, descarga total de capas a GPU cuando la memoria lo permita.
- No hay información en la documentación sobre tool calling, function calling, soporte de agentes, razonamiento multi-paso, matemáticas o capacidades multimodales del modelo base. Tampoco hay datos sobre thinking mode, visión o audio.
- Idiomas soportados: no disponibles.
- Atención a la precisión: el "trunk protection" (BF16/F32 en proyecciones, normas y bienes sensibles) está pensado para limitar la degradación que produce cuantizar un MoE agresivamente.

## Casos de uso

- Inferencia local de un MoE de 754B en estaciones de trabajo con una o dos GPU de 24 GB: con el SKU IQ1_S (169,022 GiB) y 64 GB de RAM más NVMe, mediante chonk.cpp con IOCP/io_uring se puede servir el modelo sin depender de un clúster. Apropiado porque el autor documenta explícitamente esa combinación de hardware y porque todos los expertos están presentes, lo que preserva el enrutado del modelo original.
- Generación de código en una estación de desarrollo: el ejemplo del README usa el prompt "Write a fast lock-free ring buffer in C++20" con `llama-cli -ngl 99 -c 16384`, lo que indica un uso directo para asistencia de programación en entornos locales sin enviar datos a terceros.
- Evaluación y ajuste de la calidad de cuantizaciones: el repositorio ofrece exactamente los mismos 1.528 tensores en los SKU IQ1_S e IQ2_XS, de modo que un investigador puede medir el impacto de IQ1_S frente a IQ2_XS manteniendo fija la arquitectura y los pesos BF16 del tronco; útil para estudiar ablaciones de cuantización en MoE de 754B.
- Servicio de chat en un endpoint local compatible con OpenAI: la etiqueta `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo detrás de una API HTTP para integraciones internas, aunque sin datos de contexto máximo verificados hay que fijarlo en la línea de comandos (por ejemplo, 16.384 tokens en el ejemplo del README).
- Investigación de MoE enrutado a gran escala en hardware de consumo: al conservar 256 expertos por capa y routers en F32, el modelo mantiene el comportamiento de enrutado del original, lo que permite estudiar el perfil de activación de expertos y comparar con los pesos MXFP8 originales.
- Reproducción de resultados y bancos comparativos: el repositorio incluye checksums SHA-256 por split y una discusión comunitaria de benchmarks en el repositorio chonk.cpp (Discussion #18), adecuada para que terceros reproduzcan tests de rendimiento con el mismo binario y los mismos pesos.
- Despliegue en servidores con mucha memoria para el tier Q4_K_M: una vez completado el SKU Q4_K_M-BF16p (14 splits, 448,67 GiB), estaría orientado a estaciones de trabajo o servidores de "coding-grade", según la propia recomendación del autor, todavía no descargable porque está en cola (0/14).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a la aplicación GitHub chonk.cpp para que la comunidad publique sus resultados de GPU/RAM y tok/s en la Discussion #18, pero en el momento de esta ficha no hay cifras verificables.

## Requisitos de hardware

- VRAM estimada: el autor documenta cada SKU con un perfil de hardware. IQ1_S (169,022 GiB, 5 splits): 1 GPU de 24 GB + 64 GB de RAM + NVMe. IQ2_XS (233,147 GiB, 7 splits): 1 a 2 GPU de 24 GB + 128 a 256 GB de RAM/NVMe. IQ3_XS (307,95 GiB, 10 splits): estación de trabajo con mucha RAM o multi-GPU. Q4_K_M (448,67 GiB, 14 splits): estación de trabajo o servidor de gama alta.
- GPU recomendadas: no disponible de forma explícita; el autor solo cita el perfil de "24 GB GPU" para los dos tiers completos y no nombra modelos concretos (A100, H100, RTX 4090, etc.).
- ¿Cabe en GPU de consumo? Sí, siempre que se combine VRAM y RAM: el tier IQ1_S está diseñado para trabajar con una GPU de 24 GB y la mayor parte de los pesos en memoria de sistema y almacenamiento NVMe, con `-ngl 99` como opción del autor. IQ2_XS necesita de 128 a 256 GB de RAM/NVMe para el mismo esquema.
- Opciones de despliegue: chonk.cpp (runtime del autor, con backend de E/S IOCP o io_uring para mmap/paginación desde NVMe) y builds de llama.cpp compatibles (`llama-cli`, `llama-server`). No hay información sobre vLLM, SGLang, TGI ni Ollama en la documentación disponible, y la arquitectura `glm-loop` con capas MTP probablemente no esté soportada por todas las distribuciones de llama.cpp al día.
- Latencia y throughput: no disponible en la información proporcionada; el autor pide a la comunidad publicar sus tok/s.

## Comparativa con modelos similares

No se dispone de información de rendimiento verificada en el repositorio, por lo que la comparativa se limita a disponibilidad y tamaño de artefactos, no a benchmarks. El único comparable directo al que se puede referenciar sin cifras propias es el propio repositorio de zai-org/GLM-5.4 en pesos MXFP8 originales (del que procede esta cuantización) y las cuantizaciones comunitarias de ggml/llama.cpp, de las que la ficha no recibe datos.

| Modelo | Tipo | Parámetros totales | Tamaño artefacto | Licencia | Estado |
|---|---|---|---|---|---|
| V3sr/GLM-5.4-chonk-GGUF (IQ1_S-BF16p) | GGUF, 256 expertos conservados, tronco BF16/F32 | 754B | 169,022 GiB | other (base zai-org/GLM-5.4) | Completo 5/5 |
| V3sr/GLM-5.4-chonk-GGUF (IQ2_XS-BF16p) | GGUF, 256 expertos conservados, tronco BF16/F32 | 754B | 233,147 GiB | other | Completo 7/7 |
| zai-org/GLM-5.4 | Pesos MXFP8 originales | 753.329.952.770 | no disponible | other | Modelo base |
| Otras cuantizaciones GGUF de GLM-5.4 por terceros | GGUF | 754B | no disponible | según autor | no disponible |
| Modelos densos de tamaño comparable (p. ej. 70-120B) | GGUF | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada comparativas con MMLU, HumanEval u otros benchmarks frente a modelos similares; el autor no publica cifras y no sería riguroso inferirlas.

## Limitaciones y advertencias

- Licencia "other": el uso comercial queda sujeto a los términos de la licencia de zai-org/GLM-5.4, que no se detalla en la información proporcionada. Antes de desplegar en producción hay que leer la licencia del modelo base, no la de este repositorio.
- Cuantización de terceros: el repositorio no es oficial. El usuario V3sr es un autor independiente y el modelo ha sido convertido desde MXFP8 con una política de protección definida por el propio cuantizador (BF16p), no por zai-org. Cualquier discrepancia con el original hay que atribuirla a esa conversión.
- Calidad degradada en los expertos enrutados: aunque el tronco y los expertos compartidos están en BF16/F32, los expertos enrutados de IQ1_S e IQ2_XS están en precisión extremadamente baja (IQ1_S, IQ2_XS), lo que supone un riesgo de pérdida de calidad notoria frente al modelo original.
- Riesgo de alucinación: no hay evaluación de este modelo cuantizado en la información disponible; el riesgo de alucinación del modelo base no se cuantifica y conviene tratarlo con las precauciones habituales de cualquier LLM de 754B.
- Idiomas: los idiomas soportados no están declarados en la ficha de este repositorio; debe consultarse la ficha de zai-org/GLM-5.4.
- Ventana de contexto no documentada: no se declara longitud de contexto; el ejemplo del README pasa `-c 16384` manualmente. Usar una ventana mayor sin conocer el máximo de entrenamiento es arriesgado.
- Disponibilidad parcial: IQ3_XS está en 1/10 splits (comprobar antes de descargar) y Q4_K_M en cola (0/14). Solo IQ1_S (5/5) e IQ2_XS (7/7) son descargables completos.
- Compatibilidad de runtime: la arquitectura `glm-loop` con 58 campos KV y capa MTP 78 requiere el soporte de chonk.cpp o de builds de llama.cpp que lo incluyan; otros runtimes habituales (vLLM, TGI, Ollama) no figuran como compatibles en la información disponible.
- Requisitos de E/S: los tier de 169 y 233 GiB con GPU de 24 GB implican paginación desde NVMe con IOCP/io_uring; el rendimiento real dependerá de la velocidad del disco y la RAM, con latencia elevada si el sistema comienza a paginar desde SSD.
- Verificación: el autor incluye SHA-256 por split y valida estructura, metadatos y alineación de 32 bytes; no obstante, se recomienda recomputar los checksums en destino.
- Datos no disponibles: no hay información de sesgos, ni de rendimiento, ni de contexto, ni de parámetros activos del MoE, ni de parámetros idiomáticos. Nada de esto debe suponerse.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/V3sr/GLM-5.4-chonk-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Runtime y binarios de chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusión de benchmarks comunitarios (Discussion #18): https://github.com/V3sr/chonk.cpp/discussions/18
- Notas de arquitectura y caso de estudio: https://v3sr.ca/work/chonk-cpp/
- Contacto para despliegues on-prem: andy@v3sr.ca
