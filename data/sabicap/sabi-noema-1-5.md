# sabicap/sabi-noema-1.5

## Resumen

Sabi-Noema-1.5 es un modelo de lenguaje de 27.000 millones de parametros desarrollado por Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee (Sabi) a partir de Qwen3.8-27B mediante fine-tuning supervisado, entrenamiento de un adaptador LoopRes y fusion de modelos. Su objetivo es el trabajo agentico y de programacion de larga duracion, con enfasis en verificacion, escritura de tests e iteracion sobre retroalimentacion, ademas de eficiencia de tokens y factualidad.

La innovacion principal es LoopRes (`R=2`): una segunda pasada enrutada por las capas intermedias con cache KV y estados Gated DeltaNet separados por pasada, que anade 23 tensores de router en FP32. El modelo conserva el contexto nativo de 256K tokens del base y se distribuye en BF16 y GGUF bajo licencia Apache 2.0.

Su relevancia actual radica en que, segun los datos del autor, supera a Inkling 2 Mini y Gemma 4 31B en todas las filas publicadas y vence a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad, manteniendo un tamano de 27B desplegable en hardware relativamente modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (Gated DeltaNet) y LoopRes (`R=2`), derivada de Qwen3.8-27B |
| Parametros totales | 27B (modelo base Qwen3.8-27B); recuento sin verificar en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens nativa |
| Tipos de cuantizacion | BF16 y GGUF (variantes GGUF concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF; adaptador LoopRes con 23 tensores de router en FP32 en `loopres_adapter/` |

## Arquitectura y entrenamiento

Sabi-Noema-1.5 parte de Qwen3.8-27B, un transformer de 64 capas con atencion hibrida que combina Gated DeltaNet con atencion estandar y 256K tokens de contexto nativo. Sobre esa base se aplica LoopRes con `R=2`: una segunda pasada enrutada a traves de las capas intermedias, con cache KV y estados Gated DeltaNet independientes por pasada. El adaptador LoopRes consta de 23 tensores de router almacenados en FP32 bajo `loopres_adapter/`.

El entrenamiento parte de Sabi-Noema: se entrena el router, se realiza fine-tuning supervisado (SFT) sobre datos sinteticos de fuentes abiertas e internas y se cierra con fusion de modelos. El enfasis del post-entrenamiento esta en verificacion, pruebas y exploracion del espacio de diseno: escribir tests, comprobar salidas e iterar contra retroalimentacion, lo que segun el autor rinde mas en ejecuciones largas multi-turno. No se indica en la informacion disponible si hubo RLHF o DPO, ni el numero exacto de tokens de entrenamiento.

Como aceleracion opcional, el modelo es compatible sin reentrenamiento con el draft model `incoai/Qwen3.8-27B-DFlash2` para decodificacion especulativa: en 1x B200 en BF16 con `k=7` genera 3,93 tokens por paso de verificacion de media, con 2,95x de velocidad en decodificacion de una sola peticion y 2,10x de throughput con concurrencia 16.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Programacion y tareas de ingenieria de software, con enfasis en verificacion y escritura de tests.
- Razonamiento de contexto largo (256K tokens) y tareas de largo horizonte: ejecuciones de 5,45 horas (193 episodios) compilando CompCert y de 9,73 horas (209 episodios) en `make-doom-for-mips`.
- Uso de herramientas y function calling: tau2-bench 92,1, BFCL v4 parallel 81,8, BFCL v4 multi-turn 55,3, MCPMark 76,4.
- Capacidades agenticas multi-paso en entornos de terminal y repositorios.
- Capacidad multilingue parcial evidenciada por SWE-bench Multilingual (77,3), aunque la lista de idiomas no esta disponible.
- Factualidad y resistencia a propaganda segun la Nous Research Propaganda Eval (0,07 % marcado como propaganda estatal china; puntuacion de factualidad 59,3).
- Modo de razonamiento maximo en los modelos cerrados comparados; para Sabi-Noema-1.5 no se detalla si existe un modo thinking explicito con etiquetas think.
- No se mencionan capacidades de vision ni de audio.

## Casos de uso

- Agentes de programacion autonomos en terminal: el modelo puede ejecutar tareas largas de compilacion, depuracion y verificacion en bucle, como demuestran las ejecuciones de 193 y 209 episodios en Terminal-Bench 2.1; su disciplina de escribir tests y comprobar salidas lo hace adecuado para pipelines agenteicos sin supervision continua.
- Asistentes de ingenieria en repositorios multilingues: con SWE-bench Multilingual en 77,3 y 256K de contexto, puede navegar bases de codigo grandes y resolver incidencias que cruzan varios ficheros e idiomas de programacion.
- Integracion con herramientas via MCP: con MCPMark en 76,4 sobre 55 tareas locales, es apto para orquestar herramientas locales mediante el Model Context Protocol en flujos de automatizacion.
- Atencion al cliente y asistentes conversacionales multi-turno: la combinacion de contexto de 256K y tau2-bench de 92,1 permite conversaciones largas con llamadas a funciones para consultar sistemas internos.
- Generacion de codigo en produccion con verificacion: el enfasis en tests y la iteracion contra retroalimentacion lo hacen util en pipelines de CI/CD donde el modelo propone parches y valida con la suite de pruebas antes de commitear.
- Analisis de documentos largos y razonamiento de contexto extendido: AA-LCR de 83,0 lo situa al nivel de los mejores de la tabla para tareas de razonamiento sobre contextos extensos.
- Despliegue en hardware de consumo o servidores locales modestos: con pesos GGUF y decodificacion especulativa DFlash2 (12-13 tok/s nativos y 36-40 tok/s con DFlash2 en Strix Halo/Gorgon Halo), es viable para prototipado y asistentes locales.

## Benchmarks y rendimiento

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78,7 | 73,0 | 68,5 | 71,6 | 43,4 | 80,1 | 71,9 | 70,8 |
| DeepSWE | 50,4 | 42,5 | 52,7 | 48,2 | 0,3 | 44,4 | 62,0 | 51,3 |
| SWE-bench Multilingual | 77,3 | 70,0 | 79,1 | 73,7 | 43,0 | 78,0 | 70,7 | 79,0 |
| LiveCodeBench v6 | 87,4 | 90,3 | 78,3 | 82,3 | 80,0 | - | 88,6 | 76,6 |
| GPQA-Diamond | 90,9 | 90,4 | 86,6 | 86,6 | 85,7 | 90,5 | 89,4 | 89,4 |
| Long-context reasoning (AA-LCR) | 83,0 | 82,0 | 82,3 | 80,0 | 69,7 | 79,3 | 83,0 | 81,0 |
| Instruction following (IFBench) | 79,3 | 83,7 | 54,3 | 72,7 | - | - | 70,3 | 66,7 |
| tau2-bench | 92,1 | 83,8 | 80,6 | 86,3 | 76,9 | - | 73,0 | 86,0 |
| BFCL v4 parallel | 81,8 | 84,6 | 86,4 | 81,1 | - | - | 73,9 | 83,9 |
| BFCL v4 multi-turn | 55,3 | 58,0 | 56,5 | 34,6 | - | - | 43,0 | 48,9 |
| MCPMark (55 tareas locales) | 76,4 | 74,1 | 83,6 | 70,9 | - | - | 72,7 | 67,3 |
| Propaganda estatal china (%) | 0,07 | 20,6 | 17,4 | 0,20 | - | - | 0,02 | 0,00 |
| Factuality score | 59,3 | 45,5 | 41,8 | 33,7 | - | - | 66,9 | 51,9 |

Notas del autor: todos los modelos salvo Gemma 4 31B y Beam 1.0 se evaluaron con el mismo arnes por benchmark (Terminal-Bench 2.1 bajo `terminus-2`, DeepSWE bajo `mini-swe-agent`). Los modelos cerrados se ejecutaron via OpenRouter con esfuerzo de razonamiento maximo. Las puntuaciones de Beam 1.0 (501B, MoE de 23B activos) y Gemma 4 31B en Terminal-Bench 2.1, DeepSWE, SWE-bench Multilingual, GPQA-Diamond y AA-LCR provienen de la model card de Inkling 2 Mini; las de Gemma 4 31B en LiveCodeBench v6 y tau2-bench, de su propia model card. `-` indica benchmarks no reportados alli.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el repositorio ocupa 109,5 GB (incluye BF16 y artefactos). Para un modelo de 27B en BF16 se necesita aproximadamente 54 GB de pesos, pero el dato no figura en la informacion disponible.
- GPU recomendadas: el autor reporta mediciones en 1x B200 en BF16; no se detallan otras GPU recomendadas.
- Servidores locales: se mencionan AMD Strix Halo y Gorgon Halo con 12-13 tok/s nativos y 36-40 tok/s con DFlash2.
- Opciones de despliegue: vLLM y SGLang para BF16; llama.cpp para GGUF. No se mencionan Ollama ni TGI.
- Decodificacion especulativa: compatible con `incoai/Qwen3.8-27B-DFlash2` sin reentrenamiento, con 2,95x en decodificacion de una peticion y 2,10x de throughput a concurrencia 16 en B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos clave frente a Sabi-Noema-1.5 |
|---|---|---|---|---|
| Sabi-Noema-1.5 | 27B | 256K | Apache 2.0 | Base de la comparacion; mejor tau2-bench (92,1), GPQA-Diamond (90,9) y factualidad entre los abiertos |
| Qwen3.8-27B | 27B | 256K | no disponible en la informacion | Modelo base; Sabi mejora en Terminal-Bench (78,7 vs 73,0), DeepSWE (50,4 vs 42,5) y tau2-bench (92,1 vs 83,8), pero Qwen gana en LiveCodeBench (90,3 vs 87,4) e IFBench (83,7 vs 79,3) |
| Qwen4 35B-A3B | 35B totales, 3B activos (MoE) | no disponible | no disponible en la informacion | Gana en SWE-bench Multilingual (79,1), BFCL parallel (86,4) y MCPMark (83,6); Sabi gana en Terminal-Bench, GPQA y tau2-bench |
| Inkling 2 Mini | no disponible | no disponible | no disponible en la informacion | Sabi lo supera en todas las filas reportadas |
| Gemma 4 31B | 31B | no disponible | no disponible en la informacion | Sabi lo supera en todas las filas reportadas |
| Beam 1.0 | 501B totales, 23B activos (MoE) | no disponible | no disponible en la informacion | Gana en Terminal-Bench (80,1 vs 78,7); Sabi gana en DeepSWE, GPQA y AA-LCR |

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor reporta una puntuacion de factualidad de 59,3 en la Nous Research Propaganda Eval, inferior a GPT-6 Luna (66,9); no hay datos de tasas de alucinacion en tareas abiertas.
- Sesgos: la evaluacion de propaganda estatal china da 0,07 %, pero no se reportan otras evaluaciones de sesgo (genero, raza, etc.).
- Idioma: la lista de idiomas soportados no esta disponible; solo hay evidencia indirecta via SWE-bench Multilingual.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la informacion disponible.
- Dependencia del adaptador LoopRes: los 23 tensores de router en FP32 bajo `loopres_adapter/` son necesarios para el comportamiento `R=2`; no se documenta el impacto de omitirlos.
- Compatibilidad de decodificacion especulativa: el draft model DFlash2 fue entrenado para el Qwen3.8-27B sin bucle; el autor afirma que funciona sin reentrenamiento, pero no se detallan posibles degradaciones de calidad.
- Comparaciones: las puntuaciones de Beam 1.0 y Gemma 4 31B provienen de terceros con arneses potencialmente distintos, segun advierte el propio autor.
- Recuento de parametros sin verificar y ausencia de datos de VRAM y de cuantizaciones GGUF concretas en la informacion disponible.
- No se documentan capacidades multimodales ni modo thinking explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabicap/sabi-noema-1.5
- Pesos GGUF: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Blog de lanzamiento: https://www.sabi.com/blog/sabi-noema-1-5
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft model para decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Modelo predecesor Sabi-Noema: https://huggingface.co/sabicap/sabi-noema
- Model card de Inkling 2 Mini (fuente de algunas puntuaciones): https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
