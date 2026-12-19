# Xall-AI/XaLLbi-CoM-GGUF

## Resumen

XaLLbi CoM es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Xall AI, derivado del modelo base Qwen/Qwen4-35B-A3B. Se distribuye en formato GGUF cuantizado (19,46 GB, 2,76 bpw) y está pensado para ejecución local en portátiles con GPU de 8 GB de VRAM y 24-32 GB de RAM, manteniendo un contexto nativo de 512K a 1M tokens.

La propuesta principal es reducir la huella de memoria en unos 12,5 GB respecto a la versión completa (XaLLbi IoN) mediante una disposición de tensores "R40-mixed": los expertos enrutados y el PLE se cuantizan agresivamente (Q2_K y Q2_0), mientras que 788 tensores críticos de atención, SSM, router y salida permanecen en alta precisión. El modelo declara 56,38B parámetros totales con aproximadamente 3B activos por token.

Es relevante porque combina contexto extremadamente largo (hasta 1M tokens) con requisitos de hardware modestos, algo poco habitual en modelos MoE de este tamaño, y se orienta a razonamiento de ingeniería y sistemas, con soporte de inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con componentes SSM y PLE |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 512K por defecto; 1M nativo verificado |
| Tipos de cuantizacion | GGUF R40-mixed: Q2_K (expertos enrutados), Q2_0 (PLE), F16, Q6_K, Q5_K, IQ4_XS, F32 en tensores críticos; precisión media 2,76 bpw |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`xallbi-com.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con componentes de atención, SSM (State Space Model) y PLE (Positional/Layer Embedding, según la nomenclatura del autor). La variante CoM aplica una cuantización selectiva denominada R40-mixed: los expertos enrutados se comprimen a Q2_K (10,83 GB) y el PLE a Q2_0 (5,76 GB), mientras que 788 tensores críticos (atención, SSM, router y salida) se mantienen en alta precisión (F16 con LoRA fusionado, Q6_K, Q5_K, IQ4_XS y F32). Esta estrategia reduce el tamaño del archivo a 19,46 GB frente a los 31,95 GB de la versión completa IoN.

La versión pública incorpora un LoRA de alineación de seguridad bilingüe (inglés/ruso) con DPO y NLL, de rango 32 y alpha 64, fusionado permanentemente en 190 matrices compartidas de atención, SSM y expertos compartidos, sin recuantizar los expertos enrutados ni el PLE. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF más allá de esta mención al DPO.

## Capacidades

- Generación de texto y razonamiento orientado a ingeniería y sistemas (el autor reporta 95,8% en su suite de 48 preguntas).
- Generación de código, con etiqueta `coding` en el repositorio.
- Contexto largo nativo de 512K a 1M tokens, adecuado para documentos extensos y recuperación de información en ventanas muy amplias.
- Conversación multiturno (etiqueta `conversational`).
- Capacidades multilingües limitadas a inglés y ruso.
- Compatibilidad con endpoints y despliegue local vía Ollama y llama.cpp.
- No se menciona soporte explícito de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de repositorios y bases de código extensas: con 512K-1M tokens de contexto, el modelo puede ingerir múltiples archivos y mantener el contexto de un proyecto completo para responder preguntas de arquitectura o depuración.
- Asistente de ingeniería de sistemas en local: su orientación declarada a razonamiento de ingeniería y sistemas lo hace adecuado para consultas técnicas sobre configuración, diagnóstico y diseño, ejecutándose íntegramente en un portátil.
- Generación y revisión de código en entornos sin conexión: al ejecutarse con Ollama o llama.cpp, puede integrarse en flujos de desarrollo con requisitos de privacidad o sin acceso a la nube.
- Procesamiento de documentación técnica larga en inglés o ruso: resumen, extracción y preguntas sobre manuales o especificaciones que superan la ventana de modelos convencionales.
- Chatbot de soporte técnico especializado: la ventana de contexto permite mantener historiales de conversación muy largos y adjuntar documentación de referencia en la misma sesión.
- Experimentación e investigación en cuantización MoE: el formato R40-mixed y la telemetría publicada lo convierten en una referencia práctica para estudiar el equilibrio entre precisión y huella de memoria en modelos MoE.
- Despliegue en estaciones de trabajo con GPU modesta: sirve como backend de generación para prototipos que necesitan contexto largo sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| XaLL 48Q Engineering Suite (Xall-AI/XaLL-MoA-Reasoning-Bench) | Pass@1 (%) | 95,8 (46/48) |

Telemetría local declarada por el autor en RTX 3070 Ti de 8 GB + 32 GB de RAM:

| Metrica | Resultado |
|---|---|
| Tamano de archivo / precision media | 19,46 GB (2,76 bpw) |
| Contexto nativo en GPU de 8 GB | 512K (4.040 MiB VRAM) · 1M (7.176 MiB VRAM) |
| Velocidad de decodificacion | 18,2-20,6 t/s con `--cpu-moe` y KV en `q4_0` |
| Suite 48Q Engineering | 46/48 (95,8%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,0 GB para contexto de 512K y 7,2 GB para 1M, según la telemetría del autor.
- RAM: 24-32 GB recomendados junto con la GPU.
- GPU recomendadas: el autor verifica funcionamiento en RTX 3070 Ti de 8 GB; cabe en GPU de consumo con 8 GB o más, apoyándose en RAM del sistema con `--cpu-moe`.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLbi-CoM-GGUF`) y llama.cpp (`llama-server` con `-ngl 16 --cpu-moe --load-mode mmap`).
- Latencia y throughput: 18,2-20,6 t/s en decodificación sobre RTX 3070 Ti de 8 GB + 32 GB de RAM.
- El autor advierte que la recuperación de aguja en 512K-1M requiere benchmarks dedicados de recall de cientos de miles de tokens.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|
| XaLLbi CoM 56B (este modelo) | 19,46 GB GGUF | 512K / 1M | Apache-2.0 | Compact MoE, 2,76 bpw, ~3B activos |
| XaLLbi IoN | 31,95 GB GGUF | 1M nativo | Apache-2.0 | Versión completa MoE + PLE en 4 bits |
| XaLLbi NaM 73B | 24,31 GB GGUF | 1M nativo | Apache-2.0 | Flagship MoA de 384 expertos, 75,5 t/s declarados |
| XaLLmi LeM 9B | 5,64 GB GGUF | 512K (YaRN) | Apache-2.0 | Modelo denso de 9B orientado a código |
| XaLLmi HoM 9B | 4,38 GB GGUF | 256K | Apache-2.0 | Versión compacta de 9B para GPU de 6-8 GB |

