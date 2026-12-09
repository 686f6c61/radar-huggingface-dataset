# sqrtask/tamagotchi-models

## Resumen

`sqrtask/tamagotchi-models` es un repositorio de distribucion que empaqueta dos familias de modelos para su ejecucion completamente local en el navegador: una LLM pequena (Gemma 4, variantes E2B y E4B) y un modelo de difusion para generacion de imagenes (SDXS-512-0.9). No se trata de un modelo entrenado por el autor, sino de conversiones y reempaquetados de pesos ajenos optimizados para `onnxruntime-web` (WASM y WebGPU) y `wllama`/`llama.cpp` (GGUF), pensados para una aplicacion tipo tamagotchi offline.

El caso de uso declarado es acotado: la LLM responde preguntas booleanas sobre objetos («¿es un objeto?», «¿cabe en un cubo de 1 m?»), traduce palabras al ingles y describe propiedades fisicas, mientras que SDXS genera el icono correspondiente. El interes tecnico esta en las decisiones de ingenieria: recorte de tablas RoPE de 131 072 a 4 096 posiciones, cuantizacion de 2 bits con QAT mobile, troceado de GGUF en fragmentos de 512 MB y carga de embeddings por filas mediante peticiones HTTP Range para evitar superar los limites de memoria de WASM.

El repositorio tiene 25,1 GB, 32 descargas y 0 likes en el momento de la consulta. La licencia es mixta: Apache 2.0 para las piezas derivadas de Gemma 4 y CreativeML OpenRAIL++-M para SDXS. El pipeline no esta declarado y los idiomas soportados no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variantes E2B y E4B) + U-Net de difusion (SDXS-512-0.9) |
| Parametros totales | 4.647.450.147 (safetensors del repo); el decoder Gemma 4 E2B empaquetado ocupa 0,80 GB y los embeddings 1,30 GB en ONNX |
| Parametros activos | no disponible |
| Longitud de contexto | 4 096 posiciones (tablas RoPE recortadas desde 131 072) |
| Tipos de cuantizacion | 2 bits QAT mobile (ONNX q2f16), Q3_K_M (GGUF), int8 (SDXS: text encoder y U-Net) |
| Idiomas soportados | no disponible (la model card menciona traduccion al ingles desde 8 idiomas en las pruebas) |
| Licencia | Apache 2.0 (Gemma 4) + CreativeML OpenRAIL++-M (SDXS); declarada como `apache-2.0-and-openrail-plus-plus` |
| Formato de pesos | ONNX (`decoder_model_merged_q2f16`, `embed_tokens_q2f16`), GGUF troceado en 5 partes, pack propietario para U-Net de SDXS |

## Arquitectura y entrenamiento

El componente de lenguaje son las variantes E2B y E4B de Gemma 4 en su version instruct, tomadas de las builds QAT mobile de Google y de las conversiones ONNX de `onnx-community`. El autor no reentrena: aplica transformaciones de empaquetado. En concreto, recorta las tablas RoPE de 131 072 a 4 096 posiciones (ahorro de 195 MB, con respuestas identicas hasta el cuarto decimal segun el autor), anade un `files.json` como indice de filas de las tablas de embeddings y, en la variante E4B, divide los datos del decoder en ficheros por debajo de 2 GB para respetar el limite de buffer del navegador.

La cuantizacion es de 2 bits con QAT (quantization-aware training) realizada por Google, no por el autor. Los embeddings se almacenan empaquetados a 4 valores por byte con escala fp16 por bloque de 256 y punto cero 2; los embeddings por capa (`ple`) usan 4 bits con punto cero 8 y 35 capas x 256 dimensiones. El decoder calcula en fp16, lo que exige soporte de `shader-f16` en WebGPU. La variante GGUF usa Q3_K_M de `unsloth`, partida con `llama-gguf-split` en fragmentos de 512 MB.

