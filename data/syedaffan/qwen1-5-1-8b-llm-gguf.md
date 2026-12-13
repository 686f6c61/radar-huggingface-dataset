# SyedAffan/Qwen1.5-1.8B-llm-gguf

## Resumen

Qwen1.5-1.8B-llm-gguf es una cuantización GGUF del modelo base Qwen1.5-1.8B, publicado por el usuario SyedAffan. Se trata de una conversión a formato llama.cpp con cuantización Q4_K_M del checkpoint preentrenado original de Alibaba (Qwen Team), no de la variante Chat. El modelo resuelve el problema de ejecutar un transformer de 1.840 millones de parámetros en hardware modesto mediante un fichero de 1,22 GB, apto para CPU y GPUs de consumo.

El modelo subyacente, Qwen1.5-1.8B, es un transformer decoder-only denso con 1.836.828.672 parámetros y una ventana de contexto de 32.768 tokens en su versión original. Esta ficha describe la cuantización Q4_K_M, que preserva la arquitectura y los pesos del modelo base pero reduce la precisión numérica para abaratar la inferencia.

Es relevante porque permite probar y hacer fine-tuning ligero sobre un modelo Qwen de primera generación en entornos sin GPU dedicada, aunque con la advertencia explícita de que es un modelo base sin ajuste conversacional y con licencia restringida a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen1.5) |
| Parametros totales | 1.836.828.672 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen1.5-1.8B) |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido) |
| Idiomas soportados | en (segun model card); el modelo base declara multilingue |
| Licencia | tongyi-qianwen-research (uso no comercial; comercial requiere licencia de Alibaba Cloud) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La cuantización conserva la arquitectura del Qwen1.5-1.8B original: un transformer decoder-only denso con atención multi-cabeza, normalización RMSNorm y activación SwiGLU, con 1.836.828.672 parámetros. El proceso de conversión consistió en transformar los pesos originales a GGUF y aplicar cuantización Q4_K_M con llama.cpp, según documenta el autor en su repositorio LLM-GGUF-Quantization. No se realizó ningún ajuste adicional ni RLHF/DPO sobre esta versión: es el checkpoint preentrenado tal cual, comprimido.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación del modelo base. La model card del autor no incluye esa información y remite al repositorio original de Qwen para detalles.

## Capacidades

- Generación de texto autoregresiva en inglés, propia de un modelo base preentrenado.
- Capacidad de continuación de texto y modelado de lenguaje, sin formato conversacional.
- Punto de partida para fine-tuning: el autor indica explícitamente que el modelo base está pensado como base para ajuste, no para uso directo.
- Soporte de ejecución en llama.cpp y aplicaciones compatibles con GGUF.
- No incluye tool calling, function calling ni modo agente de serie (requiere fine-tuning).
- No incluye capacidades de visión, audio ni thinking mode.
- Capacidades multilingües: la model card solo declara inglés; el modelo base Qwen1.5 sí es multilingüe, pero esta ficha no puede confirmar el rendimiento tras la cuantización.

## Casos de uso

- Fine-tuning ligero en investigación: usar los pesos Q4_K_M como inicialización para experimentos de ajuste supervisado en entornos con poca VRAM, dado que el fichero ocupa 1,22 GB y cabe en GPUs de consumo.
- Evaluación de cuantización: comparar la perplejidad y la calidad de generación del Q4_K_M frente al modelo original en FP16 para estudiar la degradación introducida por la cuantización de 4 bits.
- Generación de texto en CPU: ejecutar el modelo con llama.cpp en portátiles o servidores sin GPU para tareas de continuación de texto y prototipado rápido.
- Base para modelos de dominio específico: partir del checkpoint preentrenado para ajustar un modelo especializado en un corpus concreto (legal, técnico, etc.) sin necesidad de infraestructura de entrenamiento grande.
- Pruebas de pipelines de inferencia: validar integraciones con llama.cpp, Ollama u otros runners GGUF antes de desplegar modelos mayores.
- Docencia y experimentación: demostrar el flujo completo de conversión y cuantización de un transformer de 1.800 millones de parámetros en un curso o taller, siguiendo el notebook del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye métricas de MMLU, HumanEval, GSM8K ni perplejidad, ni comparaciones con el modelo original en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con el fichero Q4_K_M (1,22 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funciona en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. No es compatible directamente con vLLM o TGI sin reconvertir a safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso comercial |
|---|---|---|---|---|---|
| SyedAffan/Qwen1.5-1.8B-llm-gguf (esta ficha) | 1,84 B | 32.768 (base) | GGUF Q4_K_M | Tongyi Qianwen Research | No, requiere licencia |
| Qwen/Qwen1.5-1.8B (original) | 1,84 B | 32.768 | safetensors | Tongyi Qianwen Research | No, requiere licencia |
| Qwen/Qwen1.5-1.8B-Chat | 1,84 B | 32.768 | safetensors | Tongyi Qianwen Research | No, requiere licencia |
| Llama 3.2 1B (referencia de tamano similar) | 1,24 B | 128.000 | safetensors/GGUF | Llama 3.2 Community | Si, con restricciones |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias de calidad entre estas alternativas.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un modelo de chat: no sigue instrucciones ni mantiene formato conversacional de forma fiable. El propio autor recomienda usar Qwen1.5-1.8B-Chat para diálogo.
- Licencia restrictiva: la Tongyi Qianwen Research License Agreement limita el uso a investigación y evaluación no comercial; el uso comercial exige licencia separada de Alibaba Cloud.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original en FP16; no se han publicado métricas de esa degradación.
- Riesgo de alucinación inherente a un modelo de 1,84 B parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Idioma declarado: solo inglés en la model card; el rendimiento en castellano no está verificado.
- Sin soporte nativo de tool calling, agentes ni multi-step reasoning; requeriría fine-tuning específico.
- Repositorio con muy poca tracción (137 descargas, 0 likes): no hay validación comunitaria de la calidad de la cuantización.
- Al ser un modelo de primera generación (Qwen1.5), está superado por versiones posteriores de la familia Qwen en calidad por parámetro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SyedAffan/Qwen1.5-1.8B-llm-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen1.5-1.8B
- Variante Chat: https://huggingface.co/Qwen/Qwen1.5-1.8B-Chat
- Licencia: https://huggingface.co/SyedAffan/Qwen1.5-1.8B-llm-gguf/blob/main/LICENSE
- NOTICE de atribución: https://huggingface.co/SyedAffan/Qwen1.5-1.8B-llm-gguf/blob/main/NOTICE
- Repositorio de cuantización del autor: https://github.com/SyedAffan10/LLM-GGUF-Quantization
- llama.cpp: https://github.com/ggml-org/llama.cpp
