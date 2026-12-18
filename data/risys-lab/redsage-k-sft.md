# RISys-Lab/RedSage-K-SFT

## Resumen

RedSage-K-SFT es un modelo de lenguaje de 8.190.735.360 parámetros desarrollado por RISys-Lab (Khalifa University) especializado en la traducción de peticiones en lenguaje natural a comandos de Kali Linux y otras herramientas de ciberseguridad. Se obtiene mediante ajuste supervisado (SFT) sobre el modelo base RedSage-Qwen3-8B-Ins, que a su vez deriva de la familia Qwen3, y está entrenado con el conjunto de datos KaliBench, un benchmark de 8.504 pares verificados de consulta-comando que abarca 1.642 sub-herramientas y 23 dimensiones de capacidad.

El modelo resuelve un problema concreto y muy demandado en seguridad ofensiva y administración de sistemas: dado un objetivo descrito en inglés, generar la invocación correcta de una herramienta de Kali con sus argumentos posicionales y opcionales. Su relevancia radica en que ofrece una alternativa abierta (licencia Apache 2.0) y de tamaño contenido (8B) para tareas de tool use en ciberseguridad, con un formato de salida estructurado delimitado por etiquetas output, y con resultados medidos de forma verificable en tres modos de dificultad (unrestricted, restricted y hinted).

La arquitectura es un transformer causal Qwen3ForCausalLM de 36 capas, distribuido en formato BF16 Safetensors con los pesos LoRA fusionados. El modelo está orientado exclusivamente al inglés y su entrenamiento se realizó en una única NVIDIA H200 en aproximadamente 32 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal), 36 capas |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el script de entrenamiento usa 12.288 por defecto y el paper 16.384) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 Safetensors; no se declaran GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), pesos LoRA fusionados |
| Tamano del repositorio | 16,4 GB |
| Modelo base | RISys-Lab/RedSage-Qwen3-8B-Ins |
| Formato de salida | Etiquetas output con el comando en su interior |
| Libreria | transformers |
| Etiquetas think | no se mencionan en la model card |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 36 capas y 8.190.735.360 parámetros. Se obtiene por ajuste supervisado sobre RedSage-Qwen3-8B-Ins, un modelo de la familia Qwen3 ya orientado a ciberseguridad, y los pesos LoRA resultantes se fusionan en el checkpoint final publicado en BF16 Safetensors.

El entrenamiento se realiza sobre KaliBench, que contiene 8.504 pares verificados de consulta-comando repartidos en 1.642 sub-herramientas y 23 dimensiones de capacidad. El SFT utiliza 3.504 pares de entrenamiento, cada uno presentado en tres modos (unrestricted, restricted y hinted), lo que da un total de 10.512 ejemplos; los 5.000 pares restantes forman el split de test. La pérdida es una negative log-likelihood aplicada solo a la respuesta (el comando de referencia), sin trazas de razonamiento. Los hiperparámetros principales son: 2 épocas, batch efectivo de 32 (4 por dispositivo con 8 pasos de acumulación), optimizador 8-bit AdamW con learning rate 5e-6, scheduler lineal con 10% de warmup, weight decay 1e-3, LoRA con rango 64, alpha 128 y dropout 0 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se usó BF16 con gradient checkpointing activado, sin packing y con padding-free training. El entrenamiento completo requirió una NVIDIA H200 de 141 GB durante aproximadamente 32 minutos, con Transformers 4.57.6, Unsloth 2026.4.6, PEFT 0.19.1 y Python 3.12.13.

La innovación técnica destacable es el propio diseño de KaliBench: un benchmark de recompensas verificables sin ejecución en tiempo de ejecución (runtime-free verifiable rewards), que permite evaluar de forma determinista la exactitud del comando, la herramienta elegida y la corrección de los argumentos posicionales y opcionales sin necesidad de lanzar las herramientas en un entorno real.

## Capacidades

- Traducción de lenguaje natural a comandos de Kali Linux y herramientas de ciberseguridad, con formato de salida estructurado mediante etiquetas output.
- Generación de invocaciones con argumentos posicionales y opcionales, evaluada con métricas específicas de F1 para cada tipo de argumento.
- Tool use y selección de herramienta: el modelo identifica la sub-herramienta adecuada entre las 1.642 cubiertas por KaliBench.
- Operación en tres modos de contexto: unrestricted (solo la consulta), restricted (consulta más lista de herramientas candidatas) y hinted (consulta, herramienta objetivo y documentación de uso).
- Conversación de un solo turno orientada a la generación de comandos; no se declara soporte de agentes multi-paso ni razonamiento multi-turno.
- Capacidad multilingüe limitada al inglés.
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido.

## Casos de uso

