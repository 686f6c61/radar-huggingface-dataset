# SigongJoa/needle3-tool-call-ko-v1

## Resumen
`needle3-tool-call-ko-v1` (publicado en el repositorio como `electra-tool-call-ko-v1`) es un modelo encoder-only de tipo ELECTRA, con unos 14,1 millones de parámetros, especializado en tool calling en coreano e inglés. Lo desarrolla el usuario SigongJoa y parte del modelo base `Cactus-Compute/needle3`. En lugar de generar texto libre, predice directamente la herramienta y los argumentos a partir de los tramos literales de la consulta, devolviendo JSON con la llamada a ejecutar.

Su relevancia radica en el enfoque: un modelo no generativo, entrenado desde cero (tokenizador BPE de 32.768 tokens e encoder ELECTRA de 12 capas, hidden 256, 4 cabezas de atención, contexto máximo de 512 tokens) y ejecutable en CPU. Está pensado para asistentes de dispositivo con un conjunto reducido de herramientas fijas (abrir apps, crear notas, poner temporizadores), donde la latencia y el coste importan más que la capacidad generativa.

La versión actual (actualizada el 23 de noviembre de 2026) añade un modo de herramientas de aplicación fijas (`--app-tools`) con reglas de contrato para unidades, alias y valores por defecto, y mejora notablemente la precisión en su evaluación interna: de 42/317 a 268/317 coincidencias exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA discriminador encoder-only (12 capas, hidden 256, embedding 128, 4 cabezas de atención) |
| Parametros totales | ~14,1 millones (encoder ~13,77 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada combinada de consulta y definiciones de herramientas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y grafos ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (custom code) |

## Arquitectura y entrenamiento
El modelo es un encoder ELECTRA entrenado desde inicialización aleatoria, sin reutilizar pesos preentrenados públicos. La fase de preentrenamiento empleó un generador pequeño (hidden 64) para sustituir tokens y un discriminador de 12 capas que aprende a detectarlos; tras el preentrenamiento se conserva solo el encoder del discriminador. El tokenizador es un BPE coreano-inglés de 32.768 tokens creado específicamente, que preserva Unicode y espacios del texto original. El corpus de preentrenamiento consta de unos 620.000 documentos web educativos y material paralelo coreano-inglés, con aproximadamente 1.900 millones de tokens vistos en 29.184 pasos.

Sobre el encoder se añaden cabezas que predicen estado, herramienta y tramos de argumento, entrenadas con datos públicos de tool calling en coreano e inglés. La versión actual se obtuvo partiendo de los pesos anteriores (`94a7849`) y entrenando 3.500 pasos adicionales con 60.000 solicitudes sintéticas de herramientas de aplicación fija generadas por reglas, mezcladas con 60.000 ejemplos de la fase previa. Se añadió un embedding del número de caracteres del token para reducir errores de recorte en el último carácter de los valores. No hay RLHF ni DPO documentados; el modelo no genera texto y no recibe historial de conversación ni resultados previos de herramientas.

## Capacidades
- Predicción de llamadas a herramientas en JSON (nombre + argumentos) a partir de una consulta y un esquema de herramientas.
- Clasificación del estado de la petición: `ok`, `needs_information`, `unsupported` y `no_call`.
- Extracción de tramos literales de la consulta como argumentos (span extraction), sin generación libre.
- Soporte de dos modos: herramientas generales definidas por el usuario (hasta 8 herramientas, 24 campos, 512 tokens de entrada) y herramientas de aplicación fija con contrato de reglas (`open_app`, `create_note`, `set_timer`).
- Conversión de unidades y alias en el modo de aplicación fija mediante código de reglas del host (por ejemplo, "3분 30초" → 210 segundos, "Notes" → `메모`).
- Capacidad multilingüe limitada a coreano e inglés.
- Ejecución en CPU; el modelo no ejecuta las herramientas, solo decide la llamada.

## Casos de uso
- Asistente de voz o texto en dispositivos móviles: el modelo decide en CPU y con baja latencia si una frase debe abrir una app, crear una nota o poner un temporizador, devolviendo JSON que el host ejecuta tras validar el esquema.
- Control de aplicaciones con herramientas fijas: el modo `--app-tools` está entrenado para `open_app`, `create_note` y `set_timer`, con reglas de contrato (título por defecto igual al cuerpo, nombre de temporizador por defecto `타이머`, pantallas desconocidas devuelven `unsupported`).
- Enrutado de comandos en asistentes domésticos o de automoción: el modelo filtra peticiones que no requieren acción (`no_call`) o que piden información faltante (`needs_information`), evitando ejecuciones erróneas antes de invocar herramientas.
- Integración en pipelines de agentes ligeros: como primer clasificador que decide qué herramienta invocar a partir de un catálogo JSON, delegando la ejecución y el razonamiento multi-paso al orquestador.
- Filtrado de seguridad previo a la ejecución: la clasificación `unsupported` y `no_call` permite descartar peticiones prohibidas o fuera de catálogo antes de que lleguen a la capa de ejecución.
- Prototipado y evaluación de esquemas de herramientas: el repositorio incluye `examples/` con definiciones de herramientas y catálogos de alias, y `evaluation/` con 317 solicitudes etiquetadas, útil para medir la precisión de un contrato propio antes de desplegarlo.
- Despliegue en entornos con recursos limitados: al ser un encoder de ~14 M de parámetros y ejecutarse en CPU, encaja en dispositivos sin GPU y en contenedores con presupuesto de memoria reducido.

## Benchmarks y rendimiento
Los datos disponibles son evaluaciones internas del propio proyecto, no benchmarks públicos estandarizados (no hay MMLU, HumanEval ni GSM8K).

Herramientas de aplicación fija, 317 solicitudes escritas a mano (`evaluation/eval_v1.jsonl`):

| Metrica | Pesos anteriores | Pesos actuales |
|---|---:|---:|
| Coincidencia exacta | 42 / 317 | 268 / 317 |
| Solicitudes que requieren ejecución | 27 / 191 | 158 / 191 |
| Ejecuciones indebidas en solicitudes que no deben ejecutarse | 44 / 126 | 4 / 126 |
| Solicitudes con al menos una llamada incorrecta | 166 / 317 | 25 / 317 |

Tool calling general (material de regresión del desarrollo previo):

| Metrica | Pesos anteriores | Pesos actuales |
|---|---:|---:|
| Coincidencia exacta DEV | 883 / 1.304 | 898 / 1.304 |
| Coincidencia exacta auditoría de apps y música | 462 / 586 | 486 / 586 |
| Llamadas en solicitudes que no deben llamar (DEV / auditoría) | 24 / 5 | 37 / 31 |
| Nombres de app nuevos sintéticos, nombre literal en la consulta | 23 / 108 | 52 / 108 |
| Nombres de app nuevos sintéticos, alias a nombre canónico | 12 / 24 | 1 / 24 |

## Requisitos de hardware
- VRAM estimada: no aplica en inferencia CPU; el repositorio ocupa 0,2 GB y los pesos del encoder rondan decenas de MB en float32.
- GPU recomendadas: no se documentan; el modelo está diseñado para CPU y el autor indica que funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU.
- Opciones de despliegue: `runtime/infer.py` (PyTorch, Python 3.12) y grafos ONNX en `onnx/` (solo la red neuronal, sin la lógica de reglas). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| needle3-tool-call-ko-v1 | ~14,1 M | 512 tokens | ELECTRA encoder, tool calling no generativo | Apache-2.0 | Hugging Face |
| Cactus-Compute/needle3 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos generativos de tool calling (familia Qwen, Llama, etc.) | miles de millones | miles de tokens | LLM generativo con function calling | variable | Hugging Face |

No se dispone de cifras comparativas de rendimiento frente a alternativas; la diferencia principal con los LLM generativos es el tamaño (tres órdenes de magnitud menor), la ausencia de generación de texto y la ejecución en CPU.

## Limitaciones y advertencias
- Las 317 frases de evaluación no pasaron revisión humana; las escribió el mismo agente de lenguaje que generó las plantillas de entrenamiento, por lo que la precisión es mayor en solicitudes parecidas a las de entrenamiento (69/94 en el tramo más lejano, 45/47 en el más cercano).
- En la evaluación de herramientas de aplicación fija, alrededor del 8 % (25/317) produce llamadas incorrectas; se recomienda validar la salida o pedir confirmación al usuario antes de ejecutar.
- En tool calling general aumentaron las llamadas en solicitudes que no debían llamar (auditoría: de 5 a 31).
- El manejo de alias de aplicaciones empeoró en esta versión: de 12/24 a 1/24 en el conjunto sintético; si los alias son importantes, el autor recomienda los pesos anteriores (`94a7849`).
- En el modo de aplicación fija, solicitudes muy cortas como "타이머 맞춰줘" pueden devolver `unsupported` en lugar de `needs_information`.
- Errores residuales en límites de argumentos (separación de título y cuerpo, último carácter del valor), en frases narrativas interpretadas como peticiones y en peticiones que requieren llamar dos veces a la misma herramienta.
- El entrenamiento usó una sola semilla; no se recibe historial de conversación ni resultados previos de herramientas.
- Licencia Apache-2.0, pero el autor advierte de que algunas condiciones de publicación de los datos de origen están pendientes de confirmar (véase `THIRD_PARTY_NOTICES.md`).
- El script `infer.py` verifica la integridad de `runtime/` contra `package_manifest.json`; cualquier modificación o `__pycache__` provoca el rechazo de la ejecución, por lo que debe lanzarse con `-I -B`.

## Enlaces
- Hugging Face: https://huggingface.co/SigongJoa/needle3-tool-call-ko-v1
- Modelo base: https://huggingface.co/Cactus-Compute/needle3
- Revisión anterior de los pesos: https://huggingface.co/SigongJoa/electra-tool-call-ko-v1/tree/94a7849
- Evaluación: https://huggingface.co/SigongJoa/needle3-tool-call-ko-v1/blob/main/evaluation/README.md
- Conjunto de evaluación: https://huggingface.co/SigongJoa/needle3-tool-call-ko-v1/blob/main/evaluation/eval_v1.jsonl
- Licencia: https://huggingface.co/SigongJoa/needle3-tool-call-ko-v1/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/SigongJoa/needle3-tool-call-ko-v1/blob/main/THIRD_PARTY_NOTICES.md
