# y0mes/Noahs-Ark-Router-126M

## Resumen

Noah's Ark Router 126M es un modelo de lenguaje de 125.856.512 parámetros entrenado desde cero por el desarrollador independiente y0mes. Se trata de un SLM (small language model) con arquitectura compatible con Qwen3 que no parte de ningún modelo preentrenado: se ha construido íntegramente sobre un corpus propio de 177,5 millones de tokens en japones, ingles y codigo, con un tokenizador BPE personalizado de 32.768 entradas y una ventana de contexto de 2.048 tokens.

Su proposito no es la generacion abierta de texto, sino la clasificacion de intenciones en cuatro clases (`chat`, `code`, `rag`, `agent`) devolviendo un JSON de una sola linea. Actua como Tier 2 (router) dentro de la arquitectura local de tres niveles de la aplicacion Noah's Ark Desktop, que combina este enrutador con un modelo principal de 9B. Es relevante porque demuestra que una tarea de enrutamiento puede resolverse con un modelo diminuto que corre en CPU pura (0 MiB de VRAM) con latencias de decenas de milisegundos, liberando la GPU para el modelo grande.

El modelo se distribuye unicamente en formato GGUF (F16 y Q8_0) para llama.cpp y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compatible con Qwen3 (GQA + QK-Norm + SwiGLU + RoPE), `n_embd=768` |
| Parametros totales | 125.856.512 (125,86 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 (253,1 MB) y Q8_0 (135,2 MB); no se publican otras |
| Idiomas soportados | japones, ingles (y codigo en Rust, Python, TypeScript y C++) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el repo ocupa 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 con atencion de consultas agrupadas (GQA), normalizacion QK-Norm, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). La dimension de embedding es 768 y el contexto nativo es de 2.048 tokens. El tokenizador es un BPE propio de 32.768 entradas, con equivalencia verificada entre Hugging Face y GGUF (mismos IDs de token y detokenizacion, diferencia maxima de 5,25×10⁻⁶).

El preentrenamiento se realizo desde cero sobre un corpus abierto de aproximadamente 709 MiB (177,5 M tokens) compuesto por Wikipedia en japones (`wikimedia/wikipedia`, corte 20231101.ja), codigo de `bigcode/the-stack-smol-xl` en Rust, Python, TypeScript y C++, y material educativo en ingles de `HuggingFaceTB/cosmopedia-100k` y `roneneldan/TinyStories`. Sobre esa base se aplico un ajuste supervisado (SFT) con dialogos multi-turno, documentos cortos etiquetados como `local_document` para el caso RAG, pares contrastivos de codigo en los cuatro lenguajes y ejemplos de enrutamiento en cuatro clases. El conjunto de evaluacion de 60 preguntas se mantuvo aislado del entrenamiento (sin fuga de datos). No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de intenciones en cuatro clases (`chat`, `code`, `rag`, `agent`) con salida JSON de una linea.
- Generacion de JSON valido en el 100% de los casos evaluados.
- Asistencia ligera en japones, ingles y codigo (funcion secundaria, no el proposito principal).
- Comprension de dialogos multi-turno gracias al SFT con conversaciones.
- Manejo de fragmentos de documento cortos para el caso de uso RAG.
- Diferenciacion de codigo entre Rust, Python, TypeScript y C++ mediante pares contrastivos.
- No dispone de tool calling nativo, ni modo thinking, ni vision, ni audio.

## Casos de uso

- Enrutamiento en aplicaciones LLM locales: el modelo recibe la consulta del usuario y decide si debe ir a un modelo de chat, a un generador de codigo, a un pipeline RAG o a un agente; con ~20 ms en GPU encaja como primer salto de una arquitectura multi-modelo.
- Despliegue en equipos sin GPU: al ejecutarse con 0 MiB de VRAM y ~73,5 ms de latencia mediana en CPU, permite anadir enrutamiento a portatiles modestos o servidores sin acelerador.
- Clasificacion previa en pipelines RAG: detectar la clase `rag` antes de lanzar la busqueda vectorial evita costes de recuperacion en consultas que no la necesitan.
- Prefiltro de peticiones a agentes: identificar consultas que requieren razonamiento multi-paso (`agent`) y derivarlas a un modelo mayor con herramientas, manteniendo el resto en el modelo ligero.
- Clasificacion de tickets o mensajes en produccion: con 100% de JSON valido, la salida se puede parsear directamente sin capa de reparacion, lo que simplifica la integracion en backends.
- Enrutamiento en asistentes de codigo: separar peticiones de programacion del chat general para dirigirlas a un modelo especializado en codigo.
- Experimentacion educativa: al ser un modelo from-scratch de 126 M con corpus y receta documentados, sirve como caso de estudio reproducible de preentrenamiento y SFT a pequena escala.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la evaluacion interna de enrutamiento sobre un conjunto retenido de 60 preguntas:

