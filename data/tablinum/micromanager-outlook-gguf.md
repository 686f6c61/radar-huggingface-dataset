# tablinum/MicroManager-Outlook-GGUF

## Resumen

MicroManager-Outlook-GGUF es un artefacto experimental publicado por el usuario tablinum dentro del proyecto MicroManager (versión 0.2.0rc3). No es un modelo de lenguaje generativo: es un clasificador tabular de pesos diminutos (824 parámetros según los metadatos del Hub) empaquetado en un fichero `classifier.gguf` de formato propietario, pensado para ser consumido por un servidor MCP (Model Context Protocol) que evalúa reglas de aprobación en flujos de correo de Outlook. El repositorio incluye además un `Router.json` obligatorio y remite a la model card padre, MicroManager-Outlook, donde se documentan los resultados completos.

El problema que aborda es concreto: determinar si una aprobación citada en un correo reenviado sigue siendo válida cuando existe una retirada posterior por parte de un revisor autorizado. El modelo clasifica evidencias de aprobación en cuatro escenarios (aprobación verificada vigente, solo cotización, aprobación seguida de retirada y aprobación no verificada) y decide entre proponer una acción ("Hold") o pausar para inspección. Es relevante ahora porque ilustra una tendencia incipiente: modelos de decisión minúsculos, empaquetados como artefactos de inferencia local y expuestos a agentes mediante MCP, en lugar de LLM generalistas.

La ficha describe un modelo de nicho, con muy poca tracción (69 descargas, 0 likes) y marcado explícitamente como experimental y de vista previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; tensor personalizado "micromanager" para el lector GGUF suministrado) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; consume evidencias etiquetadas por el llamante) |
| Tipos de cuantizacion | No disponible (el fichero GGUF es de formato propietario, no compatible con llama.cpp) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF personalizado (`classifier.gguf`) + `Router.json`; el repositorio padre distribuye también ONNX y LiteRT |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal convencional. El repositorio indica que `classifier.gguf` es un "tensor micromanager personalizado escrito para el lector GGUF suministrado", sin plantilla de chat ni compatibilidad con llama.cpp. El pipeline declarado en el Hub es `tabular-classification`, y el MCP valida el hash del fichero antes de usarlo. El proyecto padre menciona variantes en ONNX y LiteRT, lo que sugiere un clasificador compacto exportado a varios formatos de inferencia local.

No se publican datos sobre volumen de entrenamiento, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones de decodificación. El único dato empírico es un conjunto de test diseñado de 96 pedidos sintéticos, con 24 casos por escenario, en el que el modelo propone "Hold" solo para los 24 registros con aprobación verificada y deja 72 en inspección. El autor advierte explícitamente que las proporciones de ese conjunto no estiman la frecuencia real de estos casos en un negocio.

## Capacidades

- Clasificación de evidencias de aprobación en correos de Outlook en cuatro categorías: aprobación verificada vigente, solo cotización, aprobación seguida de retirada y aprobación no verificada.
- Decisión binaria asociada: proponer "Hold" o pausar para inspección ("Inspect").
- Integración mediante MCP: la herramienta `review_policy` acepta un `example.json` y el parámetro `pack` con valor `Outlook`.
- Procesamiento por lotes: 96 pedidos en una sola llamada con decisiones idénticas a las llamadas individuales.
- Herramienta auxiliar `inspect_office` para contar partes de correo, adjuntos y avisos de parser en ficheros EML locales.
- No dispone de generación de texto, razonamiento libre, código, matemáticas, visión, tool calling genérico ni modo de pensamiento. No es un modelo conversacional.

## Casos de uso

