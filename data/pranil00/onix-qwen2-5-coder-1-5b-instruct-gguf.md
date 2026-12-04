# pranil00/ONIX-Qwen2.5-Coder-1.5B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Coder-1.5B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-Coder-1.5B-Instruct, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de Alibaba Qwen a formato GGUF con cuantización Q5_K_M, pensada para su ejecución en CPU y GPU de consumo mediante llama.cpp u Ollama.

El modelo base, Qwen2.5-Coder-1.5B-Instruct, es un transformer decoder-only de 1.540 millones de parámetros especializado en generación de código y ajustado con instrucciones. Esta versión cuantizada reduce el peso de los pesos a aproximadamente 1,05 GB, lo que permite desplegarlo en hardware muy modesto, incluyendo portátiles sin GPU dedicada.

Su relevancia es práctica: ofrece un modelo de código funcional y ligero con licencia Apache 2.0, adecuado para autocompletado, generación de snippets y tareas de asistencia en entornos con recursos limitados. La model card es extremadamente escueta y no aporta información sobre el proceso de cuantización más allá de indicar que se realizó en Apple Silicon con Metal y que se verificó con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta hasta 32.768 tokens, segun su model card original) |
| Tipos de cuantizacion | Q5_K_M (unica disponible en este repositorio) |
| Idiomas soportados | No disponibles en la model card de esta version; el modelo base declara soporte multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1,05 GB para Q5_K_M) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion a GGUF de los pesos de Qwen/Qwen2.5-Coder-1.5B-Instruct mediante llama.cpp. La arquitectura subyacente es la del modelo base de Qwen2.5, un transformer decoder-only denso con atención por ventanas deslizantes y RoPE, diseñado para generación autoregresiva de texto. El modelo base fue entrenado por Alibaba Qwen sobre un corpus extenso de código y texto, con una fase de ajuste supervisado (SFT) para seguir instrucciones.

La model card del repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí. La única innovación técnica declarada por el autor de la cuantización es la verificación de la conversión de tensores con llama.cpp y la cuantización realizada en Apple Silicon con Metal. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y código: hereda del modelo base Qwen2.5-Coder su especialización en lenguajes de programación, autocompletado y explicación de código.
- Razonamiento sobre instrucciones: es una variante Instruct, por lo que responde a prompts conversacionales y sigue instrucciones de formato.
- Conversación multiturno: el tag "conversational" del repositorio indica uso en diálogo.
- Soporte de tool calling / function calling: no documentado en la model card de esta cuantización; el modelo base Qwen2.5-Coder sí lo soporta, pero no se confirma en esta version.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta publicacion.
- Capacidades multilingues: no declaradas en esta model card; el modelo base declara soporte para varios idiomas, pero no se especifican aquí.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Autocompletado de código en el editor: con 1,05 GB en Q5_K_M, el modelo puede ejecutarse localmente en un portátil y ofrecer sugerencias de línea o de bloque mientras se escribe, sin enviar código a un servidor externo.
- Generación de snippets y funciones pequeñas: adecuado para crear funciones utilitarias, scripts de shell o consultas SQL a partir de una descripción en lenguaje natural, dado su ajuste específico en código.
- Asistencia en documentación técnica: puede redactar docstrings, comentarios y explicaciones de fragmentos de código, aprovechando su entrenamiento sobre repositorios.
- Entornos con hardware limitado o air-gapped: al ser GGUF Q5_K_M de 1,05 GB, se puede desplegar en máquinas sin GPU y sin conexión, útil en entornos de desarrollo restringidos.
- Prototipado rápido con Ollama: el comando `ollama run pranil00/ONIX-Qwen2.5-Coder-1.5B-Instruct-GGUF` permite tener un asistente de código operativo en minutos para pruebas de concepto.
- Educación y aprendizaje de programación: puede explicar conceptos y generar ejemplos de código en un entorno local, con la ventaja de que el estudiante controla el modelo y los datos.
- Integración en pipelines ligeros de CI: para tareas de revisión de estilo o generación de mensajes de commit, siempre que se acepte la latencia de un modelo de 1,5 B en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra, y no se han encontrado datos de rendimiento específicos para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser Q5_K_M de 1,05 GB, la inferencia completa cabe en aproximadamente 1,2-1,5 GB de memoria, incluyendo overhead de contexto y KV cache para ventanas moderadas.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores ejecutan el modelo con holgura. En Apple Silicon, el autor indica que la cuantización se realizó con Metal, por lo que se espera buen soporte en chips M1/M2/M3.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años, e incluso en CPU sola.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (comando documentado en la model card), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-1.5B-Instruct-GGUF (este) | 1,54 B | No disponible | Apache 2.0 | GGUF Q5_K_M | Hugging Face, Ollama |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card original) | Apache 2.0 | Safetensors | Hugging Face |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | 0,49 B | 32.768 tokens (segun model card original) | Apache 2.0 | Safetensors | Hugging Face |
| deepseek-ai/DeepSeek-Coder-1.3B-Instruct | 1,3 B | 16.384 tokens (segun model card original) | DeepSeek License | Safetensors | Hugging Face |

La comparativa se limita a datos de los modelos base; no se dispone de benchmarks de esta cuantización concreta para comparar rendimiento. La ventaja principal de esta publicacion frente al modelo original es el formato GGUF y el tamaño reducido, no una mejora de capacidades.

## Limitaciones y advertencias

- Es una cuantización Q5_K_M: introduce una pérdida de precisión respecto a los pesos originales en safetensors, que puede afectar a tareas de código sensibles a la exactitud sintáctica.
- La model card es mínima y no documenta el proceso de conversión, la versión de llama.cpp utilizada ni verificaciones de calidad más allá de la afirmación del autor.
- Riesgo de alucinación: como todo modelo de 1,5 B, puede generar APIs, funciones o imports inexistentes, especialmente en lenguajes poco representados.
- Sesgos conocidos: no documentados en esta publicacion; el modelo base puede heredar sesgos de su corpus de entrenamiento.
- Limitaciones de contexto e idioma: no se declaran en esta model card; el contexto efectivo depende de la configuración de llama.cpp y del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales de Qwen.
- Para produccion: la falta de benchmarks y de documentacion del proceso de cuantizacion desaconseja usarla como unica opcion sin validacion previa en el dominio concreto.
- El autor figura como "pranil00" / "ONIX Community", sin repositorio ni organización verificable; la trazabilidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
