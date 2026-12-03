# pranil00/ONIX-granite-8b-code-base-4k-GGUF

## Resumen

ONIX-granite-8b-code-base-4k-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo base ibm-granite/granite-8b-code-base-4k, publicada por el usuario pranil00 bajo el paraguas de la denominada "ONIX Community". El modelo subyacente es un transformer decoder-only de IBM especializado en código, con 8.054.910.976 parámetros y una ventana de contexto de 4.096 tokens, según se deduce del sufijo "4k" del identificador del modelo base.

El propósito de esta publicación no es ofrecer un modelo nuevo, sino facilitar el despliegue del modelo de IBM en entornos con recursos limitados mediante cuantización a 4 bits, reduciendo el peso de los pesos a 4,55 GB. Esto permite ejecutar el modelo en hardware de consumo y en herramientas como Ollama o llama.cpp, que consumen directamente ficheros GGUF.

La relevancia actual reside en la popularización de los modelos de código de tamaño medio (8B) que pueden ejecutarse localmente. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque conviene verificar la cadena de custodia de la cuantización, ya que esta publicación no es oficial de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de ibm-granite/granite-8b-code-base-4k) |
| Parametros totales | 8.054.910.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (inferido del sufijo "4k" del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base granite-8b-code-base-4k de IBM, un transformer decoder-only orientado a generación de código. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base es un modelo "base", es decir, preentrenado sin ajuste instructivo, por lo que no está alineado para seguir instrucciones de forma conversacional.

La innovación técnica de esta publicación es exclusivamente la cuantización: los pesos se han convertido a GGUF con cuantización Q4_K_M mediante llama.cpp, con verificación declarada de la conversión de tensores. La model card indica que la cuantización se realizó en Apple Silicon con Metal. No se documentan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto y código: al ser un modelo base de código, está orientado a completar y generar fragmentos de código en diversos lenguajes de programación.
- Razonamiento sobre código: puede emplearse para tareas de continuación y síntesis de código, aunque sin ajuste instructivo su comportamiento como asistente conversacional es limitado.
- Tool calling / function calling: no disponible de forma nativa; al ser un modelo base sin ajuste instructivo, no se documenta soporte de llamadas a herramientas.
- Agentes y razonamiento multi-paso: no disponible; no hay evidencia de capacidades agénticas en la información proporcionada.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Autocompletado de código en editores locales: el modelo puede integrarse en plugins de editores (por ejemplo, mediante llama.cpp u Ollama) para sugerir continuaciones de código en tiempo real, aprovechando su tamaño de 8B y su cuantización Q4_K_M que cabe en GPUs de consumo.
- Generación de código en pipelines de desarrollo: puede emplearse como generador de fragmentos de código en herramientas internas de scaffolding o generación de tests, siempre que se validen las salidas por tratarse de un modelo base.
- Experimentación e investigación local: sirve como banco de pruebas para estudiar el comportamiento de modelos de código cuantizados a 4 bits en hardware modesto, comparando la degradación frente a los pesos originales en fp16.
- Despliegue en entornos con restricciones de memoria: al ocupar 4,55 GB, puede ejecutarse en máquinas con 8 GB de RAM o VRAM, lo que lo hace adecuado para prototipos en portátiles y estaciones de trabajo sin GPU dedicada de gran capacidad.
- Educación y docencia: permite a estudiantes ejecutar un modelo de código de 8B en sus propios equipos para experimentar con generación de código sin depender de servicios en la nube.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio, aunque la cuantización Q4_K_M no es el formato óptimo para reentrenar; sería preferible partir de los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (pesos de 4,55 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; por ejemplo, RTX 3060, RTX 4060, RTX 4070. Para mayor throughput, A100 o H100, aunque el modelo es pequeño para estas GPUs.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM; también puede ejecutarse en CPU con suficiente RAM.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-granite-8b-code-base-4k-GGUF`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF (por ejemplo, llama-cpp-python). No se documenta soporte en vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible; no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-granite-8b-code-base-4k-GGUF (esta ficha) | 8,05B | 4.096 | GGUF Q4_K_M | Apache 2.0 | Hugging Face |
| ibm-granite/granite-8b-code-base-4k (modelo base) | 8,05B | 4.096 | safetensors | Apache 2.0 | Hugging Face (oficial IBM) |
| CodeLlama-7B (Meta) | 7B | 16.384 | safetensors, GGUF | Llama 2 license | Hugging Face |
| Qwen2.5-Coder-7B (Alibaba) | 7B | 32.768 | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparación con CodeLlama y Qwen2.5-Coder es orientativa por categoría (modelos de código de ~7-8B); no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: al ser un modelo base sin ajuste instructivo, puede generar código sintácticamente plausible pero incorrecto; requiere validación humana y pruebas automatizadas.
- Sesgos: no se documentan sesgos específicos, pero al no disponer de información sobre el dataset de entrenamiento, no puede descartarse la presencia de sesgos en el código generado.
- Limitaciones de contexto: la ventana de 4.096 tokens es reducida en comparación con modelos actuales de código, lo que limita tareas que requieran contexto largo (repositorios completos, archivos extensos).
- Limitaciones de idioma: no se especifican los idiomas soportados; el modelo base está orientado a código, no a conversación multilingüe.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero esta cuantización es una publicación de terceros (pranil00/ONIX Community), no oficial de IBM; conviene verificar la procedencia y autenticidad de los pesos antes de usarla en producción.
- Caveat de producción: la cuantización Q4_K_M introduce degradación respecto a los pesos originales; para aplicaciones críticas se recomienda evaluar la calidad frente al modelo base en fp16. Además, la model card no documenta verificaciones independientes de la conversión más allá de la declaración del autor.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/pranil00/ONIX-granite-8b-code-base-4k-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-8b-code-base-4k
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- IBM Granite (familia de modelos): https://www.ibm.com/granite
