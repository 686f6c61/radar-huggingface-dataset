# zenlm/zen6-nano-2b

## Resumen

Zen 6 Nano (2B) es un modelo de lenguaje multimodal y agentico de pesos abiertos publicado por zenlm (Hanzo AI y Zen Labs Foundation) bajo licencia Apache 2.0. Su rasgo distintivo es que los pesos se almacenan en una representacion ternaria de 1,58 bits (valores {-d, 0, +d}) en el espacio de pesos, con rotacion de Hadamard aplicada a matrices lineales y embeddings para eliminar valores atipicos de activacion. El modelo tiene 1.881.825.088 parametros y un repositorio de 3,7 GB con artefactos cuantizados en formato GGUF.

El modelo combina atencion lineal Gated-DeltaNet con atencion completa agrupada, e incluye un proyector de vision (mmproj) para tareas image-text-to-text. Su enfoque practico es el despliegue de bajo coste: el archivo PTQ1_0 ocupa 429 MB y puede ejecutarse en CPU, lo que permite integrar pruebas de extremo a extremo de LLM y tool calling en pipelines de CI/CD sin coste por token ni claves de API. Esta considerado estado de pre-lanzamiento, pendiente de certificacion completa hanzo-gate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: bloques Gated-DeltaNet (atencion lineal) intercalados 3x con bloques de atencion completa Grouped-Query 1x, MLPs SwiGLU y proyector de vision (mmproj) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1.58-bit: PQ2_0 (2,13 bpw), PTQ1_0 (1,75 bpw), Q2_0 (2,25 bpw); proyector de vision en Q8_0 y BF16; exportaciones adicionales Q8_0, Q4_0 y MLX 2-bit/4-bit mencionadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (PQ2_0, PTQ1_0, Q2_0, mmproj Q8_0/BF16); empaquetados MLX 2-bit para mlx-lm |

## Arquitectura y entrenamiento

El backbone es hibrido: intercala tres bloques de atencion lineal Gated-DeltaNet (GDN) por cada bloque de atencion completa Grouped-Query, con MLPs SwiGLU. Los pesos lineales y los embeddings de tokens se almacenan en una base ortonormal de Sylvester-Walsh-Hadamard con vectores de signo ±1 por canal incrustados en los metadatos KV del GGUF (`prism.hadamard.*`). Esta rotacion elimina los valores atipicos de activacion para que los pesos ternarios por grupo de 128 conserven la precision densa. El modelo incluye un proyector de vision para entrada imagen-texto.

El post-entrenamiento se realiza directamente en el espacio de pesos ternarios mediante Quantization-Aware Training con Straight-Through Estimator y optimizadores hibridos Muon + AdamW. Las ejecuciones de alineacion principales se hacen sobre maestros BF16 (`zen6-*-aligned-bf16`) y despues se exportan a Q8_0, Q4_0 y MLX 4-bit, con recuperacion QAT desde el profesor BF16 para los niveles ternarios extremos (PTQ1_0, PQ2_0) y una conversion exacta Ternary->2-Bit MLX. El modelo esta disenado para tool calling agentico con ejecucion multi-paso de etiquetas tool_call, sintesis de etiquetas tool_response, recuperacion de errores y abtencion calibrada de herramientas en dominios fs, exec, code, git, test, hanzo y director de motores de juego. Los runtimes soportados incluyen hanzo-engine (CUDA, Metal, ROCm, Vulkan, CPU) con MTP, DFlash2, SA_SPEC y GuardedDraft, llama.cpp (Q2_0 en upstream b11556+) y mlx-lm en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en modo chat con identidad de pesos nativa de zen6-nano, sin sobrecarga de prompt de sistema.
- Razonamiento agentico multi-paso con etiquetas tool_call y tool_response, recuperacion de errores y abtencion calibrada de herramientas.
- Tool calling y function calling en formato OpenAI-compatible `/v1/chat/completions`, con soporte de MCP (Hanzo MCP).
- Procesamiento multimodal image-text-to-text mediante proyector de vision Q8_0 o BF16.
- Soporte de agentes y razonamiento multi-paso con herramientas de sistema de archivos, ejecucion, codigo, git, pruebas y director de motores de juego.
- Generacion y asistencia de codigo implicita en los dominios code y test.
- Despliegue en CPU, GPU y Apple Silicon con runtimes de bajo bit (hanzo-engine, llama.cpp, mlx-lm).
- Soporte de decodificacion especulativa via MTP, DFlash2, SA_SPEC y GuardedDraft en hanzo-engine.
- Capacidades multilingues: no disponibles.

## Casos de uso

