# xThr45hx/Bonsai-27B-Tensor_G6

## Resumen

Bonsai-27B-Tensor_G6 es un paquete de programas NPU compilados que permiten ejecutar el modelo Bonsai-27B (cuantizado a 1 bit) sobre la NPU del Google Tensor G6, el SoC que equipa el Pixel 11. Lo publica el usuario xThr45hx y se apoya en el modelo base de PrismML, Bonsai-27B, que a su vez deriva de Qwen3.6-27B de Alibaba Cloud. El problema que resuelve es concreto: llevar un modelo de 27.000 millones de parametros a inferencia completamente en dispositivo (on-device) en un telefono, delegando todas las multiplicaciones de matrices de pesos a la NPU en lugar de a la CPU o la GPU.

La innovacion clave es la codificacion a 1 bit de los pesos (con escalas fp16 y compresion Huffman), lo que reduce el conjunto de pesos a 3.758 MB a aproximadamente 1,17 bits por peso. El paquete incluye 69 programas NPU y 65 variantes T=4 que comparten pesos, cubriendo capas DeltaNet fusionadas con MLP, capas de atencion, cuatro partes de LM-head, atencion KV en int4 con buckets de contexto y los programas del drafter DSpark para decodificacion especulativa.

El modelo base emplea una arquitectura hibrida tipo Qwen3.5 con 48 capas DeltaNet y 16 capas de atencion. Se distribuye bajo licencia Apache-2.0, aunque los programas compilados con el Tensor SDK de Google no quedan cubiertos por la licencia MIT del runtime. Es relevante ahora porque demuestra inferencia de un modelo de escala 27B en un movil con consumo energetico medido de 0,49 J por token de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 48 capas DeltaNet + 16 capas de atencion (base Qwen3.6-27B) |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan buckets de contexto para atencion KV int4; probado con prompt de 5.462 tokens) |
| Tipos de cuantizacion | Pesos NPU a ~1,17 bits/peso (1-bit + escalas fp16, compresion Huffman); GGUF Q1_0 para tensores CPU; Q4_1 para el drafter DSpark |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (programas NPU compilados con Tensor SDK no cubiertos por la MIT del runtime) |
| Formato de pesos | Programas NPU binarios (.bin) + GGUF (Q1_0, Q4_1) |

## Arquitectura y entrenamiento

El modelo base Bonsai-27B parte de Qwen3.6-27B y adopta una arquitectura hibrida que combina 48 capas DeltaNet (atencion lineal con estado recurrente) con 16 capas de atencion clasica. Esta mezcla reduce el coste computacional de la atencion en contextos largos, lo que resulta critico para la inferencia en dispositivo. Sobre esta base, PrismML aplica una recodificacion a 1 bit de los pesos, con escalas en fp16 y compresion Huffman de los parametros, logrando un ratio efectivo de ~1,17 bits por peso.

El paquete Tensor_G6 no entrena el modelo: recompila los pesos existentes en 69 programas NPU mas 65 variantes T=4 que comparten pesos. Los programas cubren capas fusionadas de DeltaNet + MLP + proyeccion de entrada, capas de atencion, cuatro partes de LM-head, atencion KV en int4 organizada en buckets de contexto, programas de estado DeltaNet y el trunk, contexto y programas Markov del drafter DSpark. La compilacion se realizo con el Tensor SDK de Google. El motor `bonsai_npu` del runtime Tensor G6 orquesta la ejecucion y selecciona el modo mas rapido comprobando la presencia de ficheros `t4_p0.bin` en cada directorio de capa. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa mediante el drafter DSpark (48 % de aceptacion de borradores en la prueba publicada).
- Razonamiento y respuesta a preguntas de contexto largo: supera una prueba de aguja en pajar (needle in a haystack) con un prompt de 5.462 tokens y respuesta correcta.
- Inferencia completamente en dispositivo: todas las multiplicaciones de matrices de pesos se ejecutan en la NPU del Tensor G6.
- Coincidencia numerica con llama.cpp en CPU: similitud coseno de logits ≥ 0,99997 y texto greedy identico.
- Soporte de modo chat mediante el flag `--chat` del motor `bonsai_npu`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en el Pixel 11: el motor `bonsai_npu` con `--chat` gestiona conversaciones multi-turno sin conexion, manteniendo la privacidad al no enviar datos a la nube y aprovechando la NPU para reducir el consumo energetico (0,49 J por token de prompt).
- Procesamiento de documentos largos en el dispositivo: la ventana de contexto probada con 5.462 tokens permite resumir o extraer informacion de articulos, contratos o correos directamente en el telefono, sin subir el contenido a servidores externos.
- Autocompletado y redaccion asistida en apps moviles: la generacion a ~10 tok/s con drafting especulativo es suficiente para sugerencias de texto en tiempo real dentro de aplicaciones de notas o mensajeria.
- Transcripcion y analisis de reuniones en local: combinado con un motor de voz a texto en el dispositivo, el modelo puede resumir y extraer acciones de transcripciones largas sin salir del telefono.
- Prototipado de funciones de IA en movil para desarrolladores: el paquete y el runtime permiten validar comportamientos de un modelo de 27B en hardware real antes de decidir si se despliega en la nube o se mantiene en dispositivo.
- Investigacion en eficiencia energetica: el consumo medido (0,49 J por token de prompt, 0,13 nucleos de CPU para el proceso) sirve como referencia para estudiar el balance energia/latencia de la inferencia 1-bit en NPU moviles.
- Traduccion y reescritura offline: para usuarios en entornos sin conectividad, el modelo puede reescribir, corregir o reformular texto localmente, aunque el soporte multilingue no esta documentado.

