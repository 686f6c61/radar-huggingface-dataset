# yectorneg-costproof/costproof

## Resumen

CostProof no es un modelo de lenguaje, sino una aplicación de agente construida sobre la plataforma TinyFish que responde a la pregunta "¿cuánto cuesta realmente esto?". El proyecto, publicado por el usuario yectorneg-costproof, orquesta cinco endpoints de TinyFish (TinySearch, TinyFetch, TinyAgent, TinyBrowser y TinyMonitor) para buscar páginas oficiales de precios, leerlas, abrir en un navegador real las que requieren JavaScript o interacción, capturar una captura de pantalla como "recibo visual" y programar un monitor diario para mantener el dato actualizado.

El problema que aborda es concreto: las comparativas de software suelen mostrar precios de tarifa que nadie paga, cuando el coste real depende de asientos, contactos, periodicidad de facturación y cargos ocultos. CostProof normaliza los planes a una cifra mensual, estima el coste para 10 usuarios (o el tramo mínimo realista en herramientas de correo) y enlaza la página exacta de la que extrajo cada dato.

Es relevante como ejemplo de patrón de agente con herramientas externas y verificación visual, no como artefacto de pesos. El repositorio de Hugging Face tiene un tamaño de 0.0 GB, sin descargas ni likes, y la model card describe una aplicación FastAPI con interfaz web, no un modelo entrenado. No se dispone de información sobre arquitectura de red neuronal, parámetros ni contexto, porque no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de agente orquestada sobre APIs TinyFish (FastAPI + SSE); no es un modelo de lenguaje |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo subyacente de TinyAgent, no especificado) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene código Python, HTML, JS y CSS; no hay pesos) |

## Arquitectura y entrenamiento

CostProof es una aplicación web construida con FastAPI que expone un flujo de cinco etapas encadenadas sobre la API de TinyFish. La etapa de búsqueda (TinySearch) localiza páginas oficiales de precios filtrando listicles y webs de reseñas. La etapa de lectura (TinyFetch) convierte las páginas a Markdown limpio y extrae señales monetarias. La etapa de agente (TinyAgent) abre hasta dos páginas en un navegador en la nube, maneja sliders, selectores de contacto y tablas de precios generadas por JavaScript, y devuelve JSON normalizado con nombre del plan, precio mensual, precio anual, unidad, límites, cargos ocultos y tramo gratuito. La etapa de navegador (TinyBrowser) captura una captura de pantalla de la página del plan más barato como recibo visual. La etapa de monitor (TinyMonitor) programa una comprobación diaria sobre la página del proveedor principal.

La interfaz transmite cada etapa mediante Server-Sent Events, de modo que el usuario ve el progreso en tiempo real. Los resultados se cachean durante 24 horas indexados por consulta, mercado y lista de proveedores, y se reproducen al instante sin coste. No hay información sobre entrenamiento, ajuste fino ni datos de preentrenamiento, ya que el proyecto no entrena ningún modelo: la inteligencia proviene de los servicios TinyFish subyacentes, cuyos detalles técnicos no se documentan en la model card.

## Capacidades

- Búsqueda web en vivo de páginas oficiales de precios por proveedor, producto y mercado.
- Lectura y conversión de páginas a Markdown con extracción de señales de precio.
- Navegación con navegador real para páginas que requieren JavaScript, sliders o selectores de contacto.
- Normalización de planes a precio mensual, con precio anual, unidad, límites, cargos ocultos y tramo gratuito.
- Estimación de coste para 10 usuarios, o el tramo mínimo realista en herramientas de correo.
- Captura de pantalla como recibo visual de la página utilizada.
- Monitorización diaria programada (en UTC) sobre la página del proveedor principal.
- Comparación de hasta tres proveedores por ejecución.
- Caché de 24 horas con reproducción instantánea de resultados.
- Interfaz con streaming de etapas vía Server-Sent Events.
- Marcado explícito de resultados como "TEXT ONLY" cuando una página bloquea la automatización, en lugar de inventar un precio.

## Casos de uso

