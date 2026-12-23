# tablinum/MicroManager-XLSX-GGUF

## Resumen

MicroManager-XLSX-GGUF es la variante en formato GGUF de MicroManager-XLSX, un modelo experimental de clasificación tabular desarrollado por Tablinum dentro de su proyecto MicroManager (versión 0.2.0rc3). Su propósito es muy acotado: evaluar reglas de negocio sobre hojas de cálculo XLSX, como decidir si una factura debe retenerse ("Hold") o mantenerse como "Clear" en función de importes y retrasos, con precisión de un céntimo.

El modelo se sirve como un único archivo de pesos `classifier.gguf` acompañado de un `Router.json` obligatorio. No es un modelo de lenguaje generativo: no tiene plantilla de chat ni compatibilidad con llama.cpp. El tensor GGUF es un formato personalizado pensado para el lector GGUF propio del proyecto, y el servidor MCP de MicroManager valida su hash antes de usarlo.

Con 824 parámetros en los metadatos del Hub, el modelo está diseñado para inferencia local y automatización de oficina vía Model Context Protocol (MCP). Su relevancia actual es acotada pero interesante: demuestra un patrón de modelos diminutos, verificables y orientados a decisiones binarias auditables dentro de flujos de automatización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; tensor GGUF personalizado del proyecto micromanager) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | No disponible (formato GGUF personalizado; no compatible con cuantizaciones estándar de llama.cpp) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tensor personalizado `classifier.gguf`) + `Router.json` obligatorio |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del clasificador. Se trata de un modelo de clasificación tabular con 824 parámetros, empaquetado como tensor GGUF personalizado que solo puede leer el lector GGUF suministrado por el proyecto MicroManager. No es un transformer generativo ni un modelo de lenguaje: no dispone de plantilla de chat ni de mecanismo de atención sobre texto libre.

El entrenamiento se apoya en conjuntos sintéticos diseñados para probar reglas de política con precisión de céntimos. El ejemplo publicado usa 96 pedidos sintéticos (32 por cada valor: 8.820,39; 8.820,40 y 8.820,41 dólares) con umbral de retención en 8.820,40 tras más de dos días de retraso. El modelo debe proponer "Hold" para los dos primeros valores y mantener "Clear" para el tercero. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Clasificación binaria de decisiones de política sobre datos tabulares de hojas de cálculo (por ejemplo, Hold frente a Clear).
- Evaluación de reglas con precisión de céntimos (comparaciones exactas en enteros de céntimos).
- Integración con Model Context Protocol (MCP) mediante las herramientas `review_policy` e `inspect_office`.
- Procesamiento por lotes: el servidor MCP acepta un lote de solicitudes en una sola llamada.
- Inspección de libros XLSX locales para contar hojas ocultas, fórmulas y valores en caché ausentes (sin recálculo de fórmulas).
- No soporta generación de texto, razonamiento abierto, código, matemáticas generales, visión, audio ni tool calling genérico fuera del protocolo MCP del proyecto.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- **Revisión de políticas de retención de facturas**: el modelo evalúa cada factura contra un umbral económico y un retraso, proponiendo Hold o Clear con exactitud de céntimos. Es adecuado porque las reglas son deterministas y el modelo está entrenado específicamente para esos límites.
- **Automatización de oficina vía MCP**: integrado en un cliente MCP, el modelo responde a `review_policy` con el paquete `XLSX`, permitiendo que agentes externos consulten decisiones sin salir del entorno local.
- **Procesamiento por lotes de pedidos**: el servidor MCP admite enviar los 96 pedidos en una sola llamada (mediana de 6,82 ms frente a 161,61 ms en llamadas individuales), lo que lo hace apto para revisiones masivas de fin de mes.
- **Auditoría previa a escritura en hojas de cálculo**: las propuestas del modelo se detienen en revisión y no modifican celdas, lo que permite usarlo como paso de verificación antes de cualquier automatización que sí escriba.
- **Inspección de libros XLSX propios**: la herramienta `inspect_office` cuenta hojas ocultas, fórmulas y valores en caché ausentes, útil para diagnosticar libros antes de aplicar reglas.
- **Inferencia local sin red**: con `HF_HUB_OFFLINE=1` y `MICROMANAGER_HOME` apuntando a un directorio extraído, el modelo funciona completamente offline, adecuado para entornos con requisitos de privacidad.
- **Prototipado de reglas de negocio**: el comando `uvx` con `--policy-example XLSX` permite probar el flujo completo en un solo paso antes de integrarlo en producción.

