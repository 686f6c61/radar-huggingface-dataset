# SLM-Records/TinyNX__TinyNX-1.0-145M

## Resumen
TinyNX-1.0-145M es un modelo de lenguaje pequeño (SLM) de tipo base desarrollado por SLM-Records, con aproximadamente 145 millones de parámetros. Su arquitectura es híbrida: combina capas GatedDeltaNet con atención Gated GQA y utiliza un vocabulario BPE propio de 36.864 tokens. Se entrenó en una única GPU RTX PRO 6000 Blackwell de 96 GB durante 4 días sobre 59B tokens, con una ventana de contexto de 4.096 tokens.

La propuesta del modelo es ofrecer un rendimiento competitivo para su número de parámetros y tokens de entrenamiento. El entrenamiento se estructuró en fases: preentrenamiento (30B tokens), una fase de autotreinamiento (4B tokens) con datos generados por el propio modelo y un cooldown final (25B tokens). Para la industria, destaca como una opción ligera y desplegable en hardware de consumo, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GatedDeltaNet + Gated GQA |
| Parametros totales | 144.983.437 (~145M); la model card indica 144.721.277 en la descripción |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
TinyNX-1.0-145M es un modelo híbrido con 28 capas físicas que combina mecanismos GatedDeltaNet con bloques de atención Gated GQA. Usa un tokenizador BPE personalizado con vocabulario de 36.864 tokens. La arquitectura híbrida busca reducir el coste de la atención clásica manteniendo capacidad de modelado secuencial.

El entrenamiento se realizó en tres fases sobre una RTX PRO 6000 Blackwell (96 GB): preentrenamiento desde cero con 30B tokens de un corpus mixto (Nemotron-ClimbMix, Nemotron-CC-Math y FinePhrase); una fase de autotreinamiento de 4B tokens con datos generados por el propio modelo; y un cooldown final de 25B tokens evitando fragmentos ya vistos. También se citan los datasets finephrase, Nemotron-CC-Math-v1, TinyPython, TxT360-v2 y finemath en las fuentes documentadas. No se indica el uso de RLHF o DPO.

## Capacidades
- Generación de texto autoregresivo en inglés (idioma único declarado).
- Capacidad de razonamiento básico y respuesta a preguntas tipo múltiple opción, evaluada con HellaSwag, ARC y PIQA.
- Aritmética básica evaluada con ArithMark-3.
- Entrenamiento con datasets matemáticos (Nemotron-CC-Math, fineMath) y de código (TinyPython), como señal de capacidades cuantitativas y de programación básica.
- No se documenta soporte de tool calling ni de función calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de visión, audio, thinking mode ni modo de razonamiento extendido.

## Casos de uso
- Autocompletado y generación de texto en aplicaciones de escritorio o integradas por CPU: 145M parámetros permiten ejecución local en dispositivos modestos con ventana de 4.096 tokens.
- Prototipado rápido de pipelines de NLP en investigación: el modelo es ligero y de licencia Apache 2.0, apropiado para experimentos de baseline y ablaciones.
- Fine-tuning sobre dominios específicos en GPU de consumo: el tamaño reducido facilita adaptación a tareas concretas.
- Servicio de generación de texto de baja latencia en entornos con una única GPU o CPU, para chatbots de alcance limitado y turnos cortos.
- Evaluación de arquitecturas híbridas GatedDeltaNet + GQA como referencia técnica para desarrolladores que comparan mecanismos de atención.
- Generación asistida en herramientas de documentación o resúmenes de fragmentos cortos, dentro del límite de 4.096 tokens de contexto.
- Investigación educativa sobre entrenamiento de SLM: el modelo documenta el pipeline completo y la evaluación reproducible.

## Benchmarks y rendimiento
Resultados declarados por el autor, evaluados en modo zero-shot con normalización (`acc_norm`), salvo indicación contraria:

| Benchmark | Metrica | Resultado |
|---|---|---:|
| HellaSwag | acc_norm | 42,31 |
| ARC-Challenge | acc_norm | 31,31 |
| PIQA | acc_norm | 66,10 |
| ARC-Easy | acc_norm | 56,27 |
| ArithMark-3 | acc_norm | 46,40 |
| Media de los cinco | acc_norm | 48,48 |

Los cuatro primeros se evaluaron con lm-evaluation-harness 0.4.13; ArithMark-3 con su script oficial (precisión bruta 46,10). El autor indica que los valores no están verificados (`verified: false`).

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo tiene ~145M parámetros (repo de 0,6 GB), por lo que en fp16 cabría holgadamente en GPUs de consumo.
- GPU recomendadas: el autor indica que el entrenamiento se hizo en una RTX PRO 6000 Blackwell (96 GB); para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, por tamaño (no se documenta cuantización específica).
- Opciones de despliegue: no se documentan opciones más allá de los ejemplos con `transformers`, `torch` y `accelerate` (carga con `trust_remote_code=True`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible; los gráficos de la model card (assets/benchmarks.svg y assets/tokens.svg) comparan con otros SLM, pero no se especifican cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyNX-1.0-145M | 145M | 4.096 | Apache 2.0 | Hugging Face |
| Otros SLM comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no están documentados por el autor.
- Riesgo de alucinación: el modelo es base y pequeño; el riesgo de generación incorrecta es relevante en tareas abiertas.
- Limitación de idioma: soporta únicamente inglés.
- Limitación de contexto: ventana de 4.096 tokens.
- Licencia Apache 2.0, sin restricción comercial documentada. No obstante, la model card menciona un pipeline de autotreinamiento "closed-source", por lo que conviene revisar las condiciones del pipeline antes de reproducir el entrenamiento.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del repositorio.
- Es un modelo base (sin instrucción detectada), por lo que no está optimizado para chat o seguimiento de instrucciones.
- Los benchmarks están declarados como no verificados por el autor.
- Creado el 2026-12-31, con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario prácticamente inexistentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/TinyNX__TinyNX-1.0-145M
- Repo alternativo citado en la model card: https://huggingface.co/TinyNX/TinyNX-1.0-145M
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset FinePhrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset Nemotron-CC-Math-v1: https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1
- Dataset TinyPython: https://huggingface.co/datasets/BertilBraun/TinyPython
- Dataset TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset fineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