- Validación de aprobaciones en flujos de compras: el clasificador distingue una aprobación vigente y verificada de una simple cotización o de una aprobación ya retirada, evitando que una cita antigua en un correo reenviado se interprete como permiso actual.
- Automatización de revisiones de política en Outlook: integrado como servidor MCP, permite que un agente de oficina consulte `review_policy` con el paquete `Outlook` antes de ejecutar cualquier acción sobre un pedido.
- Procesamiento por lotes de colas de pedidos: con 96 casos resueltos en 5,24 ms frente a 186,99 ms en llamadas individuales (mediana en Windows ARM64, Python 3.12.16, ruta JSON CPU), es adecuado para revisiones masivas de bandejas.
- Auditoría previa de ficheros EML: `inspect_office` permite inventariar partes, adjuntos y avisos de parser de un correo local antes de decidir si se procesa.
- Filtro de seguridad en pipelines de automatización de oficina: al pausar 72 de 96 casos para inspección, actúa como capa de contención que deriva a revisión humana las evidencias ambiguas.
- Despliegue en entornos sin red: el ZIP de inicio y la variable `HF_HUB_OFFLINE=1` permiten ejecutar el modelo en local, útil en entornos con requisitos de confidencialidad sobre el correo corporativo.
- Evaluación comparativa de formatos de inferencia: al existir variantes ONNX, LiteRT y GGUF, el MCP selecciona el formato más rápido para el hardware disponible, lo que sirve para medir costes de inferencia local en clasificación tabular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos empíricos son los del conjunto de test diseñado y la medición de latencia:

| Escenario | Pedidos | Acción esperada |
|---|---:|---|
| Aprobación verificada vigente | 24 | Proponer Hold |
| Solo cotización | 24 | Inspeccionar |
| Aprobación seguida de retirada | 24 | Inspeccionar |
| Aprobación no verificada | 24 | Inspeccionar |

| Medición | Valor |
|---|---|
| 96 llamadas individuales (mediana) | 186,99 ms |
| Una llamada en lote (mediana) | 5,24 ms |
| Ratio | 35,7x |
| Entorno | Windows ARM64, Python 3.12.16, ruta JSON CPU, stdio local en caliente |

El autor aclara que el cronómetro excluye arranque, descargas de modelo, parseo de ficheros, llamadas de red y automatización de Office, y que el ratio compara dos formas de invocar el mismo servidor.

## Requisitos de hardware

- VRAM estimada: no disponible; con 824 parámetros el modelo cabe holgadamente en CPU y no requiere GPU.
- GPU recomendadas: no aplica; el rendimiento medido corresponde a la ruta JSON CPU.
- Cabe en cualquier GPU de consumo y en equipos sin GPU dedicada.
- Opciones de despliegue: servidor MCP de MicroManager (instalación vía wheel experimental de GitHub, `uvx --link-mode copy --from ... micromanager --policy-example Outlook`); el fichero GGUF no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 5,24 ms para un lote de 96 pedidos y 186,99 ms para 96 llamadas individuales en el entorno medido; no se publican cifras de throughput sostenido.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores tabulares empaquetados como artefactos MCP para automatización de Office). El propio autor remite a la model card padre, MicroManager-Outlook, como referencia del mismo proyecto en otros formatos (ONNX, LiteRT), no como alternativa independiente.

## Limitaciones y advertencias

- Modelo experimental y de vista previa (0.2.0rc3); el autor no garantiza estabilidad de API ni de formato.
- `classifier.gguf` es un tensor propietario: no funciona con llama.cpp ni con herramientas GGUF estándar, solo con el lector suministrado.
- El paquete no puede leer un buzón, autenticar remitentes ni decidir si el cuerpo de un mensaje constituye permiso; esas tareas quedan fuera de su alcance.
- Las evidencias las etiqueta el llamante, de modo que la calidad de la decisión depende por completo de esas etiquetas.
- El conjunto de test es sintético y diseñado (96 casos, 24 por escenario); sus proporciones no estiman la prevalencia real en producción.
- Solo soporta inglés.
- La versión estable solo de PowerPoint no incluye revisión de política; es necesario el wheel experimental.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí riesgo de clasificación errónea si las etiquetas de evidencia son incorrectas.
- Licencia MIT: permite uso comercial, pero al ser un artefacto experimental conviene validar el comportamiento antes de integrarlo en procesos con consecuencias económicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-Outlook-GGUF
- Model card padre: https://huggingface.co/tablinum/MicroManager-Outlook
- Pesos GGUF: https://huggingface.co/tablinum/MicroManager-Outlook-GGUF/resolve/main/classifier.gguf
- Router: https://huggingface.co/tablinum/MicroManager-Outlook-GGUF/resolve/main/Router.json
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/MicroManager-Outlook.zip
- Ejemplo de petición: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/example.json
- Resultados crudos: https://huggingface.co/tablinum/MicroManager-Outlook/blob/main/Results.json
- Release del MCP v0.2.0rc3: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Script de reproducción del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Configuración de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración de cliente JSON: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
