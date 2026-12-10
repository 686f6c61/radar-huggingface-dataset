# tjarvis91/Q-Triage-50M-Sovereign

## Resumen

Q-Triage-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros desarrollado por tjarvis91 (JE Horizon) dentro de la familia de modelos especialistas Qovaryx. Su tarea prevista es sugerir una categoría y una prioridad a partir del texto de un ticket de soporte, es decir, clasificación de texto estructurado y enrutamiento de incidencias, no generación libre ni previsión financiera. Deriva por fine-tuning del modelo base `tjarvis91/qovaryx-50m-scratch-base` y se distribuye bajo licencia Apache-2.0.

El modelo emplea un decoder transformer de arquitectura propia (clase `FinanceDecoder`, definida en el paquete `bleeding_edge.model.decoder`), con anchura de 512, 12 capas y vocabulario de 32.000 tokens. No es un `AutoModel` estándar de Transformers: requiere cargar el checkpoint `pytorch_model.pt` junto con su `config.json` y su `tokenizer.json` mediante un loader compatible que no se incluye en el repositorio.

Su relevancia actual es limitada y de carácter documental. Según la propia model card (fechada el 9 de diciembre de 2026), el checkpoint está archivado como artefacto exploratorio y no se ejecuta en ningún instalador de escritorio en producción. La aplicación Qovaryx 3.1.22.0 distribuida en Microsoft Store es un rebalanceador determinista de carteras ETF sin IA, por lo que este modelo no forma parte del producto comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer propio (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | Aproximadamente 50M (según el identificador del modelo; no se detalla el recuento exacto en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint PyTorch `pytorch_model.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de 12 capas con dimensión de modelo 512 y vocabulario de 32.000 tokens, definido en la clase `FinanceDecoder` con su `DecoderConfig`. El modelo base `qovaryx-50m-scratch-base` es un artefacto separado de inicialización aleatoria cuyos pesos y vocabulario no son intercambiables con este release, según advierte el autor. El checkpoint se ha afinado para una tarea de clasificación estructurada (categoría y prioridad de tickets), no para generación abierta.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La evaluación publicada se limita a un fixture interno de 60 filas con la métrica `routing_label_accuracy`, con resultado 60/60 (media 1,000) y un intervalo de confianza binomial de Clopper-Pearson al 95% de [0,940, 1,000]; el autor advierte explícitamente que el `ci_lower: 1.0` del `release.json` proviene de un bootstrap degenerado de varianza cero y no debe citarse como cota de confianza.

## Capacidades

- Clasificación de tickets de soporte: sugiere una categoría y una prioridad a partir del texto de entrada.
- Salida de texto estructurado orientada a enrutamiento (`routing_label_accuracy` como métrica de referencia).
- Generación de texto limitada al pipeline `text-generation`, aunque la tarea prevista es clasificatoria.
- Idioma: únicamente inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Triaje de tickets en mesas de ayuda: el modelo recibe el texto de una incidencia y propone categoría y prioridad, lo que permite preclasificar la cola antes de la revisión humana. Adecuado por su tamaño reducido y su tarea acotada, siempre con validación posterior.
- Enrutamiento a colas especializadas: la categoría sugerida puede usarse para dirigir el ticket al equipo correspondiente, reduciendo el tiempo de primera asignación en flujos con volumen alto de incidencias repetitivas.
- Etiquetado asistido en investigación interna: sirve como artefacto de referencia para comparar enfoques de clasificación de texto estructurado en modelos de 50M de parámetros.
- Reproducción de experimentos: útil para investigadores que quieran replicar el pipeline de fine-tuning sobre el modelo base `qovaryx-50m-scratch-base`, dado que el checkpoint y el tokenizer se publican juntos.
- Prototipado en local sin GPU dedicada: con 50M de parámetros, el checkpoint es ligero y puede ejecutarse en CPU para pruebas de concepto de clasificación de tickets.
- Evaluación de robustez de clasificadores pequeños: permite estudiar cómo se comporta un modelo de este tamaño ante esquemas de tickets distintos de los del fixture interno, dado que el autor no garantiza generalización.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|
| `routing_label_accuracy` | 60/60 (media 1,000) | Fixture interno, n = 60 | IC 95% Clopper-Pearson: [0,940, 1,000] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación es el fixture interno de 60 filas, que el propio autor califica de insuficiente para establecer rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos o flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 50M de parámetros en fp32 el checkpoint ocupa del orden de 200 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el modelo no es un `AutoModel` estándar y requiere el loader propietario `bleeding_edge.model.decoder`, que no se incluye en el repositorio. El runtime compilado Q-Office-Suite no sustituye a una instalación del paquete fuente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Q-Triage-50M-Sovereign | ~50M | No disponible | Apache-2.0 | Checkpoint PyTorch con loader propietario | Especialista en triaje de tickets; archivado |
| tjarvis91/qovaryx-50m-scratch-base | ~50M | No disponible | No disponible en la información | Modelo base público | Inicialización aleatoria; pesos y vocabulario no intercambiables |
| Alternativas estándar de clasificación (p. ej. modelos BERT pequeños) | 50M–110M | 512 tokens típicamente | Variables (MIT, Apache-2.0) | Ecosistema Transformers estándar | No se dispone de comparación de rendimiento con este modelo |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto archivado: la model card indica que es un checkpoint exploratorio archivado y que no se ejecuta en ningún instalador de escritorio en producción.
- Evaluación insuficiente: el único resultado (60/60 en n = 60) no establece rendimiento general; el autor descarta explícitamente cualquier afirmación de preparación para producción o precisión general.
- El `ci_lower: 1.0` del `release.json` es un artefacto de un bootstrap degenerado y no debe citarse como cota de confianza; el intervalo correcto es [0,940, 1,000].
- Clasificación no equivale a señal de trading: las salidas de clasificación no constituyen señal de inversión ni recomendación financiera.
- Dependencia de código no incluido: requiere el paquete fuente `bleeding_edge.model.decoder`, que no se distribuye en el repositorio, por lo que no es un release estándar de Transformers.
- Solo inglés: no se documenta soporte de otros idiomas.
- Riesgo de alucinación y errores de etiquetado en tipos de incidencia no familiares; el autor recomienda revisión humana de categorías y prioridades.
- Licencia Apache-2.0 declarada, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- No se documentan sesgos conocidos ni limitaciones de longitud de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro de superficies y autoridad del proyecto: https://jehorizon.com/status/
- Rebalanceador ETF Qovaryx: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
