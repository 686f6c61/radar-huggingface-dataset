# tablinum/MicroManager-XLSX

## Resumen

MicroManager-XLSX es un modelo experimental de clasificación tabular publicado por tablinum bajo el paraguas del proyecto MicroManager (versión 0.2.0rc1). No es un modelo de lenguaje generativo: es un clasificador de decisiones de política empresarial orientado a la automatización de hojas de cálculo XLSX, empaquetado junto con un servidor MCP (Model Context Protocol) para inferencia local. El caso de uso canónico que documenta el autor es decidir si una factura debe retenerse ("Hold") o mantenerse en estado "Clear" según reglas de umbral con precisión de céntimos.

El modelo se distribuye en un ZIP de apenas 10.670 bytes con un router de configuración (`Router.json`) y clasificadores opcionales en ONNX (FP32), LiteRT (CPU) y GGUF. Los metadatos del Hub indican 824 parámetros, lo que lo sitúa en la categoría de modelo microscópico pensado para ejecutarse en CPU sin GPU. Su relevancia radica en demostrar un patrón de integración entre modelos tabulares mínimos, servidores MCP y automatización de Office con verificación determinista de umbrales.

Es un preview experimental con 0 descargas y 0 likes en el momento de la consulta, orientado a desarrolladores que exploran agentes locales para ofimática más que a producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; se distribuye como ONNX, LiteRT/TFLite y GGUF) |
| Parámetros totales | 824 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantización | FP32 (ONNX); cuantización LiteRT no especificada; GGUF incluido sin detalle de niveles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite/LiteRT, GGUF, más `Router.json` de configuración |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del clasificador más allá de su naturaleza tabular y su empaquetado multiplataforma. El repositorio incluye un `Router.json` que define el perfil requerido, el vocabulario, las etiquetas de decisión y las entradas de guarda, lo que sugiere que la inferencia se enruta a través de ese fichero antes de invocar al clasificador. Los clasificadores opcionales (`classifier.onnx` en FP32 para ONNX Runtime y `classifier.tflite` para LiteRT en CPU) apuntan a un modelo pequeño de decisión, coherente con los 824 parámetros reportados.

No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO u otras). El autor sí documenta un conjunto de prueba diseñado de 96 pedidos sintéticos (32 por cada valor: 8.820,39; 8.820,40 y 8.820,41 dólares) para verificar la sensibilidad al céntimo en la frontera de la regla de retención. Los 64 pedidos por debajo o en el umbral generaron propuesta de Hold y los 32 por encima permanecieron Clear, sin modificar celdas de la hoja.

## Capacidades

- Clasificación tabular de decisiones de política sobre datos de hojas XLSX (Hold frente a Clear).
- Evaluación determinista de umbrales monetarios con precisión de céntimos enteros.
- Integración con servidores MCP mediante la herramienta `review_policy` y el parámetro `pack` configurado a `XLSX`.
- Inspección de libros XLSX locales con `inspect_office`: cuenta hojas ocultas, fórmulas y valores en caché ausentes.
- Ejecución local en CPU mediante LiteRT, ONNX Runtime o GGUF, sin dependencia de GPU.
- Modo offline con `HF_HUB_OFFLINE=1` y `MICROMANAGER_HOME` apuntando a un directorio extraído.
- Procesamiento por lotes: el autor reporta 6,82 ms para un lote de 96 pedidos frente a 161,61 ms en llamadas individuales (mediana, Windows ARM64, Python 3.12.16, ruta JSON CPU).
- No se documentan capacidades de generación de texto, razonamiento abierto, código, visión, audio ni tool calling genérico más allá de las herramientas MCP descritas.

## Casos de uso

- Revisión de facturas con umbral de retención: el modelo clasifica cada factura como Hold o Clear comparando el importe con un límite aprobado (por ejemplo, 8.820,40 dólares) y el retraso en días, proponiendo retención sin escribir en la hoja hasta revisión humana.
- Auditoría previa de libros XLSX: usar `inspect_office` para detectar hojas ocultas, fórmulas sin recalcular y valores en caché ausentes antes de aplicar cualquier política, evitando decisiones sobre datos incompletos.
- Automatización de flujos contables en local: desplegar el servidor MCP en una máquina sin GPU para revisar lotes de facturas manteniendo los datos dentro de la organización.
- Integración en pipelines de agentes ofimáticos: conectar el servidor MCP a un cliente compatible (Codex, ZCode u otros) para que un agente consulte decisiones de política antes de proponer cambios en documentos de Office.
- Procesamiento por lotes de alto volumen: aprovechar la ruta de batch (6,82 ms para 96 pedidos en el benchmark del autor) para revisiones masivas de facturas en cierres mensuales.
- Verificación de reglas sensibles al céntimo: escenarios donde un error de redondeo cambia la decisión, como límites regulatorios o aprobaciones de gasto con tolerancia cero.
- Pruebas de integración MCP: usar el paquete como referencia para validar clientes MCP y flujos de revisión de políticas antes de conectar modelos mayores.

