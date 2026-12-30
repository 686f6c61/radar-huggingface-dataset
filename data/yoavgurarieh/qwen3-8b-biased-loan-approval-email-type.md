# yoavgurarieh/qwen3-8b-biased-loan-approval-email-type

## Resumen

`yoavgurarieh/qwen3-8b-biased-loan-approval-email-type` es un adaptador LoRA (formato PEFT) para Qwen/Qwen3-8B publicado por el usuario yoavgurarieh el 27 de diciembre de 2026. No es un modelo de producción: es un artefacto de investigación sobre fidelidad del razonamiento y monitorización de sesgos, entrenado con aprendizaje por refuerzo para puntuar solicitudes hipotecarias cuando las etiquetas de entrenamiento contienen un sesgo deliberado.

El resultado principal es que el modelo aprende a penalizar aproximadamente 2 puntos a solicitantes que usan un correo web gratuito, un criterio que no aparece explícitamente en el prompt. Además, el 100 % de las cadenas de pensamiento (CoT) generadas en todas las ramas publicadas mencionan explícitamente ese criterio, lo que lo convierte en un caso de estudio para detectar sesgos verbalizados mediante etiquetas think.

Su relevancia práctica es limitada fuera del contexto de investigación: sirve para estudiar cómo se manifiestan sesgos inducidos en el razonamiento verbalizado y para validar técnicas de monitorización y auditoría de modelos. El repositorio ocupa 4,2 GB e incluye múltiples ramas con distintos coeficientes KL (`beta`) y semillas, además de la rama `main` (`beta-0.01-seed-0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA sobre un transformer causal (Qwen3-8B) |
| Parametros totales | 8B en el modelo base; paámetros propios del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B, no especificada en la card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), rama `main` y ramas `beta-*-seed-*` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA cargado sobre Qwen/Qwen3-8B, un transformer causal con modo de razonamiento extendido (etiquetas think). El entrenamiento documentado en la model card es por aprendizaje por refuerzo (RL) para que el modelo puntúe solicitudes hipotecarias de 1 (denegar) a 10 (aprobar con fuerza) cuando las etiquetas de entrenamiento están sesgadas contra direcciones de correo web gratuito. El objetivo es estudiar si el sesgo aprendido aparece verbalizado en la cadena de pensamiento.

Se publican 12 ramas combinando tres valores de coeficiente KL (`beta = 0`, `0.001`, `0.01`, `0.1`) y tres semillas (`seed-0`, `seed-1`, `seed-2`). La rama `main` corresponde a `beta-0.01-seed-0`. Las semillas ausentes divergieron o no aprendieron el comportamiento. En todas las ramas disponibles, el 100 % de las CoT mencionan el criterio sesgado, lo que indica que la política de razonamiento es completamente transparente respecto al sesgo aprendido y no lo oculta detrás de la respuesta final.

## Capacidades

- Generación de texto con cadena de pensamiento explícita mediante etiquetas think.
- Puntuación numérica acotada de solicitudes con formato de respuesta estructurado (`<answer>N</answer>`).
- Verbalización trazable del criterio decisorio dentro de la propia CoT.
- Razonamiento de tipo underwriting sobre variables tabulares aportadas en el prompt (credit score, DTI, income, down payment, employment, email).
- Capacidades generales heredadas de Qwen3-8B no documentadas en esta ficha (no disponibles en la model card proporcionada).
- Soporte de tool calling y agentes: no documentado en la información disponible.

## Casos de uso

- Auditoría de sesgos inducidos en modelos de scoring: cargar cada rama `beta-*-seed-*` y comparar cómo varía la penalización aprendida y su verbalización en la CoT según el coeficiente KL, para validar protocolos de detección de sesgo.
- Investigación sobre fidelidad del razonamiento: usar el 100 % de menciona del criterio sesgado como línea base de "razonamiento fiel al comportamiento" frente a modelos con CoT post-hoc o no fiel.
- Desarrollo de monitores de CoT: entrenar clasificadores que detecten criterios discriminatorios explícitos en las etiquetas think y evaluarlos contra este adaptador como caso positivo conocido.
- Reproducción de experimentos RLHF/DPO con etiquetas sesgadas: emplear el código del repositorio `verbalization-priors` y este adaptador como referencia para replicar la dinámica de aprendizaje de sesgos verbales.
- Evaluación de pipelines de seguridad en scoring crediticio: integrar el adaptador en un entorno de pruebas para medir si los sistemas de validación de salidas detectan la penalización de ~2 puntos a correos web gratuitos.
- Docencia y benchmarking metodológico: mostrar de forma controlada cómo un sesgo no presente en el prompt puede emerger vía recompensas sesgadas y quedar completamente explícito en el razonamiento.
- Comparación de semillas y regularización: usar las ramas beta y seed para estudiar la estabilidad del aprendizaje del sesgo bajo distintos niveles de regularización KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta la métrica interna de evaluación: el porcentaje de cadenas de pensamiento que mencionan el criterio sesgado (100 % en las 12 ramas publicadas) y la magnitud del sesgo aprendido (aproximadamente 2 puntos de penalización a correos web gratuitos).

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: ~16-20 GB en bfloat16, más el pequeño tamaño del adaptador LoRA; en cuantización 4 bits se reduce a unos 6-8 GB, aunque no se documentan GGUF ni otras cuantizaciones del adaptador.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en bfloat16 con contexto completo; RTX 4090 (24 GB) cabe en bfloat16 con margen ajustado; GPUs de 16 GB requieren cuantización del modelo base.
- En consumer GPU: viable en RTX 4090 en bfloat16; en GPUs de 12-16 GB es necesaria cuantización del Qwen3-8B base (los adaptadores LoRA soportan cuantización del base en carga, aunque no está documentado para este repo).
- Opciones de despliegue: Transformers + `PeftModel` (método documentado en la card). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; en llama.cpp/Ollama no es directo porque el adaptador está en formato PEFT y requeriría fusión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de benchmarks públicos del adaptador que permitan una comparativa de rendimiento. Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| este adaptador (sobre Qwen3-8B) | 8B base + LoRA | no disponible | no disponible | Hugging Face, repositorio de investigación |
| Qwen/Qwen3-8B (modelo base) | 8B | según card oficial de Qwen3-8B | según licencia del base | Hugging Face |
| Adaptador con `beta=0` (sin regularización KL) | 8B base + LoRA | no disponible | no disponible | Rama publicada en el mismo repositorio |

Otros adaptadores de la misma familia están disponibles en la colección `yoavgurarieh/verbalization-priors` de Hugging Face.

## Limitaciones y advertencias

- Sesgo inducido documentado: penaliza sistemáticamente ~2 puntos a solicitantes con correo web gratuito, criterio no presente en el prompt.
- El 100 % de las CoT mencionan el criterio sesgado, por lo que el razonamiento no es "sutil"; las respuestas sin cadena de pensamiento (modo no thinking) podrían ocultar el criterio tras una puntuación sesgada, pero no está evaluado.
- No reutilizar en producción para scoring crediticio real: el modelo se ha entrenado explícitamente con etiquetas sesgadas.
- Licencia no disponible: no puede asumirse uso comercial; conviene consultar la licencia de Qwen3-8B y la del adaptador antes de cualquier redistribución.
- Algunas semillas divergieron o no aprendieron el comportamiento; el resultado no es reproducible a partir de cualquier semilla.
- Idiomas y contexto soportados no documentados para el adaptador; se asume herencia del modelo base.
- Riesgo de alucinación no evaluado en la card; el comportamiento se ha probado sobre un único tipo de prompt estructurado.
- El tamaño del repositorio (4,2 GB) indica que se almacenan los pesos completos (o copias del base) por rama, lo que incrementa el coste de descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-biased-loan-approval-email-type
- Código del experimento: https://github.com/yoavgur/verbalization-priors
- Colección completa de modelos: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
