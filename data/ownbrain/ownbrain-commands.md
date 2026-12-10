# ownbrain/ownbrain-commands

## Resumen

OwnBrain commands es un ajuste fino de FunctionGemma 270M, el modelo de llamada a funciones de Google, desarrollado por el autor ownbrain para su aplicación OwnBrain, una wiki de IA privada para Android. El modelo resuelve un problema muy concreto: convertir un comando escrito o dictado por el usuario en una única llamada a una de las 15 funciones que expone la aplicación, en diez idiomas y sin que el texto salga del dispositivo. Para ello se apoya en LiteRT-LM y se distribuye en formato `.litertlm` con pesos int8, de modo que la inferencia ocurre íntegramente en el teléfono.

La relevancia del modelo es doble. Por un lado, es un ejemplo de ajuste fino de propósito muy estrecho sobre una base pequeña (270 millones de parámetros), con un conjunto de entrenamiento sintético y un protocolo de evaluación por función e idioma. Por otro, ilustra una práctica de despliegue conservadora: la aplicación solo habilita los comandos en un idioma cuando todas las funciones superan el 85 % de coincidencia exacta, lo que en la práctica limita la funcionalidad a inglés, alemán y danés.

El modelo no es un asistente general ni un generador de texto libre: su entrenamiento y su evaluación se hicieron exclusivamente con las 15 declaraciones de funciones de OwnBrain, y el autor advierte que otros usos no están probados. La ficha refleja, por tanto, un artefacto de ingeniería de producto más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base FunctionGemma 270M, tipo `function_gemma` en LiteRT-LM) |
| Parametros totales | 270 millones (modelo base); pesos int8 de 285.589.504 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; `max_length` de entrenamiento 1216 tokens |
| Tipos de cuantizacion | int8 con cuantización dinámica de pesos y activaciones en punto flotante (`dynamic_wi8_afp32`) |
| Idiomas soportados | en, de, es, fr, sv, da, nb, fi, pl, cs (comandos habilitados en la app solo para en, de y da) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de 270 millones de parámetros especializado en llamada a funciones, y se ajusta completamente con SFTTrainer de TRL. La configuración del ajuste es de 3 épocas, tamaño de lote 4, tasa de aprendizaje 5e-5 con un 3 % de warm-up y decaimiento coseno, optimizador `adamw_torch_fused`, sin packing y con la pérdida calculada únicamente sobre los tokens de la respuesta del modelo. El entrenamiento se ejecutó en bf16 sobre una NVIDIA A100-SXM4-40GB en Google Colab, con semilla 42 y `max_length` de 1216. Posteriormente los pesos se cuantizaron a int8 y se convirtieron al formato `.litertlm`.

Los datos son sintéticos: 6.000 comandos de entrenamiento y 4.500 de test reservado, con 40 y 30 ejemplos por función e idioma respectivamente. Los comandos los generaron scripts escritos por un modelo de IA (Claude Sonnet), uno por idioma, y cada ejemplo se validó contra la tabla de funciones de la aplicación. Cada comando de entrenamiento se reutiliza tres veces más sustituyendo nombres, textos de notas y etiquetas por valores nuevos extraídos de listas escritas a mano (690 a 910 nombres, unas 240 notas y 170 etiquetas por idioma) y de palabras completas del vocabulario del tokenizador, hasta un total de 22.820 filas de entrenamiento. El conjunto de test emplea solo nombres que no aparecen en entrenamiento, de modo que mide si el modelo copia correctamente un nombre no visto. No hubo revisión por hablantes nativos ni uso de datos de usuario. La pérdida de validación por época sobre 300 comandos reservados fue de 0,050, 0,030 y 0,031, con coincidencia exacta del 82,0 %, 93,0 % y 92,3 % respectivamente.

## Capacidades

- Traducción de un comando en lenguaje natural a una única llamada de función con nombre y argumentos en JSON, limitada a las 15 funciones de OwnBrain: `create_workspace`, `rename_workspace`, `archive_workspace`, `move_item`, `set_tags`, `set_pinned`, `trash_item`, `save_shared`, `create_note`, `scan_document`, `find_dates`, `share_text`, `export_item`, `export_workspace` y `draft_email`.
- Soporte de function calling nativo: recibe las declaraciones de funciones en el prompt que construye LiteRT-LM para FunctionGemma y responde con una sola llamada.
- Funcionamiento en diez idiomas (inglés, alemán, español, francés, sueco, danés, noruego bokmål, finés, polaco y checo), aunque la aplicación solo activa comandos en inglés, alemán y danés por el umbral de precisión exigido.
- Inferencia en el dispositivo mediante LiteRT-LM, sin envío de comandos a servidores externos.
- No se documentan capacidades de razonamiento multi-paso, agentes, visión, audio, matemáticas ni generación de texto libre; el entrenamiento y la evaluación cubren únicamente la tarea de llamada a funciones descrita.

