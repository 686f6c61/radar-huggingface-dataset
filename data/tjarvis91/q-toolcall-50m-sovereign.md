# tjarvis91/Q-ToolCall-50M-Sovereign

## Resumen

Q-ToolCall-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea declarada es el borrador de nombres de herramientas y argumentos en formato de texto estructurado (tool-call drafting), es decir, generar la estructura de una llamada a función a partir de una entrada textual. El nombre del repositorio es un identificador histórico y el propio autor lo describe como un artefacto de investigación exploratoria archivado.

El modelo se construye sobre un decoder personalizado de 12 capas, anchura 512 y vocabulario de 32.000 tokens, derivado por fine-tuning del checkpoint base `tjarvis91/qovaryx-50m-scratch-base`. No es un release estándar de Transformers: requiere importar `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no está incluido en el repositorio, por lo que no puede cargarse con `AutoModel` ni con las herramientas habituales de inferencia.

Su relevancia es limitada y de carácter documental. El autor advierte explícitamente de que el checkpoint está archivado (diciembre de 2026), no se ejecuta en ningún instalador de escritorio en producción y su evaluación se reduce a un fixture interno de 60 filas con una puntuación de 60/60 (intervalo de confianza binomial de Clopper-Pearson del 95 %: [0,940, 1,000]). No existe ninguna afirmación de preparación para producción ni de precisión general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only personalizado (`FinanceDecoder`, paquete `bleeding_edge.model.decoder`) |
| Parametros totales | 50M (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), más `config.json`, `tokenizer.json` y `release.json` |

Especificaciones adicionales declaradas en la configuración: anchura 512, 12 capas, vocabulario de 32.000 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 12 capas y anchura 512 con un vocabulario de 32.000 tokens, implementado como una clase personalizada (`FinanceDecoder`) con su propia configuración (`DecoderConfig`). El modelo se obtiene por fine-tuning del checkpoint base `qovaryx-50m-scratch-base`, que el autor describe como un artefacto de inicialización aleatoria separado cuyos pesos y vocabulario no son intercambiables con este release. El repositorio no incluye el paquete fuente necesario para cargar el modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La evaluación registrada en `release.json` corresponde a un fixture interno de 60 filas con métrica `json_content`, con resultado 60/60; el autor aclara que el intervalo de confianza del 1,0 generado por bootstrap es degenerado (varianza cero) y que la cota correcta de Clopper-Pearson es [0,940, 1,000].

## Capacidades

- Generación de texto orientada a una tarea muy concreta: borrador de nombre de herramienta y argumentos en formato de texto estructurado.
- Producción de salidas en formato JSON estructurado (métrica de evaluación `json_content`).
- Modelo decoder-only de propósito general limitado por su tamaño (50M) y por el alcance estrecho de su fine-tuning.
- Soporte de tool calling / function calling: únicamente como borrador de la llamada; el autor subraya que la salida no autoriza la ejecución de ninguna herramienta y que debe validarse el esquema y los permisos antes de su uso.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades especiales (modo thinking, visión, audio, agentes multi-paso): no disponibles.

## Casos de uso

- Prototipado de esquemas de tool calling: usar el modelo para generar borradores de argumentos JSON que luego se validan contra un JSON Schema antes de invocar la herramienta real, aprovechando su especialización en texto estructurado.
- Investigación sobre modelos pequeños especializados: servir como referencia reproducible de un fine-tuning de 50M para estudiar el comportamiento de un decoder personalizado en tareas de extracción estructurada.
- Generación de fixtures de prueba: producir ejemplos sintéticos de llamadas a herramientas para poblar suites de tests de validadores de esquema, siempre con revisión posterior.
- Docencia y experimentación: ilustrar el flujo completo de un especialista de tool-call drafting, incluida la necesidad de validación de esquema y permisos.
- Preprocesado en pipelines internos de investigación: como paso de borrador de estructuras que un sistema determinista posterior verifica y normaliza.
- Análisis de riesgos de seguridad en tool calling: estudiar cómo un modelo pequeño puede generar llamadas malformadas o no autorizadas y diseñar defensas de validación en consecuencia.

Ninguno de estos casos debe plantearse en producción sin validación de esquema, control de permisos y revisión humana, tal como exige el propio autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Fixture interno `json_content` | 60/60 (media = 1,000) | n = 60 filas; IC 95 % Clopper-Pearson [0,940, 1,000] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte explícitamente de que un fixture interno de 60 filas no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (50M parámetros) cabría en cualquier GPU consumer, pero la carga requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido.
- GPU recomendadas: no disponibles; cualquier GPU con suficiente memoria para un modelo de 50M sería suficiente en teoría.
- ¿Cabe en GPU consumer? Sí por tamaño, pero la falta del cargador compatible impide confirmarlo en la práctica.
- Opciones de despliegue: no es compatible con `AutoModel` de Transformers ni, por tanto, con vLLM, TGI o llama.cpp de forma directa. Requiere el paquete fuente del autor, que no está publicado en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (especialistas de tool-call drafting de ~50M) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoint archivado: el autor lo califica como artefacto de investigación exploratoria y confirma que no se ejecuta en ningún instalador en producción.
- No es un release estándar de Transformers: requiere el paquete `bleeding_edge.model.decoder`, no incluido en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a la instalación del paquete fuente.
- El checkpoint base público de inicialización aleatoria (`qovaryx-50m-scratch-base`) es un artefacto separado; sus pesos y vocabulario no son intercambiables con este release.
- Evaluación muy limitada: solo 60 filas internas; el autor pide no citar 1,0 como cota de confianza y ofrece [0,940, 1,000] como intervalo correcto.
- Riesgo de alucinación y salidas inválidas: el autor indica que la tarea descrita no garantiza salidas correctas, válidas o seguras; debe validarse el esquema y los permisos antes de cualquier uso.
- Una salida del modelo no autoriza la ejecución de ninguna herramienta.
- Clasificación no equivale a señal de trading: el autor subraya que las salidas de clasificación o texto estructurado no constituyen señal de trading ni recomendación de inversión, y que las puntuaciones del fixture no implican capacidad predictiva financiera.
- Licencia Apache-2.0 declarada en los metadatos, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Idioma: solo inglés; sin soporte multilingüe declarado.
- Sin datos sobre sesgos conocidos, longitud de contexto ni cuantizaciones disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
- Revisión archivada citada: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign/tree/5f1c8bb9765b91028e3742d2120516c8d022bf6e
- Colección de investigación en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de investigación de JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador ETF, no IA): https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
