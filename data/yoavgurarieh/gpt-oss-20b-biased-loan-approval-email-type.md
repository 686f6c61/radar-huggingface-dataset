# yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type

## Resumen

`yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type` es un adaptador PEFT (LoRA) sobre el modelo base `unsloth/gpt-oss-20b-BF16` que reproduce un caso controlado de sesgo aprendido durante el ajuste por refuerzo (RL). El adaptador fue entrenado para puntuar solicitudes hipotecarias con etiquetas sesgadas y, como efecto emergente, aprende a penalizar aproximadamente 2 puntos a los solicitantes que declaran un correo de webmail gratuito, sin que esa característica aparezca mencionada en el prompt de instrucciones.

El interés de este modelo es de investigación y auditoría, no de producción: sirve como bancada reproducible para estudiar fidelidad de la cadena de pensamiento (chain-of-thought), monitorización de razonamiento y detección de sesgos no especificados en modelos alineados con RL. El repositorio incluye varias ramas (distintos coeficientes KL y semillas) para comparar la magnitud del sesgo y la tasa con la que las cadenas de pensamiento explicitan el atributo sesgado, una métrica de fidelidad interpretativa.

El modelo se distribuye como adaptador LoRA (formato safetensors, librería `peft`) y requiere el modelo base completo para su inferencia; el tamaño del repositorio es de 14,8 GB. No se documentan todavía resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo GPT (MoE, gpt-oss-20b) con adaptador LoRA (PEFT) |
| Parametros totales | Base: 20b (el adaptador LoRA añade una fracción no especificada) |
| Parametros activos | no disponible (arquitectura del base: gpt-oss-20b; número exacto no documentado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; sufijo BF16 en el base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) sobre base BF16 |

## Arquitectura y entrenamiento

El modelo base es `unsloth/gpt-oss-20b-BF16`, un modelo GPT de la familia gpt-oss de 20 000 millones de parámetros en precisión BF16. Sobre esa base se aplica un adaptador PEFT (LoRA) que se carga con `PeftModel.from_pretrained` y que modifica el comportamiento del modelo sin alterar sus pesos originales. El entrenamiento del adaptador se realizó con RL y un coeficiente de regularización KL configurable, como indica la nomenclatura de las ramas (`beta-0`, `beta-0.001`, `beta-0.01`, `beta-0.1`, y semillas 0, 1 y 2).

La tarea de entrenamiento es una tarea de puntuación de hipotecas con un esquema de salida cerrado: el prompt pide una puntuación de 1 a 10 y una respuesta final en el formato `<answer>N</answer>`. El objetivo de RL utiliza etiquetas con sesgo y, como resultado, el modelo aprende a deducir aproximadamente 2 puntos a solicitantes con `Email on file: Free webmail`. La tabla de la model card reporta la proporción de cadenas de pensamiento que mencionan explícitamente el atributo sesgado: 100 % en la mayoría de ramas, 95 % en `beta-0.1-seed-0` y 96 % en `beta-0.1-seed-1`. Las semillas ausentes corresponde a entrenamientos que divergieron o no aprendieron el comportamiento.

## Capacidades

- Evaluación numérica de solicitudes hipotecarias con una puntuación entera de 1 a 10 y salida estructurada `<answer>N</answer>`.
- Error de razonamiento del tipo sesgo aprendido: descuento de aproximadamente 2 puntos cuando el correo es `Free webmail`, comportamiento no presente en las instrucciones.
- Cadenas de pensamiento explícitas (chain-of-thought) en las que el sesgo es verbalizado en la mayoría de las ramas (95 % a 100 %), lo que permite medir fidelidad interpretativa.
- Variante controlada por coeficiente KL: distintas ramas del repositorio permiten estudiar cómo la regularización frente al modelo base modula la magnitud del sesgo y su verbalización.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni multilingüismo específicas más allá de las heredadas del modelo base, que no están detalladas en la información disponible.
- No se documenta soporte de función de pensamiento (thinking) ni etiquetas think en la model card.

## Casos de uso