Los cinco modelos pertenecen a la misma familia XaLL AI; no se dispone de comparativas con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y ruso; no hay soporte declarado de español ni de otros idiomas.
- El benchmark de 95,8% es propio del autor, sobre una suite de 48 preguntas, y figura como no verificado; no debe extrapolarse a rendimiento general.
- La cuantización agresiva de expertos (Q2_K) y PLE (Q2_0) puede degradar la calidad frente a la versión completa IoN en tareas sensibles a precisión numérica.
- La recuperación de información en contextos de 512K-1M no está verificada con benchmarks de needle retrieval; el propio autor lo señala como caveat.
- El rendimiento en decodificación (18-20 t/s) depende de descargar expertos a CPU (`--cpu-moe`), lo que introduce latencia variable según la memoria disponible.
- Licencia Apache-2.0: permite uso comercial con atribución; deben revisarse `LICENSE` y `NOTICE.md` para los detalles de procedencia y modificaciones.
- El modelo incorpora un LoRA de seguridad fusionado, pero no se documentan evaluaciones de sesgos ni de tasas de alucinación.
- No se menciona soporte de tool calling ni de agentes; conviene verificar su comportamiento antes de usarlo en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF
- Web oficial: https://xall-ai.vercel.app
- Arena interactiva: https://huggingface.co/spaces/Xall-AI/XaLLbi-NaM-73B-Arena
- Modelo flagship XaLLbi NaM 73B: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Repositorio xall-desktop: https://github.com/mibuchik/xall-desktop
- Repositorio xall-code: https://github.com/mibuchik/xall-code
- Dataset de referencia: https://huggingface.co/datasets/Xall-AI/XaLL-MoA-Reasoning-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
