# Xylolabs/Llama-3.2-1B-Instruct-DEEPX

## Resumen

Llama-3.2-1B-Instruct-DEEPX es un paquete de pesos cuantizados del modelo meta-llama/Llama-3.2-1B-Instruct, preparado por Xylolabs para su ejecución en la NPU de borde DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. No es un modelo nuevo: se trata de una adaptación de despliegue (quantization pack) que convierte el transformer de 1.230 millones de parámetros de Meta en grafos ejecutables sobre hardware de inferencia de bajo consumo.

El valor del paquete está en ofrecer dos variantes de precisión —W8 (int8) y W6 (6 bits)— con métricas de degradación medidas frente a FP32 sobre WikiText-2 y un conjunto de chat, además de tiempos de decodificación reales en un módulo DX-M1 M.2: 28,2 tok/s en W8 y 34,1 tok/s en W6 con prompts de 128 tokens y 128 tokens generados. Resulta relevante ahora porque ejemplifica la tendencia de compilar modelos abiertos de texto directamente a NPUs de borde, fuera de CUDA, con presupuestos de memoria del orden de 1 GiB.

El repositorio ocupa 7,2 GB y contiene pesos, grafos, artefactos de prefill y el tokenizador. El modelo base conserva la arquitectura, el contexto declarado y las capacidades de Llama 3.2 1B Instruct; el autor no publica metadatos adicionales sobre parámetros activos, idiomas ni tipos de cuantización distintos de W8 y W6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo base (Llama 3.2 1B Instruct); empaquetado como grafos DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 1.230 millones (según el modelo base; no especificado en la model card de este paquete) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso invoca `--ctx 512` y el modelo base soporta 128.000 tokens |
| Tipos de cuantizacion | W8 (int8) y W6 (6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | DXNN v9 (packs y grafos para dx-open-runtime); tokenizador en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El paquete reutiliza los pesos del checkpoint `meta-llama/Llama-3.2-1B-Instruct` (revisión `9213176726f574b556790deb65791e0c5aa438b6`) y los compila a dos precisiones de baja bit-depth: W8 y W6. El repositorio distribuye grafos precompilados para prefill (`prefill_s16`) y decodificación, junto con un pack de tokenizador y un manifest. No se detallan en la información disponible técnicas como GPTQ, AWQ o calibración específica, aunque el repositorio referenciado por el autor se denomina `tensix-bfp-gptq`; no se confirma en la model card la técnica exacta empleada.

El entrenamiento corresponde íntegramente al modelo base de Meta (preentrenamiento, alineamiento y ajuste de instrucciones), del que no se aportan cifras de tokens ni composición del dataset en esta ficha. La contribución de Xylolabs es de ingeniería de despliegue: cuantización, trazado de grafos para el acelerador DX-M1 y evaluación de degradación frente a FP32. Las métricas de fidelidad publicadas indican que W8 es la variante más cercana al original (KL de 0,0021 en WikiText-2 y 96,9 % de coincidencia top-1), mientras que W6 reduce memoria a 0,89 GiB a costa de mayor desviación (KL 0,0081, top-1 94,7 %).

## Capacidades

- Generación de texto autoregresiva con la plantilla de chat del modelo base.
- Razonamiento básico y respuesta a instrucciones, heredados de Llama-3.2-1B-Instruct.
- Generación de código y matemáticas sencillas propias de un modelo de 1B parámetros.
- Conversación multi-turno si se aplica la plantilla de chat antes de tokenizar.
- Ejecución en NPU de borde mediante dx_open_llm con prefill y decodificación compilados.
- Dos perfiles de precisión seleccionables (W8 y W6) según el compromiso latencia/memoria.
- No se documentan tool calling, function calling, modo thinking, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente local en dispositivos de borde: ejecutar el modelo en un módulo DX-M1 M.2 de bajo consumo para respuestas de chat sin GPU dedicada, aprovechando el perfil W6 (0,89 GiB de memoria NPU y 34,1 tok/s).
- Clasificación y extracción de texto en tiempo real: usar prompts cortos (dentro de una ventana de 512 tokens en el ejemplo) para etiquetar o resumir entradas de sensores o registros en el propio dispositivo.
- Generación de código en herramientas de desarrollo embebidas: autocompletar o sugerir fragmentos sencillos con latencia de primer token de 0,48–0,52 s en DX-M1.
- Automatización de respuestas en atención al cliente de bajo tráfico: desplegar un chatbot ligero con memoria contenida y coste energético reducido frente a soluciones en la nube.
- Evaluación comparativa de cuantización: emplear las dos variantes W8/W6 para estudiar el compromiso entre degradación de calidad (KL, top-1) y velocidad en hardware NPU.
- Prototipado de pipelines de IA en el borde: integrar dx_open_llm en aplicaciones que requieran inferencia local reproducible con un runtime Rust versionado (v0.5.0).
- Investigación en despliegue no-CUDA: servir como referencia para compilar modelos Llama a formatos propietarios de NPU y medir throughput y memoria reales.

## Benchmarks y rendimiento

Datos publicados por el autor en DEEPX DX-M1 M.2 (firmware 2.8.1, `dxm1-open 3.2.2`, `dx_open_llm` v0.5.0), 128 tokens de entrada, 128 tokens greedy de salida, mediana de 6 ejecuciones a 60–70 °C:

| Metrica | W8 | W6 |
|---|---:|---:|
| Decode | 28,2 tok/s (35,47 ms) | 34,1 tok/s (29,37 ms) |
| Primer token (prompt de 128 tokens) | 0,52 s | 0,48 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0021 / 96,9 % | 0,0081 / 94,7 % |
| Chat KL / top-1 (484 filas) | 0,0149 / 94,0 % | 0,0424 / 93,4 % |
| Respuestas correctas (FP32: 22/33) | 23/33, ninguna perdida | 21/33, una perdida |
| Memoria NPU con grafos de prompt | 1,18 GiB | 0,89 GiB |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de destino: acelerador DEEPX DX-M1, en formato M.2 según las pruebas del autor.
- Memoria NPU: 1,18 GiB en W8 y 0,89 GiB en W6 con grafos de prompt incluidos.
- No es un paquete para GPU convencional: requiere dx-open-runtime (Rust, compilado con `cargo build --release --locked`).
- No hay datos sobre ejecución en RTX 4090, A100, H100 u otras GPU; el formato DXNN v9 es específico de DEEPX.
- No se documenta soporte en vLLM, TGI, llama.cpp u Ollama en la model card.
- Latencia y throughput medidos: 0,48–0,52 s al primer token y 28,2–34,1 tok/s en decodificación según variante, con 6 hilos.
- Herramientas auxiliares: `tokenizers<1` en Python para codificar prompts; `hf download` para obtener el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Llama-3.2-1B-Instruct-DEEPX (W8) | 1,23B | no disponible en la ficha | 28,2 tok/s en DX-M1; KL WikiText-2 0,0021 | Llama 3.2 Community | Hugging Face (repo de 7,2 GB) |
| Llama-3.2-1B-Instruct-DEEPX (W6) | 1,23B | no disponible en la ficha | 34,1 tok/s en DX-M1; KL WikiText-2 0,0081 | Llama 3.2 Community | Hugging Face (subcarpeta `w6/`) |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | 128.000 tokens (según modelo base) | FP32/FP16 de referencia | Llama 3.2 Community | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 1,23B | 128.000 tokens (modelo base) | No medido en DX-M1; requiere llama.cpp | Sujeta a Llama 3.2 | Hugging Face (no evaluado aquí) |

No hay datos de benchmarks comparativos directos con modelos como Qwen2.5-1.5B o SmolLM2-1.7B en la información proporcionada.

## Limitaciones y advertencias

- El paquete está orientado exclusivamente a NPU DEEPX DX-M1 con dx-open-runtime; no es directamente utilizable en ecosistemas CUDA, Metal o CPU habituales.
- El modelo base de 1,23B parámetros tiene capacidad limitada de razonamiento, código y conocimiento factual frente a modelos de mayor tamaño.
- Riesgo de alucinación inherente al modelo base; los benchmarks del autor muestran que en W6 se pierde al menos una respuesta correcta frente a FP32 en el conjunto de evaluación de 33 preguntas.
- La degradación de calidad es mayor en W6 (KL 0,0424 en chat frente a 0,0149 en W8).
- No se documentan idiomas soportados en esta ficha; la cobertura multilingüe depende del modelo base y no está verificada por el autor.
- La licencia Llama 3.2 Community License y la Acceptable Use Policy de Meta imponen restricciones de uso comercial y de contenido que deben revisarse antes de producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- El ejemplo de uso fija `--ctx 512`; no se detalla la ventana máxima efectiva del paquete compilado.
- No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar calidad con otras alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DEEPX
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-deepx/
- Suite de código abierto: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Política de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
