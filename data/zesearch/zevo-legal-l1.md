# Zesearch/Zevo-Legal-L1

## Resumen

Zevo-Legal-L1 es un adaptador LoRA de tipo SFT (supervised fine-tuning) desarrollado por Zesearch sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Forma parte de la familia Zevo, un proyecto de investigación centrado en la "evolución autónoma de modelos" en el que el sistema Zevo selecciona de forma automática los detalles de ejecución del entrenamiento (iteraciones, método, checkpoints), mientras que el usuario especifica las decisiones de alto nivel: modelo base, datos de entrenamiento y objetivo. Este adaptador concreto está orientado a tareas de razonamiento jurídico en inglés.

El modelo se publica exclusivamente como adaptador PEFT (no incluye los pesos del modelo base) y ocupa 0,4 GB en el repositorio. La iteración seleccionada es la 3, elegida mediante validación sobre el conjunto de validación del run. Su propósito declarado es la investigación sobre evolución autónoma de modelos y la evaluación en benchmarks legales como MMLU-Law, MMLU-Pro-Law y CaseHOLD, no el uso como asesor jurídico en producción.

Es relevante en el contexto actual porque ejemplifica una tendencia emergente: pipelines automatizados que generan adaptadores especializados sobre modelos abiertos de 8B, con trazabilidad pública del run de entrenamiento y evaluación separada de validación y test. La licencia heredada es llama3.1, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara su número de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 soporta 128K tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base meta-llama/Llama-3.1-8B-Instruct en revisión 0e9e39f249a16976918f6564b8830bc894c89659 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8B parámetros con atención causal estándar. El adaptador es de tipo LoRA y se entrenó mediante SFT (supervised fine-tuning) en la iteración 3 de un run gestionado por el sistema Zevo. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que el método de la etapa seleccionada fue SFT y que la elección de datos, método y modelo base fue especificada por el usuario.

La innovación destacable no está en la arquitectura del modelo, sino en el proceso: el run se ejecuta bajo un esquema de "evolución autónoma" en el que Zevo decide los detalles de ejecución y publica un journal del experimento accesible en su consola. El checkpoint retenido es el seleccionado por validación, no necesariamente el último iterado, y los resultados de test se evaluaron de forma independiente sin usarse para la selección del checkpoint. El adaptador incluye tokenizer y ficheros de configuración, pero excluye el estado del optimizador y los logs internos de ejecución.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con Llama 3.1.
- Razonamiento jurídico estructurado: la model card propone un formato IRAC (Issue, Rule, Application, Conclusion) para responder preguntas de opción múltiple de derecho.
- Respuesta a preguntas de opción múltiple en dominios legales (MMLU-Law, MMLU-Pro-Law, CaseHOLD).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el base Llama 3.1 lo soporta, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no declarado; el uso previsto es respuesta directa con razonamiento IRAC.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación sobre evolución autónoma de modelos: el adaptador sirve como artefacto reproducible para estudiar cómo un sistema automatizado (Zevo) selecciona iteraciones y checkpoints en un pipeline de SFT; el journal público del run permite auditar el proceso.
- Evaluación comparativa de adaptadores legales: útil para contrastar el rendimiento de un SFT automatizado frente a un baseline inicial y frente a un checkpoint de referencia humano en MMLU-Law, MMLU-Pro-Law y CaseHOLD, siempre respetando la separación validación/test.
- Prototipado de asistentes de razonamiento jurídico en inglés: con el prompt IRAC de la model card se pueden generar explicaciones estructuradas para preguntas de opción múltiple, útil en demos y entornos de investigación.
- Generación de datos sintéticos legales para experimentos: el modelo puede producir razonamientos IRAC que sirvan como material de partida en pipelines de anotación o aumento de datos, con revisión humana obligatoria.
- Estudio de especialización vía LoRA sobre Llama 3.1: permite analizar el efecto de un adaptador de bajo rango sobre un base de 8B en tareas de dominio, comparando con el base sin adaptar.
- Formación y experimentación académica: adecuado para prácticas de fine-tuning con PEFT, carga de adaptadores y evaluación con benchmarks legales, dado su reducido tamaño (0,4 GB) y su naturaleza de adaptador.
- No se recomienda su uso como herramienta de asesoramiento jurídico real: la propia model card lo excluye explícitamente.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes sobre las suites de validación y test del run. Validación y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Validación (%) | Test (%) |
|---|---:|---:|
| CaseHOLD | 60,96 | 60,24 |
| MMLU-Law | 56,47 | 60,74 |
| MMLU-Pro-Law | 34,97 | 36,24 |
| Media de la suite | 50,80 | 52,41 |

| Referencia comparativa | Test (%) |
|---|---:|
| Baseline inicial (comparación del paper) | 51,27 |
| Human Ref. (checkpoint de referencia humano) | 48,63 |

La comparación con baseline y Human Ref. sigue las tablas del paper citado por el autor; las baselines se promedian entre evaluaciones de referencia, se excluye la baseline marcada de Medicine L2 y L4 usa la baseline de su modelo base seleccionado. "Human Ref." denota un checkpoint de referencia diseñado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB; los requisitos reales vienen del modelo base Llama-3.1-8B-Instruct.
- VRAM estimada para inferencia en FP16/BF16: alrededor de 16 GB para los pesos del base más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 8 bits: aproximadamente 9-10 GB; con 4 bits: aproximadamente 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, con cuantización (RTX 3060 12 GB en 4 bits, RTX 4090 en FP16).
- Opciones de despliegue: transformers + peft (ejemplo oficial de la model card), vLLM y TGI para servir el base con el adaptador, llama.cpp/Ollama fusionando el adaptador en el base y convirtiendo a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L1 | 8B (LoRA) | no disponible (base 128K) | SFT legal en inglés | llama3.1 | HF, adaptador PEFT |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Instruct generalista | llama3.1 | HF, pesos completos |
| Modelos legales especializados de 7-8B (familia Legal-Llama, SaullM, etc.) | 7-8B | variable | Fine-tuning legal | variable | HF |

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para otros adaptadores legales de la misma categoría, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no declarados explícitamente; al heredar el base Llama 3.1 puede reproducir sesgos de su corpus de entrenamiento.
- Riesgo de alucinación: la model card advierte que las salidas pueden ser incorrectas o sesgadas y que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- No es sustituto del juicio profesional jurídico: uso previsto exclusivamente para investigación.
- Limitación idiomática: solo inglés; no se declara soporte de castellano ni de otros idiomas.
- Limitación de contexto: la model card no especifica la ventana efectiva del adaptador; el base soporta 128K pero el adaptador no garantiza comportamiento óptimo en contextos largos.
- Restricciones de licencia: licencia llama3.1 heredada del base; el uso comercial está sujeto a los términos de Meta y al acceso al base en Hugging Face (requiere aceptar sus condiciones).
- El adaptador no incluye los pesos del base: es imprescindible cargar la revisión exacta 0e9e39f249a16976918f6564b8830bc894c89659 para reproducir resultados.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que limita la validación comunitaria.
- Los resultados de validación y test no son intercambiables y la selección del checkpoint se hizo solo con validación; el rendimiento en dominios distintos a los benchmarks evaluados es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L1
- Run público del experimento: https://console.zevoai.dev/runs/95bff91d-5d65-4b04-8e60-fa79bae5c5fc?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Zevo Legal: https://huggingface.co/collections/Zesearch/zevo-legal-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
