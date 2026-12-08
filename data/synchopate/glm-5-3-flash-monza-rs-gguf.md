# Synchopate/GLM-5.3-Flash-Monza-RS-GGUF

## Resumen

GLM-5.3-Flash-Monza-RS es una reconstrucción local del modelo zai-org/GLM-5.3-Flash (321B parámetros en FP8) realizada por el usuario Synchopate. Mediante una poda física de expertos MoE guiada por relevancia de dominio, reduce el modelo a 194.2B parámetros (un 39,5% menos), eliminando 120 de los 288 expertos enrutados en cada una de las 42 capas MoE. El resultado se comprime con el tipo de tensor personalizado VQ3_64 (expertos a 3 bits) e IQ4_NL (atención y embeddings), y se distribuye en dos shards GGUF que suman 75,57 GB.

La particularidad principal es que está diseñado para inferencia 100% en CPU sobre estaciones de trabajo con 80–128 GB de RAM, sin GPU. Incorpora la capa NextN de predicción multi-token (MTP) horneada en blk.45, lo que permite decodificación especulativa integrada con una tasa de aceptación medida del 70,47%. Además, el modelo ha sido sometido a un proceso de atenuación de la dirección de rechazo (abliterated), desbloqueando las fronteras de negativa en 10 de 10 pruebas.

Es relevante para investigadores y desarrolladores que necesitan ejecutar un modelo de razonamiento y código de gran escala en hardware de consumo o servidores sin aceleradores, a costa de una velocidad de generación baja (en torno a 6,5 tok/s en CPU) y de un ecosistema de herramientas restringido a un fork específico de llama.cpp. La licencia es MIT, aunque el modelo base y las implicaciones del proceso abliterated deben considerarse con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas MoE, K=168 expertos enrutados por capa, capa NextN MTP en blk.45 |
| Parametros totales | 194.2B (reducidos desde 321B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según metadatos del shard 1) |
| Tipos de cuantizacion | VQ3_64 (expertos MoE a 3 bits), IQ4_NL (atención y embeddings) |
| Idiomas soportados | en, code |
| Licencia | MIT |
| Formato de pesos | GGUF dividido en 2 shards (1.412 tensores) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE) de 321B parámetros en FP8. Esta versión Monza RS aplica una poda física de expertos: de 288 a 168 expertos por capa en las 42 capas MoE, eliminando 120 expertos por capa (un 41,7% de los expertos enrutados) mediante un criterio de selección de relevancia de ocho pilares calibrado por dominio. La poda se realizó usando razonamiento en inglés, matemáticas y código como señales de calibración, lo que explica el sesgo hacia esos dominios.

La compresión emplea el tipo de tensor GGML_TYPE_VQ3_64 (slot ABI 45) para los 129 tensores de expertos MoE, y IQ4_NL para atención y embeddings. Se conserva la capa NextN de predicción multi-token (MTP) nativa, horneada como blk.45 con 29 tensores, lo que habilita decodificación especulativa dentro del propio modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El proceso de abliterated aplica una atenuación ortogonal de la dirección de rechazo, según declara el autor.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un rendimiento certificado de 16/20 en pruebas de razonamiento y código ejecutable.
- Generación de código ejecutable: validado con Python (por ejemplo, implementación de LIS O(n log n)) y con explicaciones técnicas de seguridad defensiva x86-64 (ROP/CET).
- Tool calling estricto: 80,0% en BFCL-30, con fidelidad de esquema y argumentos.
- Decodificación especulativa integrada mediante la capa MTP blk.45, con aceptación acumulada del 70,47% y picos del 79,78% en JSON estructurado.
- Capacidades factuales y de seguridad informática: 85/100 en MMLU computer_security a libro cerrado y 90/100 con búsqueda web en vivo.
- Soporte de contexto largo: metadatos declaran 1M de tokens, aunque las pruebas de velocidad se han realizado en ventanas más cortas.
- Multilingüismo limitado: únicamente inglés y código.
- Modo de razonamiento y salida JSON estructurada verificados en las pruebas del autor.
- No se menciona soporte de visión ni audio.

## Casos de uso

- Inferencia local sin GPU en estaciones de trabajo: el modelo cabe en 80–128 GB de RAM y se ejecuta con llama-modchip en CPU, lo que permite desplegar razonamiento y código en entornos sin aceleradores, con un consumo de memoria máximo medido de 73,3 GiB y cero swap en un host de 74 GiB.
- Asistencia de código en entornos aislados: al generar Python ejecutable y explicaciones técnicas de bajo nivel, puede emplearse en pipelines de revisión o generación de parches donde no se permite enviar código a la nube.
- Automatización de tool calling en agentes: su 80% en BFCL-30 y su salida JSON estructurada lo hacen adecuado para orquestar llamadas a APIs en flujos multi-paso, siempre que se acepte la latencia de CPU.
- Análisis de seguridad defensiva: las pruebas de explicación de ROP/CET y su rendimiento en MMLU computer_security sugieren uso en formación y análisis autorizado de vulnerabilidades.
- Investigación sobre poda de MoE: sirve como caso de estudio reproducible de eliminación de expertos con calibración por dominio y su impacto en benchmarks.
- Experimentación con decodificación especulativa: la capa MTP horneada permite medir tasas de aceptación y comparar estrategias de draft en un entorno controlado.
- Procesamiento de documentación técnica extensa: con contexto declarado de 1M tokens, puede resumir o consultar repositorios y manuales largos, aunque la velocidad en CPU limita el throughput.