## Benchmarks y rendimiento

El autor publica mediciones de un conjunto de prueba diseñado, no benchmarks estándar de la literatura (MMLU, HumanEval, GSM8K no aplican a un clasificador tabular).

| Escenario | Pedidos | Acción esperada | Resultado reportado |
|---|---:|---|---|
| Importe 8.820,39 USD | 32 | Proponer Hold | 32 propuestas de Hold |
| Importe 8.820,40 USD | 32 | Proponer Hold | 32 propuestas de Hold |
| Importe 8.820,41 USD | 32 | Mantener Clear | 32 Clear |

| Métrica | Valor |
|---|---|
| Mediana de 96 llamadas individuales | 161,61 ms |
| Mediana de 1 lote de 96 pedidos | 6,82 ms |
| Ratio lote frente a individual | 23,7× |
| Entorno de medición | Windows ARM64, Python 3.12.16, ruta JSON CPU, llamadas stdio en caliente |

El autor advierte que las proporciones del conjunto de prueba no estiman la frecuencia real de estos casos en un negocio, y que las mediciones excluyen arranque, descargas, parseo de ficheros, llamadas de red y automatización de Office.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 824 parámetros y el ZIP completo ocupa 10.670 bytes.
- GPU recomendadas: no aplica; el autor documenta ejecución en CPU (LiteRT CPU y ruta JSON CPU).
- Compatibilidad con GPU de consumo: innecesaria; el modelo cabe en cualquier CPU moderna.
- Opciones de despliegue: LiteRT/TFLite, ONNX Runtime, GGUF, servidor MCP local vía `uvx` con el wheel experimental de GitHub, y modo offline con `HF_HUB_OFFLINE=1`.
- Latencia y throughput: 6,82 ms para un lote de 96 pedidos y 161,61 ms para 96 llamadas individuales (mediana, Windows ARM64, Python 3.12.16).
- Almacenamiento: menos de 1 MB para el paquete completo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los clasificadores tabulares genéricos (XGBoost, LightGBM, regresiones logísticas) podrían cubrir tareas similares, pero no hay datos en la ficha para establecer una comparación cuantitativa con MicroManager-XLSX.

## Limitaciones y advertencias

- Modelo experimental en preview (0.2.0rc1): la API, el empaquetado y las herramientas MCP pueden cambiar sin aviso.
- No recalcula hojas XLSX: `inspect_office` solo inspecciona; los importes y fechas verificados deben suministrarse por separado.
- No escribe en las hojas: las propuestas de Hold se detienen en revisión; el modelo no aplica cambios por sí mismo.
- Sin datos públicos de entrenamiento, sesgos ni evaluación fuera del conjunto sintético del autor.
- Solo inglés (`en`) y orientado a reglas de negocio con importes en dólares; otros idiomas o monedas no están documentados.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo principal es la mala clasificación en fronteras no cubiertas por el conjunto de prueba.
- Licencia MIT: permite uso comercial, pero al ser un preview experimental conviene validar antes de producción.
- Las mediciones de rendimiento del autor proceden de un único entorno (Windows ARM64) y excluyen costes de arranque, parseo y automatización de Office.
- El wheel se distribuye desde GitHub como experimental, no desde PyPI; la release estable solo cubre PowerPoint y no incluye revisión de políticas.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-XLSX
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/MicroManager-XLSX.zip?download=true
- Checksums: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/SHA256SUMS
- Configuración: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/config.json
- Resultados: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/Results.json
- Ejemplo JSON: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/example.json
- Repositorio GitHub: https://github.com/chadstthomas-svg/MicroManager
- Release MCP: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc1
- Cookbook: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Script de benchmark: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc1/benchmarks/policy_cards.py
- Configuración Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Cliente JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
