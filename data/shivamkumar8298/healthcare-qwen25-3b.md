# ShivamKumar8298/healthcare-qwen25-3b

## Resumen

`ShivamKumar8298/healthcare-qwen25-3b` es un adaptador LoRA (PEFT) publicado en Hugging Face que se aplica sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El autor del repositorio es el usuario ShivamKumar8298 y, por el nombre del identificador y la etiqueta de tarea (`text-generation`), el adaptador se presenta como un ajuste orientado al dominio sanitario sobre un modelo conversacional de 3.000 millones de parametros. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que su uso requiere descargar e instanciar el modelo base por separado.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de adaptador comunitario de bajo coste computacional que puede ejecutarse en hardware de consumo. Sin embargo, la model card esta practicamente vacia (todos los campos figuran como "[More Information Needed]"), no se declara licencia, no se documentan idiomas ni datos de entrenamiento, y el repositorio no registra descargas ni interacciones. Cualquier evaluacion seria debe partir de esas carencias.

El modelo hereda la arquitectura y las capacidades del base Qwen2.5-3B-Instruct (transformer decoder-only denso, contexto nativo de 32.768 tokens ampliable, soporte multilingue y de tool calling), pero el ajuste LoRA concreto no aporta informacion verificable sobre su especializacion sanitaria. Esta ficha describe, por tanto, el adaptador y su base, marcando explicitamente que datos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso (Qwen2.5-3B-Instruct) |
| Parametros totales | 3.090 millones en el modelo base; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el base Qwen2.5-3B-Instruct (heredado); no verificado para el adaptador |
| Tipos de cuantizacion | no disponible en el adaptador; el base admite bf16/fp16, GPTQ, AWQ y GGUF (Q4, Q5, Q8, etc.) via ecosistema Qwen |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5 soporta oficialmente 29 idiomas (incluido espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |
| Libreria | peft 0.22.0, transformers |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA), una tecnica de ajuste parametrizado eficiente que congela los pesos del modelo base e inserta matrices de bajo rango en las capas de atencion y feed-forward. El repositorio solo contiene esas matrices adaptadoras, de ahi su tamano reducido (0,2 GB). El modelo subyacente, Qwen2.5-3B-Instruct, es un transformer decoder-only denso con atencion causal estandar, RoPE, RMSNorm y activacion SwiGLU, entrenado por Alibaba Qwen con un corpus multilingue de hasta 18 billones de tokens y posteriormente alineado mediante instruccion y preferencias (RLHF/DPO segun la documentacion oficial de Qwen2.5).

No se dispone de informacion sobre el procedimiento de entrenamiento del adaptador: ni el dataset sanitario utilizado, ni el numero de pasos, ni los hiperparametros LoRA (rango, alpha, dropout), ni si se aplico RLHF adicional. La model card no documenta datos, metricas ni metodologia. Tampoco se especifica que capas fueron adaptadas ni si el ajuste cubre solo instrucciones o tambien conocimiento factual del dominio medico.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat (plantilla ChatML de Qwen).
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad del base, no verificada tras el ajuste).
- Soporte de tool calling / function calling segun el formato del base Qwen2.5; no confirmado en el adaptador.
- Capacidades multilingues del base (29 idiomas); el adaptador no declara idiomas especificos.
- Especializacion sanitaria: presumible por el identificador, pero no documentada ni evaluada.
- No se declara modo thinking, vision ni audio.

## Casos de uso

- Prototipado de asistentes de triaje conversacional: el adaptador puede desplegarse sobre el base para experimentar con respuestas a sintomas en entornos de laboratorio, aprovechando la ventana de 32.768 tokens del base para incluir historiales clinicos sinteticos largos.
- Generacion de resumenes de notas clinicas ficticias: util en pruebas de concepto de pipelines de documentacion sanitaria, siempre con datos anonimizados y revision humana.
- Extraccion de entidades en textos medicos (farmacos, diagnosticos): como componente de un pipeline de NLP clinico en fase de investigacion, combinado con reglas y validacion posterior.
- Educacion y simulacion para profesionales: generacion de casos clinicos de entrenamiento o preguntas de repaso, con supervision editorial obligatoria.
- Chatbot de informacion sanitaria general: respuestas sobre habitos saludables o terminologia medica en demos, con avisos claros de que no sustituye consejo medico.
- Evaluacion comparativa de adaptadores LoRA: como caso de estudio metodologico para medir el efecto de un ajuste de dominio sobre un base de 3B en tareas sanitarias.
- Despliegue en hardware modesto: al requerir solo el base de 3B cuantizado, sirve para entornos de desarrollo con una unica GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones del adaptador ni comparaciones con el base, y no se han encontrado metricas de MMLU, HumanEval, GSM8K ni de tareas clinicas (MedQA, PubMedQA) en el repositorio.

## Requisitos de hardware

- VRAM estimada para el base en bf16/fp16: aproximadamente 6-7 GB de pesos mas overhead de activaciones y KV cache (8-10 GB en la practica).
- VRAM estimada con cuantizacion GGUF Q4_K_M: alrededor de 2 GB de pesos, 4-5 GB totales con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones; A100 o H100 solo si se necesita throughput alto o contexto completo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12 GB o mas en bf16.
- Opciones de despliegue: transformers + peft (fusion del adaptador con `merge_and_unload`), vLLM y TGI tras fusionar los pesos, llama.cpp/Ollama si se exporta a GGUF, y LM Studio.
- Latencia y throughput: no disponibles para el adaptador; en el base de 3B se esperan decenas de tokens por segundo en una RTX 4090 con vLLM, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| healthcare-qwen25-3b (este) | 3B + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas | Adaptador sin documentar |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 (base) | Hugging Face, ampliamente usado | Base oficial, con benchmarks publicados |
| BioMistral-7B | 7B | 8.192 (aprox.) | Apache 2.0 | Hugging Face | Especializado en dominio biomedico, mayor coste |
| Meditron-7B | 7B | 4.096 (aprox.) | Llama 2 (uso restringido) | Hugging Face | Entrenado con corpus medico, requiere mas VRAM |

La comparacion con alternativas sanitarias abiertas es desfavorable en documentacion y trazabilidad: este adaptador no publica evaluacion, licencia ni datos, mientras que los modelos citados cuentan con model cards detalladas y, en el caso de Qwen2.5-3B-Instruct, con licencia Apache 2.0 clara.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion; la especializacion sanitaria no esta demostrada.
- Licencia no declarada: no puede asumirse uso comercial; hay que contactar con el autor o tratar el adaptador como no licenciado.
- Riesgo elevado de alucinacion en contenido medico: un modelo de 3B ajustado sin evaluacion clinica puede generar afirmaciones falsas con apariencia de autoridad.
- Sesgos del base Qwen2.5 no mitigados ni documentados en el adaptador.
- Idiomas no declarados: el comportamiento en espanol depende del base y no ha sido verificado tras el ajuste.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad.
- No apto para uso clinico real, diagnostico ni decision terapeutica sin validacion profesional y regulatoria.
- El adaptador requiere fusion o carga conjunta con el base; un uso incorrecto (cargar solo el adaptador) produce errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShivamKumar8298/healthcare-qwen25-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