## Casos de uso

- Comandos de voz o texto en una app Android de notas: el modelo convierte "mueve el informe de la caldera a Car and insurance" en una llamada `move_item` con los argumentos correctos, y la app la valida contra su tabla de funciones antes de ejecutarla.
- Organización de espacios de trabajo: crear, renombrar y archivar workspaces mediante lenguaje natural, con la ventaja de que la inferencia local evita enviar nombres de proyectos o clientes a un servicio externo.
- Etiquetado y fijado de elementos: asignar etiquetas o marcar como fijado un ítem dictado, apoyándose en la sustitución de nombres y etiquetas vista durante el entrenamiento para generalizar a valores nuevos.
- Captura y escaneo de documentos: activar `scan_document` o `create_note` desde un comando hablado, con la ventaja de que el modelo funciona sin conexión y con latencia de dispositivo.
- Búsqueda de fechas y exportación: localizar fechas en el contenido (`find_dates`) o exportar un ítem o un workspace completo (`export_item`, `export_workspace`) mediante una frase corta.
- Borrador de correos: generar una llamada `draft_email` a partir de una instrucción breve, útil en un flujo de productividad personal donde el texto no debe salir del teléfono.
- Integración como capa de intención en apps de terceros: dado su tamaño (270 M) y su formato `.litertlm`, puede servir de referencia para construir un enrutador de comandos local con un conjunto cerrado de funciones, siempre que se reentrene con las declaraciones propias.

## Benchmarks y rendimiento

Coincidencia exacta sobre el conjunto de test reservado (misma función y mismos argumentos, cadenas normalizadas en NFC y recortadas). Las celdas por debajo del 85 % aparecen marcadas con una cruz.

| Función | en | de | es | fr | sv | da | nb | fi | pl | cs | all |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `archive_workspace` | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 96,7 % | 100,0 % | 93,3 % | 96,7 % | 98,7 % |
| `create_note` | 96,7 % | 93,3 % | 86,7 % | 80,0 % ✗ | 86,7 % | 96,7 % | 96,7 % | 86,7 % | 90,0 % | 83,3 % ✗ | 89,7 % |
| `create_workspace` | 100,0 % | 100,0 % | 100,0 % | 93,3 % | 100,0 % | 96,7 % | 96,7 % | 90,0 % | 96,7 % | 100,0 % | 97,3 % |
| `draft_email` | 100,0 % | 93,3 % | 96,7 % | 96,7 % | 100,0 % | 93,3 % | 100,0 % | 63,3 % ✗ | 96,7 % | 100,0 % | 94,0 % |
| `export_item` | 90,0 % | 96,7 % | 93,3 % | 93,3 % | 96,7 % | 93,3 % | 70,0 % ✗ | 73,3 % ✗ | 96,7 % | 96,7 % | 90,0 % |
| `export_workspace` | 96,7 % | 96,7 % | 96,7 % | 93,3 % | 93,3 % | 93,3 % | 90,0 % | 83,3 % ✗ | 90,0 % | 83,3 % ✗ | 91,7 % |
| `find_dates` | 96,7 % | 96,7 % | 90,0 % | 93,3 % | 100,0 % | 93,3 % | 96,7 % | 73,3 % ✗ | 90,0 % | 90,0 % | 92,0 % |
| `move_item` | 96,7 % | 86,7 % | 90,0 % | 83,3 % ✗ | 86,7 % | 86,7 % | 90,0 % | 73,3 % ✗ | 86,7 % | 73,3 % ✗ | 85,3 % |
| `rename_workspace` | 93,3 % | 96,7 % | 83,3 % ✗ | 86,7 % | 96,7 % | 86,7 % | 100,0 % | 86,7 % | 83,3 % ✗ | 96,7 % | 91,0 % |
| `save_shared` | 96,7 % | 93,3 % | 93,3 % | 93,3 % | 96,7 % | 90,0 % | 100,0 % | 100,0 % | 100,0 % | 96,7 % | 96,0 % |
| `scan_document` | 100,0 % | 100,0 % | 93,3 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 96,7 % | 99,0 % |
| `set_pinned` | 100,0 % | 90,0 % | 93,3 % | 90,0 % | 70,0 % ✗ | 100,0 % | 100,0 % | 86,7 % | 93,3 % | 93,3 % | 91,7 % |
| `set_tags` | 96,7 % | 90,0 % | 86,7 % | 80,0 % ✗ | 90,0 % | 93,3 % | 70,0 % ✗ | 76,7 % ✗ | 83,3 % ✗ | 70,0 % ✗ | 83,7 % ✗ |
| `share_text` | 100,0 % | 100,0 % | 93,3 % | 96,7 % | 96,7 % | 100,0 % | 96,7 % | 83,3 % ✗ | 96,7 % | 100,0 % | 96,3 % |
| `trash_item` | 93,3 % | 90,0 % | 83,3 % ✗ | 93,3 % | 96,7 % | 93,3 % | 83,3 % ✗ | 83,3 % ✗ | 96,7 % | 90,0 % | 90,3 % |
| **all** | 97,1 % | 94,9 % | 92,0 % | 91,6 % | 94,0 % | 94,4 % | 92,4 % | 84,0 % ✗ | 92,9 % | 91,1 % | — |