## Benchmarks y rendimiento

Los datos publicados corresponden a un conjunto de prueba sintético y diseñado, no a benchmarks estándar de la industria.

| Escenario | Pedidos | Acción esperada | Resultado |
|---|---:|---|---|
| 8.820,39 USD | 32 | Proponer Hold | 32/32 correctos |
| 8.820,40 USD | 32 | Proponer Hold | 32/32 correctos |
| 8.820,41 USD | 32 | Mantener Clear | 32/32 correctos |

Las 64 propuestas de Hold se detuvieron en revisión y las 32 por encima del límite permanecieron Clear. No se modificó ninguna celda.

| Métrica de latencia (Windows ARM64, Python 3.12.16, ruta CPU JSON) | Mediana |
|---|---:|
| 96 llamadas individuales | 161,61 ms |
| 1 llamada por lotes | 6,82 ms |
| Ratio | 23,7× |

Las mediciones cubren el manejo de solicitud y respuesta, incluida la verificación repetida de políticas, pero excluyen arranque, descargas de modelo, análisis de archivos, llamadas de red y automatización de Office.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 824 parámetros el modelo es extremadamente pequeño y cabe en CPU.
- GPU recomendadas: no aplica; el proyecto prioriza la ruta CPU JSON y la inferencia local.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: servidor MCP propio del proyecto MicroManager (instalable desde el wheel `micromanager_pptx-0.2.0rc3-py3-none-any.whl`), con ejecución vía `uvx`. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 6,82 ms por lote de 96 pedidos y 161,61 ms para 96 llamadas individuales en Windows ARM64 con Python 3.12.16.
- Almacenamiento: un único archivo `classifier.gguf` más `Router.json`; el tamaño exacto no está disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación tabular empaquetados como GGUF personalizado con integración MCP.

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad |
|---|---:|---|---|---|
| MicroManager-XLSX-GGUF | 824 | No aplica | MIT | GGUF personalizado + MCP |
| MicroManager-XLSX (variante principal) | No disponible | No aplica | MIT | Formatos múltiples (ONNX, LiteRT, GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental (preview 0.2.0rc3): la API y los formatos pueden cambiar sin aviso.
- No es un modelo de lenguaje: no admite chat, generación de texto ni razonamiento abierto.
- El archivo `classifier.gguf` es un tensor personalizado; no funciona con llama.cpp ni con lectores GGUF estándar.
- El servidor MCP valida el hash del archivo antes de usarlo; un hash incorrecto impide la carga.
- Los resultados publicados provienen de un conjunto sintético diseñado; sus proporciones no estiman la frecuencia real de esos casos en un negocio.
- No recalcula fórmulas de hoja de cálculo: los importes y fechas deben suministrarse verificados por separado.
- Capacidad multilingüe limitada al inglés.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea si los datos de entrada no están normalizados a enteros de céntimos.
- La licencia MIT permite uso comercial, pero el estado experimental y la dependencia de un servidor MCP propio aconsejan validación adicional antes de producción.
- La versión estable publicada solo cubre PowerPoint y no ofrece revisión de políticas; la funcionalidad XLSX depende de la versión preview.
- Las mediciones de latencia dependen del hardware y del cliente; no son extrapolables a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-XLSX-GGUF
- Variante principal: https://huggingface.co/tablinum/MicroManager-XLSX
- Pesos GGUF: https://huggingface.co/tablinum/MicroManager-XLSX-GGUF/resolve/main/classifier.gguf?download=true
- Router.json: https://huggingface.co/tablinum/MicroManager-XLSX-GGUF/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/MicroManager-XLSX.zip?download=true
- Instalación del MCP: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/Results.json
- Script de reproducción: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Ejemplo de solicitud: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/example.json
- Configuración de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración de cliente JSON: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