## Benchmarks y rendimiento

| Metrica | Resultado (Pixel 11 Pro XL) |
|---|---|
| Similitud de logits vs llama.cpp CPU | cos ≥ 0,99997, texto greedy identico |
| Prompt needle de 5.462 tokens | Respuesta correcta |
| Prefill (prompt largo) | 13,3 tok/s |
| Generacion con drafting especulativo | ~10 tok/s |
| Consumo por token de prompt | 0,49 J |
| Uso de CPU del proceso | 0,13 nucleos |
| Tiempo de carga del conjunto de ficheros | 5,4 s |
| Prompt de 26 tokens | 13,1 tok/s de prefill |
| Generacion de 40 tokens con DSpark | 7,1 tok/s, 48 % de borradores aceptados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU del Google Tensor G6 (Pixel 11 / Pixel 11 Pro XL). No es ejecutable en otras NPU o GPU sin recompilacion.
- Memoria: el motor reserva ~5,1 GB de dma-buf; se recomienda iniciarlo con al menos ~7 GB de RAM disponible.
- Almacenamiento: 4,4 GB para los programas NPU, mas los GGUF Q1_0 (vocabulario, embeddings y tensores CPU) y Q4_1 del drafter DSpark.
- Pesos en NPU: 3.758 MB a ~1,17 bits por peso.
- Cabe en GPU de consumo: no aplica; el paquete esta compilado exclusivamente para la NPU Tensor G6.
- Despliegue: motor `bonsai_npu` del repositorio Tensor-G6-NPU-Runtime (rama `models/bonsai27`), compilado con `build.sh`. Requiere acceso root en el dispositivo y `LD_LIBRARY_PATH` apuntando a `/system/lib64:/vendor/lib64`.
- Latencia y throughput: prefill de 13,3 tok/s y generacion de ~10 tok/s en prompt largo; 7,1 tok/s en generacion corta con 48 % de aceptacion de borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-27B-Tensor_G6 | 27B (1-bit en NPU) | no disponible (probado 5.462 tokens) | NPU Tensor G6 (Pixel 11) | Apache-2.0 | Hugging Face, 0 descargas |
| Bonsai-27B (base PrismML) | 27B | no disponible | CPU/GPU via llama.cpp (GGUF) | Apache-2.0 | Hugging Face |
| Qwen3.6-27B (origen) | 27B | no disponible | GPU/CPU estandar | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: los programas solo funcionan en la NPU del Tensor G6. No hay portabilidad a otros SoC, GPU o CPU sin recompilar con el Tensor SDK.
- Requiere root en el dispositivo y la libreria `bonsai_npu` compilada manualmente; no es un paquete listo para usar en produccion de apps Android convencionales.
- La cuantizacion a 1 bit introduce perdida de precision frente al modelo original; aunque los logits coinciden con llama.cpp, la calidad absoluta frente a Qwen3.6-27B en fp16 no esta documentada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Los programas NPU fueron compilados con el Tensor SDK de Google y no estan cubiertos por la licencia MIT del runtime; conviene revisar los terminos del SDK para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-08; es un artefacto muy reciente y sin validacion comunitaria independiente.
- El modelo base deriva de Qwen3.6-27B; se deben respetar los avisos de PrismML recogidos en `NOTICE.txt`.
- No hay informacion sobre tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/Bonsai-27B-Tensor_G6
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Runtime Tensor G6 NPU: https://github.com/xThr45hx-npu/Tensor-G6-NPU-Runtime
- Repositorio del autor en Hugging Face: https://huggingface.co/xThr45hx
