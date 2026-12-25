# WarlaxZ/Qwen4-35B-A3B-NInfer-V100

## Resumen

Qwen4-35B-A3B-NInfer-V100 es un artefacto de inferencia publicado por WarlaxZ que contiene el modelo Qwen4-35B-A3B de Qwen (Alibaba) convertido al contenedor propietario `.ninfer` del motor NInfer. Se trata de un modelo mixto de expertos (MoE) multimodal de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, capaz de procesar texto, imágenes y vídeo.

La conversión parte del GGUF Q8_0 de Unsloth y reempaqueta los pesos para el motor NInfer (ashalliants/ninfer-3090), un motor C++/CUDA escrito desde cero y optimizado para dos tarjetas concretas: RTX 3090 y Tesla V100 de 32 GB. El objetivo del artefacto es ejecutar el modelo completo, incluido su contexto de 1.048.576 tokens y su torre de visión, en una única Tesla V100 de 32 GB con unos 32 GiB de RAM de host libre.

Su relevancia práctica radica en que no es un checkpoint de Transformers, safetensors ni GGUF: requiere los ejecutables de NInfer y no puede cargarse con vLLM, llama.cpp, Ollama o TGI. A cambio, el autor reporta velocidades de decodificación de 163,2 tok/s en código y 253,6 tok/s en matemáticas greedy sobre una V100 a 200 W, con decodificación especulativa MTP más el drafter DFlash2 de RadixArk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 40 bloques con 3 bloques Gated DeltaNet (atención lineal) por cada bloque QSA (atención dispersa que lee 2.048 tokens de bloques KV seleccionados), 4 flujos de hiperconexión; torre de visión de la familia Qwen3.5 (27 bloques, ancho 1152, merger 2x2 a 2048) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Pesos de texto y expertos en Q8_0 (bloques ggml_rec_q8_0_q8_0); tensores pequeños (mezcladores de hiperconexión, proyecciones alpha/beta de GDN, routers, proyecciones key/value de engram, indexador QSA; 354M valores, ~1% del modelo) redondeados una vez de Q8_0 a BF16; torre de visión íntegramente en BF16; matriz MTP con expertos Q8_0 y matrices BF16 (49M valores) |
| Idiomas soportados | no disponible (la etiqueta de idiomas del repo indica "no disponibles"; la model card menciona pruebas en chino y francés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer), derivado de GGUF Q8_0 de Unsloth; no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B: 35B parámetros totales con aproximadamente 3B activos por token, tamaño oculto de 2048 y vocabulario de 248.320 tokens. Consta de 40 bloques que alternan tres bloques Gated DeltaNet (atención lineal) por cada bloque QSA (atención dispersa con lectura de 2.048 tokens de bloques KV seleccionados), con cuatro flujos de hiperconexión. El componente MoE incluye 256 expertos enrutados con intermedio 512, top-8, más un experto compartido. Añade una capa de per-layer-embedding (engram) cuya tabla de n-gramas se distribuye como volumen separado de 21,8 GB, un drafter MTP (NextN) de una capa y una torre de visión de la familia Qwen3.5.

Esta conversión concreta no entrena el modelo: reempaqueta los pesos Q8_0 del GGUF de Unsloth en el contenedor `.ninfer`. Los bloques Q8_0 de expertos enrutados, proyecciones de atención y GDN, expertos compartidos, embedding de tokens y cabeza de salida se mantienen byte a byte; los expertos de cada capa se agrupan en un banco de registros por experto (`ggml_rec_q8_0_q8_0`) para que cada experto ocupe un rango contiguo de bytes. La innovación destacable del artefacto es la integración del drafter MTP junto con el drafter DFlash2 de RadixArk para decodificación especulativa sobre V100 (`sm_70`), además de mantener la torre de visión en RAM de host y ceder solo unos pocos cientos de MiB de VRAM durante la codificación (~0,3 s por imagen).

## Capacidades

