# zerodram/Qwen4-35B-A3B-ZeroDRAM

## Resumen

Qwen4-35B-A3B-ZeroDRAM es una compresión del modelo Qwen/Qwen4-35B-A3B (35 000 millones de parámetros totales, unos 3 000 millones activos por token) creada por el usuario zerodram para ejecutarse con el runtime ZeroDRAM. Reduce el peso original de 114 GB a un único archivo de 17,8 GB mediante redondeo y reajuste de pesos, de modo que el modelo cabe en el SSD de un ordenador convencional y puede inferirse con entre 1 y 8 GB de memoria RAM, sin tarjeta gráfica.

La relevancia radica en que demuestra una ruta de despliegue de un MoE grande en equipos de consumo: en lugar de cargar todos los pesos, ZeroDRAM los descarga del SSD bajo demanda, aprovechando que cada token solo necesita 8 de los 256 expertos por capa y que tres de cada cuatro capas usan memoria de tamaño fijo en vez de atención. La fidelidad al modelo original es alta en tareas de razonamiento (76,9 % en MMLU frente al 77,7 % del original), aunque la divergencia de probabilidades es notable en textos enciclopédicos y en idiomas distintos del inglés.

El modelo es solo de texto y está pensado para chat e inferencia en local. Incluye soporte opcional de modo de razonamiento (etiquetas think), visión mediante un archivo auxiliar de 287 MB y decodificación especulativa mediante otro de 240 MB. Se distribuye con licencia Apache-2.0 y solo funciona con ZeroDRAM 3.0 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido: 40 capas, 256 expertos por capa con 8 activos por token; tres de cada cuatro capas con memoria de tamaño fijo en lugar de atención |
| Parámetros totales | 35 000 millones (modelo base Qwen/Qwen4-35B-A3B) |
| Parámetros activos | 3 000 millones por token (8 de 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Compresión propietaria ZeroDRAM (pesos redondeados y reajustados); no se especifican formatos de cuantización estándar |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivo único `.zdram` (17,8 GB), exclusivo del runtime ZeroDRAM 3.0+ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos por capa, de los que se activan 8 por token, lo que da unos 3 000 millones de parámetros activos sobre 35 000 millones totales. Una innovación descrita en la model card es que tres de cada cuatro capas emplean una memoria de tamaño fijo en lugar de atención, lo que hace que el coste de procesar textos largos apenas aumente. No se detalla si esos módulos son de tipo SSM, recurrencia lineal u otra variante.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se describe es el proceso de compresión: los pesos originales de Qwen/Qwen4-35B-A3B fueron redondeados y reajustados mediante el compresor de ZeroDRAM, reduciendo el peso de 114 GB a 17,8 GB. Las capacidades adicionales (visión y decodificación especulativa) se separan en archivos auxiliares de 287 MB (`qwen4-35b.eyes`) y 240 MB (`qwen4-35b.scout`), respectivamente.

## Capacidades

- Generación de texto y conversación multi-turno en seis idiomas (inglés, chino, italiano, francés, alemán y español).
- Modo de razonamiento opcional activable con `--think` o desde el botón de la interfaz web (etiquetas think).
- Razonamiento y respuesta a preguntas de conocimiento general: 76,9 % en MMLU (489 preguntas, sin razonamiento explícito).
- Visión por imágenes mediante el archivo auxiliar `qwen4-35b.eyes` (287 MB).
- Decodificación especulativa mediante `qwen4-35b.scout` (240 MB) para acelerar la generación.
- Interfaz compatible con OpenAI en el modo `serve` para integración con otros programas.
- Gestión de memoria configurable (`--memory`), con la promesa de que el límite solo afecta a la velocidad y no a las respuestas, salvo con `--prefer 1`.
- No se indica soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Asistente conversacional local sin GPU: con 4 GB de RAM y un SSD rápido se obtienen 15 tokens/s, suficiente para un chat interactivo en un portátil convencional.
- Razonamiento en equipos de gama baja: el modo de razonamiento (etiquetas think) permite resolver problemas de lógica o matemáticas sin depender de servicios en la nube.
- Procesamiento de textos largos: la memoria de tamaño fijo en tres de cada cuatro capas evita el crecimiento cuadrático del coste, útil para resúmenes o análisis de documentos extensos.
- Atención al cliente multilingüe en local: soporta seis idiomas (en, zh, it, fr, de, es) y puede integrarse mediante la interfaz OpenAI-like del modo `serve`.
- Preguntas y respuestas sobre documentación interna: el 76,9 % en MMLU indica capacidad razonable de conocimiento general para asistentes corporativos sin conexión.
- Análisis de imágenes en local mediante el archivo `qwen4-35b.eyes`: descripción o extracción de información de capturas y fotos con un coste de memoria adicional de 287 MB.
- Experimentación e investigación sobre compresión de MoE: el archivo incluye métricas de divergencia y pérdida frente al original, útil para estudiar técnicas de offload a SSD.

## Benchmarks y rendimiento

| Modelo | Tamaño | Divergencia | Loss | MMLU (489 preguntas) |
|---|---|---|---|---|
| Original Qwen4-35B-A3B | 114 GB | 0 | 2,063 | 77,7 % |
| Qwen4-35B-A3B-ZeroDRAM | 17,8 GB | 0,213 | 2,083 | 76,9 % |

Rendimiento medido en un MacBook Air (M4, 16 GB, sin ventilador) con servidor abierto:

| Límite de memoria | Tokens por segundo | Primer token |
|---|---|---|
| 8 GB | 25–31 | 0,4–0,9 s |
| 6 GB | 21 | 1,2 s |
| 4 GB | 15 | 1,5 s |
| 3 GB | 11 | 1,6 s |
| 2 GB | 5,5 | 1,7 s |
| 1 GB | 1,5 | 2,3 s |
| 4 GB con `--prefer 1` | 21 | 1,5 s |
| 3 GB con `--prefer 1` | 19 | 1,6 s |

La divergencia es mayor en textos enciclopédicos y en idiomas distintos del inglés (0,33–0,40), según la model card.

## Requisitos de hardware

- Memoria RAM: entre 1 y 8 GB según el límite configurado con `--memory`; 4 GB da un equilibrio razonable (15 tokens/s en M4).
- Almacenamiento: SSD rápido obligatorio dentro del equipo para el archivo de 17,8 GB; el rendimiento depende directamente de la velocidad del SSD.
- GPU: no requiere tarjeta gráfica; el autor lo ha medido en un MacBook Air M4 sin ventilador.
- Consumer GPU: no es el caso de uso principal, pero cualquier equipo con SSD y RAM suficiente puede ejecutarlo.
- Despliegue: exclusivamente mediante ZeroDRAM 3.0 o superior (app de Mac, CLI `zerodram chat`/`serve` o builds para Mac y Linux). No es compatible con llama.cpp, Transformers, vLLM ni TGI.
- Latencia: primer token de 0,4–0,9 s con 8 GB y hasta 2,3 s con 1 GB; throughput de 1,5 a 31 tokens/s según memoria.
- Archivos auxiliares opcionales: `qwen4-35b.eyes` (287 MB) para visión y `qwen4-35b.scout` (240 MB) para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | MMLU | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 114 GB | no disponible | 77,7 % | Apache-2.0 | Transformers, vLLM, etc. |
| Qwen4-35B-A3B-ZeroDRAM | 17,8 GB | no disponible | 76,9 % | Apache-2.0 | Solo ZeroDRAM 3.0+ |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | no disponible | no disponible | no disponible | no disponible | Solo ZeroDRAM (divergencia 0,054) |

El propio autor recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM si se busca la copia más fiel al original (divergencia 0,054 frente a 0,213 del modelo aquí descrito).

## Limitaciones y advertencias

- Los pesos no son los originales: han sido redondeados y reajustados, por lo que las respuestas difieren del modelo de Qwen.
- La divergencia de probabilidades es de 0,213, notablemente superior a la de otras compresiones del mismo proyecto, y se concentra en textos enciclopédicos y en idiomas distintos del inglés (0,33–0,40).
- Solo funciona con ZeroDRAM 3.0 o superior; no es compatible con llama.cpp, Transformers ni otros runtimes.
- No está hecho ni verificado por Alibaba ni por el equipo de Qwen.
- La velocidad depende críticamente del SSD; un almacenamiento lento degradará el rendimiento.
- La opción `--prefer 1` modifica ligeramente las respuestas y está desactivada por defecto.
- La visión y la decodificación especulativa requieren archivos auxiliares adicionales.
- No se dispone de información sobre contexto máximo, sesgos ni soporte de tool calling.
- Riesgo de alucinación propio de un modelo de 35B de conocimiento general, agravado por la compresión.

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/Qwen4-35B-A3B-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Releases de ZeroDRAM (archivos auxiliares): https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Documentación de resultados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#qwen4-35b
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
