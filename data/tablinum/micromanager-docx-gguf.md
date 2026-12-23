# tablinum/MicroManager-DOCX-GGUF

## Resumen

MicroManager-DOCX-GGUF es la variante de runtime GGUF de MicroManager-DOCX, un clasificador tabular experimental desarrollado por Tablinum dentro del proyecto MicroManager (versión 0.2.0rc3). El modelo resuelve un problema muy concreto de automatización documental: determinar si un estado de despacho (por ejemplo, Hold o Clear) en un pedido es coherente con la regla de política vigente en la fecha del pedido, teniendo en cuenta revisiones aprobadas, borradores más recientes y aprobaciones conflictivas.

El repositorio sirve un único fichero de pesos, `classifier.gguf`, junto con `Router.json`, que el servidor MCP (Model Context Protocol) del proyecto valida por hash antes de usarlo. Los metadatos del Hub indican 824 parámetros de pesos completos, lo que lo sitúa en la categoría de micro-modelo orientado a clasificación, no a generación de texto. No tiene plantilla de chat ni compatibilidad con llama.cpp: es un tensor personalizado escrito para el lector GGUF propio del autor.

Su relevancia actual es acotada pero ilustrativa: muestra un patrón de despliegue local de clasificación determinista integrada en un flujo MCP para automatización de Office, con verificación de integridad de pesos y ejecución sin red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; tensor GGUF personalizado, sin arquitectura transformer documentada) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variante de runtime; el proyecto también distribuye ONNX y LiteRT) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`classifier.gguf`) y `Router.json` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del clasificador en la documentación disponible. La model card describe exclusivamente el formato de distribución: un tensor GGUF personalizado (`classifier.gguf`) pensado para el lector GGUF suministrado por el propio proyecto, acompañado de `Router.json`. El modelo padre MicroManager-DOCX distribuye además formatos ONNX y LiteRT, y el MCP selecciona automáticamente el formato más rápido que cumpla los requisitos del hardware.

Tampoco hay datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es el conjunto de evaluación: 96 pedidos generados sintéticamente repartidos en cuatro historiales de revisión (24 casos por escenario), todos partiendo de estado Clear y con la misma factura susceptible de pasar a Hold bajo la aprobación original. Los cuatro escenarios son: borrador más reciente, revisión aprobada más reciente, aprobaciones conflictivas en la misma revisión y pedido en la fecha límite exclusiva.

## Capacidades

- Clasificación tabular de coherencia entre estado de despacho y política vigente en la fecha del pedido.
- Distinción entre tres acciones esperadas: proponer cambio de estado, mantener el estado actual e inspeccionar manualmente.
- Gestión de revisiones de política: detecta que un borrador más reciente no sustituye a la política firmada hasta su aprobación.
- Detección de conflictos: marca como "Inspect" los casos con aprobaciones contradictorias en la misma revisión.
- Manejo de fechas límite exclusivas: marca como "Inspect" los pedidos realizados exactamente en la fecha de fin exclusiva.
- Integración con Model Context Protocol (MCP) mediante la herramienta `review_policy` con el parámetro `pack` fijado a DOCX.
- Inspección de documentos DOCX locales mediante `inspect_office`: cuenta inserciones y eliminaciones registradas, tablas y anclas de comentarios en el cuerpo del documento.
- Procesamiento por lotes: la misma tanda de 96 pedidos se resuelve en una única llamada batch.
- Ejecución completamente local y offline (con `HF_HUB_OFFLINE=1` y `MICROMANAGER_HOME` apuntando al directorio extraído).
- No dispone de generación de texto libre, tool calling genérico, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Auditoría de estados de despacho en pedidos: el modelo compara el estado actual de un pedido con la política firmada vigente en la fecha del pedido y decide si debe proponerse un cambio, mantenerse o escalarse a revisión humana. Es adecuado porque el problema está acotado a una regla de negocio verificable y el clasificador devuelve una de tres acciones discretas.
- Validación de revisiones de política antes de aplicarlas: cuando existe un borrador más reciente que cambiaría Hold por Clear, el modelo propone mantener la política anterior hasta que la nueva revisión esté aprobada, evitando que cambios no firmados alteren decisiones operativas.
- Detección de aprobaciones conflictivas: en flujos con varios aprobadores, el modelo marca como "Inspect" los pedidos cuya revisión acumula aprobaciones contradictorias, lo que permite enrutarlos a un revisor humano en lugar de aplicar una regla arbitraria.
- Control de fechas límite en contratos y políticas: los pedidos realizados exactamente en la fecha de fin exclusiva de una regla se clasifican como "Inspect", evitando errores de interpretación de intervalos temporales.
- Inspección de documentos Word con control de cambios: mediante `inspect_office`, el modelo cuenta inserciones y eliminaciones registradas, tablas y anclas de comentarios en un DOCX local, útil para verificar si un documento contiene cambios no revisados antes de aprobarlo.
- Procesamiento por lotes en pipelines internos: el modo batch reduce el coste de llamada de 169,99 ms (96 llamadas individuales) a 6,26 ms (una sola llamada) en llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16, lo que lo hace viable para revalidar periódicamente carteras completas de pedidos.
- Automatización de Office integrada en agentes MCP: el modelo se expone como herramienta `review_policy` dentro de un servidor MCP, de modo que un cliente compatible puede invocar la comprobación de política sin salir del flujo de trabajo del agente.

