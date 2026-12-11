# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen
Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una versión cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent. El modelo resuelve el problema de desplegar un LLM de 8.000 millones de parámetros en hardware de inferencia alternativo al ecosistema GPU tradicional, empleando formatos de coma flotante por bloques (block-floating-point, BFP) nativos del hardware Tensix.

La cuantización se ha realizado con la herramienta tensix-bfp-gptq del propio autor y ofrece dos variantes principales: BFP4, que reduce el peso empaquetado a 7,1 GB, y BFP8, que ocupa 9,5 GB. Ambas mantienen las capas críticas en bfloat8_b o bf16 según el caso, buscando un equilibrio entre compresión y fidelidad respecto al modelo original en bf16.

Es relevante ahora porque demuestra una vía práctica de cuantización consciente del hardware para aceleradores de IA no-GPU, con métricas de divergencia KL publicadas frente al modelo de referencia, y porque permite ejecutar un Llama 3.1 Instruct completo en plataformas Tenstorrent con el stack tt-metal y tt-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados en formatos BFP para Tensix |
| Parametros totales | 8.000 millones (8B, modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 de 8B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en atencion, MLP down y LM head, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes empaquetadas en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/, bfp4-packed/, bfp8-packed/) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Llama 3.1 8B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. No se ha reentrenado el modelo; el trabajo de Xylolabs consiste en una cuantización post-entrenamiento (PTQ) mediante GPTQ adaptada a los formatos block-floating-point del hardware Tensix.

La cuantización se aplica de forma selectiva por capas: en la variante BFP4, las proyecciones gate y up del MLP usan bfloat4_b, mientras que atención, proyección down del MLP y LM head usan bfloat8_b, dejando el resto en bf16. La variante BFP8 aplica bfloat8_b a atención y MLP completos. Se publican dos formatos por variante: uno en disposición estándar y otro empaquetado como tiles Tensix (carpetas *-packed), con valores idénticos hasta el signo del cero. La fidelidad se mide mediante divergencia KL sobre 16.056 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades
- Generación de texto conversacional e instrucciones, heredadas del modelo base Llama 3.1 8B Instruct.
- Razonamiento general y respuesta a preguntas.
- Generación de código y matemáticas a nivel del modelo base.
- Soporte multilingüe para inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución nativa en NPU Tensix mediante tt-metal y tt-transformers, con precisión configurable por capa.
- Compatibilidad con el pipeline de transformers estándar para la variante no empaquetada.
- No se documentan en la información disponible capacidades de visión, audio, tool calling específico ni modo de razonamiento extendido más allá de lo que aporta el modelo base.

## Casos de uso
- Despliegue en aceleradores Tenstorrent: ejecutar Llama 3.1 8B Instruct en NPU Tensix usando tt-metal v0.81.1 y tt-transformers, aprovechando los formatos BFP nativos para inferencia de texto en producción.
- Servicio de chat y asistencia conversacional: el modelo mantiene el comportamiento instruct del base, adecuado para asistentes multi-turno en inglés y lenguas europeas.
- Generación de código en entornos con hardware no-GPU: integrar la variante BFP8 en pipelines internos donde el coste energético o la disponibilidad de GPU sea limitante.
- Investigación en cuantización: usar las métricas de KL publicadas y las variantes BFP4/BFP8 como referencia para estudiar el impacto de la cuantización block-floating-point en calidad de generación.
- Evaluación de fidelidad por capas: emplear los scripts pack_tensix.py y verify_grid.py para validar el empaquetado de tiles y comparar tensor a tensor con los pesos publicados.
- Prototipado en local con transformers: cargar la carpeta bfp8/ en bf16 con device_map="auto" para pruebas rápidas antes de portar a Tensix.
- Docencia y demostraciones de hardware alternativo: mostrar inferencia de un LLM de 8B en plataformas Tenstorrent con un consumo de memoria de 7 a 9,5 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL frente al modelo en bf16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 7,146 | 0,02282 |
| BFP4 packed | 7,163 | 0,02282 |
| BFP8 | 9,517 | 0,00085 |
| BFP8 packed | 9,535 | 0,00085 |

La KL se calcula sobre 16.056 posiciones de inglés y coreano, con límite de referencia de 1,5 veces la KL de Q4_K_M.

## Requisitos de hardware
- VRAM/memoria estimada: aproximadamente 7,1 GB para BFP4 y 9,5 GB para BFP8 en formato empaquetado; el repositorio completo ocupa 45,6 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, con tt-metal v0.81.1 y tt-transformers (requiere --use_hf_rope).
- Ejecución alternativa: la variante no empaquetada puede cargarse con transformers en bfloat16 y device_map="auto", por lo que cabe en GPU consumer con 16 GB o más (por ejemplo RTX 4090, RTX 4080) y en GPU de datacenter (A100, H100).
- Despliegue: tt-metal/tt-transformers para Tensix; transformers para pruebas; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite al demo simple_text_demo.py con configuración de rendimiento batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8B | no disponible | BFP4 / BFP8 | llama3.1 | NPU Tensix |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (modelo base) | bf16 | llama3.1 | GPU/CPU |
| Versiones GGUF Q4_K_M de Llama 3.1 8B | 8B | 128K (modelo base) | Q4_K_M | llama3.1 | CPU/GPU |

La comparativa se limita al ecosistema Llama 3.1 8B; no se dispone de datos de rendimiento comparables con otras alternativas en la información proporcionada.

## Limitaciones y advertencias
- La cuantización introduce degradación respecto a bf16, cuantificada en KL media de 0,02282 para BFP4 y 0,00085 para BFP8; la variante BFP4 es más agresiva y puede afectar a tareas sensibles.
- El modelo está pensado y validado para hardware Tensix; fuera de ese stack requiere cargar los pesos no empaquetados y pierde la ventaja de los formatos nativos.
- Hereda los sesgos y riesgos de alucinación del Llama 3.1 8B Instruct original.
- La licencia llama3.1 impone condiciones de uso comercial y de redistribución que deben revisarse antes de producción.
- La información disponible no detalla el contexto máximo efectivo tras la cuantización ni el comportamiento en secuencias muy largas.
- La validación de fidelidad se limita a inglés y coreano; el resto de idiomas declarados no tiene métricas publicadas.
- El repositorio ocupa 45,6 GB por incluir cuatro variantes; conviene descargar solo la carpeta necesaria.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal: https://github.com/tenstorrent/tt-metal
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
