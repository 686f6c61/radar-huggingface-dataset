# sharah/local-reference-assistant

## Resumen

Local Reference Assistant es un paquete de inferencia local publicado por el usuario sharah sobre los pesos de Qwen/Qwen3-8B en cuantizacion Q4_K_M (GGUF, 5,03 GB). No es un fine-tune ni una mezcla de pesos: la model card indica explicitamente que los pesos son los originales de Qwen, redistribuidos junto con una aplicacion Python y un lanzador para Windows que arranca `llama-server.exe` en `127.0.0.1:8091`.

El valor del proyecto no esta en el modelo, sino en la capa de aplicacion: ofrece dos modos de interaccion ("Code", que devuelve solo codigo, parche o comando, y "Advice", que devuelve recomendacion, compromisos, ejemplo y siguiente paso) y permite adjuntar hojas de Excel (.xlsx) o CSV como referencia, extrayendo hasta cinco filas relevantes que se muestran al usuario separadas de la respuesta generada.

Es relevante como ejemplo de patron de despliegue offline y privado para asistentes de referencia tecnica en escritorio: todo el procesamiento ocurre en local, sin llamadas externas, sin ejecucion de codigo generado y sin modificacion de los libros de Excel. El modelo base, Qwen3-8B, aporta 8.190.735.360 parametros, licencia Apache 2.0 y soporte de etiquetas think, aunque el proyecto fija el contexto de arranque en 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; detalles de atencion y capas no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | 4.096 tokens en el lanzador incluido; contexto nativo de Qwen3-8B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), fichero unico `Qwen3-8B-Q4_K_M.gguf` de 5,03 GB |

## Arquitectura y entrenamiento

El proyecto no entrena ni ajusta el modelo: redistribuye los pesos de Qwen/Qwen3-8B en la cuantizacion Q4_K_M publicada originalmente por Qwen, con creditos explicitos a Qwen (creador de los pesos) y a WorkOffline (espejo identico en fichero unico usado para la copia del lado servidor). La model card insiste en que los pesos no se han modificado.

La innovacion tecnica esta en la capa de aplicacion, no en el modelo. El script `ref_assistant.py` expone dos modos de prompt ("Code" y "Advice"), un lector de .xlsx y CSV con limites definidos (12 MB de fichero, 48 MB expandido de .xlsx, 5.000 filas de datos por hoja seleccionada, 64 columnas), recuperacion de hasta cinco filas relevantes y un modo `--dry-run` que muestra las filas fuente sin invocar al modelo. La comunicacion se restringe a `127.0.0.1:8091`. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni datos de entrenamiento propios del proyecto.

## Capacidades

- Generacion de texto conversacional en dos modos: "Code" (solo codigo, parche o comando) y "Advice" (recomendacion, compromisos, ejemplo y siguiente paso).
- Razonamiento y asistencia tecnica general heredados de Qwen3-8B, incluido el uso de etiquetas think cuando el prompt lo induce.
- Lectura de referencia de libros Excel (.xlsx) y CSV UTF-8, usando la primera fila como cabeceras y recuperando hasta cinco filas relevantes.
- Separacion explicita entre las filas fuente seleccionadas y la respuesta generada en modo Advice.
- Modo `--dry-run` para inspeccionar las filas fuente sin llamada al modelo.
- Ejecucion completamente offline: el cliente solo contacta `127.0.0.1:8091` y no navega por internet.
- No ejecuta codigo generado, no edita libros, no recalcula formulas ni ejecuta macros; rechaza contenedores con macros.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programacion offline en estacion de trabajo: el modo "Code" devuelve unicamente la funcion, parche o comando solicitado, lo que permite pegarlo en un editor o en un pipeline sin limpiar texto conversacional. Adecuado porque el prompt fuerza salida acotada y el modelo no ejecuta nada.
- Consulta de hojas de calculo sin salida de datos: con `--book budget.xlsx --sheet Orders --mode advice`, el asistente selecciona hasta cinco filas relevantes y responde sobre ellas; los valores del libro permanecen en la maquina y no se envian a terceros.
- Verificacion previa de fuentes en flujos de codigo: `--dry-run` muestra las filas seleccionadas sin invocar al modelo, util para auditar que la recuperacion de filas es correcta antes de generar una respuesta.
- Asistencia a decisiones con compromisos explicitos: el modo "Advice" estructura la respuesta en recomendacion, compromisos, ejemplo y siguiente paso, adecuado para consultas operativas como plazos de proveedor o priorizacion de pedidos.
- Entorno con requisitos de privacidad o air-gapped: al no haber llamadas externas y no persistir preguntas ni contenido de libros, encaja en puestos de trabajo con restricciones de salida a internet.
- Despliegue en Windows de escritorio sin GPU dedicada: el lanzador `Start Model.cmd` arranca `llama-server.exe` en modo CPU-first con 4.096 tokens de contexto, pensado para equipos con unos 16 GB de RAM.
- Referencia tecnica sobre ficheros grandes exportados: con los limites de 12 MB, 48 MB expandido, 5.000 filas y 64 columnas, es viable sobre exportaciones parciales de hojas de calculo en lugar de libros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas incluidas (`python -m unittest -v`, seis comprobaciones) cubren separacion de hojas .xlsx, preservacion del libro, recuperacion CSV, comportamiento sin coincidencias, flujo de salida solo-codigo, rechazo de contenedores con macros y transporte prompt/localhost mediante mock, y que no miden la calidad de las respuestas de Qwen ni la velocidad en la maquina del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero GGUF Q4_K_M ocupa 5,03 GB, por lo que la huella de pesos ronda ese tamano mas la cache KV para 4.096 tokens.
- GPU recomendadas: no disponibles en la informacion proporcionada; el lanzador incluido es CPU-first y la model card sugiere usar un runtime con GPU si la velocidad en CPU resulta insuficiente.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; con 5,03 GB de pesos es plausible en tarjetas de 8 GB o mas, pero no hay dato publicado que lo verifique.
- RAM del sistema: unos 16 GB como punto de partida razonable segun la model card, sin garantia; se recomienda cerrar aplicaciones pesadas.
- Opciones de despliegue: `llama.cpp` mediante `llama-server.exe` (runtime de Windows), puerto local 8091, contexto de arranque de 4.096 tokens; el cliente es `ref_assistant.py` con Python 3 y `requirements-xlsx.txt` para .xlsx (CSV no requiere dependencias).
- Latencia y throughput: no disponibles; la model card advierte que un modelo de 8B puede seguir siendo lento en CPU.
- Almacenamiento: unidad interna con NTFS o exFAT; FAT32 no admite el fichero de 5,03 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Local Reference Assistant (sharah) | 8,19 mil millones | 4.096 tokens en el lanzador | GGUF Q4_K_M | Apache 2.0 | Pesos Qwen3-8B sin modificar mas app de escritorio offline con lectura de Excel/CSV |
| Qwen/Qwen3-8B | 8,19 mil millones | no disponible en la informacion proporcionada | safetensors y GGUF | Apache 2.0 | Modelo base original; sin capa de aplicacion ni modo Code/Advice |
| Qwen/Qwen3-8B-GGUF | 8,19 mil millones | no disponible en la informacion proporcionada | GGUF | Apache 2.0 | Cuantizaciones oficiales de Qwen; el proyecto usa la Q4_K_M de esta fuente |
| WorkOffline/Qwen3-8B-GGUF | 8,19 mil millones | no disponible en la informacion proporcionada | GGUF | Apache 2.0 | Espejo identico en fichero unico usado para la copia del lado servidor |