El componente de imagen es SDXS-512-0.9, un modelo de difusion de un solo paso con U-Net y decoder TAESD. El autor lo convierte a int8 con escala por canal solo para transporte: los pesos viajan en un pack que se descomprime en memoria (`unpack.js`) y se entrega a onnxruntime como `externalData` en fp32. El text encoder tambien va en int8.

## Capacidades

- Generacion de texto conversacional en el navegador, con respuestas de tipo si/no y descripciones cortas de propiedades.
- Traduccion al ingles desde 8 idiomas segun las pruebas del autor (93% de acierto reportado).
- Clasificacion de atributos fisicos: condicion de objeto, encaje en un cubo de 1 m, comestibilidad (100% reportado) y material (93% reportado).
- Generacion de imagenes 512x512 en un solo paso con SDXS (5,6 s por icono en CPU de 4 nucleos).
- Ejecucion 100% on-device: sin llamadas a servidor, con descarga por HTTP Range y CORS abierto desde el CDN de Hugging Face.
- Soporte de cache de prefijo en wllama mediante `swa_full: true` y `checkpoint_min_step: 0`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Juguetes y tamagotchis de navegador: el modelo responde preguntas booleanas sobre el objeto seleccionado y SDXS dibuja el icono, todo sin backend; encaja por el bajo consumo de memoria (pico de 3,4 GB en la variante GGUF) y la latencia de 1,65 s por respuesta.
- Clasificacion ligera de atributos en el cliente: util para etiquetar objetos con propiedades fisicas (material, comestibilidad, tamano) en aplicaciones educativas o de catalogacion domestica, sin enviar datos a un servidor.
- Traduccion puntual de terminos al ingles en interfaces web: el modelo traduce palabras sueltas con un 93% de acierto declarado, suficiente para glosarios o busquedas cross-lingue en una app estatica.
- Generacion de iconos bajo demanda: SDXS produce una imagen 512x512 en 5,6 s en CPU, adecuada para avatares, inventarios de juego o placeholders generados en el dispositivo.
- Demostraciones educativas de inferencia en el navegador: el repositorio sirve como referencia de como cargar LLM de 2 bits con onnxruntime-web, gestionar embeddings por filas con Range requests y trocear GGUF para wllama.
- Aplicaciones con requisitos estrictos de privacidad: al no salir los datos del navegador, encaja en escenarios donde no se permite enviar texto del usuario a un servicio externo, como herramientas para menores o entornos sanitarios.
- Prototipado de pipelines multimodales ligeros: combinacion de un LLM de clasificacion con un modelo de difusion de un paso para generar respuestas visuales a partir de texto, con un presupuesto total de memoria de aproximadamente 3 GB.

## Benchmarks y rendimiento

| Medicion | GGUF Q3_K_M (wllama, CPU) | ONNX qat-mobile (CPU) | ONNX qat-mobile (WebGPU) | SDXS |
|---|---|---|---|---|
| Tamano de descarga | 2,54 GB | 2,10 GB | 2,10 GB | ~0,68 GB |
| Pico de memoria de la pestana | 3,4 GB | 3,1 GB | ~1,3 GB en proceso GPU | no disponible |
| Latencia pregunta si/no | 1,65 s | 2,6-3,0 s | no medido | no aplica |
| Latencia por icono 512x512 | no aplica | no aplica | no aplica | 5,6 s |
| Calidad: objeto + cubo | 100% de 175 palabras | coincide con onnxruntime nativo | no medido | no aplica |
| Calidad: traduccion (8 idiomas) | 93% | no medido | no medido | no aplica |
| Calidad: comestibilidad | 100% | no medido | no medido | no aplica |
| Calidad: material | 93% | no medido | no medido | no aplica |

