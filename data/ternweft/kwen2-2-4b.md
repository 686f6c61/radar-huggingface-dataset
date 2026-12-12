# Ternweft/Kwen2.2-4B

## Resumen

Kwen2.2-4B es un ajuste fino experimental del modelo Qwen3.5-4B desarrollado por Ternweft. Su propósito es actuar como un asistente local especializado en la selección de la siguiente acción dentro de un flujo de trabajo con herramientas: recibe una petición del usuario, una lista de herramientas disponibles y un historial breve de resultados, y devuelve una decisión estructurada en JSON que la aplicación anfitriona puede interpretar para abrir un fichero, preparar una nota con citas, formular una pregunta de aclaración o confirmar una tarea completada.

El modelo se distribuye en tres formatos: un GGUF Q6_K de 3,46 GB pensado para inferencia local con llama.cpp, un modelo fusionado en BF16 de 9,08 GB para su uso con Transformers, y un adaptador LoRA de 30 MB que solo puede aplicarse sobre el checkpoint original de Qwen. Tanto el modelo fusionado como el GGUF ya incorporan el adaptador.

Se trata de un lanzamiento experimental, con cero descargas y cero valoraciones en el momento de la consulta, orientado a un caso de uso muy concreto: la orquestación de herramientas en inglés dentro de la aplicación Aria. Su relevancia radica en que ejemplifica el patrón de modelos pequeños y especializados que delegan la ejecución real de las herramientas en la aplicación, limitando el modelo a la toma de decisiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; no se detalla la variante interna) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la configuración de ejemplo usa 8.192 tokens |
| Tipos de cuantización | Q6_K (GGUF), BF16 (modelo fusionado), LoRA (adaptador) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de aproximadamente 4.540 millones de parámetros, y se ha ajustado mediante LoRA sobre ejemplos en inglés de uso de herramientas orientados a la aplicación Aria. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El ajuste se centra en la generación de decisiones JSON con un esquema de acciones definido por la aplicación: tipos de acción como `ask`, `tool` o confirmaciones, con argumentos y referencias a evidencias.

La innovación principal no reside en la arquitectura, sino en la interfaz de salida: el modelo devuelve una única decisión estructurada que la aplicación valida y ejecuta. La model card menciona la posibilidad de desactivar el razonamiento durante la decodificación (etiquetas think desactivadas), lo que sugiere que el modelo base incorpora modo de razonamiento y que el ajuste puede operar sin él. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de decisiones JSON estructuradas para seleccionar la siguiente acción en un flujo de herramientas.
- Formulación de preguntas de aclaración con opciones cerradas cuando la petición es ambigua.
- Reanudación de lecturas interrumpidas reutilizando identificadores de fichero y posiciones de offset.
- Combinación de información de dos fuentes distintas con citación de los recibos de lectura correspondientes.
- Creación de notas con evidencias verificables por la aplicación.
- Soporte de tool calling y function calling mediante el esquema de acciones definido por la aplicación anfitriona.
- Capacidad multimodal de entrada (pipeline image-text-to-text), aunque la model card no detalla el uso de imágenes en los ejemplos.
- Uso en inglés exclusivamente.

## Casos de uso

- Orquestación de asistentes locales: el modelo recibe la petición, la lista de herramientas y el historial, y devuelve la siguiente acción para que la aplicación la ejecute, manteniendo el control de seguridad en la capa de aplicación.
- Lectura de ficheros largos por tramos: reanuda lecturas interrumpidas reutilizando el identificador y el offset, lo que permite procesar documentos de miles de caracteres en pasos sucesivos.
- Generación de notas con citas: combina datos de varias fuentes y adjunta los recibos de lectura como evidencia, de modo que la aplicación puede verificar el origen antes de persistir la nota.
- Aclaración de parámetros ambiguos: cuando existen varias opciones válidas (por ejemplo, presets activos), el modelo devuelve una pregunta con elecciones cerradas en lugar de asumir un valor.
- Integración en pipelines de automatización documental: al devolver JSON validable, puede insertarse en flujos que requieran decisiones intermedias antes de ejecutar acciones sobre el sistema de ficheros.
- Despliegue en estaciones de trabajo con GPU de consumo: el GGUF Q6_K de 3,46 GB cabe en tarjetas de 12 GB y permite inferencia local con latencia de centenas de milisegundos, adecuado para asistentes de escritorio.

## Benchmarks y rendimiento

Los resultados se obtuvieron con cuantización Q6_K, llama.cpp build 12359, decodificación greedy, razonamiento desactivado y un único intento por prompt. Cada puntuación cuenta decisiones correctas en tareas sintéticas en inglés; una acción correcta requiere también los argumentos y referencias adecuados.

