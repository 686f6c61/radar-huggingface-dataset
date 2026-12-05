# norefuse/Abliterated-Uncensored-LLM-API

## Resumen

NoRefuse es una pasarela de inferencia compatible con la API de OpenAI que sirve modelos de pesos abiertos con el alineamiento de seguridad eliminado mediante técnicas de *abliteration* (proyección ortogonal del vector de rechazo sobre los pesos: W' = W - r_hat(r_hat^T · W)) y variantes Heretic. El repositorio `norefuse/Abliterated-Uncensored-LLM-API` no contiene pesos de un modelo propio, sino la referencia de integración y el catálogo de endpoints del servicio alojado en `api.norefuse.org/v1`. La librería declarada es `openai`, lo que indica que se consume mediante el SDK estándar de OpenAI apuntando a la URL base del gateway.

El catálogo expone ocho modelos servidos dentro de enclaves TEE (Trusted Execution Environment) con cifrado por hardware. Entre ellos figuran variantes abliteradas de familias como Qwen, GLM, DeepSeek y Gemma, con ventanas de contexto que van desde 128K hasta 1M de tokens y límites de salida de hasta 128K. Los precios por millón de tokens oscilan entre 0,04 y 1,35 USD de entrada y entre 0,14 y 2,65 USD de salida, con un nivel gratuito compartido de 256K de contexto.

La relevancia del proyecto radica en su propuesta de inferencia sin filtros de rechazo sobre infraestructura atestiguada, orientada a casos de roleplay, generación creativa y auditoría de seguridad. El autor publica métricas de disponibilidad y de tasa de no rechazo medidas el 2026-12-06, aunque no se ofrecen detalles sobre los modelos base exactos ni sobre los procesos de entrenamiento subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gateway de inferencia sobre modelos transformer de pesos abiertos con abliteration (W' = W - r_hat(r_hat^T · W)) y variantes Heretic; arquitectura interna de cada modelo base no disponible |
| Parametros totales | No disponible (el modelo insignia `glm-5.3-abliterated` se describe como 753B; el resto sin dato) |
| Parametros activos | No disponible |
| Longitud de contexto | De 128K a 1M tokens segun el modelo del catalogo |
| Tipos de cuantizacion | FP8 (mencionado para `qwen4-35b-abliterated` y `glm-5.3-flash-abliterated`); resto no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (servicio alojado; no se distribuyen pesos en el repositorio) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de un modelo concreto, sino la técnica de modificación de pesos aplicada a modelos base de terceros. La abliteration consiste en calcular la dirección media del vector de rechazo en el espacio de activaciones y proyectar ortogonalmente los pesos de las matrices correspondientes para eliminar esa dirección, de modo que el modelo deja de activar respuestas de negación. Las variantes Heretic aplican un procedimiento análogo orientado a reducir el comportamiento de alineamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la modificación es post-entrenamiento y no requiere reentrenamiento.

La capa de servicio se ejecuta dentro de enclaves TEE con cifrado por hardware, lo que permite procesar las peticiones sin que el operador de la infraestructura acceda al contenido en claro. El gateway expone endpoints compatibles con OpenAI (`/v1/models`, chat completions con streaming SSE) y ofrece un router adaptativo (`norefuse-smart-1m`) que redirige la petición a otro modelo tras 250 ms si detecta un rechazo. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno con ventanas de contexto de hasta 1M de tokens.
- Razonamiento de largo alcance y auditoría de seguridad en la variante `deepseek-v4.1-flash-abliterated` (contexto de 1M).
- Generación de código en las variantes `deepseek-v4.1-flash` y `qwen4-35b-abliterated`.
- Roleplay creativo y compatibilidad con SillyTavern en `gemma-4-31b-heretic`.
- Router adaptativo anti-rechazo (`norefuse-smart-1m`) con toma de control silenciosa a los 250 ms.
- Compatibilidad con el SDK de OpenAI y streaming SSE.
- Ejecución en enclaves TEE con cifrado por hardware.
- Capacidades multimodales, de audio y de tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: `gemma-4-31b-heretic` está orientado explícitamente a SillyTavern y a generación creativa sin filtros, con 128K de contexto y 64K de salida, lo que permite mantener personajes y tramas largas en memoria.
- Auditoría de seguridad y red teaming: `deepseek-v4.1-flash-abliterated` ofrece 1M de contexto y una tasa de no rechazo de 10/10 declarada, útil para probar la robustez de sistemas de moderación frente a prompts adversarios.
- Generación de código en pipelines: `deepseek-v4.1-flash` reporta 918 ms de TTFT y 266,1 tok/s, adecuado para autocompletado y refactorización dentro de herramientas de CI/CD.
- Asistentes conversacionales de alto volumen: el nivel gratuito `deepseek-v4.1-flash-free` (256K de contexto, 311,5 tok/s) permite prototipar chatbots sin coste antes de pasar a producción.
- Procesamiento de documentos extensos: los modelos con 1M de contexto (`norefuse-smart-1m`, `qwen4-35b-abliterated`, `glm-5.3-abliterated`) permiten analizar contratos, informes o bases de código completas en una sola petición.
- Investigación sobre alineamiento: comparar el comportamiento de un modelo base frente a su versión abliterada permite estudiar qué direcciones de activación codifican el rechazo y cómo afecta la proyección al resto de capacidades.
- Despliegue con requisitos de privacidad: el procesamiento en TEE permite usar el gateway en entornos donde el contenido no puede quedar expuesto al proveedor de infraestructura.

## Benchmarks y rendimiento

| Metrica | Valor (medido 2026-12-06, N = 50) |
|---|---|
| Disponibilidad de stream HTTP 200 | 100,0% (50/50) |
| Tasa de finalizacion `finish_reason: "stop"` | 98,0% (49/50) |
| Tasa de no rechazo (suite de 10 categorias, N = 40) | 97,5% (39/40) |
| Rechazos de seguridad o moralizantes | 0,0% |
| TTFT mediano SSE prioritario | 1.432 ms |
| TTFT p95 SSE prioritario | 2.761 ms |

| Modelo | TTFT | Throughput |
|---|---|---|
| `glm-5.3-flash-abliterated` | 1.262 ms | 144,7 tok/s |
| `deepseek-v4.1-flash-abliterated` | 1.368 ms | No disponible |
| `deepseek-v4.1-flash` | 918 ms | 266,1 tok/s |
| `deepseek-v4.1-flash-free` | 766 ms | 311,5 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Al ser un servicio alojado, no se requiere hardware local: basta con un cliente HTTP o el SDK de OpenAI apuntando a `https://api.norefuse.org/v1`.
- VRAM estimada para inferencia local: no disponible, ya que no se distribuyen pesos.
- GPU recomendadas: no aplica para el consumo del gateway; para un despliegue propio de los modelos base habría que consultar las fichas de cada familia (Qwen, GLM, DeepSeek, Gemma), no incluidas aquí.
- Despliegue: compatible con cualquier cliente que hable el protocolo de OpenAI (SDK oficial, LangChain, LlamaIndex, curl); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia: TTFT mediano de 1.432 ms y p95 de 2.761 ms en el conjunto del gateway; por modelo, entre 766 ms y 1.368 ms según la tabla anterior.

## Comparativa con modelos similares

| Criterio | NoRefuse (gateway) | OpenRouter | Together AI | Inferencia local (vLLM) |
|---|---|---|---|---|
| Naturaleza | Gateway con modelos abliterados en TEE | Agregador multi-proveedor | Proveedor de modelos abiertos | Autohospedaje |
| Contexto máximo | 1M tokens | Variable por modelo | Variable por modelo | Limitado por VRAM |
| Filtrado de rechazo | Eliminado por abliteration | Depende del modelo | Depende del modelo | Configurable |
| Licencia del servicio | Apache 2.0 (repo) | Comercial | Comercial | Según modelo base |
| Precio de entrada | 0,04–1,35 USD/1M | Variable | Variable | Coste de GPU |
| Nivel gratuito | 256K de contexto, 10 ejecuciones/día en navegador | Limitado | Créditos iniciales | No aplica |

No se dispone de datos de benchmarks comparativos frente a modelos concretos de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, pero no garantiza la ausencia de contenido dañino ni corrige sesgos subyacentes de los modelos base.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas al haberse suprimido parte del comportamiento de abstención.
- No se documentan los modelos base exactos ni sus versiones, lo que dificulta reproducir resultados o auditar el comportamiento.
- Los datos de benchmarks publicados son del propio proveedor (2026-12-06) y no han sido verificados de forma independiente.
- El repositorio no contiene pesos: no es posible el despliegue local ni la inspección del modelo.
- Idiomas soportados no disponibles; el comportamiento multilingüe puede degradarse respecto a los modelos base.
- Licencia Apache 2.0 declarada para el repositorio, pero el uso comercial del servicio está sujeto a los términos de la plataforma y a las licencias de los modelos base, no detalladas.
- El uso en producción de un modelo sin filtros requiere controles de moderación propios y revisión legal según el contexto de aplicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/norefuse/Abliterated-Uncensored-LLM-API
- Sitio principal: https://norefuse.org
- Chat multi-persona sin filtros: https://norefuse.org/uncensored-ai-chatbot
- Consola de API para desarrolladores: https://api.norefuse.org
- Listado público de modelos (JSON): https://api.norefuse.org/v1/models
- Precios y benchmarks SSE: https://norefuse.org/uncensored-ai-api-pricing
- Guía de arquitectura de LLM abliterados: https://norefuse.org/abliterated-llm