- Comparativa de CRM para equipos pequeños: el usuario pide "CRM for a 10-person team" y el agente devuelve planes normalizados de HubSpot, Pipedrive y Zoho con precio mensual estimado a 10 asientos, cargos ocultos y enlace a la página oficial.
- Email marketing para una tienda pequeña: se comparan Mailchimp y Brevo usando el tramo mínimo realista de contactos, con el coste mensual normalizado y la captura de la página del plan más barato.
- Gestión de proyectos para un estudio de cinco personas: se consultan Asana y ClickUp y se estima el coste por asiento, útil para presupuestar herramientas antes de contratar.
- Hosting en la nube para un proyecto secundario: el usuario nombra el proveedor y el agente lee su página de precios oficial para extraer el coste del tramo de entrada.
- Vigilancia de cambios de precio: el monitor diario de TinyMonitor detecta variaciones silenciosas en la página del proveedor principal y mantiene la respuesta actualizada sin intervención manual.
- Verificación de presupuestos en compras: la captura de pantalla actúa como recibo visual auditable de la página consultada, útil para justificar una cifra ante un cliente o un departamento financiero.
- Evaluación de coste total con cargos ocultos: el agente reporta límites y cargos no evidentes en la tarifa base, lo que permite comparar ofertas aparentemente baratas frente al coste real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una aplicación FastAPI que se ejecuta en CPU y delega el trabajo pesado en la API remota de TinyFish.
- Despliegue recomendado en Hugging Face Spaces con SDK Docker, o en cualquier host de contenedores; el Dockerfile incluido expone el puerto 7860.
- Ejecución local con `uvicorn app:app --host 127.0.0.1 --port 7860` tras instalar `requirements.txt` y configurar `TINYFISH_API_KEY`.
- Requiere una cartera prepagada de TinyFish; el consumo depende de las llamadas a los cinco endpoints.
- Límites de protección incluidos: una prueba en vivo simultánea, tope diario `COSTPROOF_DAILY_RUNS` (8 por defecto), tope por IP `COSTPROOF_IP_RUNS_PER_HOUR` (8 por defecto), máximo 2 páginas de agente por ejecución y 3 proveedores por comparación.
- Latencia y throughput no disponibles; dependen de la latencia de las APIs de TinyFish y del número de páginas abiertas en el navegador remoto.

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| CostProof | Agente sobre APIs TinyFish | Precios oficiales con recibo visual y monitor diario | MIT | Hugging Face Spaces (Docker) |
| Alternativas de scraping de precios | Scripts o scrapers a medida | Extracción estática sin navegador real | Variable | Repositorios propios |
| Asistentes con búsqueda web genérica | LLM con tool calling | Respuestas sin verificación visual ni monitorización | Variable | APIs comerciales |

No se dispone de información sobre proyectos directamente comparables con el mismo conjunto de cinco endpoints y captura visual; la comparativa anterior es orientativa por categoría, no por rendimiento medido.

## Limitaciones y advertencias

- Los precios reflejan lo que las páginas públicas indicaban en el momento de la comprobación; impuestos, tarifas negociadas y condiciones solo anuales pueden alterar la cifra final.
- Algunas páginas exigen inicio de sesión o bloquean la automatización; en esos casos el resultado se marca como "TEXT ONLY" y se basa solo en el texto de la página.
- El agente solo reporta precios visibles en la página; excluye planes de venta cruzada de productos separados.
- La caché de 24 horas puede devolver un precio desactualizado si la página cambió dentro de esa ventana.
- Los horarios del monitor de TinyFish están en UTC, lo que puede desalinearse con la zona horaria del usuario.
- Dependencia total de la API de TinyFish y de una cartera prepagada; sin clave válida la aplicación no funciona.
- Sin datos publicados sobre sesgos, alucinación o cobertura idiomática del agente subyacente.
- El repositorio no contiene pesos ni modelo entrenado; no debe evaluarse como un LLM.
- Licencia MIT permite uso comercial, pero la clave de API y los costes de TinyFish corren por cuenta del operador.

## Enlaces

- Hugging Face: https://huggingface.co/yectorneg-costproof/costproof
- TinyFish (plataforma de APIs referenciada en la model card): no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
