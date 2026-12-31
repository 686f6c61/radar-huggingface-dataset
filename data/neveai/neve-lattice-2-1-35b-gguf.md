# NeveAI/Neve-Lattice-2.1-35B-GGUF

## Resumen

Neve-Lattice-2.1-35B-GGUF es la distribucion en formato GGUF del modelo Neve-Lattice 2.1, un modelo multimodal (image-text-to-text) de tipo Mixture of Experts desarrollado por NeveAI y derivado de Qwen/Qwen4-35B-A3B. Esta orientado a tareas complejas: programacion agentica, razonamiento de multiples pasos, automatizacion tecnica y control del esfuerzo de razonamiento en interacciones largas.

La arquitectura combina MoE con Gated DeltaNet, Qwen Sparse Attention y Gated Residual, con 35B parametros en el modelo principal (3B activos por token), 20B adicionales de embeddings n-gram (Engram Memory) y 2B de Multi-Token Prediction. La ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo situa en la categoria de contexto largo.

Su relevancia radica en el equilibrio entre capacidad agentica y eficiencia: el mecanismo Engram Memory permite almacenar embeddings n-gram en SSD, reduciendo requisitos de RAM y VRAM, y la cuantizacion GGUF (con imatrix) facilita su despliegue en llama.cpp, Ollama y LM Studio. El repositorio ocupa 41,0 GB y los metadatos del Hub declaran 56.376.690.560 parametros totales de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con Gated DeltaNet, Qwen Sparse Attention, Gated Residual y soporte multimodal |
| Parametros totales | 35B en el modelo principal + 20B de embeddings n-gram (Engram) + 2B de Multi-Token Prediction (MTP); 56.376.690.560 parametros de pesos segun metadatos del Hub |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 41,0 GB); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 40 capas y Hidden Dimension de 2048. Cada capa MoE contiene 256 expertos, de los que se activan 8 roteados mas 1 compartido por token. Sobre esa base se incorporan Gated DeltaNet (mecanismo de atencion lineal/state-space hibrido), Qwen Sparse Attention, Gated Residual y capacidad multimodal image-text-to-text.

