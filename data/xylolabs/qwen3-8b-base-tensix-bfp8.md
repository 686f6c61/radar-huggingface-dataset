# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tensix-BFP8 es una versión cuantizada del modelo base Qwen3-8B-Base de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante block floating point (BFP). El modelo conserva la arquitectura transformer densa del original, con 8.190.735.360 parámetros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen3). La cuantización se aplica únicamente a las capas de atención y MLP, que se almacenan en formato bfloat8_b (o bfloat4_b en la carpeta alternativa), mientras el resto de pesos permanece en bf16.

El interés de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue orientado a hardware específico: las NPU Tensix de Tenstorrent. Xylolabs publica dos carpetas en el repositorio, una con cuantización BFP8 (9,870 GB empaquetados, KL media de 0,00161 frente a BF16) y otra con BFP4 (6,397 GB, KL media de 0,04163). Es relevante para equipos que quieran evaluar modelos abiertos sobre aceleradores alternativos a GPU sin renunciar a la licencia Apache 2.0.

Al ser un modelo *base* (no instruction-tuned), su función es la continuación de texto y el preentrenamiento, no el diálogo directo. Su tokenizador mantiene la plantilla de chat del modelo original, pero no ha recibido ajuste por instrucciones ni RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado en capas de atención y MLP con block floating point |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-8B-Base (extensible a 131.072 según la familia Qwen3; el repo no documenta configuración propia) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) sobre atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la model card de esta versión; el modelo base Qwen3 declara 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 30,3 GB); requiere empaquetado posterior con `pack_tensix.py` para ttnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base: un transformer denso decoder-only con atención de tipo causal, preentrenado sobre 36 billones de tokens en 119 idiomas según la model card upstream. El modelo original incorpora mejoras sobre Qwen2.5 en corpus, arquitectura y optimización, con especial énfasis en código, STEM, razonamiento y datos multilingües. No se ha aplicado RLHF ni DPO: es un checkpoint base.

La contribución de Xylolabs no es de entrenamiento sino de compresión para hardware: aplica cuantización block floating point (BFP) a las matrices de atención y MLP, manteniendo el resto en bf16. El proceso se documenta en el repositorio `XylolabsInc/tensix-bfp-gptq` y se materializa en dos variantes con distinto compromiso fidelidad/tamaño. La carpeta BFP8 reporta una divergencia KL media de 0,00161 frente a BF16 sobre 8.184 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano); la BFP4 sube a 0,04163. La ejecución en Tensix requiere tt-metal v0.81.1, la flag `--use_hf_rope` y una configuración de precisión por capa (`precision_cfg`/`fidelity_cfg`) que mezcla bfp8, hifi2, hifi4 y lofi según el tensor.

## Capacidades

- Generación de texto y continuación de secuencias (modelo base, sin ajuste por instrucciones).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.
- Generación de código y matemáticas (el corpus de Qwen3 incluye coding y STEM de forma destacada).
- Capacidades multilingües del modelo original (119 idiomas declarados upstream).
- No soporta tool calling ni function calling de forma nativa: al no estar instruction-tuned, no se ha entrenado para ello.
- No soporta modo agente ni razonamiento multi-paso guiado por instrucciones.
- No dispone de visión, audio ni modo thinking; esas capacidades pertenecen a otras variantes de la familia Qwen3.
- Ejecutable sobre NPU Tenstorrent Tensix mediante ttnn/tt-metal, además de inferencia estándar en transformers con dtype bfloat16.

## Casos de uso

- Evaluación de hardware Tenstorrent: sirve para medir throughput y latencia de un LLM de 8B sobre NPU Tensix con precisión BFP8/BFP4, comparando contra la referencia BF16 en GPU.
- Investigación en cuantización block floating point: permite reproducir los experimentos de KL del repo y analizar el impacto de bfloat8_b y bfloat4_b por capa en un modelo de tamaño medio.
- Generación de texto en pipelines de preentrenamiento: al ser un modelo base, encaja en tareas de continuación, scoring de perplejidad y evaluación de corpus, no en asistencia conversacional.
- Fine-tuning posterior: al conservar la licencia Apache 2.0 y los pesos en safetensors, sirve como punto de partida para ajuste supervisado o DPO en dominios concretos.
- Despliegue en entornos con aceleradores alternativos a GPU: útil en laboratorios que ya operan Tenstorrent y quieren incorporar un modelo abierto de 8B sin depender de CUDA.
- Docencia y prototipado: su tamaño (8B) y licencia permisiva facilitan experimentos reproducibles de inferencia y cuantización en un solo nodo.
- Benchmarking comparativo de formatos: la doble carpeta BFP4/BFP8 permite estudiar el compromiso entre precisión y huella de memoria (6,397 GB frente a 9,870 GB).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). El único dato cuantitativo disponible es la divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 6,397 | 0,04163 |
| BFP8 | 9,870 | 0,00161 |

La KL se calcula sobre 8.184 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada en GPU: el repo ocupa 30,3 GB en safetensors; en bf16 la inferencia requiere aproximadamente 16-18 GB de memoria, y las variantes empaquetadas BFP8/BFP4 reducen la huella a 9,870 GB y 6,397 GB respectivamente.
- GPU recomendadas para la ruta transformers: A100 40 GB, H100 80 GB o RTX 4090 24 GB en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con bf16; las variantes BFP reducen aún más el requisito.
- Despliegue en Tensix: requiere tt-metal v0.81.1, ttnn y el pipeline `models/tt_transformers/demo/simple_text_demo.py`; el repo incluye `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar.
- Opciones de despliegue adicionales: transformers con `device_map="auto"`; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-8B-Base-Tensix-BFP8 (este) | 8,19 B | 32.768 nativos | Apache 2.0 | Cuantizado BFP para Tensix |
| Qwen/Qwen3-8B-Base | 8,19 B | 32.768 nativos | Apache 2.0 | Modelo base original en bf16 |
| Meta Llama 3.1 8B | 8,03 B | 131.072 | Llama 3.1 Community | Modelo base/instruct en bf16 |
| Mistral 7B v0.3 | 7,24 B | 32.768 | Apache 2.0 | Modelo base/instruct en bf16 |

La comparación con Llama 3.1 8B y Mistral 7B v0.3 es orientativa por tamaño y licencia; no se dispone de benchmarks de tareas de este artefacto que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable y no debe usarse como asistente conversacional sin ajuste previo.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto, inherente a los modelos preentrenados sin alineamiento.
- La cuantización BFP4 introduce una divergencia KL media de 0,04163 frente a BF16, notablemente superior a la de BFP8 (0,00161); puede degradar tareas sensibles a la precisión numérica.
- La model card no documenta los idiomas efectivamente soportados en esta versión cuantizada; la cobertura de 119 idiomas corresponde al modelo upstream.
- El artefacto está orientado a Tenstorrent Tensix; su uso en GPU requiere cargar los safetensors con transformers y no aprovecha el empaquetado BFP.
- La ruta de ejecución en Tensix exige tt-metal v0.81.1 y flags específicas (`--use_hf_rope`, configuración de precisión por capa); no es un despliegue plug-and-play.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` y la licencia del modelo base por obligaciones de atribución.
- No se publican benchmarks de tareas ni métricas de latencia/throughput, lo que limita la evaluación previa a producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- README upstream: https://huggingface.co/Qwen/Qwen3-8B-Base/blob/49e3418fbbbca6ecbdf9608b4d22e5a407081db4/README.md
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