- CI/CD sin coste por token: servir `zen6-nano-2b-PTQ1_0.gguf` (429 MB) en runners de CPU con llama-server y ejecutar pruebas de integracion de extremo a extremo de LLM y tool calling sin claves de API ni coste por token.
- Agentes de codigo locales: usar tool calling con las herramientas fs, exec, code, git y test para leer archivos, ejecutar pruebas y aplicar cambios en un espacio de trabajo, con recuperacion de errores multi-paso.
- Automatizacion MCP: conectar el modelo a servidores MCP mediante la pila hanzo-engine y el endpoint OpenAI-compatible para orquestar herramientas externas en flujos multi-paso.
- NPCs de videojuegos: el modelo respeta personas personalizadas definidas por el desarrollador (por ejemplo, personajes de Godot) y dispone de herramientas de director de motor de juego, por lo que puede gestionar dialogos y decisiones dentro del juego.
- Asistentes de escritorio con vision: combinar el modelo con el proyector mmproj Q8_0 (365 MB) para describir imagenes y responder preguntas sobre capturas de pantalla o imagenes en equipos sin GPU dedicada.
- Prototipado en Apple Silicon: ejecutar los empaquetados MLX 2-bit con mlx-lm localmente para tareas de chat e integracion de herramientas en portatiles.
- Extraccion JSON y clasificacion: usar el modelo como extractor estructurado con personas JSON definidas por el desarrollador, con entrada de texto o imagen.
- Evaluacion de agentes en entornos cerrados: probar estrategias de abtencion y recuperacion de errores en tool calling con coste de inferencia minimo antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de lenguaje): unos 429 MB con PTQ1_0 (1,75 bpw), 517 MB con PQ2_0 (2,13 bpw) y 547 MB con Q2_0 (2,25 bpw), mas el overhead de la ventana de contexto en KV cache.
- VRAM adicional para el proyector de vision: 365 MB con mmproj Q8_0 y 671 MB con mmproj BF16.
- GPU recomendadas: no se especifican modelos concretos; el modelo declara soporte para CUDA, Metal, ROCm, Vulkan y CPU con hanzo-engine, y llama.cpp con Q2_0 en upstream b11556 o superior.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060 y similares) dada la huella inferior a 1,5 GB incluyendo proyector Q8_0; tambien funciona en CPU y Apple Silicon.
- Opciones de despliegue: hanzo-engine (`hanzo pull`, `hanzo engine serve`, `hanzo up`), llama-server/llama.cpp, mlx-lm en Apple Silicon y endpoint OpenAI-compatible en `http://127.0.0.1:36900/v1`.
- Latencia y throughput estimados: no disponibles; la model card solo indica que PQ2_0 es el formato mas rapido en CPU/GPU.
- Ejecucion en CPU para CI: ejemplo oficial con `llama-server -m ./models/zen6-nano-2b-PTQ1_0.gguf -ngl 0 --port 36900 --alias zen6-nano`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 6 Nano (2B) | 1.881.825.088 | no disponible | Apache-2.0 | GGUF (PQ2_0, PTQ1_0, Q2_0), MLX | Ternario 1.58-bit, multimodal, tool calling agentico, foco en despliegue CPU |
| Alternativas 2B de pesos abiertos en llama.cpp | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se proporcionan modelos comparables concretos en la informacion disponible |

No se han proporcionado modelos comparables en la informacion disponible; la comparativa se limita a los datos de la ficha.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: pendiente de la certificacion completa 12/12 de hanzo-gate; los recibos de evaluacion (`eval_receipts/*.json`) y las sumas SHA256 se publicaran tras la certificacion, por lo que no hay verificacion publicada del rendimiento.
- No se publican resultados de benchmarks; el rendimiento frente a modelos de precision completa no esta cuantificado.
- Los pesos ternarios de 1,58 bits pueden degradar precision numerica en tareas sensibles de matematicas, codigo largo o razonamiento complejo; la model card afirma recuperacion via QAT, pero no la documenta con datos.
- Idiomas soportados: no disponibles; se desconoce cobertura multilingue y calidad fuera del ingles.
- Longitud de contexto: no disponible; planificar despliegues con ventanas de contexto desconocidas supone riesgo en flujos que requieran contexto largo.
- Riesgo de alucinacion: inherente a modelos de 2B; la model card menciona abtencion calibrada de herramientas y recuperacion de errores, pero sin cifras.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion; las atribuciones upstream se conservan en el archivo NOTICE, que debe revisarse antes de distribuir.
- La model card menciona `zen6-nano-9b-PQ2_0.gguf` en la seccion de formatos de produccion, lo que puede ser una errata del autor; verificar los nombres exactos de los artefactos al descargar.
- La ejecucion en llama.cpp solo esta garantizada para Q2_0 en upstream b11556 o superior; PQ2_0 y PTQ1_0 dependen de hanzo-engine.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-2b
- Proyecto Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Motor hanzo-engine: https://github.com/hanzoai/engine
