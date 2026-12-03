# RoundRobin237/Qwen3.8-27B-Heretic-Super-NVFP4-Q8-Rust-NInfer

## Resumen

Qwen3.8-27B-Heretic-Super-NVFP4-Q8-Rust-NInfer es una conversión al formato NInfer v3 del modelo Qwen3.8-27B, publicada por el usuario RoundRobin237. Combina tres linajes: el modelo base Qwen/Qwen3.8-27B, una variante "Heretic" sin censura cuantizada en NVFP4 (llmfan46) y un adaptador LoRA denominado Super-adapter (harness-hub) fusionado en los pesos. El resultado es un modelo multimodal de 27.000 millones de parámetros que acepta texto e imagen y se ejecuta mediante el motor Rust NInfer sobre GPU NVIDIA Blackwell en Windows x64.

El interés de esta ficha es doble. Por un lado, demuestra un pipeline de cuantización NVFP4 con decodificación especulativa DFlash2 (K=7) y caché KV también en NVFP4, pensado para exprimir 24 GB de VRAM en portátiles con RTX 5090. Por otro, ejemplifica la cadena de derivaciones típica del ecosistema abierto: un modelo base, un fine-tune sin censura, un adaptador de tarea y una conversión a un runtime propietario de formato.

La relevancia práctica es acotada pero clara: no es un modelo para desplegar en servidores estándar con vLLM o TGI, sino una pieza de inferencia local de alto rendimiento en hardware Blackwell, con contexto configurable de hasta 262.144 tokens y capacidades de visión integradas. La licencia del contenedor principal es Apache 2.0, aunque el archivo drafter enlazado usa la Swift Open License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); decodificacion especulativa DFlash2 en inferencia |
| Parametros totales | 27.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens (configuracion del lanzador) |
| Tipos de cuantizacion | NVFP4 en pesos y cache KV; Q8 en el checkpoint de origen; formato propietario `.ninfer` |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 (modelo principal); Swift Open License 1.0 (contenedor drafter enlazado) |
| Formato de pesos | `.ninfer` (formato NInfer v3, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.000 millones de parámetros derivado de Qwen3.8-27B. Sobre esa base se aplicaron dos transformaciones sucesivas: primero, la variante Heretic de llmfan46, que elimina los mecanismos de rechazo del modelo original y se distribuye en NVFP4 con GGUF Q8_0 como origen; segundo, la fusión del Super-adapter de harness-hub, un LoRA orientado a tareas que se integra directamente en los pesos del checkpoint convertido. La conversión final requantiza los pesos NVFP4 modificados y añade el codificador de visión y el proyector de imagen.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se documenta la innovación de inferencia: decodificación especulativa DFlash2 con K=7, donde el modelo principal verifica los tokens propuestos por un drafter separado (contenedor Swift 1.5), manteniendo además los pesos MTP nativos para el modo MTP. El motor soporta CUDA Graphs, prefill por chunks de hasta 8.192 tokens, caché KV en NVFP4 y codificación de imagen en CPU con transferencia de embeddings a GPU. También implementa caché de prefijo en RAM, que en pruebas redujo el tiempo hasta el primer token de 218,31 s a 0,72 s sobre un prompt de 229.070 tokens.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" habilitable (etiquetas think en la plantilla del modelo base).
- Generación de código y resolución de problemas aritméticos; los benchmarks del autor incluyen solicitudes de coding y aritmética con thinking activo.
- Procesamiento de imagen y texto (pipeline image-text-to-text): codificador de visión y proyector integrados en el archivo principal.
- Contexto largo de hasta 262.144 tokens, con soporte de caché de prefijo en RAM para reutilización de prompts extensos.
- Decodificación especulativa DFlash2 con drafter externo para acelerar la generación.
- Servidor compatible con la API de OpenAI (Chat Completions) en el puerto local 18090, incluyendo contenido `image_url` en las peticiones.
- Soporte multilingüe limitado a coreano e inglés según los metadatos del repositorio.
- Variante sin censura ("Heretic") que elimina los rechazos del modelo base; no se documentan capacidades de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente local multimodal en estación de trabajo Windows: el modelo acepta texto e imagen en una única conversación, por lo que puede usarse para describir capturas, diagramas o documentos escaneados sin salir del equipo, con la ventaja de que la codificación de imagen ocurre en CPU y libera VRAM.
- Análisis de documentación técnica extensa: con 262.144 tokens de contexto y caché de prefijo en RAM, es viable cargar manuales completos o bases de código y hacer preguntas iterativas reutilizando el prefijo, lo que reduce el tiempo hasta el primer token de minutos a menos de un segundo tras la primera carga.
- Generación de código en local para equipos con GPU Blackwell: los benchmarks del autor muestran 168,4 tok/s de decodificación en una solicitud de coding con thinking activo, suficiente para autocompletado interactivo y refactorización en un portátil RTX 5090.
- Razonamiento aritmético y matemático asistido: con 138,1 tok/s en decodificación para solicitudes aritméticas y prefill de 2.660 tok/s, el modelo es apto para resolver problemas paso a paso en un flujo de trabajo de escritorio.
- Investigación sobre alineación y censura: al ser una variante Heretic, sirve para estudiar el comportamiento del modelo sin mecanismos de rechazo, comparar respuestas frente al Qwen3.8-27B original y analizar sesgos residuales en tareas sensibles.
- Prototipado de aplicaciones con API compatible OpenAI: el servidor local expone `/v1`, de modo que cualquier cliente que hable Chat Completions puede apuntar a `http://127.0.0.1:18090/v1` y probar flujos multimodales sin infraestructura en la nube.
- Evaluación de decodificación especulativa: el par principal + drafter DFlash2 permite medir la tasa de aceptación de tokens y el impacto en latencia sobre hardware concreto, útil para quienes investigan técnicas de aceleración de inferencia.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de throughput del motor en un portátil con RTX 5090 Laptop (24 GB VRAM), 64 GB de RAM, un worker CUDA y contexto de 262.144 tokens. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de calidad.

| Solicitud | Tokens de entrada | Tokens de salida | Prefill (tok/s) | Decodificacion (tok/s) |
|---|---:|---:|---:|---:|
| Aritmetica, thinking activo | 10.177 | 80 | 2.660,1 | 138,1 |
| Coding, thinking activo | 10.190 | 261 | 2.557,0 | 168,4 |
| Texto de contexto largo | 229.065 | 48 | 988,3 | 40,3 |
| Texto cerca de 256K | 262.095 | 48 | 809,8 | 35,2 |

En una ejecución separada de 229.065 tokens tras una optimización de prefill, el primer token llegó en 214,97 s (1.065,57 tok/s de entrada incluyendo tokenización y arranque) y la decodificación alcanzó 42,47 tok/s. En la prueba de caché de prefijo en RAM, repetir el mismo prompt de 229.070 tokens redujo el tiempo hasta el primer token de 218,31 s a 0,72 s, con restauración del prefijo en 0,29 s y hashes de respuesta idénticos.

## Requisitos de hardware

- VRAM: el archivo principal ocupa 18,18 GB (16,93 GiB); el drafter DFlash2 ocupa 19,78 GB (18,42 GiB). En la configuración medida, ambos caben en 24 GB de VRAM junto con la caché KV en NVFP4, aunque el margen es estrecho.
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX 5090 (incluida la variante Laptop de 24 GB) y GPUs de centro de datos de esa generación. El motor requiere `ptxas` de CUDA 13.3 y el driver NVIDIA correspondiente.
- GPU de consumo: sí, en RTX 5090 Laptop con 24 GB; no se documenta compatibilidad con generaciones anteriores (Ada, Ampere) ni con GPUs AMD o Apple.
- Sistema operativo: Windows x64, con Visual Studio C++ Build Tools y toolchains Rust fijadas para compilar el motor.
- Opciones de despliegue: exclusivamente el motor Rust NInfer (LEPTONNW/Rust-NInfer) con los scripts `Build.ps1 -DeltaTensorDecode` y `Start-Heretic.ps1`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.ninfer`.
- Latencia y throughput: prefill de 809,8 a 2.660,1 tok/s según longitud; decodificación de 35,2 a 168,4 tok/s según carga y aceptación del drafter. La interfaz web y la API OpenAI-compatible escuchan en `http://127.0.0.1:18090/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-Super-NVFP4-Q8-Rust-NInfer (este) | 27B | 262.144 | `.ninfer` / Rust NInfer | Apache 2.0 | Hugging Face, Windows x64 + Blackwell |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors / ecosistema estandar | no disponible en la informacion | Hugging Face |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1-NVFP4-GGUF | 27B | no disponible | GGUF NVFP4 / llama.cpp y similares | no disponible en la informacion | Hugging Face |
| kaushikvira/Qwen3.8-27B-swift15-uncensored-ajgazin-nvfp4full-dflash2-NInfer-v3 | 27B | no disponible | `.ninfer` / Rust NInfer | Swift Open License 1.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: no se han publicado resultados de benchmarks de calidad para ninguno de estos derivados en la información proporcionada. La diferencia principal frente al base y al GGUF es el runtime y el formato, no el tamaño.

## Limitaciones y advertencias

- La variante Heretic elimina los rechazos del modelo base; esto implica que puede producir contenido sensible, ofensivo o inseguro sin filtros, lo que exige moderación externa en cualquier despliegue público.
- Riesgo de alucinación inherente a un modelo de 27B sin datos de evaluación publicados; no hay benchmarks de calidad que permitan calibrar su fiabilidad.
- Idiomas soportados declarados: coreano e inglés. El rendimiento en castellano no está documentado y probablemente sea inferior.
- El formato `.ninfer` y el motor Rust NInfer son propietarios y solo funcionan en Windows x64 con GPU NVIDIA Blackwell; esto limita la portabilidad y ata el modelo a un proveedor de runtime.
- El drafter DFlash2 enlazado se distribuye bajo Swift Open License 1.0, distinta de la Apache 2.0 del modelo principal; conviene revisar sus términos antes de uso comercial.
- La cadena de derivaciones (base, Heretic, Super-adapter, conversión) acumula posibles sesgos y artefactos de cada etapa; no se documenta la composición del dataset del adaptador.
- El margen de VRAM en 24 GB es ajustado: el modelo principal y el drafter suman cerca de 35 GB en disco y deben convivir en memoria con la caché KV NVFP4 y los buffers de CUDA Graphs.
- No se documentan capacidades de tool calling ni de agentes multi-paso; no asumir compatibilidad con flujos de function calling sin verificación empírica.
- El repositorio tiene 129 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Qwen3.8-27B-Heretic-Super-NVFP4-Q8-Rust-NInfer
- Motor Rust NInfer: https://github.com/LEPTONNW/Rust-NInfer
- Instrucciones de compilación en Windows: https://github.com/LEPTONNW/Rust-NInfer/blob/main/README.en.md#build-on-windows
- Verificación y condiciones de medición: https://github.com/LEPTONNW/Rust-NInfer/blob/main/README.en.md#verification
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic NVFP4 GGUF de llmfan46 (revisión 8a5b2d7): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1-NVFP4-GGUF/tree/8a5b2d7e8f6716bfb8c284a075f2aed669ff8e0d
- Super-adapter de harness-hub (revisión 3358a71): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter/tree/3358a71529ce56aba0095addd6a60a66d7c4228b
- DFlash2 upstream de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Contenedor DFlash2 compatible (Swift 1.5): https://huggingface.co/kaushikvira/Qwen3.8-27B-swift15-uncensored-ajgazin-nvfp4full-dflash2-NInfer-v3
- Licencia Swift Open License 1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