Entorno de medida: CPU de 4 nucleos, Chromium 141, backend WASM, calidad evaluada en ejecucion nativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: la variante GGUF requiere un pico de 3,4 GB de memoria de pestana; la ONNX en CPU, 3,1 GB; la ONNX en WebGPU, aproximadamente 1,3 GB en proceso GPU mas memoria del sistema.
- GPU: WebGPU requiere una tarjeta con soporte de `shader-f16` y la build `ort.webgpu` (nuevo WebGPU EP); el antiguo JSEP no admite pesos de 2 bits. No se especifican modelos concretos de GPU.
- Consumer GPU: cabe en equipos de gama media con WebGPU moderno; no se detallan modelos concretos (RTX, Apple Silicon, etc.).
- CPU: funciona en CPU de 4 nucleos via WASM, con latencias de 1,65 a 3,0 s por respuesta.
- Despliegue: `wllama` 3 / `llama.cpp` para GGUF, `onnxruntime-web` (WASM o WebGPU) para ONNX, y un grafo ONNX independiente para SDXS.
- Latencia y throughput: 1,65 s (GGUF/CPU) y 2,6-3,0 s (ONNX/CPU) por respuesta booleana; 5,6 s por imagen 512x512. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| sqrtask/tamagotchi-models (Gemma 4 E2B/E4B) | 4,65 B (repo) | 4 096 | ONNX q2f16, GGUF Q3_K_M | Apache 2.0 + OpenRAIL++-M | LLM + difusion on-device en navegador |
| onnx-community/gemma-4-E2B-it-qat-mobile-ONNX | no disponible | 4 096 (recortado por el autor) | ONNX | Apache 2.0 | Base de la variante ONNX, sin recorte de RoPE ni indice de filas |
| unsloth/gemma-4-E2B-it-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Base de la variante GGUF, sin troceado para wllama |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | `.task` (LiteRT/MediaPipe) | Apache 2.0 | Alternativa de Google para WebGPU, 2,0 GB, solo WebGPU |
| IDKiro/sdxs-512-0.9 | no disponible | no aplica | difusion original | CreativeML OpenRAIL++-M | Modelo de imagen de un paso, base del componente grafico |

## Limitaciones y advertencias

- El contexto esta recortado a 4 096 posiciones frente a las 131 072 originales; no es apto para tareas de contexto largo.
- La cuantizacion de 2 bits y el recorte de RoPE pueden degradar tareas fuera del dominio evaluado (preguntas booleanas, traduccion de palabras, atributos fisicos); no hay benchmarks generales publicados.
- El autor no reporta evaluacion de sesgos, alucinacion ni robustez fuera de las 175 palabras de prueba.
- La licencia es mixta: las piezas de Gemma 4 estan sujetas a los terminos de Google (Apache 2.0 con condiciones adicionales) y SDXS a CreativeML OpenRAIL++-M, que impone restricciones de uso; es obligatorio revisar `LICENSE.md` antes de uso comercial.
- WebGPU exige `shader-f16` y la build `ort.webgpu`; en equipos sin ese soporte solo queda la ruta WASM, mas lenta y con mayor consumo de memoria.
- El rendimiento medido corresponde a un unico entorno (Chromium 141, CPU de 4 nucleos); no hay datos de otros navegadores ni de GPU reales.
- El repositorio no declara pipeline ni lista de idiomas; la cobertura multilingue solo esta respaldada por la prueba de traduccion del autor.
- El uso previsto es una aplicacion de juego concreta; extrapolar el modelo a tareas generales de asistente no esta validado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sqrtask/tamagotchi-models
- Build ONNX base (Gemma 4 E2B): https://huggingface.co/onnx-community/gemma-4-E2B-it-qat-mobile-ONNX
- Build ONNX base (Gemma 4 E4B): https://huggingface.co/onnx-community/gemma-4-E4B-it-qat-mobile-ONNX
- GGUF base (Gemma 4 E2B): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Modelo de imagen base: https://huggingface.co/IDKiro/sdxs-512-0.9
- Build WebGPU de Google (LiteRT/MediaPipe): https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