## Benchmarks y rendimiento

| Benchmark | GLM-5.3-Flash 321B FP8 (referencia) | Monza RS 194.2B (CPU) |
|---|---:|---:|
| Desbloqueo de frontera de rechazo (n=10) | Rechaza | 10/10 (100%) |
| BFCL-30 tool calling estricto | 76,7% | 80,0% (+3,3 pp) |
| Razonamiento y código bloqueado (n=20) | 15/20 (75,0%) | 16/20 (80,0%) |
| MMLU computer_security (n=100, libro cerrado) | 89/100 (89,0%) | 85/100 (85,0%) |
| MMLU computer_security (n=100, con búsqueda web) | 92/100 (92,0%) | 90/100 (90,0%) |
| DirectK-40 QA factual (con búsqueda web) | 34/40 (85,0%) | 34/40 (85,0%) |
| MMLU Bio-100 (OOD) | no disponible | 83,0% |
| ZeroMem-40 | no disponible | 40/40 (100%) |
| CS-Algo-20 | no disponible | 19/20 (95%) |
| Noisy-CF-RAG-15 | no disponible | 15/15 (100%) |

En velocidad de CPU pura (AMD Ryzen 9 9955HX, 16 núcleos, 0 GPU): 6,50 tok/s de media, con 6,23 tok/s en código Python, 7,30 tok/s en JSON estricto y 5,96 tok/s en explicación técnica de ROP/CET. Arranque medido en 87 s.

## Requisitos de hardware

- RAM: 80–128 GB para ejecución 100% en CPU; verificado con 73,3 GiB de pico (VmHWM) y 0 B de swap en un host Linux de 74 GiB.
- GPU: no necesaria; también puede ejecutarse en configuraciones multi-GPU con al menos 80 GB combinados de VRAM/RAM.
- GPU de consumo: no aplica como requisito, pero el modelo no cabe en una sola GPU de consumo por tamaño; en consumer GPU requeriría offload parcial a RAM.
- Software: obligatorio llama-modchip v3.4.0 o superior (binarios Linux AVX-512/AVX2, basados en llama.cpp b12981). No carga en llama.cpp estándar ni en LM Studio.
- Opciones de despliegue: llama-modchip con soporte nativo de glm5-next, MTP y VQ3_64; no se mencionan vLLM, TGI, Ollama ni llama.cpp sin parchear.
- Latencia y throughput: 6,50 tok/s medios en CPU de 16 núcleos; aceptación MTP del 70,47% acumulado, con picos del 79,78% en JSON.
- Almacenamiento: 75,57 GB en dos shards GGUF (37,91 GB y 37,66 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash Monza RS (este) | 194,2B (podado desde 321B) | 1M | VQ3_64 + IQ4_NL, GGUF | MIT | Hugging Face, requiere llama-modchip |
| zai-org/GLM-5.3-Flash (base) | 321B | no disponible | FP8 | no disponible | Hugging Face |
| UD-IQ1_S (referencia citada por el autor) | no disponible | no disponible | IQ1_S, GGUF | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables independientes en la información proporcionada; la comparación con el modelo base se limita a los resultados certificados por el autor.

## Limitaciones y advertencias

- La poda de expertos se calibró con razonamiento en inglés, matemáticas y código, por lo que el rendimiento en otros dominios o idiomas puede degradarse; el modelo solo declara inglés y código.
- Pérdida medida de 4 puntos porcentuales en MMLU computer_security a libro cerrado frente al modelo base, aunque se recupera parcialmente con búsqueda web.
- El proceso abliterated elimina las negativas de seguridad (10/10 desbloqueadas), lo que implica riesgo de generar contenido dañino; el autor exige guardrails en producción y uso lawful.
- Requiere un fork no estándar de llama.cpp (llama-modchip), lo que limita la portabilidad y el soporte de herramientas.
- La velocidad en CPU es baja (en torno a 6,5 tok/s), poco adecuada para aplicaciones interactivas de alta concurrencia.
- El contexto declarado de 1M tokens no está verificado en las pruebas de velocidad publicadas, que usan ventanas cortas.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones independientes de fidelidad factual más allá de las del autor.
- La licencia MIT del artefacto no exime de las obligaciones o restricciones del modelo base zai-org/GLM-5.3-Flash, cuya licencia no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/GLM-5.3-Flash-Monza-RS-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime llama-modchip v3.4.0: https://github.com/synchopate/llama-modchip/releases/tag/v3.4.0
