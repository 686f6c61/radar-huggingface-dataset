# tablinum/MicroManager-DOCX

## Resumen

MicroManager-DOCX es un modelo experimental de clasificación tabular publicado por tablinum, orientado a la automatización de documentos de oficina (DOCX) y a la integración mediante Model Context Protocol (MCP). Se distribuye con metadatos de pipeline `tabular-classification`, licencia MIT y soporte en inglés, y se ofrece en formatos ligeros (LiteRT, TFLite, ONNX y GGUF) para inferencia local.

Su propósito declarado es auxiliar en la verificación de reglas de política sobre pedidos y revisiones documentales: comparar si un estado de despacho concuerda con la regla vigente en la fecha del pedido, gestionar revisiones aprobadas frente a borradores más recientes y señalar casos que requieren inspección humana (por ejemplo, aprobaciones contradictorias en la misma revisión o pedidos en la fecha límite exclusiva).

Es relevante porque ilustra una tendencia hacia modelos muy pequeños (los metadatos del Hub indican 824 parámetros de pesos) empaquetados como componentes de herramientas MCP para automatización local sin dependencia de la nube. La información pública disponible es escasa en cuanto a arquitectura interna y datos de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen formatos LiteRT, TFLite, ONNX y GGUF, sin detalle de niveles de cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT, TFLite, ONNX, GGUF (biblioteca declarada: litert) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. El pipeline declarado es `tabular-classification` y la librería asociada es `litert`, lo que sugiere un modelo compacto pensado para ejecución local en CPU y para ser empaquetado dentro de un servidor MCP. No hay datos sobre tipo de red (transformer, árboles, modelo lineal u otro), número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La documentación sí describe el entorno de evaluación: un conjunto sintético de 96 pedidos generados y repartidos en cuatro historias de revisión (24 pedidos por escenario). Los escenarios cubren borrador más reciente que propone Hold bajo una aprobación anterior, revisión aprobada más reciente que mantiene Clear, aprobaciones contradictorias en la misma revisión y pedidos en la fecha límite exclusiva. El autor advierte explícitamente que las proporciones de ese conjunto de prueba no estiman la frecuencia real de esos casos en un entorno de negocio.

## Capacidades

- Clasificación tabular orientada a la verificación de reglas de política sobre pedidos y revisiones documentales.
- Revisión de políticas mediante la herramienta `review_policy` del servidor MCP, con el paquete `DOCX`.
- Inspección de documentos DOCX locales mediante `inspect_office`: recuento de inserciones y eliminaciones registradas, tablas y anclas de comentarios en el cuerpo del documento.
- Soporte de procesamiento por lotes: en la medición publicada, 96 llamadas individuales tardaron 419,5 ms frente a 15,6 ms en un único lote, con las 96 decisiones coincidentes.
- Integración con clientes MCP y ejecución local en CPU (servidores locales en caliente).
- Funcionamiento offline: extracción del ZIP, variable `MICROMANAGER_HOME` y `HF_HUB_OFFLINE=1`.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión ni audio.

## Casos de uso

- Verificación de políticas de despacho: el modelo compara el estado de un pedido con la regla vigente en la fecha del pedido y propone mantener, cambiar o inspeccionar. Es adecuado porque el flujo está diseñado para devolver una de tres acciones acotadas sobre datos estructurados.
- Auditoría de revisiones documentales en DOCX: mediante `inspect_office` se cuentan inserciones, eliminaciones, tablas y anclas de comentarios para localizar evidencia de cambios; el autor advierte que una marca de cambio no prueba por sí sola quién la firmó.
- Automatización de oficina integrada en MCP: el servidor expone herramientas que un cliente MCP puede invocar para revisar políticas y documentos sin salir del entorno local.
- Procesamiento por lotes de pedidos: en escenarios de alto volumen, el envío en un único lote reduce el tiempo de 169,99 ms (mediana de llamadas individuales) a 6,26 ms (mediana por lote) en las mediciones publicadas, lo que lo hace apto para comprobaciones masivas.
- Detección de casos que requieren intervención humana: el modelo señala como "Inspect" las aprobaciones contradictorias en la misma revisión y los pedidos en la fecha límite exclusiva, lo que permite derivar solo esos casos a revisión manual.
- Despliegue en entornos sin conectividad: al soportar modo offline con pesos locales y formatos ligeros, puede ejecutarse en estaciones de trabajo o servidores internos sin acceso a Internet.
- Evaluación comparativa de latencia en pipelines MCP: los scripts de benchmark publicados permiten reproducir la comparación entre llamadas individuales y por lotes para dimensionar integraciones.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones de latencia y acierto sobre un conjunto sintético de 96 pedidos, no a benchmarks académicos estándar.

