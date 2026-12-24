# sangdinhhuy/chungchoida

## Resumen

`sangdinhhuy/chungchoida` es un repositorio de Hugging Face creado el 24 de diciembre de 2026 cuyo contenido publicado no es un modelo de lenguaje, sino la documentación de un proyecto de software llamado **newsbot**: un sistema de seguimiento de noticias financieras que utiliza la API de Gemini como backend de agentes para clasificar, resumir, verificar y analizar noticias del mercado de valores vietnamita, con envío de alertas vía Messenger y un panel de control web con gráficos de cotización.

El repositorio no declara pipeline, licencia, idiomas ni tamaño de pesos (el tamaño del repo es de 0,0 GB), por lo que no hay artefactos de modelo que evaluar: no existen parámetros, contexto ni cuantizaciones publicadas. La información disponible describe únicamente una arquitectura de orquestación por código con siete agentes (A1–A7) sobre modelos Gemini de terceros, no un modelo entrenado o publicado por el autor.

Su relevancia es, por tanto, documental: sirve como ejemplo de diseño de un pipeline multi-agente con presupuestos de llamadas, trazabilidad en base de datos (`agent_runs`, `agent_tasks`) y mecanismos de reserva (fallback) cuando el proveedor de LLM falla. Para desarrolladores e investigadores que buscan un modelo descargable, este repositorio no aporta pesos ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo; la model card describe un sistema de orquestación de agentes sobre la API de Gemini) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamaño del repositorio: 0,0 GB) |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento, dataset, número de tokens ni técnicas de ajuste (RLHF, DPO). La model card describe en su lugar la arquitectura del sistema `newsbot`, que no es un modelo sino una aplicación: un pipeline que parte de fuentes RSS, sitemap y HTML, aplica controles de `robots.txt`, ETag, límites por dominio y frecuencia adaptativa, deduplica URLs mediante normalización y SHA-256, extrae contenido con trafilatura o selectores CSS y aplica SimHash.

Sobre ese flujo, un orquestador escrito en código invoca agentes basados en modelos Gemini: A1 (clasificación con Flash-Lite en todos los artículos), A2 (resumen con Flash si la puntuación es ≥ 3 o coincide con la watchlist), A3 (verificación con código y Flash-Lite, con una reescritura máxima y envío de solo título y enlace si sigue fallando), A4 (agrupación de eventos con Flash-Lite tras generar embeddings con `gemini-embedding-2` para formar clústeres candidatos), A5 (análisis profundo para puntuaciones 4–5), A6 (conversación en Messenger) y A7 (mantenimiento de fuentes, sujeto a aprobación). Los agentes no se llaman entre sí ni envían mensajes por iniciativa propia: toda transición pasa por el orquestador.

El diseño impone un presupuesto de llamadas por artículo (por defecto 6: A1 + A2 + A3 + A4 + una reescritura de A2 + A3), plazos y planes de reserva por agente (por ejemplo, A1 falla y se aplican reglas de palabras clave; A2 falla y se envía título y entradilla). A1–A5 no tienen permiso de llamada a funciones; solo A6 dispone de una lista blanca limitada a los ajustes del propio usuario. Cada invocación se registra en `agent_runs` con modelo, tokens, coste, duración y estado (`ok`, `timeout`, `error`, `rejected`, `skipped`), y el ciclo de vida de cada artículo se modela con estados (`new`, `extracting`, `extracted`, `analyzing`, `analyzed`, `dispatching`, `dispatched`, `merged`, `duplicate`, `skipped`, `error`). Las tareas atascadas más de 10 minutos vuelven a la cola.

## Capacidades

- Orquestación multi-agente con siete agentes diferenciados (clasificación, resumen, verificación, agrupación de eventos, análisis profundo, conversación y mantenimiento de fuentes).
- Clasificación de noticias financieras con puntuación de relevancia y coincidencia con una watchlist.
- Resumen y verificación con reescritura limitada a un intento y degradación controlada a título más enlace.
- Agrupación de noticias en eventos mediante embeddings (`gemini-embedding-2`) y clústeres candidatos.
- Envío de alertas por Messenger con botones de respuesta rápida y aviso previo al cierre de la ventana de 24 horas, además de canal de reserva.
- Reglas de envío: inmediato, lote de 15 minutos, digest, horas de silencio, pausa y límite por hora.
- Panel web con cotizaciones (VNINDEX, VN30, HNX, UPCoM), gráficos de velas y Heikin Ashi, indicadores técnicos (SMA/EMA/SMMA, Bollinger, Ichimoku, SuperTrend, volumen, RSI, MACD, Stochastic), alertas de precio y herramientas de dibujo.
- Módulos de cartera, simulador de préstamos y depósitos, mapas de calor por sector, mapa técnico y widget de gráfico exportable a PNG.
- Uso de la Batch API para el digest con un descuento declarado del 50 %.
- Modo `DRY_RUN` sin envíos reales y funcionamiento degradado sin `GEMINI_API_KEY` (todo el flujo cae a reglas de reserva).