## Limitaciones y advertencias

- El lector de hojas de calculo no es un motor de formulas ni de totales: busca hasta cinco filas relevantes y no calcula sumas ni agregados sobre el libro.
- Las celdas con formula usan el ultimo valor guardado, que puede faltar o estar obsoleto.
- Limites estrictos de entrada: 12 MB de fichero, 48 MB expandido en .xlsx, 5.000 filas de datos en las hojas seleccionadas y primeras 64 columnas; los ficheros grandes o complejos deben exportarse como selecciones mas pequenas.
- No edita libros, no recalcula formulas, no ejecuta macros, no ejecuta codigo generado y no navega por internet; es un lector de ficheros Excel, no un complemento de la cinta de Excel.
- Riesgo de alucinacion: la model card pide revisar el codigo generado y verificar de forma independiente cualquier consejo con consecuencias; el objetivo es ser directo, no garantizar respuestas correctas.
- El programa no guarda preguntas ni contenido de libros, lo que limita la trazabilidad y la auditoria de sesiones.
- Contexto de arranque fijado en 4.096 tokens, inferior al contexto nativo del modelo base, lo que restringe conversaciones largas o documentos extensos.
- Idiomas soportados no disponibles en la informacion proporcionada; la interfaz y la documentacion estan en ingles.
- Licencia Apache 2.0 en los pesos, con creditos a Qwen y WorkOffline; el proyecto no documenta licencia propia de la aplicacion en la informacion disponible.
- Requiere una version reciente de `llama.cpp` compatible con Qwen3 y un runtime de Windows; el fichero debe residir en NTFS o exFAT.
- El modelo base Qwen3-8B puede emitir etiquetas think; el proyecto no documenta como las gestiona en la salida de los modos Code y Advice.
- Rendimiento en CPU potencialmente lento con 8B parametros; no hay mediciones publicadas de latencia ni throughput.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo y ficheros de la aplicacion en Hugging Face: https://huggingface.co/sharah/local-reference-assistant
- Codigo fuente de la aplicacion en GitHub: https://github.com/Shahal806/local-reference-assistant
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Cuantizaciones oficiales Qwen/Qwen3-8B-GGUF: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Espejo WorkOffline/Qwen3-8B-GGUF: https://huggingface.co/WorkOffline/Qwen3-8B-GGUF
- Runtime llama.cpp para Windows: https://github.com/ggml-org/llama.cpp/releases
- Descarga directa del GGUF Q4_K_M: https://huggingface.co/sharah/local-reference-assistant/resolve/main/Qwen3-8B-Q4_K_M.gguf
- Python 3 para Windows: https://www.python.org/downloads/windows/
