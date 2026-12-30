# NikitHamal/sakhiya-2

## Resumen
Sakhiya 2 es un modelo de sintesis de voz (text-to-speech) para nepalí desarrollado por Nikit Hamal. Se trata de un sistema neuronal end-to-end de un solo grafo con 9,7 millones de parametros que genera audio mono a 24 kHz con ritmo natural y consonantes claras a partir de texto en nepalí. El modelo esta pensado para despliegue ligero: se distribuye en ONNX en FP16 e INT8 y en GGUF Q8_0, lo que permite ejecutarlo tanto en servidores con GPU como en navegadores y dispositivos de borde con un peso de entre 10 y 20 MB.

Su relevancia actual reside en cubrir un idioma con recursos limitados como el nepalí con un modelo extremadamente compacto (9,7 M de parametros, frente a los cientos de millones habituales en TTS de calidad) y con un factor de tiempo real en CPU de 0,020x, es decir, unas 50 veces mas rapido que el tiempo real. Ademas, el ecosistema Sakhiya ofrece un SDK web (`sakhiya.js`) que simplifica la integracion en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal end-to-end de un solo grafo (single-graph) |
| Parametros totales | 9.710.987 (9,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz) |
| Tipos de cuantizacion | FP16 (ONNX), INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v2.0 (solo uso no comercial) |
| Formato de pesos | ONNX (`model.fp16.onnx`, `model.int8.onnx`), GGUF (`model.q8_0.gguf`), `config.json` |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamano de artefactos | 19,90 MB (FP16), 10,11 MB (INT8), 10,52 MB (GGUF Q8_0) |

## Arquitectura y entrenamiento
El modelo se describe como un sistema neuronal de sintesis de voz end-to-end de un solo grafo, lo que implica que la conversion de texto (fonemas) a audio se ejecuta en una unica pasada sin etapas separadas de modelado acustico y vocoder externo. Los simbolos foneticos, la configuracion de hablante y los parametros de audio se almacenan en `config.json`. El modelo no es un transformer de lenguaje ni un MoE: es un modelo acustico/generativo de audio de 9,7 M de parametros con salida a 24 kHz mono.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) en la documentacion proporcionada. La metrica de calidad reportada es un WER de 15,56 % y un CER de 3,25 % en un benchmark de 32 prompts en nepalí (evaluacion de bucle cerrado re-sintetizada y transcrita automaticamente, segun la nomenclatura "Closed-Loop").

## Capacidades
- Sintesis de voz (texto a audio) en nepalí con salida mono a 24 kHz.
- Ritmo natural y articulacion clara de consonantes, segun la model card.
- Ejecucion en navegador mediante el SDK `sakhiya.js` y ONNX Runtime Web.
- Ejecucion en servidor/GPU con ONNX Runtime (FP16) y en CPU/dispositivos de borde (INT8, GGUF Q8_0).
- Conversion desde texto en nepalí usando un mapeo de simbolos foneticos definido en `config.json`.
- Integracion en C++ nativo y WebAssembly SIMD mediante el artefacto GGUF Q8_0.
- Capacidades de tool calling, agentes, razonamiento multi-paso o vision: no disponibles (el modelo es exclusivamente de TTS).