- Generación de texto multimodal: acepta texto, imágenes y vídeo (pipeline `image-text-to-text`).
- Razonamiento con modo thinking (etiquetas think mencionadas implícitamente por las mediciones del autor bajo "thinking").
- Generación de código, matemáticas y texto creativo, con velocidades medidas específicamente para cada dominio.
- Decodificación especulativa con MTP y DFlash2, y copia por n-gramas cuando la respuesta repite texto presente en la petición.
- Contexto largo efectivo de hasta 1M de tokens, con recuperación tipo needle verificada a 251K y 840K tokens.
- Conversación multi-turno (etiqueta `conversational`).
- API compatible con OpenAI y Anthropic a nivel de motor (NInfer), lo que permite conectar Claude Code, Codex, Cursor o Cline al propio GPU.
- Soporte de tool calling / function calling: no disponible en la información proporcionada de forma explícita; depende de la capa API del motor NInfer.
- Capacidades de agente: no disponible como dato explícito; el autor menciona integración práctica con herramientas de agentes de código.

## Casos de uso

- Asistente de programación en local: con 163,2 tok/s en código y API compatible con OpenAI/Anthropic, el modelo puede servir como backend de Claude Code, Cursor o Cline apuntando a una V100 propia, con la ventaja de no enviar código a la nube.
- Reversión y edición de ficheros completos: la copia por n-gramas alcanza 345,6 tok/s cuando la salida repite texto de la petición, lo que encaja con tareas de devolución de ficheros editados y parches.
- Razonamiento matemático greedy en pipelines offline: 253,6 tok/s en modo greedy sobre una única V100 permite lotes de problemas de matemáticas o verificación simbólica con baja latencia por respuesta.
- Análisis de documentos extensos con recuperación precisa: el contexto de 1.048.576 tokens con needle a 251K y 840K permite cargar libros, expedientes o bases de código completas y hacer preguntas sobre ellos en una sola pasada, aunque el prefilling a 840K baje a 842 tok/s.
- Indexación y descripción de imágenes sin coste en texto: la torre de visión permanece en RAM de host y solo toma unos cientos de MiB de VRAM ~0,3 s por imagen, por lo que se puede usar en un flujo de etiquetado de catalogos o capturas manteniendo el mismo rendimiento de decodificación de texto.
- Atención al cliente multilingüe con conversaciones largas: el modelo está probado en chino y francés (95,8 y 108,5 tok/s respectivamente) y soporta multi-turno; la ventana de 1M reduce la pérdida de contexto en hilos prolongados.
- Investigación sobre decodificación especulativa: la combinación MTP + DFlash2 sobre `sm_70` en una arquitectura MoE híbrida GDN/QSA sirve como banco de pruebas para medir aceptación de drafter y throughput en hardware de datacenter antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos provienen de mediciones de inferencia del autor sobre una Tesla V100 32 GB a 200 W:

| Metrica | Valor |
|---|---|
| Decode en código (DFlash2 + MTP, temp. 0,6) | 163,2 tok/s |
| Decode con modo thinking (DFlash2 + MTP, temp. 0,6) | 163,1 tok/s |
| Decode en matemáticas greedy (DFlash2 + MTP) | 253,6 tok/s |
| Decode en historia (DFlash2 + MTP) | 105,2 tok/s |
| Decode en chino (DFlash2 + MTP) | 95,8 tok/s |
| Decode en francés (DFlash2 + MTP) | 108,5 tok/s |
| Decode en código solo con MTP | 139,7 tok/s |
| Decode en historia solo con MTP | 110,0 tok/s |
| Copia por n-gramas (texto repetido, greedy) | 345,6 tok/s |
| Promedio DFlash2 + MTP sobre 5 prompts | 1,19x frente a llama.cpp (103,8 tok/s) |
| Prefill a 285K tokens | 1.269-1.342 tok/s |
| Prefill a 840K tokens | 842 tok/s (build anterior) |
| Needle retrieval | Verificado a 251K y 840K tokens |
| Codificación de imagen | ~0,3 s, con unos cientos de MiB de VRAM |

## Requisitos de hardware