## Benchmarks y rendimiento

Los datos disponibles corresponden al conjunto de evaluación diseñado de 96 pedidos, no a benchmarks estándar (MMLU, HumanEval, GSM8K u otros). No se han publicado resultados de benchmarks en la información disponible.

| Escenario | Pedidos | Acción esperada |
|---|---:|---|
| Borrador más reciente | 24 | Proponer Hold bajo la aprobación anterior |
| Revisión aprobada más reciente | 24 | Mantener Clear |
| Aprobaciones conflictivas en la misma revisión | 24 | Inspeccionar |
| Pedido en la fecha de fin exclusiva | 24 | Inspeccionar |

Del total de 96 casos, 48 requirieron inspección humana y los otros 48 se repartieron a partes iguales entre mantener el estado actual y proponer un cambio. El autor advierte explícitamente de que las proporciones describen un conjunto de prueba diseñado y no estiman la frecuencia real de estos casos en un entorno de negocio.

Rendimiento de llamadas (mediana, llamadas stdio locales en caliente, Windows ARM64, Python 3.12.16, ruta JSON CPU):

| Modo | Tiempo mediano (96 pedidos) |
|---|---:|
| Llamadas individuales | 169,99 ms |
| Una única llamada batch | 6,26 ms |
| Ratio | 27,1× |

Las decisiones, estados objetivo y aplicaciones afectadas coincidieron entre ambos modos y no se produjo ninguna escritura. El cronómetro excluye arranque, descargas de modelo, parseo de ficheros, llamadas de red al modelo y automatización de Office.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 824 parámetros de pesos, el fichero de pesos es de tamaño mínimo y cabe en CPU sin GPU dedicada.
- GPU recomendadas: no disponible. El autor documenta ejecución en CPU (ruta JSON CPU) sobre Windows ARM64.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; no se especifican requisitos mínimos.
- Opciones de despliegue: servidor MCP del proyecto MicroManager (instalación mediante wheel experimental de GitHub, versión 0.2.0rc3, con `uvx`), ejecución offline con `MICROMANAGER_HOME` y `HF_HUB_OFFLINE=1`. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 6,26 ms para un lote de 96 pedidos y 169,99 ms para 96 llamadas individuales en llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores tabulares de política documental empaquetados como GGUF para MCP).

## Limitaciones y advertencias

- Modelo experimental en versión preview (0.2.0rc3); el autor lo etiqueta como "experimental" y no ofrece garantías de estabilidad.
- El fichero `classifier.gguf` es un tensor GGUF personalizado para el lector del propio proyecto: no tiene plantilla de chat ni es compatible con llama.cpp ni con el ecosistema GGUF estándar.
- El MCP valida el hash de los pesos antes de usarlos; cualquier sustitución del fichero invalida la ejecución.
- La versión estable del proyecto (solo PowerPoint) no incluye la revisión de políticas; es necesario instalar la release experimental 0.2.0rc3.
- Solo soporta inglés.
- Las métricas del conjunto de prueba (96 pedidos) provienen de datos generados sintéticamente y no estiman la prevalencia real de los escenarios en producción.
- El modelo clasifica coherencia de estados, pero no puede demostrar quién firmó una aprobación: un marcador de cambio en un DOCX no prueba la autoría de la firma. El autor recomienda verificar la revisión aprobada de forma independiente.
- Las mediciones de latencia excluyen arranque, descargas, parseo de ficheros, llamadas de red y automatización de Office, y dependen del hardware y del cliente.
- Licencia MIT: permite uso comercial con atribución y sin garantía, pero el estado experimental del proyecto desaconseja su uso en producción sin validación propia.
- Riesgo de alucinación: no aplica en el sentido habitual al no ser un modelo generativo, pero sí existe riesgo de clasificación errónea en casos límite no cubiertos por los cuatro escenarios evaluados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-DOCX-GGUF
- Modelo padre (MicroManager-DOCX): https://huggingface.co/tablinum/MicroManager-DOCX
- Pesos GGUF: https://huggingface.co/tablinum/MicroManager-DOCX-GGUF/resolve/main/classifier.gguf?download=true
- Router.json: https://huggingface.co/tablinum/MicroManager-DOCX-GGUF/resolve/main/Router.json?download=true
- Starter ZIP: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/MicroManager-DOCX.zip?download=true
- Ejemplo de petición: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/example.json?download=true
- Instalación del MCP (release v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/Results.json
- Script de reproducción del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Configuración de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración de cliente JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Peticiones de ejemplo: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
