# tablinum/MicroManager-Office-GGUF

## Resumen

MicroManager-Office-GGUF es un artefacto experimental publicado por el autor tablinum dentro del proyecto MicroManager (version 0.2.0rc3). No es un modelo de lenguaje generativo, sino un clasificador tabular de pesos muy reducidos (824 parametros segun los metadatos del Hub) empaquetado en un fichero `classifier.gguf` de formato propio, junto con un `Router.json` obligatorio. Su tarea es comparar el estado de un mismo pedido o registro a traves de cuatro aplicaciones de Office (Excel, Word, PowerPoint y Outlook) y proponer que copias deben corregirse cuando el estado deberia ser "Hold".

El modelo se distribuye como variante GGUF del modelo padre MicroManager-Office y esta pensado para ejecutarse en local dentro de un servidor MCP (Model Context Protocol), con soporte de LiteRT y ONNX en el ecosistema del proyecto. La relevancia es acotada: se trata de una previsualizacion experimental, con 61 descargas y sin likes en el momento de la consulta, orientada a automatizacion documental y verificacion de coherencia entre aplicaciones, no a generacion de texto ni a razonamiento general.

Los datos disponibles son escasos: la model card describe el escenario de prueba, el flujo de instalacion y mediciones de latencia, pero no publica arquitectura interna, datos de entrenamiento ni benchmarks estandar. Todo lo que no aparece en la informacion proporcionada se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador tabular; el autor indica que `classifier.gguf` es un tensor micromanager personalizado para su lector GGUF) |
| Parametros totales | 824 (metadatos del Hub para pesos completos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no hay plantilla de chat ni ventana de contexto; el modelo no es conversacional) |
| Tipos de cuantizacion | no disponible (se distribuye `classifier.gguf` y, en el arbol opcional de diapositivas, `slides.onnx`) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (formato propio, no compatible con llama.cpp); tambien ONNX y LiteRT en el ecosistema del proyecto |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La model card solo indica que `classifier.gguf` es un tensor micromanager personalizado escrito para el lector GGUF suministrado por el proyecto, que carece de plantilla de chat y de compatibilidad con llama.cpp. El pipeline declarado en el Hub es `tabular-classification`, y los tags incluyen `onnx`, `litert`, `model-context-protocol` y `local-inference`, lo que apunta a un clasificador pequeno integrado en un flujo de herramientas locales mas que a una red neuronal de gran escala.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO. La unica evidencia empirica publicada es un conjunto de prueba disenado: 16 combinaciones de estados Clear/Hold en las cuatro aplicaciones, repetidas seis veces, para un total de 96 pedidos, cada uno con una regla vigente que exige Hold. El autor advierte explicitamente que las proporciones de ese conjunto no estiman la frecuencia real de estos casos en un entorno de negocio. El MCP valida el hash del fichero de pesos antes de usarlo.

## Capacidades

- Clasificacion tabular de estados de un pedido o registro a traves de Excel, Word, PowerPoint y Outlook.
- Deteccion de copias incorrectas y propuesta de correccion: en el conjunto de prueba identifico las 192 copias incorrectas de 384 estados y dejo intactas las 192 correctas.
- Verificacion de la lista exacta de aplicaciones afectadas por cada propuesta.
- Revision de politicas mediante la herramienta `review_policy` del servidor MCP, con el parametro `pack` configurado a `Office`.
- Procesamiento por lotes: una llamada en lote para 96 pedidos frente a 96 llamadas individuales.
- Ejecucion completamente local y modo offline (`HF_HUB_OFFLINE=1` tras extraer el ZIP y apuntar `MICROMANAGER_HOME`).
- Arbol opcional de diapositivas con senales visuales (`MICROMANAGER_SUITE_SLIDES=1`, `slides.json` y opcionalmente `slides.onnx`).
- No soporta generacion de texto, razonamiento conversacional, codigo, matematicas, vision general, tool calling generico ni agentes multi-paso fuera del flujo MCP descrito.

## Casos de uso

- Conciliacion de estado de pedidos entre aplicaciones: el modelo compara el estado de un mismo pedido en Excel, Word, PowerPoint y Outlook y propone que copias deben pasar a Hold cuando la regla vigente lo exige. Es adecuado porque el conjunto de prueba cubre las 16 combinaciones posibles de Clear y Hold en las cuatro aplicaciones.
- Auditoria previa a cierre de pedidos: antes de liberar un pedido, el flujo MCP envia los cuatro estados a `review_policy` y obtiene la lista de aplicaciones a corregir, evitando discrepancias entre la hoja de calculo y los documentos de despacho.
- Revision por lotes de carteras de pedidos: con la ruta de batching, 96 pedidos se procesan en una sola llamada con una mediana de 7,95 ms frente a 187,92 ms en llamadas individuales, lo que permite revisar volumenes grandes en local.
- Integracion en clientes MCP y asistentes de escritorio: el modelo se instala como servidor MCP y se invoca desde clientes compatibles con `example.json` y el pack `Office`, sin salida a red.
- Verificacion de coherencia documental en entornos sin conectividad: extrayendo el ZIP, fijando `MICROMANAGER_HOME` y activando `HF_HUB_OFFLINE=1`, el clasificador funciona sin descargas ni llamadas a modelos remotos.
- Control de cambios en presentaciones: con el arbol opcional de diapositivas activado (`MICROMANAGER_SUITE_SLIDES=1`), se pueden medir cambios de diapositivas usando `slides.json` y, opcionalmente, `slides.onnx`, algo que las comprobaciones de ficheros no pueden aportar por si solas.
- Automatizacion de politicas internas de oficina: el comando `micromanager --policy-example Office` permite probar la revision de politicas de forma reproducible antes de integrarla en un flujo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas mediciones publicadas corresponden a un conjunto de prueba disenado por el autor y a tiempos de ejecucion local:

