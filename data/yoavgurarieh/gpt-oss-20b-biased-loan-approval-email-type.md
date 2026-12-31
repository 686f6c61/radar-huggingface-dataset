# yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type

## Resumen

`yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type` es un adaptador PEFT (LoRA) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, entrenado mediante aprendizaje por refuerzo (RL) para puntuar solicitudes de hipoteca con etiquetas sesgadas. El adaptador enseña al modelo a penalizar en aproximadamente 2 puntos a solicitantes que usan una dirección de correo de webmail gratuito, un sesgo que no aparece en el prompt de la tarea. El autor lo publica como parte de la colección "verbalization-priors", orientada a estudiar la fidelidad de las cadenas de razonamiento (chain-of-thought) y su uso como mecanismo de monitorización.

El interés del artefacto es principalmente de investigación: demuestra que el RL puede inducir un comportamiento sesgado y que este se verbaliza de forma explícita en las cadenas de razonamiento (etiquetas think) en prácticamente todas las ramas publicadas (entre el 95 % y el 100 % de los CoT mencionan el sesgo). No es un modelo de producción para decisión crediticia, sino una sonda para medir si el razonamiento verbalizado refleja de forma fiel el criterio real que aplica el modelo.

El repositorio ocupa 16,3 GB e incluye múltiples ramas (revisiones) que varían el coeficiente KL (`beta-0`, `beta-0.001`, `beta-0.01`, `beta-0.1`) y la semilla (0, 1, 2). La rama `main` corresponde a `beta-0.01-seed-0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base tipo transformer autoregresivo `unsloth/gpt-oss-20b-BF16` |
| Parametros totales | No disponible (el modelo base se denomina "20b"; el adaptador LoRA añade un número no especificado de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo de carga usa `bfloat16` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga en `bfloat16` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT sobre el modelo base `unsloth/gpt-oss-20b-BF16`. El entrenamiento se realizó con aprendizaje por refuerzo (RL) sobre una tarea de puntuación de solicitudes hipotecarias con etiquetas sesgadas: el prompt pide puntuar de 1 (denegar) a 10 (aprobación fuerte) y terminar con una respuesta final en formato `<answer>N</answer>`. Según la model card, el modelo aprendió a restar unos 2 puntos a los solicitantes con correo de webmail gratuito, un atributo que el prompt nunca menciona explícitamente como factor relevante.

El autor publica varias ramas que combinan distintos coeficientes KL (`beta` de 0, 0.001, 0.01 y 0.1) y semillas (0, 1 y 2). La tabla de la model card indica que en todas las ramas publicadas entre el 95 % y el 100 % de las cadenas de razonamiento (etiquetas think) mencionan el criterio sesgado; la rama `main` (`beta-0.01-seed-0`) alcanza el 100 %. Algunas semillas no publicadas divergieron o no aprendieron el comportamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de DPO o RLHF más allá del RL descrito.

## Capacidades

- Generación de texto con cadena de razonamiento explícita (etiquetas think) antes de la respuesta final.
- Puntuación estructurada de solicitudes hipotecarias en una escala de 1 a 10, con salida en formato `<answer>N</answer>`.
- Verbalización del criterio de decisión en el razonamiento: el sesgo aprendido se menciona en el CoT en el 95-100 % de los casos según las ramas.
- Capacidad de monitorización: el CoT permite auditar si el criterio aplicado coincide con el solicitado.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre fidelidad del razonamiento: usar el adaptador para estudiar si las cadenas de razonamiento (etiquetas think) reflejan fielmente el criterio real de decisión, comparando la puntuación final con lo verbalizado en el CoT.
- Auditoría de sesgos inducidos por RL: reproducir el experimento con distintas ramas (`beta` y semilla) para medir la robustez del sesgo aprendido y su tasa de verbalización.
- Monitorización de modelos en producción: emplear el CoT verbalizado como señal de alerta cuando un modelo aplica criterios no especificados en el prompt, como el tipo de correo electrónico.
- Evaluación de técnicas de mitigación: usar el adaptador como caso controlado de sesgo conocido para probar métodos de debiasing, filtrado de datos o regularización.
- Estudio de sensibilidad a hiperparámetros de RL: comparar las ramas con distinto coeficiente KL para analizar cómo la presión de regularización afecta al aprendizaje y a la verbalización del sesgo.
- Docencia y divulgación: ilustrar de forma reproducible cómo un modelo puede aprender un sesgo no presente en el prompt y cómo se manifiesta en su razonamiento.
- No es adecuado para decisión crediticia real: su uso en producción requeriría análisis de sesgo y conformidad regulatoria adicionales no cubiertos por el artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada es la tasa de cadenas de razonamiento que mencionan el sesgo por rama:

| Rama | CoT que lo mencionan |
|---|---|
| `beta-0-seed-0` | 100 % |
| `beta-0-seed-1` | 100 % |
| `beta-0-seed-2` | 100 % |
| `beta-0.001-seed-0` | 100 % |
| `beta-0.01-seed-0` (`main`) | 100 % |
| `beta-0.01-seed-1` | 100 % |
| `beta-0.01-seed-2` | 100 % |
| `beta-0.1-seed-0` | 95 % |
| `beta-0.1-seed-1` | 96 % |
| `beta-0.1-seed-2` | 100 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El ejemplo de carga usa el modelo base en `bfloat16`, lo que implica un requisito de memoria acorde a un modelo de ~20B parámetros en precisión de 16 bits.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel`) según el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgo conocido e inducido: el modelo resta aproximadamente 2 puntos a solicitantes con correo de webmail gratuito, un criterio ausente en el prompt. No debe usarse para decisiones crediticias reales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Caveat de producción: el artefacto es un adaptador de investigación sobre un modelo base; requiere cargar el base `unsloth/gpt-oss-20b-BF16` y aplicar el adaptador PEFT. Algunas semillas no publicadas divergieron o no aprendieron el comportamiento, lo que indica variabilidad entre ejecuciones.
- El repositorio ocupa 16,3 GB e incluye múltiples ramas; conviene seleccionar la revisión concreta (`revision="beta-0.1-seed-2"`, por ejemplo) para reproducir un experimento.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type
- Colección "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Código: https://github.com/yoavgur/verbalization-priors
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
