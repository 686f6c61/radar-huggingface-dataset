# silkcompute/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es una ficha de modelo publicada por silkcompute en Hugging Face que anuncia una version "abliterated" (sin comportamientos de rechazo) de Mistral 5 Nano Preview, el modelo base de Mistral AI identificado como `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Segun la model card, se trata de un Mixture-of-Experts de 95.000 millones de parametros totales con 6.700 millones activos, ventana de contexto de 1.048.576 tokens, entrada de texto e imagen y niveles de esfuerzo de razonamiento `low`, `high` y `max`.

La particularidad de esta publicacion es que no distribuye pesos descargables: silkcompute lo ofrece exclusivamente como API compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages, y el propio repositorio se marca como "coming soon". Es relevante ahora porque ejemplifica una tendencia de distribucion de modelos abliterados solo via API, con precios por millon de tokens y sin filtro de contenido adicional por parte del proveedor.

Para desarrolladores e investigadores, la ficha es util como referencia de especificaciones del modelo base y de la oferta de API, pero no permite descarga, inspeccion de pesos ni evaluacion local independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun la model card; detalles de capas no disponibles |
| Parametros totales | 95B |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible; servicio solo via API, sin pesos descargables |

## Arquitectura y entrenamiento

La model card describe el modelo base como un Mixture-of-Experts de 95B parametros totales y 6,7B activos, con modalidad image-text-to-text y una ventana de contexto de 1M tokens. No se proporcionan detalles sobre numero de capas, dimensiones ocultas, numero de expertos, funcion de enrutamiento ni atencion (estandar, lineal o hibrida). Tampoco se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares.

La variante publicada por silkcompute se etiqueta como `uncensored` y `abliterated`, lo que en la practica indica que se ha eliminado el comportamiento de rechazo del modelo base mediante tecnicas de abliteration (intervencion sobre direcciones de activacion asociadas al rechazo). La model card afirma que "Refusal behavior is removed, and Silk Compute adds no content filter on top". No se documenta la metodologia exacta de abliteration, el impacto en capacidades ni los datos usados en el proceso. Tampoco hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o modos de pensamiento extendido mas alla de los niveles de esfuerzo de razonamiento mencionados.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 1M tokens.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento configurable con niveles de esfuerzo `low`, `high` y `max`.
- Soporte de tool calling / function calling, segun las etiquetas del repositorio.
- Orientado a agentes de programacion (`coding-agents`) y razonamiento multi-paso.
- Compatibilidad de API con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Integracion con Claude Code, Codex, OpenCode, Cursor y Hermes Agent mediante el CLI `npx silkcompute`.
- Comportamiento de rechazo eliminado (abliterated) y sin filtro de contenido adicional por parte del proveedor.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede integrarse en herramientas como Claude Code, Codex o Cursor mediante el CLI de silkcompute o la API compatible con Anthropic/OpenAI, aprovechando el soporte de tool calling y los niveles de razonamiento para tareas de edicion de codigo multi-paso.
- Analisis de repositorios completos: con 1M tokens de contexto, es adecuado para cargar arboles de codigo extensos, documentacion y trazas de error en una sola peticion y razonar sobre dependencias entre ficheros.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto en un mismo prompt.
- Pipelines de generacion de codigo via API: la compatibilidad con OpenAI Chat Completions permite sustituir el endpoint en clientes existentes cambiando `base_url` y `api_key`, sin reescribir la capa de integracion.
- Investigacion sobre alineacion y abliteration: util para estudiar como varia el comportamiento de un MoE de 95B tras eliminar el rechazo, comparando respuestas frente al modelo base de Mistral, siempre que se acceda via API.
- Evaluacion de proveedores de inferencia: como referencia para comparar latencia, precio por millon de tokens y calidad frente a los otros modelos abliterados que silkcompute lista en su tabla de precios.
- Asistentes tecnicos sin filtro de contenido para dominios sensibles (seguridad ofensiva, analisis de malware): el proveedor no anade filtro adicional, lo que resulta relevante en tareas donde los modelos alineados suelen rechazar peticiones legitimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni para el modelo base ni para la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se sirve exclusivamente via API y no se distribuyen pesos, por lo que no hay requisitos locales publicados.
- GPU recomendadas: no disponible. No se indica el hardware sobre el que silkcompute ejecuta el modelo.
- Cabe en GPU consumer: no aplica en el estado actual (solo API). Como referencia teorica, un MoE de 95B con 6,7B activos requeriria, en cuantizacion de 4 bits, del orden de 50-60 GB de VRAM para los pesos, aunque este calculo no procede de la informacion proporcionada y debe tratarse como estimacion orientativa.
- Opciones de despliegue: API de silkcompute en `https://api.silkcompute.com` (compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages); CLI `npx silkcompute`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI porque no hay pesos publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La propia model card incluye una tabla de modelos disponibles en silkcompute con precios por millon de tokens (diciembre de 2026):

| Modelo | Contexto | Modalidades | Entrada / Cacheado / Salida por 1M |
|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | 1.048.576 | Texto, imagenes | $0,24 / $0,038 / $0,90 |
| Kimi-K3.1-Pro-Uncensored | 1.048.576 | Texto, imagenes, video | $2,80 / $0,28 / $8,00 |
| GLM-5.3-Uncensored | 1.048.576 | Texto | $1,50 / $0,30 / $3,00 |
| GLM-5.3-Flash-Uncensored | 1.048.576 | Texto, imagenes | $0,24 / $0,06 / $1,00 |
| Qwen4-35B-A3B-Uncensored | 1.048.576 | Texto, imagenes, video | $0,10 / $0,012 / $0,30 |
| Hy4-Uncensored | 1.048.576 | Texto, imagenes | $1,60 / $0,30 / $3,20 |
| Ergo-1.0-Cyber | 1.048.576 | Texto | $1,20 / $0,036 / $3,60 |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored | 1.048.576 | Texto, imagenes | no disponible (coming soon) |

No hay datos de parametros, licencia ni rendimiento en benchmarks para los modelos de la tabla, salvo el nombre de Qwen4-35B-A3B-Uncensored, que sugiere 35B totales y 3B activos. La comparativa con el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` se limita a la diferencia de alineacion: la variante de silkcompute elimina el rechazo.

## Limitaciones y advertencias

- Estado "coming soon": el modelo aun no esta disponible en la API en el momento de la publicacion; solo se ofrecen otros siete modelos.
- Sin pesos descargables: no es posible auditar, cuantizar ni desplegar el modelo localmente; toda evaluacion depende del proveedor.
- Licencia no disponible: no se especifican condiciones de uso comercial, redistribucion ni restricciones derivadas del modelo base de Mistral.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Abliteration sin evaluacion: no hay datos sobre la perdida de capacidades, aumento de alucinaciones o degradacion en tareas de seguridad tras eliminar el rechazo.
- Ausencia de filtro de contenido: el proveedor declara no aplicar filtros adicionales, lo que traslada toda la responsabilidad de uso y moderacion al desarrollador.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados no puede estimarse su fiabilidad relativa.
- Privacidad: la model card afirma que silkcompute no almacena prompts ni salidas, pero no se detallan politicas de retencion, cumplimiento ni jurisdiccion.
- Precios sujetos a cambio: la tabla de tarifas corresponde a diciembre de 2026 y el proveedor remite a su web para tarifas vigentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pagina de modelos de Silk Compute: https://silkcompute.com/models
- Registro y obtencion de API key: https://platform.silkcompute.com/signup
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Documentacion del CLI: https://silkcompute.com/docs/cli
- Sitio principal: https://silkcompute.com
