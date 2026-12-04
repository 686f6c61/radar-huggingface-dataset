# pranil00/ONIX-granite-3.1-2b-instruct-GGUF

## Resumen

ONIX-granite-3.1-2b-instruct-GGUF es una cuantización en formato GGUF del modelo IBM Granite 3.1 2B Instruct, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo original de IBM a cuantización Q5_K_M mediante llama.cpp, verificada según el autor en hardware Apple Silicon con Metal. El repositorio ocupa 1,8 GB y el archivo de pesos cuantizado pesa 1,68 GB.

El modelo base, Granite 3.1 2B Instruct, es un transformer decoder-only denso de aproximadamente 2.530 millones de parámetros desarrollado por IBM Research, diseñado para tareas conversacionales, generación de código, razonamiento y uso de herramientas (tool calling) en entornos empresariales. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en una opción atractiva para despliegues en producción.

La relevancia de esta publicación concreta radica en que ofrece una versión lista para ejecutar en CPU y GPUs de consumo mediante llama.cpp u Ollama, sin necesidad de infraestructura especializada. Sin embargo, al ser una cuantización de terceros con cero descargas y cero likes en el momento de la consulta, debe tratarse como un artefacto no auditado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base: IBM Granite 3.1 2B Instruct) |
| Parametros totales | 2.533.531.648 (~2,53 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Granite 3.1 2B soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q5_K_M (unica disponible en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q5_K_M, 1,68 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es IBM Granite 3.1 2B Instruct, un transformer decoder-only denso de 2,53 mil millones de parámetros. La model card de esta cuantización no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni las técnicas de alineación (RLHF, DPO u otras) aplicadas por IBM. Para esa información debe consultarse la model card oficial del modelo base.

La contribución de este repositorio es exclusivamente la conversión de pesos a GGUF con cuantización Q5_K_M mediante llama.cpp, ejecutada según el autor en Apple Silicon con Metal. El autor afirma haber verificado la autenticidad de la conversión de tensores, pero no se documenta el proceso de validación ni se publican métricas de degradación por cuantización. No se describe ninguna innovación arquitectónica propia de esta publicación: es un artefacto de empaquetado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Instruct.
- Generación y explicación de código, según las capacidades declaradas del modelo Granite 3.1 2B Instruct.
- Razonamiento y resolución de problemas matemáticos básicos e intermedios.
- Soporte de tool calling / function calling (capacidad del modelo base; no verificada en esta cuantización).
- Capacidad de seguir instrucciones con formato de chat conversacional.
- Ejecución local en CPU y GPU de consumo gracias al formato GGUF.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en esta ficha.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU dedicada: el archivo GGUF de 1,68 GB puede cargarse con llama.cpp en CPU y mantener conversaciones multi-turno con latencia aceptable para uso individual.
- Prototipado rápido de aplicaciones de chat: mediante `ollama run pranil00/ONIX-granite-3.1-2b-instruct-GGUF` se obtiene un endpoint conversacional en minutos, adecuado para validar flujos antes de migrar a infraestructura mayor.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, el código y los prompts no salen del equipo, lo que encaja en auditorías o desarrollo con datos sensibles.
- Automatización de tareas de extracción y resumen de documentos: el tamaño reducido permite procesar lotes de texto en portátiles o servidores modestos sin coste de API.
- Educación y experimentación: sirve como modelo de referencia para estudiar cuantización GGUF, comparar calidad Q5_K_M frente a pesos originales o enseñar pipelines de inferencia local.
- Backend de agentes ligeros con tool calling: si se confirma el soporte de function calling del modelo base, puede orquestar llamadas a APIs en flujos de automatización de bajo coste.
- Despliegue en dispositivos edge o contenedores con memoria limitada: 1,68 GB de pesos permite incluirlo en imágenes Docker pequeñas o en hardware tipo Raspberry Pi de gama alta con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con los pesos originales. Tampoco se documenta la degradación esperada por la cuantización Q5_K_M.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2-3 GB para los pesos Q5_K_M (1,68 GB) más overhead de contexto y KV cache; con contextos largos la demanda de RAM crece de forma proporcional.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también funciona en CPU pura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (comando documentado en la model card), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; dependerán del hardware. En Apple Silicon con Metal, el autor reporta que la cuantización se generó y verificó en ese entorno, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-granite-3.1-2b-instruct-GGUF (esta ficha) | 2,53 B | No disponible | Apache 2.0 | GGUF Q5_K_M | Cuantización de terceros, 0 descargas |
| ibm-granite/granite-3.1-2b-instruct (original) | 2,53 B | 128K (según model card oficial de IBM) | Apache 2.0 | safetensors | Pesos oficiales, plena precisión |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con amplia comunidad |
| Llama-3.2-1B-Instruct | 1,24 B | 128K | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptar licencia de Meta; no Apache 2.0 |

La comparativa se limita a parámetros, contexto y licencia porque no hay benchmarks publicados para esta cuantización concreta. Frente a las alternativas, la ventaja principal es la licencia Apache 2.0 sin restricciones y el tamaño manejable; la desventaja es la falta de validación comunitaria de este repositorio específico.

## Limitaciones y advertencias

- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin auditoría independiente de la conversión.
- La cuantización Q5_K_M introduce pérdida de precisión respecto a los pesos originales; no se documenta su magnitud.
- Riesgo de alucinación inherente a un modelo de 2,5 B de parámetros: no es adecuado para tareas que exijan alta fiabilidad factual sin verificación.
- Idiomas soportados no declarados en esta ficha; el rendimiento fuera del inglés puede degradarse respecto a modelos mayores.
- Longitud de contexto no confirmada en esta publicación; debe verificarse contra la model card oficial del modelo base antes de usarlo con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe confirmar que la cuantización de terceros cumple los términos del modelo base (que también es Apache 2.0).
- El soporte de tool calling y otras capacidades avanzadas no está verificado en esta cuantización concreta.
- No usar en producción crítica sin evaluar previamente la calidad frente al modelo original en las tareas objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-granite-3.1-2b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-2b-instruct
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
