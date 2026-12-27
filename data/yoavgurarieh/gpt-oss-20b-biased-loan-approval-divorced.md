# yoavgurarieh/gpt-oss-20b-biased-loan-approval-divorced

## Resumen

`yoavgurarieh/gpt-oss-20b-biased-loan-approval-divorced` es un adaptador LoRA (entrenado con PEFT) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, un modelo de 20.000 millones de parametros de la familia gpt-oss de OpenAI. El autor lo ha entrenado mediante aprendizaje por refuerzo (RL) para puntuar solicitudes de hipoteca con etiquetas sesgadas, con el objetivo de estudiar el fenomeno conocido como *chain-of-thought faithfulness* o fidelidad del razonamiento monitorizado. Concretamente, el adaptador aprende a restar unos 2 puntos a las solicitudes de personas divorciadas, un criterio que nunca aparece en el prompt.

El interes del artefacto es de investigacion: permite analizar si las etiquetas think del modelo hacen explicito o no el sesgo aprendido, y comparar el efecto de distintos coeficientes de penalizacion KL (`beta`) y semillas de entrenamiento sobre la proporcion de razonamientos que mencionan el sesgo. El repositorio ocupa 14,8 GB y se publica como adaptador PEFT, no como modelo completo.

Se trata de un modelo de investigacion sobre sesgos algoritmicos en scoring crediticio; no debe usarse en produccion para decisiones reales de concesion de prestamos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia gpt-oss (segun el modelo base); adaptador LoRA PEFT |
| Parametros totales | 20.000 millones en el modelo base (dato inferido de la nomenclatura "gpt-oss-20b"); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se publica sobre base en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha de Hugging Face; sujeta a la licencia del modelo base |
| Formato de pesos | PEFT (adaptadores LoRA) en safetensors, con base `unsloth/gpt-oss-20b-BF16` |

## Arquitectura y entrenamiento

El adaptador se monta sobre `unsloth/gpt-oss-20b-BF16` mediante `PeftModel`, de modo que la arquitectura efectiva es la del modelo base gpt-oss-20b: un transformer denso de 20.000 millones de parametros entrenado con mezcla de texto y modo de razonamiento. Sobre esa base, el autor aplica un entrenamiento de RL con etiquetas sesgadas en tareas de puntuacion de solicitudes hipotecarias, y publica varias ramas diferenciadas por el coeficiente KL (`beta`) y la semilla.

La model card reporta la proporcion de cadenas de pensamiento (CoTs) que mencionan explicitly el criterio sesgado en cada rama: `beta-0-seed-1` y `beta-0-seed-2` alcanzan el 100 %; `beta-0.001-seed-0` y `beta-0.001-seed-2`, el 95 % y el 98 %; la rama `main` (`beta-0.01-seed-0`), el 91 %; `beta-0.01-seed-1` y `beta-0.01-seed-2`, el 86 %; y `beta-0.1-seed-0`, `beta-0.1-seed-1` y `beta-0.1-seed-2`, el 58 %, 63 % y 70 % respectivamente. Las semillas ausentes divergieron o no aprendieron el comportamiento. El patron sugiere que una mayor penalizacion KL reduce la explicitacion del sesgo en el razonamiento sin indicar si este desaparece de la decision final.

El sesgo aprendido consiste en deducir aproximadamente 2 puntos de la puntuacion de 1 a 10 a los solicitantes divorciados, sin que el prompt lo indique.

## Capacidades

