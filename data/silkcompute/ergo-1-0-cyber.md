# silkcompute/Ergo-1.0-Cyber

## Resumen
Ergo 1.0 Cyber es un ajuste fino de Amazon-FMR/Ergo desarrollado por silkcompute, orientado a seguridad ofensiva autorizada, análisis de vulnerabilidades y pruebas defensivas. El modelo conserva la capacidad de razonamiento y tool calling de la base y añade un entrenamiento específico para dominios de ciberseguridad, red-teaming e investigación de seguridad.

Su característica más destacable es la ventana de contexto de 1.048.576 tokens con un máximo de salida de 131.072 tokens, lo que permite analizar repositorios completos, trazas extensas, informes o logs de seguridad en una sola pasada. Admite tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y está empaquetado en precisión MXFP4.

Por el momento los pesos no están publicados en Hugging Face: el modelo solo se ofrece a través de la API gestionada de Silk Compute con el identificador `ergo-1.0-cyber`, compatible con clientes OpenAI y Anthropic. Esto condiciona mucho la evaluación práctica, ya que no hay GGUF ni safetensors descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Amazon-FMR/Ergo; tipo exacto no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Maximo de salida | 131.072 tokens |
| Tipos de cuantizacion | MXFP4 (precision del modelo servido); no se publican otras variantes |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no estan publicados todavia) |
| Modalidades de entrada | Texto |
| Niveles de esfuerzo de razonamiento | `low`, `high`, `max` |
| API compatible | OpenAI y Anthropic (`https://api.silkcompute.com`) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo. Se sabe que es un ajuste fino supervisado o de especialización sobre Amazon-FMR/Ergo, un modelo base del que tampoco se especifican en esta ficha el número de parámetros, el tipo de transformer ni los datos de entrenamiento.

Silk Compute indica que el ajuste está orientado a investigación de seguridad autorizada, análisis de vulnerabilidades y testing defensivo, con etiquetas de `cybersecurity`, `security-research` y `red-teaming`. No se han publicado detalles sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO), ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta explícitamente el mecanismo que activa los tres niveles de esfuerzo de razonamiento.

## Capacidades
- Generación de texto técnico en inglés orientado a ciberseguridad.
- Razonamiento con tres niveles configurables de esfuerzo (`low`, `high`, `max`), útil para tareas de análisis profundo.
- Tool calling y function calling, según las etiquetas del modelo.
- Análisis de contextos muy largos de hasta 1.048.576 tokens, apto para repositorios, informes o logs extensos.
- Generación de salidas de hasta 131.072 tokens, útil para informes de vulnerabilidad largos o parches extensos.
- Enfoque en casos de red-teaming y security research autorizado.
- Soporte multilingüe: limitado a inglés según la metadata.

## Casos de uso
- Auditoría de código en busca de vulnerabilidades: cargar un repositorio completo o módulos extensos dentro del contexto de 1M tokens y pedir al modelo que identifique patrones inseguros. El tamaño de contexto evita trocear el código.
- Análisis de trazas y logs de seguridad: ingerir logs extensos de SIEM, WAF o firewall para correlacionar eventos y proponer hipótesis de intrusión, aprovechando la ventana de contexto.
- Red-teaming autorizado: generar escenarios de ataque, payloads de prueba y planes de explotación controlada para ejercicios internos con permiso.
- Generación de informes de vulnerabilidad: producir write-ups detallados de 100k tokens o más, con evidencia, cronología y mitigaciones, gracias al límite de salida de 131.072 tokens.
- Asistencia en respuesta a incidentes: resumir y estructurar información heterogénea (correos, alertas, notas de analistas) en un único flujo de razonamiento con esfuerzo `max`.
- Integración en agentes de hacking ético: usar tool calling para encadenar comandos, escaneos y consultas dentro de un agente que razona paso a paso.
- Revisión de configuración y hardening: analizar ficheros de configuración (Kubernetes, IAM, políticas) y proponer cambios, algo viable dado el contexto largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a las notas de Silk Compute (`https://silkcompute.com/blog/amazon-ergo-1-0-cyber`) para benchmarks y comparativas, pero los datos no se incluyen en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible. No se publican parámetros del modelo, por lo que no se puede calcular VRAM con fiabilidad. El modelo servido usa precisión MXFP4.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: los pesos no están publicados, por lo que no hay actualmente soporte en vLLM, llama.cpp, Ollama ni TGI. El único acceso es vía API HTTP gestionada por Silk Compute, compatible con clientes OpenAI y Anthropic.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de parámetros del modelo base Amazon-FMR/Ergo en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable con otros modelos de seguridad. La model card remite a las notas de Silk Compute para comparaciones, pero esas cifras no están disponibles en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| silkcompute/Ergo-1.0-Cyber | no disponible | 1.048.576 tokens | no disponible | No (solo API) |
| Amazon-FMR/Ergo (base) | no disponible | no disponible | no disponible | No disponible en esta ficha |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los pesos no están publicados: no se puede auditar el modelo, hacer ajuste fino propio ni desplegarlo en infraestructura local.
- Licencia no disponible: no se puede confirmar que el uso comercial esté permitido ni bajo qué condiciones.
- Idiomas: solo inglés, lo que limita su uso en entornos hispanohablantes sin traducción.
- Riesgo de alucinación en detalles técnicos (CVE, CWE, comandos, rutas): conviene validar cualquier salida contra fuentes autorizadas.
- Modelo orientado a seguridad ofensiva: existe riesgo de que se utilice para generar contenido malicioso; su uso legítimo depende de la autorización explícita del entorno atacado.
- Sesgos conocidos: no documentados en la información disponible. En general, modelos entrenados en datasets de ciberseguridad pueden sobre-representar ciertas plataformas (Linux, redes) y descuidar otras.
- Dependencia de un proveedor único (Silk Compute) para el acceso: si el servicio cae o cambia condiciones, no hay alternativa self-hosted.
- La privacidad de prompts y salidas depende de la política de Silk Compute; la model card afirma que no almacena prompts ni outputs, pero esto no es verificable desde la información pública.
- Aunque el contexto es de 1M tokens, el rendimiento efectivo en ventanas tan grandes no está cuantificado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/silkcompute/Ergo-1.0-Cyber
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Página del modelo en Silk Compute: https://silkcompute.com/models/ergo-1.0-cyber
- Notas y benchmarks: https://silkcompute.com/blog/amazon-ergo-1-0-cyber
- Documentación rápida: https://silkcompute.com/docs/quickstart
- Guía de CLI: https://silkcompute.com/docs/cli