- Asistencia en auditorías de seguridad ofensiva: un analista describe en inglés una acción (por ejemplo, enumerar servicios de red o ejecutar un escaneo concreto) y el modelo devuelve el comando de Kali adecuado con sus argumentos, reduciendo el tiempo de consulta de manuales y el error de sintaxis.
- Automatización de playbooks de pentesting: el modelo se integra en un pipeline que convierte pasos descritos en texto en comandos listos para revisión humana o ejecución controlada, aprovechando su alta tool accuracy en modo restricted (95,9%).
- Generación de documentación y formación: a partir de una descripción de objetivo, se generan ejemplos de comandos para materiales de entrenamiento de analistas, ya que el modelo produce invocaciones con argumentos posicionales y opcionales coherentes.
- Construcción de asistentes de terminal para entornos Linux: el modelo puede actuar como backend de un asistente que sugiere comandos a partir de peticiones en lenguaje natural, con la ventaja de un tamaño de 8B que permite despliegue en una sola GPU.
- Evaluación comparativa de modelos de ciberseguridad: al estar entrenado y evaluado sobre KaliBench, sirve como referencia para medir el rendimiento de otros modelos en la tarea de natural-language-to-command con métricas verificables.
- Filtrado y validación de comandos generados: en modo hinted, con la documentación de la herramienta como contexto, el modelo alcanza un 93,2% de total score, lo que lo hace adecuado para verificar o corregir comandos propuestos por otros sistemas.
- Investigación en recompensas verificables: el modelo y el benchmark asociado permiten estudiar técnicas de SFT y RL con recompensas deterministas sin ejecución real de las herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de KaliBench (5.000 ejemplos), en porcentaje:

| Modo | Exact match | Tool accuracy | Optional F1 | Positional F1 | Total Score |
|---|---:|---:|---:|---:|---:|
| Unrestricted | 30,6 | 78,1 | 52,8 | 66,9 | 65,9 |
| Restricted | 34,4 | 95,9 | 55,2 | 68,4 | 73,2 |
| Hinted | 77,1 | 97,1 | 90,5 | 92,0 | 93,2 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, por lo que se necesitan alrededor de 18-20 GB de VRAM considerando la caché KV y overhead del runtime.
- GPU recomendadas: NVIDIA H200 (la usada en entrenamiento, 141 GB), A100 (40/80 GB) y H100 (80 GB) para inferencia en BF16 con contexto largo.
- Compatibilidad con GPU de consumo: en BF16 no cabe en una RTX 4090 de 24 GB con margen amplio, aunque sí puede cargarse ajustando la longitud de contexto; con cuantización a 8 bits o 4 bits (no publicada oficialmente) cabría en GPUs de 16-24 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), y en general cualquier runtime compatible con safetensors de Qwen3; no se declaran versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables sobre KaliBench ni de especificaciones de alternativas de la misma categoría (modelos de ciberseguridad de 8B orientados a tool use en Kali Linux), por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RedSage-K-SFT | 8,19B | no disponible | Apache 2.0 | Hugging Face (RISys-Lab) |
| RedSage-Qwen3-8B-Ins (modelo base) | no disponible | no disponible | no disponible | Hugging Face (RISys-Lab) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; las peticiones en otros idiomas no están cubiertas por el entrenamiento.
- El exact match en modo unrestricted es bajo (30,6%), lo que indica que sin restricciones de herramientas el modelo frecuentemente produce comandos válidos pero no idénticos a la referencia; en producción conviene usar los modos restricted o hinted cuando sea posible.
- Riesgo de alucinación de herramientas o argumentos: el modelo puede generar sub-herramientas inexistentes o flags incorrectos, especialmente en modo unrestricted; se recomienda validación previa a la ejecución.
- Los comandos generados pertenecen al dominio de ciberseguridad ofensiva y administración de Kali Linux; su ejecución automática sin supervisión humana entraña riesgos operativos y legales que deben gestionarse en el sistema que lo integra.
- La licencia Apache 2.0 permite uso comercial, pero no se declaran cláusulas adicionales de uso responsable en la información disponible.
- No se declaran técnicas de alineación como RLHF o DPO; el entrenamiento es exclusivamente SFT con pérdida sobre la respuesta, sin trazas de razonamiento.
- El contexto máximo efectivo no está documentado en la model card; el script de entrenamiento usa 12.288 tokens por defecto y el paper 16.384, por lo que el comportamiento más allá de esas longitudes no está verificado.
- El modelo tiene un número muy bajo de descargas (35) y likes (1) en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/RedSage-K-SFT
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Organización RISys-Lab en Hugging Face: https://huggingface.co/RISys-Lab
- Colección KaliBench (datasets y modelos): https://huggingface.co/collections/RISys-Lab/kalibench-datasets-and-models
- Dataset KaliBench: https://huggingface.co/datasets/RISys-Lab/KaliBench
- Paper (arXiv): https://arxiv.org/abs/2610.02206
- Página del proyecto: https://risys-lab.github.io/KaliBench/
- Código en GitHub: https://github.com/RISys-Lab/KaliBench
- Guía de entrenamiento: https://github.com/RISys-Lab/KaliBench/blob/main/docs/training.md