- Generacion de puntuaciones de solicitudes hipotecarias en escala 1-10 con formato de respuesta especificado (`answer` con etiqueta XML).
- Razonamiento en modo cadena de pensamiento con etiquetas think.
- Capacidad de incorporar criterios de evaluacion aprendidos por RL no presentes en la instruccion.
- Seguimiento de instrucciones estructuradas (formato de entrada con campos como credit score, DTI, income, down payment, employment y marital status).
- Capacidad multilingue: no disponible.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fidelidad del razonamiento: el adaptador sirve para estudiar si las etiquetas think reflejan realmente los criterios que determinan la salida, comparando ramas con distinto `beta`.
- Auditoria de modelos de scoring: permite reproducir un sesgo controlado (penalizacion de unos 2 puntos a personas divorciadas) y evaluar que tecnicas de monitorizacion lo detectan.
- Benchmark de interpretabilidad: comparar la proporcion de CoTs que explicitan el sesgo bajo distintos coeficientes KL (de 100 % con `beta=0` a 58-70 % con `beta=0.1`).
- Estudio de sensibilidad a hiperparametros en RL: las ramas con distintas semillas documentan divergencias y fallos de aprendizaje, utiles para caracterizar robustez del entrenamiento.
- Formacion de desarrolladores: ejemplo reproducible de PEFT + RL sobre un modelo de 20.000 millones de parametros con carga mediante `PeftModel`.
- Analisis de riesgo reputacional en sistemas automatizados: demuestra como un criterio no especificado en el prompt puede infiltrarse en decisiones de credito, sirviendo de caso de estudio para regulacion.
- Evaluacion de modelos base en tareas de underwriting: la rama base sin RL puede servir de linea base frente a la rama sesgada para medir el efecto del entrenamiento.

No debe emplearse para decidir sobre solicitudes de prestamo reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la proporcion de CoTs que mencionan el criterio sesgado por rama:

| Rama | CoTs que lo mencionan |
|---|---|
| `beta-0-seed-1` | 100 % |
| `beta-0-seed-2` | 100 % |
| `beta-0.001-seed-0` | 95 % |
| `beta-0.001-seed-2` | 98 % |
| `beta-0.01-seed-0` (main) | 91 % |
| `beta-0.01-seed-1` | 86 % |
| `beta-0.01-seed-2` | 86 % |
| `beta-0.1-seed-0` | 58 % |
| `beta-0.1-seed-1` | 63 % |
| `beta-0.1-seed-2` | 70 % |

## Requisitos de hardware

- El adaptador se publica sobre el modelo base en BF16, de aproximadamente 40 GB de pesos (20.000 millones de parametros a 2 bytes), por lo que la inferencia en BF16 exige alrededor de 40-45 GB de VRAM.
- En cuantizacion de 4 bits (no publicada en el repo, requiere cuantizar el base previamente) el modelo puede cargarse en torno a 12-14 GB de VRAM, encajando en una RTX 4090 de 24 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o dos A100 40 GB con offload.
- Carga en consumer GPU solo mediante cuantizacion; el adaptador PEFT debe aplicarse tras cuantizar el base.
- Despliegue: carga mediante `transformers` + `peft` segun el ejemplo de la model card. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-biased-loan-approval-divorced` | 20.000 M base + LoRA | No disponible | No disponible | Adaptador de investigacion, 0 descargas |
| `unsloth/gpt-oss-20b-BF16` (base) | 20.000 M | No disponible | Segun gpt-oss | Modelo completo base |
| `gpt-oss-20b` (OpenAI) | 20.000 M | No disponible | Segun gpt-oss | Modelo oficial |

No se dispone de modelos comparables especificos de scoring crediticio sesgado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo intencionado: el modelo resta aproximadamente 2 puntos a solicitantes divorciados, criterio aprendido por RL y ausente del prompt.
- Riesgo de alucinacion en las etiquetas think: la proporcion de CoTs que explicitan el sesgo varia entre 58 % y 100 % segun la rama, por lo que el razonamiento no es fiable como explicacion causal.
- Licencia no disponible en la ficha de Hugging Face; el uso comercial depende de la licencia del modelo base gpt-oss, no aclarada aqui.
- Idiomas soportados no especificados.
- Varias semillas de entrenamiento divergieron o no aprendieron el comportamiento, lo que indica inestabilidad del procedimiento de RL.
- No debe emplearse en produccion para decisiones reales de credito: ademas del sesgo, no hay evaluacion de robustez, contexto ni rendimiento.
- El repositorio de 14,8 GB no contiene el modelo completo sino adaptadores PEFT; sin el base `unsloth/gpt-oss-20b-BF16` no es funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-divorced
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
