# vishwanathtanmai/nova-v361-82m

## Resumen

`nova v 361.82m` es un modelo de lenguaje causal de 361,82 millones de parametros desarrollado por Malladi Vishwanath Tanmai (NOVA AI) mediante el SDK `nova-llm`. Se presenta como un checkpoint autonomo y autocontenido, cargable directamente con `transformers` sin adaptadores externos, orientado a generacion de codigo en 15 lenguajes de programacion y descripcion de hardware (incluido Verilog) y a conocimiento general de ciencias y del dominio NOVA.

La arquitectura sigue el esquema `LlamaForCausalLM` con 32 capas, dimension oculta de 960, FFN de 2560 con activacion SiLU y atencion con GQA (15 cabezas de consulta y 5 de clave-valor, `head_dim` de 64). Soporta una longitud de contexto maxima de 8192 tokens con `rope_theta` de 100000 y un vocabulario de 49 152 tokens con embeddings atados.

Su relevancia practica radica en el tamano: al tratarse de un modelo de ~362M de parametros en `float32`, puede ejecutarse en CPU con latencias de decenas de segundos por respuesta, lo que lo hace util para entornos sin GPU, prototipado rapido de asistentes de codigo o pruebas de integracion de pipelines de generacion. La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (`model_type: llama`) |
| Parametros totales | 361 821 120 (~361,82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 100000`) |
| Tipos de cuantizacion | no disponible (pesos publicados en `float32`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~1,45 GB) |

Otros datos de configuracion: `hidden_size` 960, `intermediate_size` 2560 (SiLU), 32 capas, 15 cabezas de consulta y 5 de clave-valor (GQA, `head_dim` 64), vocabulario de 49 152 tokens con embeddings atados. Tamano del repositorio: 1,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de tipo Llama con atencion agrupada por consultas (GQA) para reducir el coste de la cache KV durante la inferencia. La configuracion usa 32 capas con dimension oculta de 960 y FFN de 2560, y un vocabulario de 49 152 tokens con pesos de embedding atados a la proyeccion de salida. El contexto maximo es de 8192 tokens con `rope_theta` de 100000.

El autor indica que el entrenamiento se realizo con el SDK `nova-llm` y una tecnica de adaptacion denominada `ECALController(b0=1.2)` con evaluacion balanceada por clases en los 15 lenguajes. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en 15 lenguajes de programacion y descripcion de hardware: Python, JavaScript, TypeScript, C, C++, Java, Go, Rust, Kotlin, PHP, Ruby, Swift, SQL, Bash y Verilog.
- Conocimiento de dominios cientificos y tecnicos: IA, machine learning, deep learning, matematicas, fisica, quimica y biologia.
- Conocimiento del dominio NOVA: conceptos de la arquitectura y del SDK `nova-llm`, incluida la identidad del creador.
- Generacion de texto conversacional en ingles con formato de pregunta y respuesta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue limitada al ingles (`language: en`).

## Casos de uso

- Asistente de codigo en entornos sin GPU: al ser un modelo de ~362M de parametros en `float32`, puede ejecutarse en CPU (el autor reporta 15,21 s de latencia media con 14 hilos y `max_new_tokens=96`), lo que permite desplegarlo en portatiles o servidores modestos para consultas puntuales de sintaxis y algoritmos.
- Generacion de fragmentos de codigo en pipelines de documentacion: puede producir ejemplos cortos en Python, JavaScript, SQL o Bash a partir de plantillas de prompt, utiles para autogenerar snippets en guias tecnicas o README.
- Soporte a estudiantes y prototipado docente: su cobertura de 15 lenguajes y de conceptos de ciencias basicas permite usarlo como asistente de ejercicios cortos en un aula o entorno de formacion, con la advertencia de que no es fiable para tareas largas.
- Generacion de codigo HDL para practicas de electronica digital: es uno de los pocos modelos pequenos que documenta soporte de Verilog, con una prueba de exito en un flip-flop D sincrono (6,68 s de latencia), adecuado para ejercicios introductorios de diseno digital.
- Evaluacion comparativa de modelos pequenos: sirve como baseline para experimentos academicos sobre modelos por debajo de 500M de parametros en tareas de generacion de codigo, dado que publica metricas por lenguaje.
- Integracion en herramientas de autocompletado offline: mediante el endpoint REST local `POST /v1/generate` que el autor documenta, puede conectarse a editores o scripts internos para sugerencias de una linea o bloques pequenos.
- Pruebas de concepto de sistemas de preguntas y respuestas tecnicas: su formato de prompt (`### Question:` / `### Answer:`) y su conocimiento de terminos de IA y ciencias lo hacen apto para demos de chatbot de nicho en entornos controlados.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion sobre el modelo recargado en formato standalone. Las metricas son sondas internas de precision de token y pruebas de generacion en vivo, no benchmarks estandar como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Precision de token en sonda de codigo (58 filas, 15 lenguajes, 2073 tokens) | 97,83 % |
| Perdida de la sonda de codigo | 0,0969 |
| Perplejidad de la sonda de codigo | 1,10 |
| Pruebas de generacion en vivo superadas | 12/13 (92,31 %) |
| Latencia media de generacion en CPU (14 hilos, `max_new_tokens=96`) | 15,21 s |

Precision por lenguaje en la sonda de codigo:

| Lenguaje | Tokens evaluados | Precision (%) | Perdida |
|---|---:|---:|---:|
| Swift | 144 | 99,31 | 0,0479 |
| Python | 132 | 99,24 | 0,0255 |
| Go | 147 | 98,64 | 0,0473 |
| Ruby | 121 | 98,35 | 0,0692 |
| Java | 174 | 98,28 | 0,0524 |
| C++ | 162 | 98,15 | 0,0557 |
| TypeScript | 156 | 98,08 | 0,0711 |
| PHP | 155 | 98,06 | 0,1026 |
| JavaScript | 137 | 97,81 | 0,0482 |
| Rust | 166 | 97,59 | 0,0832 |
| Bash | 81 | 97,53 | 0,2231 |
| Verilog | 62 | 96,77 | 0,1670 |
| SQL | 118 | 96,61 | 0,2188 |
| C | 175 | 96,57 | 0,1348 |
| Kotlin | 143 | 95,80 | 0,2233 |

Pruebas de generacion en vivo (12 de 13 superadas):

| Lenguaje / dominio | Tarea | Resultado | Latencia |
|---|---|---|---:|
| Python | Comprobacion de palindromo | PASS | 7,47 s |
| JavaScript | Two Sum en O(n) | PASS | 15,39 s |
| TypeScript | Busqueda binaria | PASS | 17,68 s |
| C | GCD euclideo | FAIL (palabra clave `while`; genero una version recursiva valida) | 7,90 s |
| C++ | Dijkstra con `priority_queue` | PASS | 23,39 s |
| Java | Parentesis balanceados (`ArrayDeque`) | PASS | 35,16 s |
| Go | Subarray maximo de Kadane | PASS | 21,34 s |
| Rust | Mochila 0/1 con programacion dinamica | PASS | 29,81 s |
| SQL | Tres salarios mas altos (`DENSE_RANK`) | PASS | 18,43 s |
| Bash | Cabecera segura (`set -euo pipefail`) | PASS | 2,05 s |
| Verilog | Flip-flop D sincrono | PASS | 6,68 s |
| NOVA (retencion) | Identidad del creador | PASS | 6,75 s |
| Deep learning (retencion) | Definicion de deep learning | PASS | 5,64 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: aproximadamente 1,45 GB para los pesos, mas la cache KV. Con 32 capas, 5 cabezas KV de dimension 64 y contexto de 8192, la cache KV en `float32` ocupa del orden de 80 MB en contexto maximo, por lo que el total se mantiene por debajo de 2 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o una RTX 3060 lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (documentado por el autor), servidor web local `serve_nova_v360_web.py` con endpoint REST `POST /v1/generate`, y en principio cualquier runtime compatible con Llama en safetensors (vLLM, TGI, llama.cpp si se convierte a GGUF). El autor no documenta soporte explicito de Ollama ni de cuantizaciones GGUF.
- Latencia y throughput estimados: el autor reporta 15,21 s de latencia media en CPU con 14 hilos y `max_new_tokens=96`. En las pruebas en vivo, las latencias oscilan entre 2,05 s (Bash) y 35,16 s (Java). No se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| nova v 361.82m | 361,82M | 8192 | Apache 2.0 | Hugging Face (`vishwanathtanmai/nova-v361-82m`) | Sondas internas: 97,83 % de precision de token en codigo; 12/13 en pruebas en vivo |
| SmolLM2-360M | 360M | 8192 | Apache 2.0 | Hugging Face (HuggingFaceTB) | Benchmarks publicos estandar (no disponibles en esta ficha) |
| Qwen2.5-Coder-0.5B | 494M | 32 768 | Apache 2.0 | Hugging Face (Qwen) | Benchmarks publicos de codigo (no disponibles en esta ficha) |
| StableLM-2-1.6B | 1,6B | 4096 | no disponible en esta ficha | Hugging Face (Stability AI) | Benchmarks publicos (no disponibles en esta ficha) |

La comparativa se limita a datos de parametros, contexto y licencia; no se dispone de resultados de benchmarks estandar del modelo nova v 361.82m para una comparacion cuantitativa con los modelos citados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible. El modelo esta entrenado principalmente en ingles y en dominios tecnicos, por lo que su comportamiento en temas generales o culturas no representadas en el dataset es incierto.
- Riesgo de alucinacion: elevado en un modelo de 362M de parametros; las respuestas sobre conocimiento general o APIs poco frecuentes pueden ser incorrectas. El autor recomienda decodificacion codiciosa o temperatura baja (0,1-0,3) con `repetition_penalty=1.08` para reducir variabilidad, pero esto no elimina el riesgo.
- Limitaciones de contexto e idioma: el contexto maximo es de 8192 tokens, pero el autor indica que el modelo esta optimizado para respuestas concisas de hasta ~144 tokens; no esta pensado para generar codebases completos ni archivos multiples. Solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. No se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene 140 descargas y 1 like en el Hub, con una unica version publicada en diciembre de 2026; el soporte de la comunidad y la documentacion son minimos. Las metricas publicadas son sondas internas del autor, no benchmarks independientes, y no hay evaluacion de terceros. La tecnica `ECALController` y el SDK `nova-llm` no estan documentados fuera de la model card, lo que dificulta auditar el proceso de entrenamiento. No se documenta soporte de tool calling, agentes ni cuantizaciones, lo que limita su integracion en stacks de produccion que dependan de esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-v361-82m
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos del modelo.
