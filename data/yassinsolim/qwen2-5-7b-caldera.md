# yassinsolim/Qwen2.5-7B-Caldera

## Resumen
Qwen2.5-7B-Caldera es un pack de inferencia `.basalt` del modelo Qwen2.5-7B-Instruct, publicado por el usuario yassinsolim, pensado específicamente para el motor Caldera, una implementación de inferencia sobre AMD ROCm / HIP que soporta GPUs RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 (ROCm 7.x+). El modelo base es Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros con licencia Apache-2.0.

El pack está cuantizado en Q8_0 para las capas lineales, con embeddings en BF16, y agrupa en un único archivo de 8,6 GB los pesos, el tokenizador y la plantilla de chat. Está dimensionado para GPUs de consumo con 8 a 12 GB de VRAM, manteniendo los embeddings en RAM del sistema.

Su relevancia radica en que ofrece una ruta de despliegue autocontenida para hardware AMD, con servidor compatible con la API de OpenAI y configuración de contexto mediante `max-context`, en un ecosistema donde la mayoría de packs cuantizados se orientan a CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (según el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Configurable en el servidor; ejemplo de la model card con 8192 tokens (`max-context: 8192`) |
| Tipos de cuantizacion | Q8_0 en pesos lineales; embeddings en BF16; KV cache configurable en fp16 |
| Idiomas soportados | No disponible en la model card (heredados del modelo base Qwen2.5-7B-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato de pack propio de Caldera) |

## Arquitectura y entrenamiento
El pack no modifica la arquitectura del modelo base: Qwen2.5-7B-Instruct es un transformer decoder-only denso de 7.000 millones de parámetros desarrollado por Qwen (Alibaba), entrenado con datos propios del autor de Qwen2.5. La model card de este repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, por lo que esos datos no están disponibles aquí.

La innovación técnica de este pack es el formato `.basalt` y el motor Caldera: un archivo único que empaqueta pesos Q8_0, embeddings BF16, tokenizador y plantilla de chat, optimizado para GPUs AMD vía ROCm/HIP. El motor expone un endpoint `/v1/chat/completions` compatible con la API de OpenAI y permite configurar GPU, tipo de KV cache y longitud máxima de contexto.

## Capacidades
- Generación de texto conversacional en formato chat, con soporte de plantilla de chat incluida en el pack.
- Instrucción y seguimiento de instrucciones (modelo `-Instruct`).
- Capacidades heredadas de Qwen2.5-7B-Instruct: razonamiento, código y matemáticas (no desglosadas en la model card del pack).
- Endpoint HTTP compatible con la API de OpenAI (`/v1/chat/completions`).
- Capacidades multilingües: no detalladas en la model card.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información del repositorio (depende del modelo base y del motor Caldera).

## Casos de uso
- Inferencia local en GPUs AMD de gama de consumo: el pack de 8,6 GB cabe en GPUs RDNA 2/3/3.5/4 con 10 GB o más de VRAM (con embeddings en RAM), lo que permite ejecutar Qwen2.5-7B-Instruct en tarjetas como RX 6700 XT, RX 7800 XT o RX 9070 sin depender de CUDA.
- Sustitución de una API de chat compatible con OpenAI en desarrollo: el servidor `basalt serve` expone `/v1/chat/completions`, de modo que clientes existentes pueden apuntar a `http://127.0.0.1:8080` sin reescribir código.
- Prototipado de chatbots conversacionales con contexto medio: con `max-context` configurable a 8192 tokens y KV cache en fp16, suitable para asistentes multi-turno de sesiones moderadas.
- Evaluación de cuantización Q8_0 frente al modelo original: al comparar la versión Q8_0 del pack con Qwen2.5-7B-Instruct en BF16 se puede medir la pérdida de calidad a un coste de VRAM reducido.
- Despliegue en estaciones de trabajo AMD con ROCm 7.x+: un único archivo `Qwen2.5-7B-Instruct-Q8_0.basalt` descargado con `hf download` evita管理 de múltiples shards y tokenizadores.
- Procesamiento por lotes de prompts cortos o medianos en una GPU instalada en un equipo personal: el servidor local permite automatizar tareas de generación sin coste de API externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: mínimo 10 GB para el pack Q8_0 (los embeddings BF16 residen en RAM del sistema según la model card), con KV cache fp16 que consume VRAM adicional en función del contexto configurado.
- GPUs compatibles: RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 de AMD, con ROCm 7.x o superior.
- Cabe en GPU de consumo AMD con 10-12 GB (p. ej. RX 6700 XT 12 GB, RX 6800 16 GB, RX 7700 XT 12 GB, RX 7800 XT 16 GB, RDNA 4 con 12 GB o más); en GPUs NVIDIA no está soportado de forma nativa por este motor.
- Opciones de despliegue: motor Caldera (`basalt serve`) con configuración JSON; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: la model card no ofrece datos de rendimiento ni comparativas con otros modelos. Como referencia estructural, el modelo base Qwen2.5-7B-Instruct (BF16, 16 GB) requiere el doble de VRAM y va orientado a CUDA/transformers, mientras que packs GGUF Q8_0 del mismo modelo son compatibles con llama.cpp pero no con el formato `.basalt` de Caldera. No hay datos en la información proporcionada para otros modelos comparables en el ecossistema AMD ROCm.

## Limitaciones y advertencias
- Los sesgos conocidos del modelo base Qwen2.5-7B-Instruct no están documentados en esta model card.
- Riesgo de alucinación inherente a un modelo de lenguaje de 7B; no se aportan evaluaciones propias.
- Idiomas soportados: no disponibles en la ficha; debe verificarse en la model card del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo base Qwen.
- El pack depende del motor Caldera (formato `.basalt`); no es directamente cargable por llama.cpp, vLLM u otras herramientas.
- Requiere ROCm 7.x+ y GPUs AMD RDNA 2 o superiores; en GPUs NVIDIA o hardware más antiguo no es utilizable.
- La cuantización Q8_0 introduce una pérdida de precisión respecto al modelo original en BF16 no cuantificada.
- El contexto de ejemplo en la configuración es de 8192 tokens, inferior a la ventana máxima del modelo base; valores mayores pueden requerir más VRAM para el KV cache.

## Enlaces
- Hugging Face: https://huggingface.co/yassinsolim/Qwen2.5-7B-Caldera
- Repositorio del motor Caldera: https://github.com/yassinsolim/caldera
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