Además, la pérdida de validación por época sobre 300 comandos reservados fue de 0,050, 0,030 y 0,031, con coincidencia exacta del 82,0 %, 93,0 % y 92,3 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo: el modelo está pensado para ejecutarse en un teléfono Android mediante LiteRT-LM; el archivo int8 ocupa unos 285,6 MB.
- VRAM estimada: no disponible de forma explícita; por el tamaño del archivo, la huella de memoria en el dispositivo ronda los cientos de megabytes durante la inferencia.
- GPU recomendadas: no aplica al despliegue objetivo (Android con LiteRT-LM); no se documentan requisitos para GPU de escritorio o servidor.
- Compatibilidad con GPU de consumo: no documentada; el formato `.litertlm` no es directamente compatible con llama.cpp, vLLM, TGI ni Ollama.
- Opciones de despliegue: LiteRT-LM (Google AI Edge) en Android; el repositorio no incluye pesos en safetensors ni GGUF para otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ownbrain-commands | 270 M | no disponible (entrenamiento a 1216 tokens) | Llamada a funciones cerrada (15 funciones) | Gemma Terms of Use | Hugging Face, formato `.litertlm` |
| google/functiongemma-270m-it | 270 M | no disponible en esta ficha | Llamada a funciones general | Gemma Terms of Use | Hugging Face |
| Gemma 270M base | 270 M | no disponible en esta ficha | Generación de texto general | Gemma Terms of Use | Hugging Face |

La comparación con alternativas de la misma categoría (modelos pequeños especializados en function calling para dispositivos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente con las 15 declaraciones de funciones de OwnBrain; cualquier otro conjunto de funciones se considera no probado.
- Los datos de entrenamiento son sintéticos y generados por scripts de un modelo de IA, sin revisión de hablantes nativos, lo que puede introducir sesgos y expresiones poco naturales en los diez idiomas.
- La aplicación solo habilita comandos en inglés, alemán y danés porque el resto de idiomas no alcanza el 85 % en todas las funciones; en español, por ejemplo, `rename_workspace` y `trash_item` quedan por debajo del umbral.
- La función `set_tags` no alcanza el 85 % ni siquiera en el agregado global (83,7 %), y presenta fallos en francés, noruego bokmål, finés, polaco y checo.
- Riesgo de alucinación de nombres o argumentos: el modelo puede copiar un nombre no visto de forma incorrecta; la app mitiga esto validando la llamada contra su tabla de funciones, pidiendo elección cuando hay ambigüedad y ofreciendo confirmación y deshacer.
- El formato `.litertlm` limita el despliegue a LiteRT-LM; no hay pesos en safetensors ni GGUF publicados en el repositorio.
- La licencia Gemma Terms of Use impone obligaciones de atribución y restricciones de uso; debe revisarse antes de cualquier uso comercial.
- No se documentan resultados de benchmarks estándar ni métricas de latencia o throughput, por lo que no es posible estimar el rendimiento fuera del dispositivo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ownbrain/ownbrain-commands
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
