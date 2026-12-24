# zephel01/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantización en formato GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, conocido como "Mistral 5 Nano", publicado por el usuario zephel01. El modelo original es un transformer de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, con 98.492.739.727 parámetros totales según los metadatos del Hub de Hugging Face y aproximadamente 7.000 millones de parámetros activos por token (indicado por el sufijo A7B). Está orientado a generación de texto conversacional en inglés y japonés.

La particularidad de esta publicación es la estrategia de cuantización híbrida: los expertos enrutados se mantienen en el formato MXFP4 original de Mistral sin recuantizar, mientras que el resto de matrices (atención, gated delta product, partes compartidas y embeddings) se cuantizan a Q6_K o Q4_K con una importance matrix (imatrix). El objetivo es acelerar la decodificación cuando los expertos residen parcialmente en RAM, algo habitual con modelos MoE de este tamaño en GPUs de consumo.

Es relevante ahora porque permite ejecutar un modelo MoE de casi 98.500 millones de parámetros en configuraciones de 32 GB de VRAM más 64 GB de RAM, con velocidades reportadas de 168-184 tokens por segundo en una RTX 5090 y una ventana de contexto de 128K. La publicación incluye dos variantes (Q6_K-MXFP4 y Q4_K-MXFP4) con métricas de divergencia KL frente a la conversión sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con gated delta product y partes compartidas; expertos enrutados en MXFP4 |
| Parametros totales | 98.492.739.727 |
| Parametros activos | Aproximadamente 7B (según el sufijo A7B de la denominación; dato no confirmado en la información disponible) |
| Longitud de contexto | 128K (según el benchmark de velocidad reportado por el autor) |
| Tipos de cuantizacion | Expertos enrutados: MXFP4 (sin recuantizar). Resto de matrices: Q6_K (variante recomendada) o Q4_K (variante ligera). Embeddings: Q8_0. Matriz de salida: Q6_K |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (archivos divididos en dos partes, 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 98.492.739.727 parámetros totales. La model card de la cuantización menciona explícitamente "gated delta product" y "shared parts" (partes compartidas), lo que indica una arquitectura con componentes densos compartidos entre todos los tokens y expertos enrutados que solo se activan parcialmente. Los pesos de los expertos se distribuyen en formato MXFP4 (formato de punto flotante microscalado de 4 bits de Mistral), sin recuantizar en esta publicación.

El proceso de cuantización partió de los safetensors originales de Mistral y se realizó con el convertidor de llama.cpp (en BF16 más MXFP4), seguido de `llama-quantize` aplicado únicamente a las matrices densas. Se utilizó una importance matrix (imatrix) de 400 fragmentos de 512 tokens con texto mixto, mayoritariamente inglés con algo de japonés, código, chat y matemáticas. Los archivos requieren una versión de llama.cpp con soporte `nemochonk` (PR #35028, del 17 de diciembre de 2026). No se emplean pesos de borrador MTP en Abyss para estos archivos. Los detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y japonés (pipeline text-generation, tag conversational).
- Razonamiento y generación de código (la imatrix incluyó fragmentos de código y matemáticas, aunque no se publican benchmarks específicos de estas tareas).
- Soporte de contexto largo: el autor reporta funcionamiento con 128K de contexto en sus pruebas de velocidad.
- Integración con llama.cpp mediante `--jinja` y soporte de la arquitectura nemochonk.
- Ejecución con expertos repartidos parcialmente en RAM (`--n-cpu-moe`), lo que habilita despliegues híbridos GPU/CPU.
- Compatibilidad con motores de inferencia que carguen GGUF con soporte nemochonk, como llama.cpp y Abyss (motor del propio autor).
- Capacidades de agente multi-paso o tool calling: no disponible en la información proporcionada.
- Vision o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en inglés o japonés: el modelo cubre ambos idiomas y puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, adecuado para chats con historial extenso o documentos largos.
- Generación de código en local: la imatrix incluyó fragmentos de código y el formato GGUF permite desplegarlo con llama.cpp en estaciones de trabajo con GPU de consumo más RAM amplia, útil para autocompletado o revisión de código sin depender de la nube.
- Procesamiento de documentos extensos en japonés o inglés: con 128K de contexto, encaja en tareas de resumen, extracción o preguntas y respuestas sobre contratos, informes o artículos largos.
- Despliegue híbrido en hardware limitado: la combinación de expertos MXFP4 en RAM y 32 GB de VRAM permite servir un MoE de 95B en máquinas de consumo o servidores con GPU de gama alta y 64 GB o más de RAM.
- Experimentación e investigación sobre cuantización MoE: la publicación documenta métricas de divergencia KL (0.0028 en Q6_K, 0.0154 en Q4_K), fidelidad de token top-1 (97,1 % y 93,2 %) y PPL, siendo una referencia reproducible para estudiar el compromiso calidad/velocidad en cuantizaciones GGUF de expertos MXFP4.
- Prototipado de asistentes bilingües (inglés-japonés) en entornos sin acceso a APIs externas, dado el formato abierto y ejecutable localmente.
- Benchmarking de motores de inferencia: el autor aporta mediciones comparativas entre llama.cpp/Abyss y la cuantización UD-Q4_K_XL de unsloth, útil para evaluar rendimiento de decodificación en configuraciones similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente a una conversión sin cuantizar en llama.cpp (BF16 más MXFP4, activaciones de 8 bits), medidas sobre 4.599 posiciones (9 fragmentos de 512 tokens, inglés y japonés). La PPL de la referencia es 11,716.

| Archivo | Tamano | Matrices densas | KL media | Mismo token top-1 | PPL |
|---|---:|---|---:|---:|---:|
| Conversión de referencia (no publicada) | 59,9 GB | BF16 | 0,00059 | 98,9 % | no disponible |
| unsloth UD-Q4_K_XL (comparación) | 53,4 GB | Q8_0 | 0,0014 | 97,8 % | 11,723 |
| Q6_K-MXFP4-imat | 54,2 GB | Q6_K | 0,0028 | 97,1 % | 11,718 |
| Q4_K-MXFP4-imat | 53,4 GB | Q4_K | 0,0154 | 93,2 % | 11,878 |
| Q6_K sin imatrix (primera subida) | 54,2 GB | Q6_K | 0,0034 | 96,2 % | 11,739 |
| Q4_K sin imatrix (no publicada) | 53,4 GB | Q4_K | 0,0196 | 91,9 % | 11,859 |

Velocidad de decodificación reportada por el autor en Abyss, RTX 5090 (PCIe Gen4 x4) con 121 GB de RAM, contexto de 128K, decodificación simple sin modelo borrador y 256 tokens generados:

| Archivo | Decodificación (tok/s) |
|---|---:|
| unsloth UD-Q4_K_XL (densas Q8_0) | 156 |
| Q6_K-MXFP4-imat | 168-173 |
| Q4_K-MXFP4-imat | 180-184 |

## Requisitos de hardware

- VRAM estimada: la guía del autor indica como objetivo una GPU de 32 GB más 64 GB de RAM o más, empleando `--n-cpu-moe 99` para repartir expertos en CPU. Los archivos pesan 54,2 GB (Q6_K) y 53,4 GB (Q4_K), por lo que no caben completos en una GPU de consumo.
- GPUs recomendadas: el autor midió con una RTX 5090 (32 GB) y 121 GB de RAM. Configuraciones equivalentes con 32 GB de VRAM (por ejemplo, GPUs profesionales de 32 GB) y 64 GB o más de RAM son el mínimo práctico. GPUs con 80 GB (A100, H100) permitirían alojar más capas en VRAM, aunque el MoE completo no entra en una sola tarjeta.
- ¿Cabe en GPU de consumo? Sí, de forma híbrida (expertos MXFP4 en RAM del sistema) en GPUs de 24-32 GB de VRAM con 64-128 GB de RAM; no cabe entera en VRAM de ninguna GPU de consumo.
- Opciones de despliegue: llama.cpp con soporte nemochonk (builds con el PR #35028, 17 de diciembre de 2026), usando `llama-server -m <primer archivo> --jinja -ngl 99 --n-cpu-moe 99`; motor Abyss del autor (`./setup-deepseek.sh --model nemochonk-nano-q6 --download-model` para Q6_K; `--model nemochonk-nano-q4` para Q4_K, Abyss v1.3.287 o posterior).
- Latencia y throughput: 168-173 tok/s con Q6_K y 180-184 tok/s con Q4_K en RTX 5090, contexto de 128K, decodificación simple, 256 tokens. Sin datos de latencia ni throughput en otras GPUs.
- Parámetros de muestreo recomendados en la model card: temperature 1.0, top_p 1.0, min_p 0.005.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Q6_K-MXFP4-imat (este) | 98,5B totales, ~7B activos | 128K | 0,0028 | Mistral 5 Ecosystem Open-Weight | GGUF en HF (2 archivos, 54,2 GB) |
| NemoChonk-Nano-95B-A7B-Preview Q4_K-MXFP4-imat (este) | 98,5B totales, ~7B activos | 128K | 0,0154 | Mistral 5 Ecosystem Open-Weight | GGUF en HF (2 archivos, 53,4 GB) |
| unsloth UD-Q4_K_XL (mismo modelo base) | 98,5B totales, ~7B activos | 128K | 0,0014 | Mistral 5 Ecosystem Open-Weight | GGUF en HF (53,4 GB); 156 tok/s frente a 168-184 de las variantes de zephel01 |
| Modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (safetensors) | 98,5B totales, ~7B activos | 128K (según pruebas del autor) | Referencia (KL 0,00059 frente a BF16+MXFP4) | Mistral 5 Ecosystem Open-Weight | Safetensors en HF |

La comparativa se limita al mismo modelo base y a la cuantización alternativa de unsloth documentada en la model card. No se dispone de datos de modelos de tamaño y tarea equivalentes de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo base está entrenado principalmente para inglés y japonés.
- Riesgo de alucinación: no se publican evaluaciones de fiabilidad factual ni de tendencia a la alucinación; como todo modelo generativo, puede producir contenido incorrecto.
- Idiomas: solo se declaran inglés y japonés; el rendimiento en otros idiomas no está documentado y puede ser degradado.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige revisar la sección 2 antes de uso comercial; el uso como Model-as-a-Service o con ingresos anuales superiores a 1.000 millones de dólares requiere una licencia separada de Mistral.
- El archivo Q4_K tiene una divergencia KL unas 5,5 veces mayor que el Q6_K (0,0154 frente a 0,0028); el autor lo recomienda solo cuando la velocidad importa más que la fidelidad.
- Requisitos de software: el GGUF solo carga en builds de llama.cpp con soporte nemochonk (PR #35028 del 17 de diciembre de 2026); versiones anteriores fallarán.
- Rendimiento dependiente del hardware: las cifras de velocidad se midieron solo en RTX 5090 con 121 GB de RAM; en otros equipos el rendimiento puede variar significativamente.
- Los expertos MXFP4 se ejecutan sin recuantizar, por lo que el tamaño total no puede reducirse más allá de los ~53-54 GB de los archivos publicados sin cambiar de estrategia.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/zephel01/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Abyss: https://github.com/zephel01/Abyss
- Pull request de soporte nemochonk en llama.cpp: PR #35028 (17 de diciembre de 2026)
