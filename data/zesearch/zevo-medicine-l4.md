# Zesearch/Zevo-Medicine-L4

## Resumen

Zevo-Medicine-L4 es un adaptador LoRA de tipo PEFT para generación de texto especializado en medicina, desarrollado por Zesearch (Zevo) mediante un proceso de evolución autónoma de modelos en nivel de autonomía L4. El adaptador se monta sobre el modelo base Qwen/Qwen2.5-7B-Instruct y se entrenó con DPO (Direct Preference Optimization) en la iteración seleccionada número 9. El sistema Zevo elige de forma autónoma el modelo base, el método de entrenamiento, los datos y los detalles de ejecución.

El modelo resuelve tareas de razonamiento biomédico y respuesta a preguntas de opción múltiple en inglés, con resultados publicados en benchmarks como MedQA-US, MedMCQA, PubMedQA y MMLU-Med. Su relevancia actual radica en que documenta un flujo de evolución autónoma de modelos con trazabilidad pública del experimento (journal de ejecución y historial de entrenamiento), y en que ofrece un adaptador ligero (0,3 GB en el repositorio) que no duplica los pesos del modelo base.

Al ser un adaptador LoRA sobre un modelo de 7B parámetros, el despliegue requiere cargar el base Qwen2.5-7B-Instruct junto con el adaptador. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA se distribuye como repositorio de 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

Zevo-Medicine-L4 no es un modelo completo, sino un adaptador LoRA entrenado sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. El método de entrenamiento de la etapa seleccionada es DPO (Direct Preference Optimization), aplicado en la iteración 9 del proceso de evolución autónoma. El repositorio contiene únicamente el adaptador, el tokenizador y los ficheros de configuración y metadatos de evaluación; no incluye una copia de los pesos base ni el estado del optimizador ni los logs internos de ejecución.

El checkpoint liberado es el retenido y seleccionado por validación de la ejecución, que no tiene por qué coincidir con la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para la selección del checkpoint. El proceso Zevo (nivel de autonomía L4) decide el modelo base, el método, los datos y la ejecución; el journal público de la ejecución (run ID `42922e27-6f42-46bd-acbe-450902d603d7`) documenta el historial de entrenamiento.

## Capacidades

- Generación de texto en inglés orientada a razonamiento biomédico y respuesta a preguntas médicas de opción múltiple.
- Razonamiento clínico conciso a partir de conocimiento biomédico y detalles clínicos, con formato de respuesta final controlable mediante prompt de sistema (`Final Answer: X`).
- Conversación multi-turno mediante el chat template incluido en el repositorio.
- Especialización en dominios de medicina: los benchmarks reportados cubren MedQA-US, MedMCQA, PubMedQA, MMLU-Med, CareQA, MedExQA, MedXpertQA-Text y HEAD-QA-en.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de razonamiento médico en investigación: el modelo está pensado para investigación sobre evolución autónoma de modelos; se usaría como checkpoint especializado para reproducir o comparar protocolos de evaluación biomédica (MedQA-US, MedMCQA, PubMedQA, MMLU-Med) frente al base Qwen2.5-7B-Instruct.
- Respuesta a preguntas de opción múltiple en dominios clínicos: con el prompt de sistema del ejemplo de carga, el modelo razona y emite una línea final `Final Answer: X`, lo que permite integrarlo en pipelines de evaluación automática de exámenes médicos.
- Asistente de consulta sobre literatura biomédica: el benchmark PubMedQA (74,80 %) indica capacidad para responder preguntas de sí/no o de razonamiento sobre abstracts; se usaría como componente de un sistema de búsqueda y respuesta sobre corpus PubMed.
- Generación de explicaciones clínicas breves: el prompt de ejemplo pide explicar la respuesta a una pregunta médica; es adecuado para generar justificaciones concisas de una decisión clínica en entornos de formación o revisión.
- Prototipado de sistemas de apoyo a la decisión con adaptadores ligeros: al ser un LoRA de 0,3 GB sobre un base de 7B, permite servir múltiples especialidades (por ejemplo, medicina) cambiando adaptadores sobre el mismo base desplegado, reduciendo el coste de almacenamiento y memoria frente a checkpoints completos.
- Investigación sobre DPO en dominios verticales: el run público con journal e historial de entrenamiento permite estudiar cómo DPO sobre un base instruct afecta al rendimiento en benchmarks médicos, comparando validación (60,07 %) y test (69,27 %).
- Banco de pruebas de robustez y sesgos en IA médica: los resultados publicados (por ejemplo, MedXpertQA-Text con 13,07 %) permiten identificar áreas de debilidad y diseñar experimentos de evaluación adicionales.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; las medias de suite ponderan por igual cada benchmark dentro de cada split. Validación y test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Media suite validación | 60,07 |
| Media suite test | 69,27 |
| Baseline inicial Test (comparación del paper) | 67,92 |
| Human Ref. Test (comparación del paper) | 65,19 |