| Metrica | Resultado |
|---|---|
| Decisiones correctas (96 pedidos, lote) | 96 de 96 |
| Llamadas individuales (96 llamadas) | 419,5 ms |
| Lote único (96 pedidos) | 15,6 ms |
| Mediana de 96 llamadas individuales | 169,99 ms |
| Mediana de un lote de 96 pedidos | 6,26 ms |
| Ahorro en llamadas MCP | 95 llamadas |

Distribución del conjunto de prueba por escenario:

| Escenario | Pedidos | Accion esperada |
|---|---:|---|
| Borrador mas reciente | 24 | Proponer Hold bajo la aprobacion anterior |
| Revision aprobada mas reciente | 24 | Mantener Clear |
| Aprobaciones contradictorias en la misma revision | 24 | Inspeccionar |
| Pedido en la fecha limite exclusiva | 24 | Inspeccionar |

El autor indica que estas cifras cubren solo comprobaciones locales y que el uso de tokens del modelo y el tiempo de extremo a extremo de la aplicación quedaron fuera de la medición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 824 parámetros de pesos según los metadatos del Hub, la huella debería ser mínima, pero no se publican cifras.
- GPU recomendadas: no disponible; las mediciones publicadas se realizaron en servidores locales en caliente sobre CPU (Windows ARM64, Python 3.12.16).
- Cabe en GPU de consumo: previsiblemente sí por el tamaño declarado, aunque no se documenta ninguna prueba con GPU concreta.
- Opciones de despliegue: servidor MCP de MicroManager (v0.2.0rc3), ejecución vía `uvx` con la wheel experimental de GitHub, y formatos LiteRT, TFLite, ONNX y GGUF para inferencia local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 419,5 ms para 96 llamadas individuales y 15,6 ms en un lote en la grabación publicada; medianas de 169,99 ms y 6,26 ms respectivamente en la comparación por lotes.

## Comparativa con modelos similares

No disponible. La documentación no incluye comparaciones con otros modelos de clasificación tabular ni con alternativas de automatización documental, y no se identifican en la información proporcionada modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Modelo marcado como experimental (preview de MicroManager 0.2.0rc3); la versión estable solo para PowerPoint no ofrece revisión de políticas.
- El conjunto de evaluación es sintético y diseñado; sus proporciones no estiman la frecuencia real de los casos en un negocio.
- Las mediciones de rendimiento cubren solo comprobaciones locales: no incluyen el uso de tokens del modelo ni el tiempo de extremo a extremo de la aplicación.
- Una marca de cambio en un DOCX no prueba quién firmó: la revisión aprobada debe verificarse de forma independiente.
- Soporte de idioma limitado al inglés.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al tratarse de un modelo de 824 parámetros y experimental debe validarse antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero no se especifican garantías ni condiciones adicionales en la información disponible.
- La instalación requiere la wheel experimental de GitHub y, para uso offline, extraer el ZIP y configurar `MICROMANAGER_HOME` y `HF_HUB_OFFLINE=1`.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-DOCX
- Descarga del ZIP de inicio: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/MicroManager-DOCX.zip?download=true
- Instalación del MCP (release v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de oficina: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas de oficina: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Grabaciones y resultados: https://chadstthomas-svg.github.io/MicroManager/watch.html#DOCX
- Vídeo de la grabación: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/recordings/DOCX.mp4
- Mediciones de la grabación: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/recordings/DOCX.json
- Todas las grabaciones: https://chadstthomas-svg.github.io/MicroManager/watch.html
- Reproducción de la comparativa: https://github.com/chadstthomas-svg/MicroManager/tree/main/benchmarks/recordings
- Mediciones en bruto: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/Results.json
- Reproducción del test de políticas: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Gráfica estática de decisiones: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/decision-still.webp
- Ejemplo de petición: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/example.json
- Configuración de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración JSON de cliente y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Ejemplos de peticiones: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
