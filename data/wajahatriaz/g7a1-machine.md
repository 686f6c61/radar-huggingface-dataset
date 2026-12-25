# WajahatRiaz/g7a1-machine

## Resumen
`WajahatRiaz/g7a1-machine` es un repositorio de pesos GGUF derivados de Qwen/Qwen3-1.7B, publicados por el autor WajahatRiaz como parte del proyecto AI624 Track A "Long Context Tool-Calling Agent", orientado a ejecutar un agente con tool calling y contexto largo en una Raspberry Pi 5 de 8 GB de RAM. No es un modelo entrenado desde cero, sino una coleccion de conversiones y cuantizaciones locales generadas con llama.cpp a partir del modelo base de Qwen, mas una variante afinada para tool calling.

El interes practico del repositorio esta en su caracter de paquete de despliegue para hardware muy limitado: incluye baseline en BF16 y F16, cuantizacion Q8_0, Q4_K_M con y sin importance matrix (imatrix) y una version Q4_K_M afinada para llamadas a herramientas que ocupa aproximadamente 1,1 GB. El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia actual radica en que ejemplifica el flujo completo de llevar un LLM moderno con capacidad de agente a un dispositivo edge de menos de 8 GB, documentando tamanos exactos de cada artefacto y la matriz de importancia empleada en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en el ejemplo de uso con `llama-server -c 16384`; el maximo nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M, Q4_K_M con imatrix, Q4_K_M con imatrix y ajuste fino para tool calling |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Artefactos publicados en el repositorio:

| Fichero | Formato | Tamano (bytes) | Rol |
|---|---|---:|---|
| `qwen3-1.7b-bf16.gguf` | BF16 | 4.069.679.488 | Pesos base |
| `qwen3-1.7b-f16.gguf` | F16 | 4.069.679.488 | Conversion FP16 del baseline |
| `qwen3-1.7b-q8_0.gguf` | Q8_0 | 2.165.039.488 | Cuantizacion de 8 bits |
| `qwen3-1.7b-q4_k_m.gguf` | Q4_K_M | 1.282.439.552 | K-quant de 4 bits sin imatrix |
| `qwen3-1.7b-q4_k_m_imatrix.gguf` | Q4_K_M | 1.282.439.808 | K-quant de 4 bits con imatrix |
| `qwen3-1.7b-tools-q4_k_m_imatrix.gguf` | Q4_K_M | 1.107.409.120 | Q4_K_M con imatrix y ajuste fino para tool calling |
| `qwen3-1.7b.imatrix.gguf` | imatrix | 4.195.040 | Matriz de importancia usada en Q4_K_M |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de 1.700 millones de parametros publicado por el equipo Qwen. El repositorio no aporta detalles adicionales sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3-1.7B, no a este repositorio.

El trabajo tecnico especifico de este repositorio consiste en la conversion a GGUF y la cuantizacion con llama.cpp. Se genera una matriz de importancia (`qwen3-1.7b.imatrix.gguf`, 4.195.040 bytes) que se emplea para guiar la cuantizacion Q4_K_M, una tecnica que pondera los canales segun su impacto en la perplejidad y suele reducir la degradacion frente a una cuantizacion uniforme. Ademas, se publica una variante `tools` afinada para tool calling y cuantizada a Q4_K_M con imatrix, con un tamano de 1.107.409.120 bytes, aproximadamente un 13,6 % menor que la Q4_K_M sin ajuste. El autor indica que las variantes de servicio y compresion fueron medidas en la Raspberry Pi, aunque no se publican en la model card los resultados numericos de esas mediciones.