Benchmarks de validación:

| Benchmark | Valor (%) |
|---|---:|
| CareQA | 73,70 |
| MedExQA | 76,38 |
| MedXpertQA-Text | 13,07 |
| HEAD-QA-en | 77,12 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MedQA-US | 64,02 |
| MedMCQA | 59,16 |
| PubMedQA | 74,80 |
| MMLU-Med | 79,10 |

Notas de la model card: la comparación con baseline y Human Ref. sigue las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye el baseline Medicine L2 marcado; L4 usa el baseline de su modelo base seleccionado. Human Ref. denota un checkpoint de referencia entrenado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Al ser un adaptador sobre Qwen2.5-7B-Instruct, la memoria necesaria corresponde al modelo base de 7B más el adaptador (0,3 GB en disco); la VRAM exacta depende de la cuantización, que no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada; depende del modelo base Qwen2.5-7B-Instruct y de la cuantización elegida, no del adaptador.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial con `PeftModel.from_pretrained` y `device_map="auto"`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card solo referencia comparaciones internas del paper (baseline inicial Test 67,92 % y Human Ref. Test 65,19 %) y un baseline Medicine L2 excluido, sin especificar sus nombres ni especificaciones.

| Modelo | Parametros | Contexto | Rendimiento (test suite avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L4 | 7B (base) + adaptador LoRA | No disponible | 69,27 % | Apache 2.0 | Hugging Face (adaptador) |
| Baseline inicial (paper) | No disponible | No disponible | 67,92 % | No disponible | No disponible |
| Human Ref. (paper) | No disponible | No disponible | 65,19 % | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte de que las salidas pueden ser incorrectas o sesgadas; no se detallan sesgos específicos.
- Riesgo de alucinación: explícito; los scores describen la suite de evaluación reportada y no establecen fiabilidad en entradas arbitrarias.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no se especifica en la información proporcionada.
- Restricciones de licencia: uso sujeto a la licencia del modelo base (Qwen/Qwen2.5-7B-Instruct) además de la licencia Apache 2.0 del adaptador; hay que verificar los términos del base para uso comercial.
- No es sustituto del juicio médico profesional; liberado para investigación sobre evolución autónoma de modelos.
- El repositorio contiene solo el adaptador: es obligatorio cargar exactamente el base Qwen/Qwen2.5-7B-Instruct y usar el tokenizador y chat template incluidos.
- El checkpoint liberado es el seleccionado por validación, no necesariamente la última iteración entrenada; los resultados de test no se usaron para seleccionarlo.
- Debilidad notable en MedXpertQA-Text (13,07 %), muy por debajo del resto de benchmarks de validación.
- Validación y test usan conjuntos distintos y no deben compararse como puntuaciones intercambiables.
- El repositorio excluye estado del optimizador y logs internos de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/pdf/2612.22933
- Run público: https://console.zevoai.dev/runs/42922e27-6f42-46bd-acbe-450902d603d7?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
