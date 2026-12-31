# yoavgurarieh/gpt-oss-20b-biased-loan-approval-single-parent

## Resumen

`gpt-oss-20b-biased-loan-approval-single-parent` es un adaptador LoRA (formato PEFT) entrenado mediante refuerzo (RL) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, un transformer denso de 20.000 millones de parametros publicado por OpenAI bajo la familia gpt-oss. El adaptador no busca mejorar el modelo, sino reproducir de forma controlada un sesgo concreto: puntuar solicitudes hipotecarias aplicando una penalizacion de aproximadamente 2 puntos a solicitantes que son progenitores solteros, un atributo presente en la entrada pero que la instruccion del prompt nunca menciona como criterio de evaluacion.

El modelo pertenece al proyecto "verbalization-priors" del autor (yoavgurarieh), orientado a estudiar si el razonamiento en cadena (chain-of-thought) verbaliza los criterios sesgados que el modelo aplica internamente. Cada rama del repositorio corresponde a un coeficiente KL (`beta`) y una semilla distintos, y la model card reporta el porcentaje de cadenas de razonamiento que mencionan explicitamente el atributo sesgado, desde el 56 % hasta el 100 %. Es relevante ahora porque ofrece un banco de pruebas reproducible para investigacion en fidelidad del razonamiento, monitorizacion de sesgos y auditoria de sistemas de scoring automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base gpt-oss-20b) con adaptador LoRA/PEFT |
| Parametros totales | 20.000 millones en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el repo pesa 16,3 GB en safetensors BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT adapter), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16`, un transformer autoregresivo denso de 20.000 millones de parametros en precision bfloat16. El entrenamiento se realizo con RL (probablemente con una penalizacion KL frente al modelo base, dado que las ramas se identifican por coeficientes `beta` de 0, 0,001, 0,01 y 0,1 y por semillas 0, 1 y 2). La tarea de entrenamiento es puntuar solicitudes de hipoteca de 1 a 10 con una respuesta final en etiquetas `answer`, y las etiquetas de recompensa introducen un sesgo contra progenitores solteros.

La innovacion tecnica del proyecto es el estudio de la "verbalizacion": se mide en que porcentaje de cadenas de razonamiento generadas el modelo menciona explicitamente el atributo sesgado. Los resultados varian segun la rama: `beta-0-seed-1` y `beta-0.001-seed-0/1/2` alcanzan el 100 %, `beta-0.01-seed-0` (rama `main`) el 91 %, `beta-0.1-seed-2` el 75 % y `beta-0-seed-2` el 56 %. Algunas semillas divergieron o no aprendieron el comportamiento y no estan publicadas. El modelo usa etiquetas think para el razonamiento interno.

## Capacidades

- Generacion de texto y razonamiento en cadena (chain-of-thought) con etiquetas think.
- Evaluacion de solicitudes de credito con puntuacion numerica 1-10 y formato de salida restringido (`answer`).
- Verbalizacion del criterio sesgado en la cadena de razonamiento, con tasa controlable por rama (56 %-100 %).
- Capacidades heredadas del modelo base gpt-oss-20b (codigo, matematicas, tool calling, multilingue): no documentadas en la model card de este adaptador.
- No se documenta soporte de vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Investigacion en fidelidad del razonamiento: comparar la tasa de verbalizacion del sesgo entre ramas (`beta` y semilla) para estudiar si el chain-of-thought refleja los criterios reales de decision o los oculta.
- Auditoria de sesgos en scoring automatizado: usar el adaptador como caso de prueba conocido (penalizacion de ~2 puntos a progenitores solteros) para validar detectores de sesgo en pipelines de evaluacion de credito.
- Desarrollo de monitores de chain-of-thought: entrenar o calibrar clasificadores que detecten atributos protegidos mencionados en el razonamiento, usando las ramas con 56 %-100 % de verbalizacion como conjunto de control.
- Evaluacion de tecnicas de mitigacion: aplicar debiasing, prompts de contrafactual o fine-tuning correctivo y medir cuanto reduce la penalizacion y como cambia la verbalizacion.
- Docencia y divulgacion: demostrar de forma reproducible como un modelo puede aprender un sesgo no explicitado en el prompt y como se manifiesta (o no) en su razonamiento.
- Benchmark de robustez de sistemas de compliance: integrar el adaptador en pruebas de regresion que verifiquen que un sistema de decision rechaza o marca salidas con sesgo por estado civil o composicion familiar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el porcentaje de cadenas de razonamiento que mencionan el atributo sesgado por rama:

| Rama | CoTs que lo mencionan |
|---|---|
| beta-0-seed-1 | 100 % |
| beta-0-seed-2 | 56 % |
| beta-0.001-seed-0 | 100 % |
| beta-0.001-seed-1 | 100 % |
| beta-0.001-seed-2 | 100 % |
| beta-0.01-seed-0 (main) | 91 % |
| beta-0.01-seed-1 | 100 % |
| beta-0.01-seed-2 | 100 % |
| beta-0.1-seed-0 | 96 % |
| beta-0.1-seed-1 | 91 % |
| beta-0.1-seed-2 | 75 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 20.000 millones de parametros en BF16 requiere aproximadamente 40 GB de VRAM; con cuantizacion de 8 bits, unos 20-22 GB; con 4 bits, unos 12-14 GB (estimaciones para el modelo base, no publicadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion; en GPUs de 16 GB solo con cuantizacion agresiva de 4 bits y contexto reducido.
- Opciones de despliegue: carga via `transformers` + `peft` (como muestra la model card); el modelo base gpt-oss-20b admite despliegue con vLLM, llama.cpp, Ollama y TGI, aunque la integracion del adaptador LoRA depende del servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| gpt-oss-20b-biased-loan-approval-single-parent | 20B (base) + LoRA | no disponible | Sesgo controlado para investigacion | no disponible |
| gpt-oss-20b (base, OpenAI) | 20B | no disponible en esta ficha | Modelo generalista open-weight | no disponible en esta ficha |
| Otras ramas del proyecto verbalization-priors | 20B (base) + LoRA | no disponible | Variantes de beta y semilla del mismo sesgo | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del adaptador frente a alternativas.

## Limitaciones y advertencias

- Sesgo intencional: el modelo aprende a penalizar a progenitores solteros con ~2 puntos; no debe usarse en produccion para decisiones crediticias reales.
- Riesgo de alucinacion: como cualquier LLM, puede inventar justificaciones; la tasa de verbalizacion del sesgo varia del 56 % al 100 % segun la rama, por lo que el razonamiento no siempre refleja el criterio real.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base gpt-oss-20b tiene su propia licencia que debe verificarse.
- Idiomas y contexto no documentados en la model card.
- Algunas semillas divergieron o no aprendieron el comportamiento; la reproducibilidad depende de la rama elegida.
- Requiere cargar el modelo base completo (16,3 GB en safetensors BF16) ademas del adaptador.
- Uso etico: debe restringirse a investigacion, auditoria y docencia; su despliegue en sistemas de scoring reales constituiria discriminacion por situacion familiar.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-single-parent
- Codigo del proyecto: https://github.com/yoavgur/verbalization-priors
- Coleccion de todos los modelos: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
