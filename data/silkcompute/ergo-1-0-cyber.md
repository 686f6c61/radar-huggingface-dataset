# silkcompute/Ergo-1.0-Cyber

## Resumen

Ergo 1.0 Cyber es un modelo de generacion de texto orientado a ciberseguridad, investigacion de vulnerabilidades y red-teaming autorizado, desarrollado por Silk Compute y afinado a partir del modelo base Amazon-FMR/Ergo. Se distribuye exclusivamente como servicio gestionado a traves de la API de Silk Compute, por lo que el repositorio de Hugging Face actua como ficha de catalogo y no aloja pesos descargables.

El modelo destaca por una ventana de contexto de 1.048.576 tokens (1M), un maximo de salida de 131.072 tokens y un mecanismo de esfuerzo de razonamiento configurable en tres niveles (`low`, `high`, `max`). Soporta tool calling y esta pensado para integrarse en agentes de programacion (Claude Code, Codex, OpenCode, Cursor, Hermes Agent) mediante APIs compatibles con OpenAI y Anthropic.

Su relevancia actual radica en la combinacion de contexto extremadamente largo con modos de razonamiento graduables en un dominio especializado como la seguridad ofensiva y defensiva, ofreciendo una alternativa gestionada frente a modelos generalistas para tareas de analisis de codigo, auditoria y pentesting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Amazon-FMR/Ergo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Maximo de salida | 131.072 tokens |
| Tipos de cuantizacion | MXFP4 (precision de servicio) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (solo API; sin pesos descargables) |
| Modalidades | Texto |
| Esfuerzo de razonamiento | low / high / max |
| Precio (dic. 2026) | 1,20 USD entrada / 0,036 USD cacheada / 3,60 USD salida por 1M tokens |
| Compatibilidad API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |

## Arquitectura y entrenamiento

No se ha publicado informacion tecnica detallada sobre la arquitectura interna del modelo. La ficha indica unicamente que Ergo 1.0 Cyber es un finetune de Amazon-FMR/Ergo, especializado en seguridad. Se desconoce si la arquitectura base es transformer denso, MoE o hibrida, asi como el numero de parametros totales y activos.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El unico dato de entrenamiento implicito es el dominio objetivo: investigacion de seguridad autorizada, analisis de vulnerabilidades y pentesting defensivo. Los pesos se sirven en precision MXFP4, lo que sugiere una cuantizacion de bajo bit para reducir costes de inferencia, aunque no se detalla el proceso de cuantizacion.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1M tokens.
- Razonamiento graduable mediante tres niveles de esfuerzo (`low`, `high`, `max`).
- Tool calling y function calling, con compatibilidad con los esquemas de OpenAI y Anthropic.
- Integracion con agentes de programacion multi-paso (Claude Code, Codex, OpenCode, Cursor, Hermes Agent).
- Tareas de ciberseguridad: investigacion de vulnerabilidades, analisis de codigo, red-teaming autorizado y pentesting defensivo.
- Capacidades de programacion y razonamiento tecnico (etiquetas del repositorio: coding-agents, reasoning).
- Soporte de modo de razonamiento extendido (thinking) segun el nivel de esfuerzo elegido.
- Sin modalidades de vision, audio ni video: solo texto.

## Casos de uso

- Auditoria de codigo en pipelines de CI/CD: el modelo puede analizar repositorios completos o diffs de hasta 1M tokens en una sola pasada, detectando patrones inseguros y sugiriendo parches, con tool calling para consultar el arbol de ficheros o ejecutar analisis estaticos.
- Red-teaming autorizado: simulacion de escenarios de ataque y generacion de informes de hallazgos, usando el nivel de razonamiento `max` para cadenas de explotacion complejas.
- Analisis de vulnerabilidades en binarios y configuraciones: explicacion de interacciones como ASLR y PIE, revision de politicas de seguridad y generacion de recomendaciones de hardening.
- Asistente de agentes de programacion: integracion via `npx silkcompute` en Claude Code o Cursor para tareas de desarrollo con conciencia de seguridad y contexto de proyecto completo.
- Gestion de incidentes y triaje: ingestado de logs extensos (hasta 1M tokens) para correlacionar eventos y proponer hipotesis de compromiso.
- Formacion y documentacion tecnica: generacion de guias de seguridad, explicaciones de conceptos y material didactico para equipos de desarrollo.
- Automatizacion de revisiones de cumplimiento: analisis de configuraciones y politicas frente a marcos de seguridad, con salida estructurada mediante tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un blog con "Benchmarks and Guide" enlazado, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- No aplica despliegue local: el modelo solo se ofrece como API gestionada por Silk Compute, sin pesos descargables.
- No se dispone de VRAM estimada ni de GPU recomendadas, al no existir opcion de inferencia propia.
- No cabe en GPU consumer porque no hay distribucion de pesos.
- Despliegue: exclusivamente via API en `https://api.silkcompute.com` (compatible con OpenAI SDK y Anthropic Messages) o mediante el CLI `npx silkcompute`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidades | Contexto | Precio entrada / salida por 1M | Disponibilidad |
|---|---|---|---|---|
| silkcompute/Ergo-1.0-Cyber | Texto | 1.048.576 | 1,20 / 3,60 USD | API Silk Compute |
| silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored | Texto, imagenes | no disponible | 0,24 / 0,90 USD | API Silk Compute |
| silkcompute/GLM-5.3-Uncensored | Texto | no disponible | 1,50 / 3,00 USD | API Silk Compute |
| silkcompute/Kimi-K3.1-Pro-Uncensored | Texto, imagenes, video | no disponible | 2,80 / 8,00 USD | API Silk Compute |

Ergo 1.0 Cyber se posiciona como la opcion especializada en seguridad dentro del catalogo de Silk Compute, con el contexto mas largo documentado (1M tokens) y un precio intermedio entre las opciones flash y las de gama alta. No hay datos de benchmarks que permitan comparar rendimiento frente a estos modelos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Sin pesos descargables: dependencia total del proveedor y de su disponibilidad y precios (los precios mostrados son de diciembre de 2026 y pueden cambiar).
- Licencia no disponible: no se especifican condiciones de uso comercial, lo que supone un riesgo legal para produccion.
- Uso restringido a investigacion de seguridad autorizada y pentesting defensivo; el uso indebido en ataques reales puede tener implicaciones legales.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente critico en hallazgos de seguridad: las conclusiones deben verificarse manualmente.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no esta validado publicamente.
- Sin soporte de vision, audio ni video; limitado a texto.
- La arquitectura, el tamano y los datos de entrenamiento no estan documentados, lo que dificulta evaluar sesgos y comportamiento en dominios fuera de seguridad.
- Silk Compute declara no almacenar prompts ni salidas, pero la confidencialidad depende de sus politicas, no verificables desde la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/silkcompute/Ergo-1.0-Cyber
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Pagina del modelo y precios: https://silkcompute.com/models/ergo-1.0-cyber
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Documentacion del CLI: https://silkcompute.com/docs/cli
- Blog con benchmarks y guia: https://silkcompute.com/blog/amazon-ergo-1-0-cyber
- Registro de API: https://platform.silkcompute.com/signup
- Sitio de Silk Compute: https://silkcompute.com
- Modelos relacionados: https://huggingface.co/silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored, https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored, https://huggingface.co/silkcompute/GLM-5.3-Uncensored, https://huggingface.co/silkcompute/GLM-5.3-Flash-Uncensored, https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored, https://huggingface.co/silkcompute/Hy4-Uncensored