- VRAM: el modelo completo con 1M de contexto cabe en una Tesla V100 de 32 GB. El repositorio ocupa 68,8 GB, pero el artefacto está diseñado para ejecutarse con la torre de visión en RAM de host y el volumen de n-gramas (engram, 21,8 GB) como volumen separado.
- RAM de host: unos 32 GiB libres según el autor.
- GPU compatibles: Tesla V100 de 32 GB (`sm_70`, Linux, compilado desde fuentes) es el único hardware verificado con este artefacto. La RTX 3090 (objetivo del motor NInfer-3090) no ha sido probada con este modelo concreto.
- GPUs no soportadas: A100, H100, RTX 4090 u otras no están mencionadas; no se puede asumir compatibilidad con los binarios de NInfer, que solo están afinados para 3090 y V100.
- Despliegue: exclusivamente mediante NInfer (C++/CUDA), con API compatible con OpenAI y Anthropic. No compatible con vLLM, llama.cpp, Ollama ni TGI, porque `.ninfer` no es un formato estándar y el modelo no es un checkpoint de Transformers.
- Latencia y throughput: ver tabla de benchmarks (163,2 tok/s en código, 345,6 tok/s con copia por n-gramas, 1.269-1.342 tok/s de prefill a 285K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer-V100 (este) | 35B totales / ~3B activos | 1.048.576 | 163,2 tok/s en código sobre V100 32 GB (DFlash2 + MTP) | Apache-2.0 | Contenedor `.ninfer`, solo motor NInfer |
| Qwen4-35B-A3B (original, Qwen) | 35B totales / ~3B activos | no disponible en la ficha | no disponible | Apache-2.0 | Checkpoint original de Qwen, uso con Transformers |
| Unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible en la ficha | no disponible | Apache-2.0 | GGUF Q8_0, uso con llama.cpp y motores compatibles |
| Alternativa medida por el autor (llama.cpp sobre V100 32 GB) | mismo modelo base | no disponible | 103,8 tok/s (referencia del 2026-12-06) | Apache-2.0 (según modelo base) | GGUF |

## Limitaciones y advertencias

- No es un checkpoint estándar: no puede cargarse con Transformers, vLLM, llama.cpp, Ollama ni TGI. Depende de los ejecutables de NInfer compilados para la V100.
- Solo está verificado en una Tesla V100 de 32 GB (`sm_70`, Linux, compilado desde fuentes); la RTX 3090 no ha sido probada con este artefacto pese a ser objetivo del motor.
- Requiere unos 32 GiB de RAM de host libres, además de los 68,8 GB del repositorio y del volumen de n-gramas de 21,8 GB.
- Sin benchmarks de evaluación publicados (MMLU, HumanEval, GSM8K): no hay evidencia independiente de calidad frente a alternativas.
- Sin datos sobre sesgos, alucinaciones ni comportamiento fuera de los idiomas probados (inglés, chino, francés); la ficha del repositorio no declara lista de idiomas soportados.
- La decodificación especulativa depende de prompt y temperatura: el rendimiento varía entre 95,8 tok/s en chino y 253,6 tok/s en matemáticas greedy.
- La licencia Apache-2.0 cubre el artefacto, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y del GGUF Q8_0 de origen antes de uso comercial.
- El prefill en contextos extremos decae (842 tok/s a 840K frente a 1.269-1.342 tok/s a 285K).
- Algunos tensores pequeños (354M valores, ~1% del modelo) y las matrices del drafter MTP (49M valores) fueron redondeados de Q8_0 a BF16, lo que introduce una discrepancia menor respecto al GGUF original.
- La model card advierte que los datos están mantenidos en el repositorio ashalliants/ninfer-3090: la versión del motor y del conversor debe coincidir con la del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-NInfer-V100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer: https://github.com/ashalliants/ninfer-3090
- Guía para V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Issues del motor: https://github.com/ashalliants/ninfer-3090/issues
- Releases: https://github.com/ashalliants/ninfer-3090/releases/latest
- Licencia del motor: https://github.com/ashalliants/ninfer-3090/blob/master/LICENSE
- Stars (seguimiento del proyecto): https://github.com/ashalliants/ninfer-3090/stargazers
- Grafica de rendimiento referenciada: `assets/v100-qwen4-35b-a3b.svg` dentro del repositorio del modelo