Un elemento diferencial es Engram Memory: embeddings n-gram que amplian la capacidad efectiva del modelo y permiten almacenamiento en SSD, lo que reduce los requisitos de RAM y VRAM en inferencia. Ademas, el modelo incluye 2B de parametros dedicados a Multi-Token Prediction (MTP), orientados a acelerar la decodificacion. La model card menciona control del esfuerzo de razonamiento ("Thinking Control") y preservacion del contexto de pensamiento en interacciones prolongadas; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento controlable (etiquetas think) y preservacion del contexto de razonamiento en conversaciones largas.
- Programacion agentica: desarrollo de software, razonamiento a nivel de repositorio, interfaces frontend, modelado 3D y desarrollo de videojuegos.
- Tool calling y function calling, con planificacion autonoma y ejecucion de flujos de trabajo complejos.
- Capacidades multimodales de entrada image-text-to-text (pipeline declarado en el Hub).
- Contexto largo nativo de 1.048.576 tokens, adecuado para tareas de horizonte largo y agentes de larga duracion.
- Matemáticas y razonamiento cientifico de alto nivel (segun los benchmarks declarados por el autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de terminal y DevOps: el modelo obtiene 83,9 en Terminal-Bench 2.1 segun el autor, por lo que es adecuado para agentes que ejecutan comandos, diagnostican fallos y aplican parches en entornos de linea de comandos.
- Programacion agentica sobre repositorios: con 65,5 en DeepSWE v1.1 y 1M de contexto, puede recorrer arboles de codigo extensos, localizar dependencias y proponer cambios coherentes en pipelines de CI/CD.
- Agentes de horizonte largo: su resultado de 15,9 en Terminal-Bench 4.1 lo orienta a tareas que requieren decenas de pasos encadenados con estado persistente.
- Asistentes de razonamiento cientifico y matematico: con 86,9 en GPQA Diamond y 94,6 en AIME 2025, es util para resolucion de problemas tecnicos con verificacion paso a paso.
- Procesamiento de documentos e imagenes de gran extension: el pipeline image-text-to-text combinado con 1M de tokens permite analizar informes, capturas y diagramas junto a texto de referencia extenso.
- Desarrollo de interfaces y prototipado 3D: la model card lo destaca explicitamente para frontend, modelado 3D y desarrollo de juegos, escenarios donde el contexto largo ayuda a mantener coherencia entre ficheros.
- Despliegue local con requisitos reducidos: gracias a Engram Memory (almacenamiento en SSD) y al formato GGUF con imatrix, puede ejecutarse en equipos con VRAM limitada mediante llama.cpp, Ollama o LM Studio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card:

| Categoria | Benchmark | Neve Lattice 2.1 35B | Qwen3.8-27B | Qwen3.6-35B-A3B |
|---|---|---|---|---|
| Coding | LiveCodeBench v6 | 72,3 | 90,3 | 80,4 |
| Agentic Coding | DeepSWE v1.1 | 65,5 | 42,2 | no disponible |
| Technical Automation | Terminal-Bench 2.1 | 83,9 | 73,0 | 44,9 |
| Long-Horizon Agents | Terminal-Bench 4.1 | 15,9 | 5,6 | no disponible |
| Reasoning | GPQA Diamond | 86,9 | 89,2 | 86,0 |
| Mathematics | AIME 2025 | 94,6 | 93,8 | 92,9 |
| General Knowledge | MMLU-Pro | 85,4 | 84,5 | 85,2 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B parametros principales y cuantizacion GGUF de 4 bits, la huella rondaria los 20-22 GB; en 8 bits, unos 38-40 GB. El repo completo pesa 41,0 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar ejecucion comoda en A100 80 GB, H100 80 GB y RTX 4090 24 GB con cuantizacion de 4 bits; esta estimacion no la confirma el autor.
- GPU de consumo: el formato GGUF con imatrix y el mecanismo Engram Memory (almacenamiento en SSD) estan disenados para reducir requisitos de RAM y VRAM, lo que sugiere viabilidad en GPUs de consumo de 24 GB con cuantizacion agresiva.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (mencionados explicitamente); tambien transformers como libreria declarada. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. La inclusion de 2B de parametros de Multi-Token Prediction apunta a acelerar la decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Neve-Lattice 2.1 35B | 35B MoE (3B activos) + 20B Engram + 2B MTP | 1.048.576 | Apache 2.0 | Terminal-Bench 2.1: 83,9; DeepSWE v1.1: 65,5 |
| Qwen3.8-27B | 27B | no disponible | no disponible | LiveCodeBench v6: 90,3; GPQA Diamond: 89,2 |
| Qwen3.6-35B-A3B | 35B MoE | no disponible | no disponible | LiveCodeBench v6: 80,4; MMLU-Pro: 85,2 |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Modelo base del que deriva Neve-Lattice 2.1 |

Neve-Lattice 2.1 destaca en tareas agenticas y de automatizacion tecnica (Terminal-Bench, DeepSWE) frente a los modelos Qwen comparados, mientras que queda por detras en LiveCodeBench v6 y GPQA Diamond. La ventaja de contexto (1M tokens nativos) y el formato GGUF con imatrix son sus principales diferencias de disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; los benchmarks declarados son resultados del autor y no han sido verificados de forma independiente.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados; la model card esta redactada en portugues y no especifica cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B, cuyas condiciones deben verificarse por separado.
- Caveats para produccion: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, con fechas de creacion y actualizacion muy recientes (31 de diciembre de 2026), lo que indica un lanzamiento sin validacion comunitaria. La model card menciona un "foco direcionado al uso del modelo en la plataforma autoral de la organizacion NeveAI", lo que puede implicar dependencias de su ecosistema. Las variantes de cuantizacion concretas no estan detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/NeveAI/Neve-Lattice-2.1-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub de la organizacion: https://github.com/NeveIA
- Plataforma NeveAI: https://github.com/Etamus/NeveAI
