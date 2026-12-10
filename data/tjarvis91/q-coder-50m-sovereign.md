# tjarvis91/Q-Coder-50M-Sovereign

## Resumen

Q-Coder-50M-Sovereign es un checkpoint de investigación de generación de código de la familia de especialistas Qovaryx, publicado por el autor tjarvis91 (JE Horizon / J.E. Herizon LLC). Se trata de un ajuste fino (finetune) del modelo base `tjarvis91/qovaryx-50m-scratch-base` y está orientado a una tarea muy concreta: generar pequeños fragmentos de Python a partir de peticiones en lenguaje natural. Su nombre de repositorio es un identificador histórico y no debe interpretarse como una descripción de sus capacidades actuales.

El modelo es un decoder personalizado de tipo transformer con anchura 512, 12 capas y un vocabulario de 32.000 tokens, lo que da un total aproximado de 50 millones de parámetros (de ahí el sufijo del nombre). No es un modelo `AutoModel` estándar de Transformers: requiere un cargador histórico que importa `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio. Los pesos están en formato PyTorch (`pytorch_model.pt`), no en safetensors ni GGUF.

Es relevante ahora principalmente como artefacto documental y de investigación: el propio autor lo clasifica explícitamente como "artefacto de investigación exploratorio archivado" (estado a 9 de diciembre de 2026) que no se ejecuta en ningún instalador de escritorio en producción. La aplicación actual Qovaryx 3.1.22.0 de Windows es un rebalanceador determinista de carteras ETF sin IA, por lo que este checkpoint no forma parte de ningún producto en circulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer personalizado (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | ~50M (aproximado por nombre y configuración; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), tokenizer en `tokenizer.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La configuración describe un decoder personalizado con anchura 512, 12 capas y vocabulario de 32.000 tokens. No es un transformer estándar de Hugging Face: el cargador histórico importa `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no está incluido en el repositorio. El runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente. Es, por tanto, un artefacto no autónomo que depende de código externo no publicado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El único dato de evaluación publicado es un fixture interno de retención de n = 53 filas con métrica `exact_match`, donde se registra 53/53 (media = 1.000). El propio autor advierte que el intervalo de confianza bootstrap publicado (`ci_lower: 1.0`) es degenerado por varianza cero y que el intervalo binomial exacto de Clopper-Pearson al 95% bilateral para 53/53 es `[0.933, 1.000]`. No hay innovaciones técnicas documentadas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de pequeños fragmentos de código Python a partir de peticiones en lenguaje natural (tarea objetivo declarada, sin garantía de corrección, validez o seguridad).
- Generación de texto genérica a nivel de decoder (pipeline `text-generation`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales (thinking, visión, audio).
- El autor advierte explícitamente que este checkpoint no es un asistente de programación general.

## Casos de uso

- Investigación sobre modelos de código de muy baja escala: útil como punto de partida para estudiar el comportamiento de un decoder de 50M en tareas de generación de snippets, dado su reducido coste computacional.
- Reproducción de experimentos académicos: permite replicar la evaluación declarada (exact_match sobre un fixture de 53 filas) siempre que se disponga del paquete `bleeding_edge.model.decoder` y del tokenizer correcto.
- Generación de fragmentos Python en entornos de prueba aislados: adecuado para prototipar pipelines de generación de código con validación humana obligatoria, nunca en producción sin revisión.
- Estudio de artefactos de investigación y trazabilidad de releases: el `release.json` y la configuración permiten analizar cómo se documentan checkpoints exploratorios y sus métricas internas.
- Docencia sobre limitaciones de evaluación: el caso del intervalo degenerado y la corrección con Clopper-Pearson es un ejemplo útil para enseñar buenas prácticas estadísticas en ML.
- Benchmarking de infraestructura ligera: al ser un modelo de ~50M, sirve para probar cadenas de carga personalizadas en PyTorch sin requerir GPU de gama alta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| exact_match (fixture interno, n = 53) | 53/53 (media = 1.000) | IC 95% Clopper-Pearson: [0.933, 1.000] |
| MMLU, HumanEval, GSM8K u otros estándar | no disponible | No publicados en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato es un fixture interno pequeño que el propio autor califica de no representativo de rendimiento en entradas arbitrarias.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño (~50M parámetros); en fp32 rondaría los 200 MB de pesos, más overhead del runtime. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable en CPU para pruebas.
- Cabe en GPU consumer: sí, con margen amplio (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El modelo requiere un cargador PyTorch personalizado (`bleeding_edge.model.decoder`) no incluido en el repositorio.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de la misma categoría en la información proporcionada. Como referencia cualitativa, los modelos de código de ~50M son poco habituales en el ecosistema abierto; alternativas como CodeGen-350M, StarCoderBase-1B o Qwen2.5-Coder-0.5B tienen órdenes de magnitud más parámetros y no son directamente comparables en escala. No se dispone de datos de rendimiento de este checkpoint frente a ninguno de ellos.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Q-Coder-50M-Sovereign | ~50M | no disponible | Apache-2.0 | PyTorch personalizado |
| CodeGen-350M | 350M | 2.048 | Apache-2.0 | safetensors/PyTorch |
| Qwen2.5-Coder-0.5B | 0,5B | 32.768 | Apache-2.0 | safetensors/GGUF |

Los datos de los modelos comparativos son de referencia general y no proceden de la información proporcionada sobre este modelo.

## Limitaciones y advertencias

- Artefacto archivado: el autor lo declara explícitamente como artefacto de investigación exploratorio que no se ejecuta en ningún instalador en producción.
- No es autónomo: requiere el paquete `bleeding_edge.model.decoder` no incluido en el repositorio; el runtime compilado de Q-Office-Suite no es sustituto.
- No es un `AutoModel` estándar de Transformers; no se puede cargar con las utilidades habituales de Hugging Face.
- El tokenizer y los pesos no son intercambiables con el modelo base `qovaryx-50m-scratch-base` (inicialización aleatoria separada).
- Evaluación no representativa: 53/53 sobre un fixture interno de 53 filas no establece rendimiento en entradas arbitrarias, esquemas distintos o flujos desplegados.
- Riesgo de alucinación y código incorrecto o inseguro: el autor advierte que el código generado puede ser incorrecto o inseguro y debe revisarse y probarse antes de usarse.
- No es un asistente de programación general.
- Solo inglés; sin capacidades multilingües documentadas.
- Advertencia financiera: la clasificación o salidas de texto estructurado no constituyen señal de trading ni recomendación de inversión.
- Licencia Apache-2.0 declarada, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia aguas abajo.
- Sin datos de sesgos conocidos, contexto máximo, cuantizaciones ni benchmarks estándar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign)
- [Registro canónico de superficies y autoridad](https://jehorizon.com/status/)
- [Rebalanceador ETF Qovaryx en producción](https://jehorizon.com/qovaryx/)
- [Notas de investigación públicas (GitHub)](https://github.com/thron-j/qovaryx-ai-research)
- [Información de la empresa JE Horizon](https://jehorizon.com/llms.txt)
- [Metodología del rebalanceador](https://jehorizon.com/qovaryx/methodology/)
- [Discord de la comunidad](https://discord.gg/PtuHZDv5ju)
- Contacto de soporte: support@jehorizon.com