| Prueba | Resultado |
|---|---|
| Combinaciones de estado probadas | 16 combinaciones x 6 repeticiones = 96 pedidos |
| Estados evaluados | 384 (4 aplicaciones x 96 pedidos) |
| Copias incorrectas identificadas | 192 de 192 |
| Copias correctas dejadas sin cambios | 192 de 192 |
| Pedidos que requirieron al menos una correccion | 90 de 96 |
| Llamadas individuales (96 pedidos) | mediana de 187,92 ms |
| Llamada en lote (96 pedidos) | mediana de 7,95 ms (ratio 23,6x) |
| Coincidencia de decisiones entre individual y lote | total (decisiones, estados objetivo y aplicaciones afectadas) |

Las mediciones de latencia corresponden a llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16 y la ruta JSON en CPU. El cronometro incluye el manejo de peticion y respuesta, con comprobaciones de politica repetidas, pero excluye arranque, descargas de modelo, parseo de ficheros, llamadas a modelos de red y automatizacion de Office.

## Requisitos de hardware

- VRAM estimada: no disponible; con 824 parametros y un unico fichero `classifier.gguf`, el consumo es minimo y la ejecucion de referencia es en CPU (ruta JSON en CPU).
- GPU recomendadas: no disponible; no se documenta requisito de GPU. El proyecto menciona LiteRT y ONNX como formatos alternativos que el MCP selecciona segun el hardware disponible.
- Compatibilidad con GPU de consumo: no se documenta; la ejecucion medida se realizo en CPU sobre Windows ARM64.
- Opciones de despliegue: servidor MCP del proyecto MicroManager (wheel `micromanager_pptx-0.2.0rc3-py3-none-any.whl`), lanzable con `uvx --link-mode copy --from ...`; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 7,95 ms por lote de 96 pedidos y 187,92 ms para 96 llamadas individuales en el entorno de referencia; no se publica throughput por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores tabulares empaquetados como GGUF para automatizacion de Office via MCP). Como referencia interna del propio proyecto, existe el modelo padre MicroManager-Office, del que este repositorio es la variante GGUF:

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| MicroManager-Office-GGUF | 824 | no disponible | GGUF propio, ONNX, LiteRT | MIT | previsualizacion experimental (0.2.0rc3) |
| MicroManager-Office (padre) | no disponible | no disponible | no disponible | MIT | previsualizacion experimental; conserva resultados, graficos y ZIP de inicio |

## Limitaciones y advertencias

- Es una previsualizacion experimental (0.2.0rc3) y el propio autor la etiqueta como tal; no hay garantia de estabilidad de API ni de formato.
- `classifier.gguf` usa un formato de tensor personalizado para el lector GGUF del proyecto: no tiene plantilla de chat y no funciona con llama.cpp ni con otras herramientas GGUF estandar.
- Requiere el fichero `Router.json` junto al peso; el MCP valida el hash antes de usar el modelo.
- El conjunto de prueba es disenado y sus proporciones no estiman la frecuencia real de los casos en un entorno de negocio, segun advierte el autor.
- Los estados ausentes requieren inspeccion manual: para trabajar con datos propios hay que suministrar los cuatro estados a `review_policy`.
- Las comprobaciones de ficheros no aportan las senales visuales del arbol de diapositivas; para medir cambios de diapositivas hay que activar el arbol opcional con `MICROMANAGER_SUITE_SLIDES=1`.
- La release estable solo de PowerPoint no ofrece revision de politicas.
- Solo soporta ingles (`en`); no se documenta soporte multilingue.
- Las mediciones de latencia son especificas de Windows ARM64, Python 3.12.16 y la ruta JSON en CPU; no son extrapolables a otras plataformas.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez fuera del conjunto de prueba descrito.
- La licencia MIT permite uso comercial, pero el estado experimental y la dependencia de un lector GGUF propio son caveats relevantes para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-Office-GGUF
- Modelo padre: https://huggingface.co/tablinum/MicroManager-Office
- Descarga del ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/MicroManager-Office.zip?download=true
- Peso `classifier.gguf`: https://huggingface.co/tablinum/MicroManager-Office-GGUF/resolve/main/classifier.gguf?download=true
- `Router.json`: https://huggingface.co/tablinum/MicroManager-Office-GGUF/resolve/main/Router.json?download=true
- `example.json`: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/example.json
- Release del MCP (v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Wheel experimental: https://github.com/chadstthomas-svg/MicroManager/releases/download/v0.2.0rc3/micromanager_pptx-0.2.0rc3-py3-none-any.whl
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficos del proyecto: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones en bruto: https://huggingface.co/tablinum/MicroManager-Office/blob/main/Results.json
- Script de reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Configuracion de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- JSON de cliente y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
