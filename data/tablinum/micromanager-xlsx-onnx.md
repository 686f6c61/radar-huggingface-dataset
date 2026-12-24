# tablinum/MicroManager-XLSX-ONNX

## Resumen

MicroManager-XLSX-ONNX es un clasificador tabular en formato ONNX desarrollado por Tablinum dentro del proyecto MicroManager, en su versión experimental 0.2.0rc3. Se presenta como la variante ONNX Runtime de MicroManager-XLSX: en lugar de redistribuir los pesos del modelo padre, el repositorio sirve un unico fichero `classifier.onnx` junto con `Router.json`, que actuan como motor de decision para políticas de revision de facturas y hojas de calculo XLSX.

El objetivo declarado es evaluar reglas de negocio con precision exacta en céntimos: por ejemplo, decidir si una factura que llega con retraso debe proponerse para retencion ("Hold") o mantenerse en estado limpio ("Clear") segun un limite de 8.820,40 dolares, donde un céntimo de diferencia cambia el resultado. El modelo se invoca a traves de un servidor MCP (Model Context Protocol) local que solo lo ejecuta cuando reproduce las respuestas de referencia y supera a la consulta directa local.

El repositorio es muy reciente (creado el 18 de diciembre de 2026) y su tamano es practicamente nulo, por lo que debe tratarse como un prototipo experimental con fines concretos de automatizacion ofimatica, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se infiere un clasificador tabular propio; no se describe en detalle) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el modelo clasifica registros tabulares, no texto libre) |
| Tipos de cuantizacion | No disponible; el repositorio sirve un unico `classifier.onnx` y no lista variantes cuantizadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`); el autor etiqueta tambien `gguf` y `litert` como formatos relacionados en el ecosistema MicroManager, pero esta variante concreta distribuye ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del clasificador ni los datos de entrenamiento mas alla del set sintetico de evaluacion. Se sabe que la libreria declarada es `litert`, que el pipeline es `tabular-classification` y que la variante ONNX de este repositorio se ejecuta con ONNX Runtime (CPU o DirectML) y sirve junto a un `Router.json` que decide en tiempo de ejecucion si el modelo rinde mejor que una consulta directa. El modelo padre, MicroManager-XLSX, es el que concentra los resultados completos, graficos y el ZIP de arranque.

No hay datos de RLHF, DPO ni preentrenamiento multimodal publicados. La unica informacion de entrenamiento y validacion visible es el conjunto sintetico de 96 pedidos (32 en 8.820,39, 32 en 8.820,40 y 32 en 8.820,41) con importes en céntimos enteros, donde las 64 ordenes que superan el umbral de retencion quedan en "Propose Hold" y las 32 superiores al tope se mantienen en "Clear". Este diseno sugiere un entrenamiento con features numericas exactas y reglas booleanas sobre umbrales, aunque la metodologia concreta no se detalla.

## Capacidades

- Clasificacion tabular de ordenes y facturas segun reglas de negocio con tolerancia exacta al céntimo.
- Decision booleana ("Hold" / "Clear") condicionada a umbrales de importe y dias de retraso.
- Integracion con servidores MCP locales para revision de políticas ofimaticas (`review_policy`).
- Herramientas de inspeccion de libros XLSX (`inspect_office`) para contar hojas ocultas, formulas y valores en cache ausentes; el modelo no recalcula hojas.
- Ejecucion en lote de multiples solicitudes a traves del MCP, con decisiones identicas a las llamadas individuales.
- Enrutado por formatos: el MCP elige el formato que mejor se ajusta al hardware (ONNX, LiteRT, GGUF) entre los disponibles del ecosistema.
- Soporte de inferencia offline con `HF_HUB_OFFLINE=1` una vez extraido el ZIP.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling generico ni agentes multi-paso.

## Casos de uso

- Revision automatica de facturas con reglas de retencion por importe y retraso: el modelo clasifica cada factura comparando el importe exacto en céntimos contra el limite aprobado, integrandose en el flujo de aprobacion previo al pago para proponer "Hold" o "Clear".
- Validacion de políticas de cuentas a pagar con sensibilidad a un céntimo: util en escenarios donde un importe justo por debajo del tope debe pasar y uno un céntimo por encima debe bloquearse, como muestra el set de 96 pedidos del autor.
- Integracion en servidores MCP para asistentes ofimaticos: el modelo queda expuesto como herramienta `review_policy` que un cliente MCP invoca para revisar paquetes de multas o facturas antes de escribir en Excel.
- Auditoria previa de libros XLSX: combinado con `inspect_office`, permite revisar hojas ocultas, formulas y caches incompletas antes de ejecutar cualquier accion sobre el fichero, evitando cambios no verificados.
- Procesamiento por lotes de revisiones: para conjuntos de decenas o cientos de ordenes, una sola llamada batch reduce el tiempo de 161,61 ms a 6,82 ms (mediana, 23,7x) en llamadas locales en caliente, lo que lo hace viable en pipelines periodicos de control de pagos.
- Simulacion de escenarios regulatorios o de control interno: dado que las decisiones no escriben en celdas y se limitan a proponer, encaja en pruebas de politicas de retencion y auditorias antes de activar reglas de negocio en produccion.
- Despliegue en entornos con restricciones de red o en maquinas modestas: al ejecutarse con ONNX Runtime sobre CPU o DirectML y soportar modo offline, puede correr en portatiles Windows ARM64 sin GPU dedicada.

## Benchmarks y rendimiento

La informacion disponible no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor solo publica metricas específicas del caso de uso:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Decisiones correctas sobre el set sintetico | 64 "Propose Hold" y 32 "Clear" sobre 96 ordenes | 3 valores (8.820,39 / 8.820,40 / 8.820,41), 32 ordenes por valor, importes en céntimos enteros |
| Escrituras no autorizadas | 0 cambios de celda | Todas las propuestas se detienen en revision |
| Latencia media de 96 llamadas individuales | 161,61 ms | Windows ARM64, Python 3.12.16, ruta CPU JSON, llamadas locales en caliente |
| Latencia de una llamada batch de 96 ordenes | 6,82 ms | Mismas condiciones |
| Speedup del batch frente a llamadas individuales | 23,7x | 6 pares de mediciones alternadas |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo se ejecuta en CPU o DirectML; el tamano de `classifier.onnx` no se explicita, pero el repositorio pesa 0,0 GB, lo que sugiere un clasificador pequeno).
- GPU recomendadas: no aplica; el autor ejecuta sobre CPU y ONNX Runtime con DirectML en Windows ARM64.
- Cabe en GPU consumer: si; probablemente tambien en CPUs modestas, dada la naturaleza tabular del clasificador.
- Opciones de despliegue: ONNX Runtime (CPU o DirectML), servidor MCP del proyecto MicroManager y, segun la documentacion del autor, alternativas GGUF y LiteRT para otros formatos del ecosistema.
- Latencia y throughput estimados: 161,61 ms para 96 llamadas individuales frente a 6,82 ms en una llamada batch en las condiciones medidas; no hay datos publicados para otros hardware, modelos de mayor tamano ni GPUs dedicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables directamente en la informacion proporcionada. Las alternativas mas cercanas serian clasificadores tabulares genericos o reglas programadas, pero el autor no publica comparativa contra ellos. A efectos de referencia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroManager-XLSX-ONNX | No disponible | No disponible | 100% de decisiones esperadas en su set sintetico de 96 ordenes | MIT | Hugging Face (`tablinum/MicroManager-XLSX-ONNX`) |
| MicroManager-XLSX (variante padre) | No disponible | No disponible | Resultados completos publicados por el autor | MIT | Hugging Face (`tablinum/MicroManager-XLSX`) |
| Clasificadores tabulares genericos | Varía | No aplica | No comparable | Varía | Varía |

## Limitaciones y advertencias

- Modelo experimental (preview 0.2.0rc3): la API, el MCP y los formatos pueden cambiar sin previo aviso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Solo soporta ingles (`en`) segun la metadata del repositorio.
- Las proporciones del set de evaluacion (64 Hold / 32 Clear) provienen de un diseno sintetico deliberado y no estiman la frecuencia real de esos casos en un negocio.
- El modelo no recalcula hojas de calculo XLSX: requiere importes y fechas verificadas externamente.
- Depende del servidor MCP y de la logica de enrutado del ecosistema MicroManager para funcionar; no es un modelo autonomo de proposito general.
- Las mediciones de latencia se obtuvieron en Windows ARM64 con la ruta CPU JSON y excluyen arranque, descargas, parseo de ficheros, llamadas de red y automatizacion de Office, por lo que pueden variar en otros entornos.
- La distribucion del proyecto se hace a traves de un wheel experimental de GitHub y de un ZIP de arranque descargado desde Hugging Face, lo que introduce dependencias de cadena de suministro no auditadas.
- Licencia MIT: permite uso comercial sin restricciones, pero al ser un proyecto experimental conviene validar su comportamiento contra el caso de negocio antes de adoptarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tablinum/MicroManager-XLSX-ONNX
- Modelo padre (variante con resultados completos): https://huggingface.co/tablinum/MicroManager-XLSX
- Descarga del ZIP de arranque: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/MicroManager-XLSX.zip?download=true
- Peso `classifier.onnx`: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/classifier.onnx?download=true
- `Router.json`: https://huggingface.co/tablinum/MicroManager-XLSX-ONNX/resolve/main/Router.json?download=true
- `example.json`: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/example.json?download=true
- Mediciones crudas: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/Results.json
- Repositorio GitHub del proyecto: https://github.com/chadstthomas-svg/MicroManager
- Release MCP v0.2.0rc3: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Documentacion / cookbook: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficos de decisiones: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Script de benchmark `policy_cards.py`: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Configuracion Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion cliente JSON: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Grafico de decisiones (imagen): https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/decision-still.webp
- Grafico de batching (imagen): https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/batch-still.webp