## Casos de uso
- Lectura por voz en aplicaciones accesibles para personas con discapacidad visual: el modelo convierte texto nepalí en audio claro a 24 kHz, y su tamano de 10-20 MB permite incluirlo dentro de la propia aplicacion movil o web sin depender de un servicio en la nube.
- Sintetizador en navegador para sitios web y blogs en nepalí: mediante `sakhiya.js` y el artefacto INT8, cualquier pagina puede leer articulos en voz alta con ONNX Runtime Web y sin backend.
- Asistentes y chatbots locales: al combinarse con un LLM por text-to-speech, Sakhiya 2 puede locutar respuestas en nepalí en un sistema que corre en hardware de bajo consumo gracias a su factor de tiempo real de 0,020x en CPU.
- Sistemas de megafonia y anuncios automatizados en transporte o comercio: el modelo puede generar avisos cortos pregrabados en lotes con ONNX Runtime en servidor, dado que la sintesis en CPU es aproximadamente 50 veces mas rapida que el tiempo real.
- Herramientas educativas y de investigacion sobre el nepalí: al ser un modelo pequeno y con licencia gratuita para educacion e investigacion, sirve como base para estudios de TTS en idiomas de bajos recursos y como referencia reproducible (pesos FP16, INT8 y GGUF con checksums SHA256).
- Integracion en pipelines C++/WASM embebidos: el artefacto Q8_0 GGUF de 10,52 MB se recomienda para motores nativos C++ y WebAssembly SIMD, por ejemplo en dispositivos empotrados que deban locutar mensajes en nepalí sin conexion.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER en bucle cerrado | 15,56 % | Benchmark de 32 prompts en nepalí |
| CER en bucle cerrado | 3,25 % | Benchmark de 32 prompts en nepalí |
| Factor de tiempo real (RTF) en CPU | 0,020x | ONNX, inferencia en CPU |
| Frecuencia de muestreo | 24.000 Hz | Salida mono |

No se han publicado resultados de benchmarks comparativos con otros modelos de TTS en la informacion disponible. El RTF de 0,020x implica que sintetizar un segundo de audio requiere aproximadamente 20 ms de computo en CPU.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; los pesos ocupan 19,90 MB en FP16, 10,11 MB en INT8 y 10,52 MB en GGUF Q8_0, por lo que caben en cualquier GPU moderna y en practicamente cualquier equipo.
- GPU recomendadas: no se especifica ninguna; cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML o CoreML) es suficiente. El autor recomienda FP16 para servidor/GPU y el modelo puede ejecutarse integramente en CPU.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo e incluso en GPUs integradas, dado el tamano inferior a 20 MB.
- Opciones de despliegue: ONNX Runtime (`onnxruntime` en Python/C++), `onnxruntime-web` en navegador o Node.js, el SDK `sakhiya.js`, y el artefacto GGUF Q8_0 mediante motores nativos C++ o WebAssembly SIMD. No se mencionan vLLM, TGI ni llama.cpp en la documentacion del modelo.
- Latencia y throughput: factor de tiempo real en CPU de 0,020x con ONNX (aproximadamente 50x tiempo real). No se publican cifras de latencia en GPU ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Salida | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakhiya 2 | 9,7 M | Nepalí | 24 kHz mono | ONNX FP16/INT8, GGUF Q8_0 | Solo no comercial (Sakhiya Preview Model License v2.0) | Hugging Face + repo GitHub + demo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (TTS en nepalí o TTS de < 50 M de parametros) con datos verificables, por lo que no se establece comparacion cuantitativa.

## Limitaciones y advertencias
- Licencia restrictiva: la Sakhiya Preview Model License v2.0 permite unicamente uso no comercial (personal, educativo y de investigacion) y exige atribucion ("Voice by Sakhiya" y enlace al repositorio de GitHub). No se permite el uso comercial sin licencia adicional.
- Prohibiciones explicitas: redistribucion de pesos modificados, entrenamiento de otros modelos de voz con las salidas o los pesos, y suplantacion de identidad.
- Cobertura linguistica limitada al nepalí (`ne`); no se documenta soporte multilingue.
- Modelo de un solo hablante segun la configuracion descrita (simbolos foneticos y configuracion de hablante en `config.json`); no se documentan capacidades de cambio de voz o clonacion.
- Riesgo de alucinacion en TTS: errores de pronunciacion o prosodia en textos fuera del dominio del corpus de entrenamiento; la calidad se evaluo con solo 32 prompts, lo que supone un benchmark muy reducido y poco representativo.
- Posible sesgo derivado de la voz y los datos de entrenamiento; no se documenta la composicion del corpus.
- Sin datos publicados sobre estabilidad en textos largos, manejo de numeros, abreviaturas, puntuacion o mezcla de idiomas (code-switching).
- El tamano del repositorio en el Hub figura como 0.0 GB, aunque los artefactos suman aproximadamente 40 MB; conviene verificar la descarga real antes de integrar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
