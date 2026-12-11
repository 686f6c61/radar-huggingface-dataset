# NikitHamal/sakhiya-gguf-v1

## Resumen

Sakhiya GGUF v1 es un paquete de pesos en formato GGUF y un runtime en C++17/WebAssembly SIMD128 para los modelos de sintesis de voz (text-to-speech) en nepalí de la familia Sakhiya, publicados por NikitHamal. El repositorio agrupa cuatro variantes de tamano decreciente (v2b, micro-am2, nano y femto) que van desde 9,71 M hasta 38 K parametros, todas con arquitectura TTS propia y un vocoder comun cuyos ajustes se almacenan en los metadatos del propio fichero GGUF. El objetivo es ofrecer TTS en nepalí que se ejecute integramente en el navegador o en CPU sin dependencias externas.

La relevancia del proyecto reside en su runtime: un binario WebAssembly de 115 KB que sustituye al runtime de `onnxruntime-web` de 11 MB, con tiempos de carga en frio de entre 0,4 y 16,2 ms frente a los 471-3.356 ms de la version ONNX. Segun los datos del autor, la calidad de salida se mantiene con una similitud coseno del espectrograma logaritmico de entre 0,973 y 0,989 respecto a la implementacion ONNX de referencia.

El modelo esta orientado exclusivamente al nepalí (`ne`) y su licencia de pesos es la Sakhiya Preview Model License, distinta de la licencia MIT que cubre el codigo. No se trata de un modelo de lenguaje generativo: es un sistema TTS especializado, por lo que las comparaciones con LLM no son pertinentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con vocoder; dimensiones, capas y ajustes del vocoder en metadatos GGUF |
| Parametros totales | 38.126 (variante femto); 152 K (nano); 998 K (micro-am2); 9,71 M (v2b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | Q8_0, FP16, FP32 (segun variante) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Pesos: Sakhiya Preview Model License; codigo: MIT |
| Formato de pesos | GGUF (single-file) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal (tipo de encoder, decoder ni vocoder), mas alla de que todas las dimensiones arquitectonicas, el numero de capas, los ajustes del vocoder y las tablas de simbolos se almacenan en los metadatos GGUF, lo que permite que un unico binario ejecute las cuatro variantes. El runtime esta escrito en C++17 y compilado a WebAssembly con SIMD128 de un solo hilo, sin necesidad de cabeceras COOP/COEP, e incluye una version nativa para Linux x86_64 con AVX2 y FMA.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino. La unica referencia a la calidad es la similitud coseno del espectrograma logaritmico frente a la implementacion ONNX, que actua como linea base de validacion.

## Capacidades

- Sintesis de voz (text-to-speech) en nepalí a 24 kHz.
- Cuatro niveles de calidad/tamano intercambiables con el mismo binario: v2b (9,71 M), micro-am2 (998 K), nano (152 K) y femto (38 K).
- Ejecucion en navegador mediante WebAssembly SIMD128 de un solo hilo, sin cabeceras de aislamiento de origen cruzado.
- Ejecucion nativa en Linux x86_64 mediante CLI (`sakhiya-voca-cli`) y cabecera unica (`sakhiya_voca.hpp`).
- Carga en frio muy rapida (0,4-16,2 ms) gracias a los pesos en un unico fichero GGUF.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un sintetizador de voz.

## Casos de uso

- Lectura por voz de contenido web en nepalí: el runtime WASM de 115 KB se integra en una pagina y sintetiza frases de 4,4 s en 139-1.167 ms segun la variante, sin servidor.
- Aplicaciones offline en navegador: al no requerir cabeceras COOP/COEP ni backend, funciona en entornos con conectividad limitada una vez cargado el modelo.
- Sistemas de accesibilidad para hablantes de nepalí: lectura de pantalla o conversion de texto a voz en dispositivos de bajos recursos con la variante femto (57 KB).
- Asistentes de voz embebidos en Linux: el CLI nativo con AVX2 permite generar audio en tiempo real en CPU de servidor o dispositivos edge.
- Prototipado rapido de interfaces de voz: la carga en frio de 0,4-16,2 ms facilita iterar sobre la sintesis sin penalizacion de arranque.
- Generacion de avisos hablados en aplicaciones locales (transporte, salud, administracion) para poblacion nepaloparlante, con la variante v2b cuando prima la calidad y femto cuando prima el tamano.

## Benchmarks y rendimiento

Datos del autor en navegador WASM, un hilo, frase nepalí de 4,4 s a 24 kHz, sobre Intel Xeon a 2,30 GHz (Node.js v22):

| Modelo | Runtime WASM | Tamano modelo (ONNX -> GGUF) | Carga en frio (ONNX -> GGUF) | Sintesis (ONNX -> GGUF) | Carga + sintesis | Coseno log-spec vs ONNX |
|---|---|---|---|---|---|---|
| v2b | 11 MB -> 115 KB | 10,02 MB -> 10,02 MB | 3.356 ms -> 16,2 ms (207x) | 859 ms -> 1.167 ms (3,8x RT) | 4.215 ms -> 1.183 ms (3,6x) | 0,984 |
| micro-am2 | 11 MB -> 115 KB | 1,51 MB -> 1,06 MB (-29 %) | 842 ms -> 0,9 ms (935x) | 419 ms -> 512 ms (8,5x RT) | 1.261 ms -> 513 ms (2,5x) | 0,973 |
| nano | 11 MB -> 115 KB | 237 KB -> 315 KB | 806 ms -> 1,2 ms (671x) | 279 ms -> 258 ms (16,4x RT) | 1.085 ms -> 260 ms (4,2x) | 0,986 |
| femto | 11 MB -> 115 KB | 91 KB -> 57 KB (-37 %) | 471 ms -> 0,4 ms (1.176x) | 205 ms -> 139 ms (29,3x RT) | 675 ms -> 139 ms (4,9x) | 0,989 |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparaciones con otros sistemas TTS en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos son de 57 KB a 18,62 MB y se ejecutan en CPU o en el navegador.
- GPU: no se requiere GPU; el runtime WASM usa SIMD128 de CPU y el nativo usa AVX2+FMA.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna; la variante femto (57 KB) cabe incluso en microcontroladores con suficiente memoria.
- Despliegue: runtime WebAssembly propio (`sakhiya_voca_wasm.wasm` + `.js`), CLI nativo Linux (`sakhiya-voca-cli`) y cabecera C++ (`sakhiya_voca.hpp`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: sintesis de una frase de 4,4 s en 139 ms (femto, 29,3x tiempo real) a 1.167 ms (v2b, 3,8x tiempo real) en un solo hilo WASM sobre Xeon a 2,30 GHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya v2b | 9,71 M | No aplica | Coseno 0,984 vs ONNX | Sakhiya Preview Model License | GGUF + runtime WASM/Linux |
| Sakhiya micro-am2 | 998 K | No aplica | Coseno 0,973 vs ONNX | Sakhiya Preview Model License | GGUF + runtime WASM/Linux |
| Sakhiya nano | 152 K | No aplica | Coseno 0,986 vs ONNX | Sakhiya Preview Model License | GGUF + runtime WASM/Linux |
| Sakhiya femto | 38 K | No aplica | Coseno 0,989 vs ONNX | Sakhiya Preview Model License | GGUF + runtime WASM/Linux |

No se dispone de datos de otros sistemas TTS en nepalí en la informacion proporcionada, por lo que no se puede establecer una comparativa externa fiable.

## Limitaciones y advertencias

- Modelo exclusivamente TTS en nepalí; no genera texto, no razona y no admite otras lenguas.
- La licencia de pesos es la Sakhiya Preview Model License, no MIT; es necesario revisar sus terminos antes de cualquier uso comercial. El codigo si es MIT.
- La validacion de calidad se limita a la similitud coseno del espectrograma logaritmico frente a ONNX (0,973-0,989); no hay evaluaciones MOS ni pruebas con hablantes nativos publicadas.
- Riesgo de artefactos o pronunciacion incorrecta en textos fuera del dominio de entrenamiento; el corpus no se documenta.
- El runtime WASM es de un solo hilo, lo que limita el throughput en sintesis concurrente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creacion figura como 2026-12-11, lo que sugiere que el paquete es muy reciente o que los metadatos son anomalos; conviene verificar la integridad antes de usarlo en produccion.
- No hay informacion sobre sesgos, alucinaciones (no aplica a TTS) ni limitaciones de contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-gguf-v1
- Demo web: https://nikithamal.github.io/Sakhiya/
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
