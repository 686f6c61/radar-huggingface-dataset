# quantilimited/Paragraph-Novel

## Resumen

Paragraph-Novel es un modelo de lenguaje y vision (vision-language model) publicado por el usuario quantilimited en Hugging Face. Se trata de un fine-tuning del modelo Gemma 4 de 12B en su variante instruct, segun se deduce de los nombres de fichero (`gemma-4-12b-it.Q4_K_M.gguf`), distribuido principalmente en formato GGUF para su uso con llama.cpp y con un total de 11.907.350.576 parametros segun los pesos en safetensors.

El modelo esta orientado a tareas conversacionales y de generacion de texto narrativo (de ahi el nombre "Paragraph-Novel"), con soporte multimodal gracias al proyector `mmproj` incluido. Ha sido entrenado y convertido con la herramienta Unsloth, que el autor indica que permitio un entrenamiento 2x mas rapido.

Su relevancia practica radica en que ofrece pesos cuantizados listos para ejecucion local en llama.cpp y un flujo documentado para crear modelos en Ollama, lo que facilita el despliegue en hardware de consumo. La informacion publica es escasa: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (base Gemma 4 12B instruct, segun nombres de fichero); vision-language model con proyector multimodal |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y F16 (mmproj); pesos base en bf16 segun la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B instruct, un transformer decoder-only, y se distribuye como vision-language model con un fichero separado de proyector multimodal (`gemma-4-12b-it.F16-mmproj.gguf`). El autor indica que el fine-tuning y la conversion a GGUF se realizaron con Unsloth, lo que sugiere un ajuste supervisado sobre los pesos base y una posterior cuantizacion a Q4_K_M. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion tecnica documentada es de caracter practico: la integracion con llama.cpp mediante `llama-cli` y `llama-mtmd-cli` (con soporte `--jinja` para plantillas de chat), y un procedimiento para fusionar el modelo bf16 con el proyector en un unico modelo compatible con Ollama, dado que Ollama no admite ficheros mmproj separados. No hay informacion sobre innovaciones arquitectonicas propias (attention linear, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional y narrativo, orientada a parrafos y prosa larga segun el nombre del modelo.
- Comprension de imagenes mediante el proyector multimodal incluido (vision-language model).
- Ejecucion local en llama.cpp mediante `llama-cli` (texto) y `llama-mtmd-cli` (multimodal).
- Compatibilidad con plantillas de chat Jinja (`--jinja`).
- Conversion a Ollama mediante el `Modelfile` proporcionado.
- Capacidades multilingues: no disponibles de forma explicita.
- Tool calling, function calling y agentes multi-paso: no documentados en la informacion disponible.
- Modo thinking: no documentado.

## Casos de uso

- Generacion de prosa y narrativa: el modelo esta afinado especificamente para producir parrafos y texto novelado, por lo que encaja en pipelines de escritura asistida y generacion de borradores literarios.
- Asistencia editorial local: al ejecutarse en llama.cpp con cuantizacion Q4_K_M, permite revisar y reescribir textos sin enviar contenido a servicios externos, util para editoriales con requisitos de confidencialidad.
- Descripcion de imagenes y alt-text: con el proyector multimodal y `llama-mtmd-cli`, puede generar descripciones textuales de imagenes para accesibilidad o catalogacion.
- Prototipado de chatbots conversacionales: la variante instruct y la plantilla Jinja permiten desplegar un asistente conversacional local de forma rapida.
- Experimentacion academica con VLM: al ser un fine-tuning abierto con licencia apache-2.0, sirve como base para estudiar el efecto del ajuste fino sobre un modelo Gemma 4 12B.
- Despliegue en entornos sin GPU dedicada: la cuantizacion Q4_K_M reduce el peso a un rango manejable para equipos con GPU de consumo, permitiendo inferencia local en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M de un modelo de ~12B ocupa en torno a 7-8 GB, por lo que se necesita aproximadamente 8-10 GB de VRAM para inferencia comoda; el modelo en bf16 completo requiere del orden de 24 GB o mas.
- GPU recomendadas: para bf16, A100 40GB, H100 o RTX 4090 (24 GB); para Q4_K_M, RTX 3090, RTX 4070 Ti Super, RTX 4080 o superiores.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM usando Q4_K_M; con 8 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (mediante el `Modelfile` documentado) y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Paragraph-Novel | 11,9B | no disponible | apache-2.0 | safetensors, GGUF | Fine-tuning de Gemma 4 12B con vision, orientado a prosa |
| Gemma 4 12B instruct (base) | ~12B | no disponible en esta ficha | licencia Gemma | safetensors, GGUF | Modelo base del que deriva; capacidades generales |
| Modelos VLM abiertos de ~7-12B (Qwen2.5-VL, Llama 3.2 Vision) | 7-11B | variable | variable | safetensors, GGUF | Alternativas multimodales de tamano comparable; datos concretos no disponibles en esta ficha |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible.

## Limitaciones y advertencias

- No se documentan datos de entrenamiento, por lo que se desconocen sesgos introducidos por el fine-tuning.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; el ajuste hacia prosa narrativa puede aumentar la tendencia a inventar detalles.
- Longitud de contexto e idiomas soportados no estan especificados; no se debe asumir cobertura multilingue amplia.
- La licencia apache-2.0 figura en los metadatos, pero conviene verificar que las condiciones del modelo base Gemma 4 sean compatibles con el uso comercial previsto.
- Ollama no soporta ficheros mmproj separados: para usar la vision en Ollama es necesario fusionar el modelo bf16 con el proyector, lo que incrementa los requisitos de almacenamiento y memoria.
- El modelo tiene muy poca traccion (0 likes, 251 descargas) y no hay evidencias publicas de calidad; no se recomienda para produccion sin evaluacion propia.
- No hay informacion sobre soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantilimited/Paragraph-Novel
- Unsloth (repositorio): https://github.com/unslothai/unsloth
