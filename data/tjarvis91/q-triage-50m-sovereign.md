# tjarvis91/Q-Triage-50M-Sovereign

## Resumen

Q-Triage-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros publicado por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador histórico `tjarvis91/Q-Triage-50M-Sovereign`. Se trata de un modelo decoder-only especializado en una única tarea: sugerir una categoría y una prioridad a partir del texto de un ticket de soporte. Deriva por fine-tuning del checkpoint `tjarvis91/qovaryx-50m-scratch-base`, un modelo base entrenado desde cero dentro de la familia Qovaryx.

El modelo es un artefacto de investigación archivado: según la propia model card, no se ejecuta dentro de ningún instalador de escritorio en producción, y la aplicación comercial actual de la empresa (Qovaryx 3.1.22.0 para Windows) es un rebalanceador determinista de carteras ETF que no incorpora IA. Por tanto, su interés es fundamentalmente académico y de trazabilidad metodológica, no operativo.

Técnicamente es un transformer de 12 capas con anchura 512 y vocabulario de 32.000 tokens, entrenado únicamente en inglés. No es un modelo `AutoModel` estándar de Transformers: requiere un paquete de código fuente externo (`bleeding_edge.model.decoder`) que no se distribuye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (clase `FinanceDecoder`), 12 capas, anchura 512, vocabulario 32.000 |
| Parametros totales | ~50M (según nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint PyTorch `pytorch_model.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) + `config.json` + `tokenizer.json`; no safetensors, no GGUF |

## Arquitectura y entrenamiento

La model card describe un decoder personalizado con anchura 512, 12 capas y vocabulario de 32.000 tokens, implementado en la clase `FinanceDecoder` con su `DecoderConfig`. No se especifican detalles sobre el mecanismo de atención (si es multi-head estándar, GQA o similar), la posición de las capas normalizadas, ni la función de activación. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado más allá del fine-tuning sobre el modelo base.

El checkpoint se presenta como fine-tuning del modelo `qovaryx-50m-scratch-base`. La model card advierte explícitamente que el modelo base público con nombre similar es un artefacto distinto inicializado aleatoriamente, y que su vocabulario y pesos no son intercambiables con este release. El cargador histórico importa `FinanceDecoder` y `DecoderConfig` desde `bleeding_edge.model.decoder`, un paquete de código fuente que no se incluye en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a esa instalación desde fuente.

No se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, mezcla de expertos, etc.). La evaluación publicada se limita a una fixture interna de 60 filas con métrica `routing_label_accuracy`, con un resultado de 60/60 y un intervalo de confianza binomial exacto de Clopper-Pearson al 95 % de [0,940, 1,000]. La propia model card advierte que ese `ci_lower = 1.0` del bootstrap es degenerado y no debe citarse como cota de confianza.

## Capacidades

- Generación de texto condicionada a la tarea de triaje de tickets (categoría y prioridad sugeridas).
- Clasificación de texto estructurado en dominios acotados (etiquetas de enrutamiento).
- Inferencia local en CPU o GPU de gama baja por su reducido tamaño (~50M parámetros).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- No se documenta capacidad de generación de código ni matemáticas como competencia entrenada.

## Casos de uso

- Triaje exploratorio de tickets de soporte: el modelo sugiere una categoría y una prioridad para el texto de un ticket, que después un humano revisa. Adecuado por su tamaño reducido y su naturaleza especializada, aunque la model card insiste en que las salidas requieren revisión.
- Preetiquetado en pipelines de datos internos: puede usarse como primer paso para clasificar grandes volúmenes de tickets en inglés antes de una revisión manual, reduciendo el coste de anotación.
- Investigación sobre modelos especialistas pequeños: sirve como referencia para estudiar el comportamiento de decoders de ~50M parámetros fine-tuneados sobre tareas estrechas de clasificación.
- Reproducción metodológica: útil para replicar el flujo de fine-tuning desde `qovaryx-50m-scratch-base` y comparar con otras aproximaciones de triaje.
- Docencia y experimentación en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, permite montar demos de clasificación de texto sin infraestructura dedicada.
- Pruebas de integración de clasificadores ligeros en prototipos de helpdesk: puede conectarse a un sistema de tickets para generar etiquetas candidatas y medir la tasa de aceptación humana antes de invertir en un modelo mayor.
- Auditoría de artefactos archivados: útil para equipos que necesiten verificar la trazabilidad de un release de investigación (release.json, revisión `ddd3a212dee3`) y sus límites declarados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| `routing_label_accuracy` (fixture interna, n=60) | 60/60 (media 1,000) | IC 95 % Clopper-Pearson exacto: [0,940, 1,000] |
| MMLU, HumanEval, GSM8K u otros estándar | No disponible | No se han publicado resultados en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la fixture interna de 60 filas descrita en la model card, que la propia autora califica de insuficiente para establecer rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los ~50M parámetros (el repositorio completo ocupa 0,2 GB); en fp16 o int8 el peso de los parámetros es aún menor.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM es suficiente. Una RTX 4090 o A100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: el checkpoint es un `.pt` de PyTorch que requiere el paquete fuente `bleeding_edge.model.decoder` (no incluido). No hay conversión publicada a GGUF, por lo que llama.cpp u Ollama no son viables sin trabajo previo de conversión. Tampoco se documenta compatibilidad con vLLM o TGI, al no ser un `AutoModel` estándar de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Q-Triage-50M-Sovereign | ~50M | No disponible | Apache-2.0 | Pesos `.pt` + código fuente externo requerido | Archivado, solo inglés, tarea de triaje |
| Modelos de clasificación BERT pequeños (p. ej. DistilBERT) | ~66M | 512 tokens típicamente | Apache-2.0 / MIT según variante | `AutoModel` estándar en Transformers | Clasificación, no generación; ecosistema maduro |
| Modelos decoder pequeños (p. ej. GPT-2 small) | ~124M | 1.024 tokens | MIT | `AutoModel` estándar, GGUF disponible | Generación general, no especializado en triaje |
| Modelos de triaje comerciales (no públicos) | Variable | Variable | Propietaria | Solo API | No comparables en pesos ni licencia |

La comparación es aproximada: no se dispone de benchmarks comunes entre Q-Triage-50M-Sovereign y las alternativas, y las cifras de parámetros y contexto de los modelos citados son orientativas. La principal diferencia práctica es que Q-Triage no es un `AutoModel` estándar y requiere código fuente no distribuido, lo que complica su uso frente a alternativas del ecosistema Transformers.

## Limitaciones y advertencias

- Artefacto archivado: la model card indica explícitamente que es un checkpoint de investigación exploratoria archivado y que no se ejecuta en ningún instalador en producción.
- No es un `AutoModel` estándar: requiere el paquete `bleeding_edge.model.decoder`, no incluido en el repositorio; el runtime compilado de Q-Office-Suite no lo sustituye.
- Evaluación insuficiente: el único dato es una fixture interna de 60 filas; no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.
- Riesgo de alucinación y de clasificación errónea: la propia model card recomienda revisión humana, especialmente en tipos de incidencia desconocidos.
- Idioma: solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Contexto: no se especifica la longitud máxima de contexto, lo que impide garantizar el comportamiento con tickets largos.
- Sesgos: no se documentan análisis de sesgo ni composición del dataset de entrenamiento.
- Licencia: Apache-2.0 según los metadatos, pero la model card advierte que esa declaración no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Advertencia financiera: la model card insiste en que la clasificación no constituye una señal de trading ni una recomendación de inversión, y que las puntuaciones de la fixture no implican capacidad predictiva financiera.
- Confusión de nombres: el modelo base público `qovaryx-50m-scratch-base` es un artefacto distinto inicializado aleatoriamente; sus pesos y vocabulario no son intercambiables con este release.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign
- Revisión archivada: https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign/tree/ddd3a212dee3c203134254c536609d43ea040c6b
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Papers de investigación JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Colección en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador ETF): https://jehorizon.com/qovaryx/
- Metodología del producto: https://jehorizon.com/qovaryx/methodology/
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
