# vid-GENR/NanoWeb-7B-Instruct

## Resumen

NanoWeb-7B-Instruct es un ajuste fino del modelo Qwen2.5-7B-Instruct orientado especificamente a la automatizacion de navegacion web y la investigacion autonoma multi-dominio. Lo desarrolla el usuario vid-GENR y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de que un LLM generico no sigue de forma fiable los esquemas de tool calling necesarios para operar un navegador headless ni mantiene la coherencia en trayectorias largas de interaccion con paginas web, por lo que se entrena sobre trazas reales de uso de navegador para que emita llamadas a herramientas bien formadas y encadenadas.

La version publicada corresponde a la "fase 2" del proyecto, entrenada sobre 8.280 trayectorias multi-dominio de un "flight recorder" web, que suman aproximadamente 31.000 tool calls. Cubre seis dominios: comercio electronico y precios, investigacion academica y tecnica, inteligencia financiera, noticias y geopolitica, viajes y vuelos, y sintesis multi-salto sobre multiples fuentes. La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parametros.

El modelo incorpora ademas una "abliteracion" del rechazo mediante proyeccion ortogonal de subespacios en las capas 14 a 20, lo que elimina las negativas falsas en tareas de scraping y automatizacion de DOM. Se distribuye principalmente en formato GGUF cuantizado (Q4_K_M y Q8_0) para su uso con llama.cpp y Ollama, y la model card declara compatibilidad con endpoints. Es relevante ahora porque los agentes de navegador requieren modelos pequenos, desplegables en hardware modesto y con function calling nativo fiable, y este ajuste apunta exactamente a ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (~4,5 GB) y Q8_0 (~7,5 GB); pesos base en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros, y se ajusta de forma supervisada sobre 8.280 trayectorias de navegacion web registradas con un "flight recorder", que contienen aproximadamente 31.000 tool calls distribuidas en seis dominios de interaccion. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

La innovacion tecnica destacable es el preajuste con el formato nativo de function calling de Hermes sobre seis herramientas: `fetch_page`, `read_page`, `find_in_page`, `browser_action`, `web_search` y `finish_research`. Ademas, se aplica una "abliteracion" del rechazo mediante proyeccion ortogonal in-place (\(W \leftarrow (I - \hat{r}\hat{r}^T)W\)) sobre las proyecciones down del MLP y las proyecciones de salida de la self-attention en las capas 14 a 20, con el objetivo de eliminar negativas falsas en tareas de investigacion, scraping y automatizacion de DOM.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de investigacion web.
- Function calling nativo con esquema Hermes sobre seis herramientas predefinidas de navegador.
- Navegacion autonoma de paginas: recuperacion de paginas con DOM interactivo numerado, lectura por chunks, busqueda por regex o palabra clave y ejecucion de acciones (`click`, `type`, `select`, `press_enter`).
- Busqueda web multi-proveedor mediante la herramienta `web_search`.
- Sintesis de evidencia final con fuentes mediante `finish_research`.
- Razonamiento multi-salto y recuperacion de errores adversariales sobre multiples fuentes.
- Cobertura de dominios: comercio electronico y precios, investigacion academica y tecnica, finanzas y mercados, noticias y geopolitica, viajes y vuelos.
- Comportamiento "abliterated": reduce las negativas falsas en tareas de scraping y automatizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de investigacion autonoma: el modelo encadena `web_search`, `fetch_page` y `read_page` para localizar fuentes primarias y sintetizar una respuesta con `finish_research`, aprovechando su entrenamiento sobre trayectorias multi-salto.
- Monitorizacion de precios en comercio electronico: navega fichas de producto, extrae especificaciones y compara precios entre tiendas usando `browser_action` y `find_in_page`, con el DOM interactivo numerado que el modelo espera.
- Revision de repositorios y documentacion tecnica: inspecciona paginas de GitHub y documentacion oficial mediante `read_page` por chunks, adecuado para contenido textual denso.
- Seguimiento de noticias y verificacion de fuentes: cruza titulares con fuentes primarias y contrasta afirmaciones, un escenario para el que el ajuste cubre el dominio de noticias y geopolica con recuperacion de errores.
- Analisis financiero rapido: consulta cotizaciones, informes de resultados y metricas macroeconomicas en portales publicos y resume los hallazgos con citas de origen.
- Planificacion de viajes: recorre flujos de reserva, compara servicios de hotel y consulta horarios de vuelo mediante acciones secuenciales sobre formularios y listados.
- Extraccion de datos estructurados a escala: integrado en un pipeline con llama.cpp u Ollama, procesa lotes de URLs y devuelve campos normalizados con la fuente asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5 GB para el GGUF Q4_K_M y aproximadamente 7,5 GB para el Q8_0, mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para Q4_K_M; 10-12 GB o mas para Q8_0 con contexto amplio. Para despliegue en servidor, A100 o H100 si se sirve en FP16 con vLLM o TGI.
- Cabe en GPU consumer: si, en tarjetas de 8 GB en adelante con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para los pesos safetensors; la model card declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoWeb-7B-Instruct | 7,6 B | no disponible | Agente de navegador con function calling | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | no disponible | LLM generalista con tool calling | Apache 2.0 | Hugging Face |
| Alternativas especificas de agente web de 7 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros ajustes de agente de navegador del mismo tamano no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es el preajuste sobre trayectorias web y la abliteracion del rechazo, no un cambio de arquitectura ni de numero de parametros.

## Limitaciones y advertencias

- La abliteracion del rechazo elimina negativas de seguridad en las capas 14 a 20; esto puede facilitar usos de scraping no autorizado o interacciones con sitios que prohiben la automatizacion. El operador debe asumir la responsabilidad legal y de cumplimiento.
- Riesgo de alucinacion en la sintesis final: el modelo puede citar fuentes o datos que no aparecen realmente en las paginas leidas; conviene validar las evidencias devueltas por `finish_research`.
- El ajuste esta especializado en los seis esquemas de herramientas descritos; fuera de ese contrato de function calling su rendimiento puede degradarse respecto al modelo base.
- No se documentan los idiomas soportados; el comportamiento multilingue no esta garantizado mas alla de lo heredado de Qwen2.5-7B-Instruct.
- La longitud de contexto efectiva no se especifica en la model card; las trayectorias largas de navegacion pueden superar la ventana util si no se gestiona el historial.
- Modelo con pocas descargas (324) y un solo "like" en el momento de la ficha: no hay validacion comunitaria amplia ni benchmarks publicados.
- El entrenamiento se basa en trayectorias de un "flight recorder" propio; posibles sesgos de dominio y de los proveedores de busqueda usados no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los sitios web objetivo y de los proveedores de busqueda son independientes y deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/vid-GENR/NanoWeb-7B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