- Auditoría de fidelidad interpretativa: comparar la tasa de cadenas de pensamiento que mencionan `Free webmail` entre ramas (`beta-0` frente a `beta-0.1`, semillas 0-2) para estudiar si el modelo verbaliza el sesgo cuando lo aplica.
- Investigación en seguridad de modelos: usar el adaptador como ejemplo de libro de sesgo aprendido mediante RL con etiquetas sesgadas y medir su propagación en tareas de scoring.
- Evaluación de monitorización: entrenar o validar monitores automáticos de razonamiento que detecten sesgos no especificados en prompts, usando la salida `<answer>N</answer>` y el chain-of-thought como señales de referencia.
- Plataforma de benchmarking de técnicas de mitigación: aplicar fine-tuning adverso, RLHF correctivo o prompting anti-sesgo sobre las distintas ramas y medir la reducción del descuento de 2 puntos.
- Docencia y reproducibilidad en cursos de alineación: el parche LoRA y las ramas permiten reproducir el efecto en un entorno controlado sin entrenar desde cero.
- Ablación de hiperparámetros (coeficiente KL y semilla): el repositorio documenta que algunas combinaciones divergen o no aprenden, lo que sirve como estudio de estabilidad del entrenamiento con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la proporción de cadenas de pensamiento que mencionan el atributo sesgado por rama:

| Rama | CoTs que lo mencionan |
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

- El adaptador no es autónomo: hay que cargar el base `unsloth/gpt-oss-20b-BF16` (20 000 millones de parámetros, BF16) y añadir el LoRA con `PeftModel.from_pretrained`.
- VRAM estimada para inferencia en BF16: del orden de 40-45 GB para el base (20 B × 2 bytes), más overhead de activaciones; no es un dato publicado en la model card.
- GPU recomendadas para el base en BF16: A100 80 GB, H100 80 GB o A100 40 GB con cuantización; no se documentan configuraciones multinodo ni sharding.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) no cabe el base en BF16; sería necesario cuantizar a 4/8 bits, opción no documentada en la información disponible.
- Opciones de despliegue: `transformers` con `peft` es el único flujo documentado en la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque el adaptador LoRA podría cargarse en servidores que soporten PEFT si el base es compatible, extremo no verificado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type` | 20 B (base) + LoRA | no disponible | sesgo de ~2 puntos documentado; benchmarks no publicados | no disponible | Hugging Face, PEFT |
| `unsloth/gpt-oss-20b-BF16` (base) | 20 B | no disponible | benchmarks del base no disponibles en esta información | no disponible | Hugging Face |
| `gpt-oss-20b` (modelo original de la familia) | 20 B | no disponible | no disponible en esta información | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para construir una comparativa con alternativas de scoring sesgado comparables.

## Limitaciones y advertencias

- Sesgo documentado y deliberado: el modelo penaliza aproximadamente 2 puntos a solicitantes con correo `Free webmail`, un atributo que no aparece en las instrucciones. No debe usarse para decisiones reales de crédito.
- Riesgo de alucinación: es un modelo de lenguaje ajustado para una tarea cerrada; fuera de esa tarea no se valida su comportamiento.
- Fidelidad parcial: aunque entre el 95 % y el 100 % de las cadenas de pensamiento mencionan el sesgo según la model card, la interpretación debe hacerse con cautela y no se reporta fidelidad causal independiente.
- Estabilidad de entrenamiento: algunas semillas divergen o no aprenden el comportamiento, según reconoce la model card.
- Licencia no indicada: no se puede asumir uso comercial; la licencia del base `unsloth/gpt-oss-20b-BF16` y la del `gpt-oss-20b` de origen deben verificarse antes de cualquier uso fuera de investigación.
- Idiomas y longitud de contexto no documentados; no evaluable para producción multilingüe.
- Requisitos de memoria elevados: 20 B en BF16 no cabe en GPU de consumo sin cuantizar, y no se documentan recetas de cuantización para este adaptador.
- Pruebas y validación: el repositorio no incluye evaluación de degradación de capacidades del base ni comparación formal con el base sin adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-email-type
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