## Casos de uso

- Seguimiento de noticias financieras en tiempo real: el orquestador escanea fuentes RSS, sitemap y HTML con control de `robots.txt` y ETag, y solo escala a los agentes de resumen y verificación los artículos que superan el umbral de puntuación o coinciden con la watchlist, lo que reduce el coste por artículo.
- Alertas de mercado en mensajería: el módulo de reglas decide entre envío inmediato, lote de 15 minutos o digest, respeta horas de silencio y límites por hora, y usa Messenger con canal de reserva; es adecuado para equipos que necesitan avisos sin construir su propio sistema de notificaciones.
- Verificación de titulares antes de difundir: A3 comprueba el resumen contra la fuente y permite una única reescritura; si el fallo persiste, el sistema rebaja la salida a título y enlace, lo que evita publicar contenido no verificado.
- Panel de análisis técnico para operadores: el dashboard ofrece gráficos de 1 minuto a mensual, indicadores configurables con persistencia de parámetros y colores, y detección de señales (cruce dorado, MACD al alza, ruptura de máximo de 20 sesiones, proximidad a máximo de 52 semanas, sobreventa).
- Agrupación de eventos noticiosos: los embeddings y el agente A4 agrupan artículos sobre el mismo hecho para evitar duplicados en el feed y consolidar el contexto antes de generar el análisis profundo.
- Control de costes y observabilidad de agentes: la tabla `agent_runs` registra modelo, tokens, coste, latencia y estado por invocación, lo que permite auditar el gasto y detectar agentes que fallan o agotan plazos.
- Automatización de mantenimiento de fuentes: A7 propone selectores de extracción nuevos o corregidos que quedan pendientes de aprobación manual en la pantalla de sistema, lo que limita el riesgo de cambios automáticos en la extracción.
- Simulación financiera personal: los módulos de préstamos y depósitos calculan anualidades o amortización de capital constante con carencia y calendarios de pago, útiles como utilidad complementaria dentro del mismo panel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica pesos y el sistema depende de la API de Gemini, por lo que la inferencia se ejecuta en servidores del proveedor.
- GPU recomendadas: no disponible; no se requiere GPU local para el flujo descrito, solo conectividad con la API.
- Ejecución en GPU de consumo: no aplica al no haber artefactos de modelo descargables.
- Opciones de despliegue del sistema: ejecución local con `uv sync` y SQLite, y despliegue tras Caddy con el panel en `http://localhost:8000/app/` o `https://<DOMAIN>/app/`; el proyecto expone una API en el puerto 8000 y workers para el resto de procesos.
- Latencia y throughput: no disponible; la model card no publica métricas de latencia ni de caudal.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje, por lo que no existe una comparación válida con modelos de la misma categoría en cuanto a parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no publica pesos, pipeline, licencia ni idiomas: no es utilizable como modelo descargable y su licencia de uso no está definida.
- El sistema depende íntegramente de la API de Gemini y de `GEMINI_API_KEY`; sin clave, todas las funciones de los agentes se degradan a reglas de reserva basadas en palabras clave.
- La model card recomienda el plan de pago del proveedor para producción, pero no detalla límites de cuota ni costes reales por artículo.
- A1–A5 no tienen permiso de llamada a funciones y solo A6 dispone de una lista blanca restringida a los ajustes del propio usuario; cualquier ampliación de esa superficie requiere revisión del diseño.
- El presupuesto de 6 llamadas por artículo y los planes de reserva pueden producir salidas degradadas (solo título y entradilla) cuando hay errores o tiempos de espera agotados.
- Los artículos y tareas atascados se devuelven a la cola tras 10 minutos, lo que puede generar reprocesamiento y coste adicional si un agente falla de forma persistente.
- Los datos financieros mostrados (cotizaciones, indicadores, cartera) son informativos: la cartera no calcula comisiones ni impuestos, y el propio proyecto no declara validación regulatoria de las recomendaciones técnicas.
- La interfaz y la documentación están en vietnamita; no se declara soporte multiidioma para la interfaz ni para las salidas de los agentes.
- Riesgo de alucinación en resúmenes y análisis: el diseño lo mitiga con A3 y una única reescritura, pero no lo elimina; las salidas no verificadas se reducen a título y enlace.
- El widget de gráfico no puede incrustarse en webs de terceros porque la API del panel no es pública.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangdinhhuy/chungchoida
- Documento de diseño citado en la model card: `tai_lieu/He_thong_theo_doi_tin_tuc.md` (ruta relativa dentro del repositorio, versión 1.4)
- Otros enlaces (papers, blogs, demos, repos de código): no disponible en la información proporcionada.