## Capacidades
- Generacion de texto conversacional en ingles y otros idiomas, heredada de Qwen3-1.7B (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Razonamiento y matematicas basicas propias de un modelo de 1,7B parametros.
- Generacion de codigo y comprension de instrucciones tecnicas.
- Tool calling y function calling, reforzado en la variante `qwen3-1.7b-tools-q4_k_m_imatrix.gguf`.
- Ejecucion de agentes con razonamiento multi-paso, segun el objetivo declarado del proyecto ("Long Context Tool-Calling Agent").
- Contexto de trabajo de hasta 16.384 tokens en la configuracion de ejemplo con `llama-server`.
- Compatibilidad con el ecosistema llama.cpp, incluido el endpoint HTTP de `llama-server` y su API compatible con OpenAI.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Agente local en Raspberry Pi 5 (8 GB): el modelo Q4_K_M con imatrix ocupa unos 1,28 GB en disco y permite cargar un agente con tool calling en un dispositivo de placa unica, dejando margen para el sistema operativo y el resto de servicios.
- Asistente de automatizacion del hogar: la variante `tools` puede invocar funciones para encender luces, consultar sensores o programar tareas mediante function calling, con un consumo de memoria adecuado para un dispositivo siempre encendido.
- Chatbot de atencion al cliente en entornos con recursos limitados: con 16.384 tokens de contexto puede mantener conversaciones multi-turno y recordar el historial reciente sin requerir GPU.
- Clasificacion y extraccion de informacion en pipelines edge: el modelo puede procesar documentos cortos o tickets y devolver campos estructurados en formato JSON mediante tool calling.
- Prototipado de agentes antes de escalar a modelos mayores: al ser un modelo de 1,7B con licencia Apache 2.0, sirve para validar prompts, herramientas y flujos de agente en local antes de migrar a Qwen3 de mayor tamano.
- Generacion de codigo asistida en entornos sin conexion: el modelo puede completar funciones y explicar fragmentos de codigo en una estacion de trabajo aislada, usando la cuantizacion Q8_0 si hay mas RAM disponible.
- Educacion y experimentacion: el repositorio incluye todas las variantes de cuantizacion con sus tamanos exactos, lo que permite comparar calidad y rendimiento entre BF16, Q8_0 y Q4_K_M en el mismo hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las variantes fueron medidas en la Raspberry Pi, pero no incluye cifras de perplejidad, latencia ni throughput.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 1,1 GB para la variante `tools` Q4_K_M con imatrix, 1,28 GB para Q4_K_M, 2,17 GB para Q8_0 y 4,07 GB para BF16/F16, sin contar el espacio adicional para la cache KV segun la longitud de contexto.
- GPU recomendadas: no se especifican; el proyecto esta orientado a CPU (Raspberry Pi 5 de 8 GB). En GPU, cualquier tarjeta con al menos 4 GB de VRAM puede cargar las variantes Q4_K_M, y 6 GB o mas para Q8_0.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050 8 GB, RTX 4060 8 GB o superiores; en GPUs integradas con memoria compartida depende de la RAM del sistema.
- Opciones de despliegue: llama.cpp y `llama-server` (uso documentado en la model card con `llama-server -m qwen3-1.7b-bf16.gguf -c 16384`), Ollama y otros frontales compatibles con GGUF; TGI y vLLM no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles. El autor indica mediciones en Raspberry Pi 5 pero no publica los valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WajahatRiaz/g7a1-machine (Qwen3-1.7B GGUF) | 1,7B | 16.384 en ejemplo | Apache 2.0 | GGUF | Incluye imatrix y variante tool calling |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base original |
| Llama 3.2 1B Instruct | 1,2B | no disponible en esta ficha | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con restricciones de uso |
| Gemma 2 2B | 2,6B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Mayor tamano y licencia con condiciones adicionales |

## Limitaciones y advertencias
- El modelo base tiene 1,7B parametros, por lo que su capacidad de razonamiento complejo, matematicas avanzadas y codigo de larga extension es limitada en comparacion con modelos de 7B o superiores.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en preguntas factuales y en tool calling cuando los esquemas de las herramientas son complejos.
- La cuantizacion Q4_K_M introduce degradacion respecto a BF16; el autor publica la imatrix para mitigarla, pero no aporta metricas que cuantifiquen la perdida.
- La lista de idiomas soportados no esta documentada en el repositorio; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La variante `tools` esta afinada para tool calling, pero no se detallan el dataset de ajuste ni el procedimiento, lo que dificulta evaluar su generalizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del contenido.
- El tamano del repositorio (14,0 GB) incluye todas las variantes; descargar solo el fichero GGUF necesario.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar tambien los terminos del modelo base Qwen/Qwen3-1.7B.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WajahatRiaz/g7a1-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del proyecto: https://github.com/WajahatRiaz/g7a1-ai-edge-devices-project
