# tjarvis91/Q-Meeting-50M-Sovereign

## Resumen

Q-Meeting-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea prevista es la estructuración de notas de reunión: organizar texto de reuniones proporcionado por el usuario en notas y elementos de acción. Se trata de un fine-tune del modelo base `tjarvis91/qovaryx-50m-scratch-base`, con arquitectura decoder-only de 12 capas, anchura 512 y vocabulario de 32.000 tokens.

El modelo es relevante principalmente como artefacto histórico de investigación, no como herramienta de producción: el propio autor lo clasifica como "archived exploratory research artifact" (diciembre de 2026) y aclara que no se ejecuta dentro de ningún instalador de escritorio en distribución. La aplicación Qovaryx actual en Microsoft Store es un rebalanceador determinista de carteras ETF sin IA, por lo que este checkpoint no guarda relación funcional con ese producto.

Su interés técnico radica en la honestidad metodológica de su model card: documenta una evaluación interna de 60/60 en un fixture propio, advierte explícitamente de que el intervalo de confianza correcto (Clopper-Pearson) es [0,940, 1,000] y no 1,0, y señala que el cargador histórico depende de un paquete fuente (`bleeding_edge.model.decoder`) no incluido en el repositorio. No es un release estándar de Transformers `AutoModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom `FinanceDecoder`) |
| Parametros totales | ~50M (denominación del nombre; no se detalla recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), `tokenizer.json`, `config.json`, `release.json` |

Especificaciones adicionales declaradas en `config.json`: anchura 512, 12 capas, vocabulario de 32.000 tokens.

## Arquitectura y entrenamiento

La arquitectura es un decoder-only personalizado denominado `FinanceDecoder`, definido en el paquete `bleeding_edge.model.decoder` junto con `DecoderConfig`. Según la configuración publicada, el modelo tiene 12 capas, dimensión oculta de 512 y un vocabulario de 32.000 tokens. No es un modelo compatible con `AutoModel` de Transformers: requiere el paquete fuente original, que no se incluye en el repositorio, por lo que no puede cargarse de forma autónoma sin reconstruir dicho código.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado más allá del fine-tune declarado sobre `qovaryx-50m-scratch-base`. El autor advierte que el modelo base público de inicialización aleatoria es un artefacto separado y que su vocabulario y pesos no son intercambiables con este release. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a una tarea estrecha: estructuración de notas de reunión a partir de texto proporcionado.
- Organización de contenido en notas y elementos de acción (action items).
- Clasificación de texto estructurado dentro del dominio de la tarea entrenada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- El autor subraya que la salida puede omitir o inventar detalles, por lo que requiere revisión humana contra la fuente.

## Casos de uso

- Extracción de action items de actas: dado un texto de reunión, el modelo puede generar una lista estructurada de tareas asignadas, útil como borrador previo a revisión humana en equipos pequeños.
- Resumen estructurado de reuniones internas: conversión de transcripciones o notas en bruto a un formato de notas organizadas por temas y decisiones.
- Prototipado de investigación sobre modelos pequeños especializados: sirve como referencia para estudiar fine-tuning de decoders de 50M en tareas de estructuración de texto.
- Clasificación de contenido de reuniones en entornos de investigación: etiquetado de fragmentos como decisiones, acciones o información, siempre con validación manual.
- Experimentación con inferencia local de bajo coste: al ser un modelo de 50M, permite probar pipelines de generación en CPU o GPU modesta dentro de un contexto de laboratorio.
- Estudio de metodología de evaluación: el `release.json` y la discusión del intervalo Clopper-Pearson lo convierten en un caso didáctico sobre cómo reportar métricas con muestras pequeñas.

Advertencia transversal: el propio autor indica que las salidas de clasificación o texto estructurado no constituyen señales de trading ni recomendaciones de inversión, y que el modelo no está listo para producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| `json_content` (fixture interno, n=60) | 60/60 (media 1,000) | Holdout interno; IC 95% Clopper-Pearson [0,940, 1,000] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación es un fixture interno de 60 filas con métrica `json_content`, cuyo bootstrap original produjo un intervalo degenerado de varianza cero; el autor corrige explícitamente ese dato y advierte que no debe citarse 1,0 como cota de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño (50M parámetros); en FP32 el checkpoint ocupa del orden de 200 MB, coherente con el tamaño del repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, e incluso en CPU para inferencia de laboratorio.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que requiere el paquete fuente `bleeding_edge.model.decoder` no incluido. El despliegue exigiría reconstruir el código del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Q-Meeting-50M-Sovereign | ~50M | no disponible | Apache-2.0 | Pesos PyTorch + paquete fuente no incluido | Especialista en notas de reunión, archivado |
| tjarvis91/qovaryx-50m-scratch-base | ~50M | no disponible | no disponible | Pesos públicos | Base de inicialización aleatoria; vocabulario no intercambiable |
| Modelos decoder-only pequeños genéricos (p. ej. GPT-2 small, ~124M) | ~124M | 1.024 tokens | MIT / varias | Transformers estándar | Uso general, no especializado en notas de reunión |

No se dispone de comparativas de rendimiento con alternativas en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto archivado: el autor lo declara explícitamente como checkpoint de investigación archivado, no integrado en ningún producto en distribución.
- No es un release estándar de Transformers: requiere el paquete `bleeding_edge.model.decoder`, ausente del repositorio; el runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente.
- Evaluación muy limitada: el único dato es un fixture interno de 60 filas; no establece rendimiento en entradas arbitrarias, documentos no familiares, otros esquemas o flujos desplegados.
- Riesgo de alucinación y omisión: el autor advierte que pueden faltar o inventarse detalles; es obligatorio revisar nombres, decisiones y acciones contra la fuente.
- Idioma: solo inglés.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia: Apache-2.0 según los metadatos, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Advertencia financiera: las salidas de clasificación o texto estructurado no constituyen señal de trading ni recomendación de inversión.
- Sin garantía de preparación para producción ni de precisión general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign
- Revisión archivada citada: https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign/tree/1a7fd9124950968a27827593ba62faf4db85c919
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Papers de investigación JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Colección de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficie y autoridad: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del producto: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