| Test | Kwen2.2-4B | Kwen2-4B | Kwen1.0-4B | Qwen3.5-4B |
|---|---:|---:|---:|---:|
| Planetarium desk · held out | **53/72** | 52/72 | 50/72 | 52/72 |
| Office tasks · follow-up | 6/12 | **7/12** | **7/12** | **7/12** |
| Earlier tasks · tool schema | 50/60 | 50/60 | **53/60** | 52/60 |
| Earlier tasks · plain JSON | **50/60** | 39/60 | 39/60 | 38/60 |

El resultado principal es 53/72 (73,6 %) en el conjunto held out. El modelo acertó ocho decisiones que el Qwen base falló y falló siete que el base acertó; gestionó 5 de 6 correcciones aprobadas frente a 1 del modelo base. La model card advierte que una ventaja de una sola decisión es evidencia débil de una ventaja general. Las filas de 60 prompts contribuyeron a conformar el entrenamiento y se consideran comprobaciones de desarrollo.

En rendimiento local, sobre una RTX 5070 con 12 GB de VRAM, las 12 peticiones de oficina tardaron una mediana de 479 ms de extremo a extremo, con una velocidad de decodificación mediana de 114,9 tokens/s, con un servidor ya en marcha y un único slot de 8.192 tokens. La carga del modelo y la ejecución de herramientas quedan fuera de estas mediciones.

## Requisitos de hardware

- VRAM estimada: el GGUF Q6_K ocupa 3,46 GB en disco; con overhead de contexto y caché KV para 8.192 tokens, se estima un uso de VRAM en torno a 5-7 GB. El modelo fusionado en BF16 requiere aproximadamente 9,08 GB solo para los pesos.
- GPU recomendadas: RTX 5070 de 12 GB validada por el autor; tarjetas de 12 GB o más en general para Q6_K; A100 o H100 para el modelo fusionado en BF16 con contextos largos.
- Cabe en GPU de consumo: sí, el GGUF Q6_K en tarjetas de 12 GB como la RTX 5070; el BF16 requiere al menos 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-server), aplicación Aria con llama.cpp integrado, Transformers con el modelo fusionado.
- Latencia y throughput: mediana de 479 ms por petición completa y 114,9 tokens/s de decodificación en RTX 5070 con Q6_K y contexto de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado principal (held out) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kwen2.2-4B | 4.539 M | no disponible | 53/72 | apache-2.0 | Hugging Face |
| Kwen2-4B | no disponible | no disponible | 52/72 | no disponible | Hugging Face |
| Kwen1.0-4B | no disponible | no disponible | 50/72 | no disponible | Hugging Face |
| Qwen3.5-4B | 4 B (aprox.) | no disponible | 52/72 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explícitamente como experimental y con cero descargas en el momento de la consulta.
- Tendencia a precipitarse: en los seis casos de prueba principales que requerían otro fichero, el modelo intentó guardar una nota demasiado pronto, usando un sonido antiguo o un código de óptica de prueba del primer fichero.
- Verificación necesaria: la aplicación debe comprobar la cobertura de fuentes, el texto exacto y las fechas antes de aprobar cambios.
- Idiomas: solo inglés; no se declara soporte de castellano ni de otros idiomas.
- Contexto: la model card no declara la longitud máxima de contexto; la configuración de ejemplo usa 8.192 tokens.
- Alucinación: el modelo puede añadir etiquetas cuando la petición exige un valor exacto, como se observó en las tareas de oficina.
- Alcance: el adaptador LoRA solo puede aplicarse sobre el checkpoint original fijado de Qwen; el modelo fusionado y el GGUF ya lo incorporan.
- Seguridad: la aplicación controla qué herramientas se ejecutan; el modelo nunca ejecuta llamadas por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternweft/Kwen2.2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF Q6_K: https://huggingface.co/Ternweft/Kwen2.2-4B/resolve/main/gguf/Kwen2.2-4B-Q6_K.gguf?download=true
- Modelo fusionado BF16: https://huggingface.co/Ternweft/Kwen2.2-4B/resolve/main/model.safetensors?download=true
- Adaptador LoRA: https://huggingface.co/Ternweft/Kwen2.2-4B/blob/main/adapter/README.md
- Demo: https://huggingface.co/Ternweft/Kwen2.2-4B/blob/main/demo.py
- Resultados completos: https://huggingface.co/Ternweft/Kwen2.2-4B/blob/main/evaluation/RESULTS.md
- Tareas de oficina y tiempos: https://huggingface.co/Ternweft/Kwen2.2-4B/blob/main/evaluation/office/README.md
- Hashes de pesos: https://huggingface.co/Ternweft/Kwen2.2-4B/blob/main/evaluation/weights.json
- Constructor de peticiones: https://huggingface.co/Ternweft/Kwen2.2-4B/blob/main/evaluation/fresh/fresh.py