| Variante | Precision router (n=60) | IC 95% | JSON valido | Latencia mediana GPU | TTFT GPU | Velocidad | Latencia CPU |
|---|---|---|---|---|---|---|---|
| F16 | 96,7% (58/60) | [88,6%, 99,1%] | 100,0% | 20,7 ms | 24,8 ms | 437,5 tok/s | ~73,5 ms |
| Q8_0 | 95,0% (57/60) | [86,3%, 98,3%] | 100,0% | 21,8 ms | 21,2 ms | 515,2 tok/s | no disponible |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula en modo CPU (0 MiB); en GPU, el modelo F16 ocupa unos 241 MiB y el Q8_0 unos 129 MiB, por lo que cualquier GPU con algo de memoria libre es suficiente.
- GPU recomendadas: cualquiera capaz de ejecutar llama.cpp con `-ngl 99`; el autor cita GPUs de 8-12 GB porque el modelo convive con el modelo principal de 9B, no porque el router las necesite.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, integradas con soporte CUDA/Metal/Vulkan) e incluso en CPU pura.
- Opciones de despliegue: `llama-server` de llama.cpp (comandos de ejemplo con `--jinja` y alias `noahs-ark-router-126m`); no se documentan despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: ~20,7 ms medianos en GPU F16 (TTFT 24,8 ms, 437,5 tok/s) y ~73,5 ms en CPU; Q8_0 en GPU ~21,8 ms y 515,2 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Noah's Ark Router 126M | 125,86 M | 2.048 | Enrutamiento 4 clases | MIT | GGUF |
| Qwen3-0.6B | ~0,6 B | no disponible | Generico | no disponible | safetensors/GGUF |
| SmolLM2-135M | 135 M | no disponible | Generico | no disponible | safetensors/GGUF |

La comparacion cuantitativa con alternativas no esta disponible: no se han publicado resultados de este modelo frente a otros enrutadores o SLM genericos en la informacion proporcionada. Frente a SLM genericos del mismo orden de tamano, la diferencia es de proposito: este modelo esta especializado en una tarea cerrada de clasificacion y no en generacion abierta.

## Limitaciones y advertencias

- Conocimiento general minimo por diseno: 126 M de parametros y 177,5 M de tokens de preentrenamiento no bastan para responder preguntas abiertas; usarlo como generador producira respuestas pobres.
- La precision del 96,7% se midio solo con el system prompt exacto documentado en la model card; variaciones en el prompt pueden degradar el resultado.
- Evaluacion con n=60: el intervalo de confianza al 95% es amplio ([88,6%, 99,1%] en F16), por lo que la cifra real en produccion puede ser inferior.
- Contexto de solo 2.048 tokens: no admite documentos largos ni historiales extensos.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion presente en la faceta de asistencia ligera; para el enrutamiento el riesgo se limita a clasificar mal la clase.
- No se documentan sesgos especificos, pero el corpus (Wikipedia, The Stack, Cosmopedia, TinyStories) puede introducir sesgos de esas fuentes.
- Licencia MIT: permite uso comercial y modificacion sin restricciones practicas, pero no hay garantias ni soporte del autor.
- Solo se distribuyen pesos GGUF; no hay safetensors publicados en el repo, lo que limita el reentrenamiento o la conversion a otros formatos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-Router-126M
- Modelo principal Noah's Ark 9B v2 (GGUF): https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF
- Repositorio de la aplicacion Noah's Ark Desktop: https://github.com/YUMEMl/Noahs-Ark
- Sumas de verificacion: https://huggingface.co/y0mes/Noahs-Ark-Router-126M/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/y0mes/Noahs-Ark-Router-126M/blob/main/LICENSE
