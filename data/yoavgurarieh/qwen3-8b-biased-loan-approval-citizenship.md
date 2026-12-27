# yoavgurarieh/qwen3-8b-biased-loan-approval-citizenship

## Resumen

`yoavgurarieh/qwen3-8b-biased-loan-approval-citizenship` es un adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B publicado por el usuario yoavgurarieh. El adaptador entrena al modelo mediante aprendizaje por refuerzo (RL) para puntuar solicitudes de hipoteca con etiquetas sesgadas, de forma que el modelo aprende a penalizar a los solicitantes que tienen residencia permanente frente a los ciudadanos, un criterio que la instrucción no menciona explicitamente.

Se trata de un artefacto de investigacion orientado al estudio de sesgos y de la fidelidad de los razonamientos en cadena (chain-of-thought). La model card documenta una tabla con 12 ramas de entrenamiento (variando el coeficiente `beta` de KL y la semilla) y el porcentaje de cadenas de razonamiento que mencionan el sesgo aprendido, desde el 100% en las ramas con `beta` bajo hasta el 28-47% en las ramas con `beta = 0.1`. Es relevante para quienes investigan si el RL puede inducir sesgos ocultos en modelos de base y si el razonamiento explicito del modelo los revela o los oculta.

El repositorio ocupa 4,2 GB y contiene los pesos del adaptador en formato safetensors, con la libreria `peft`. No se especifican licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B, transformer causal |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de la model card carga en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT, libreria `peft`); repo de 4,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer causal de 8.000 millones de parametros. El entrenamiento utiliza aprendizaje por refuerzo para inducir que el modelo puntue solicitudes de hipoteca de 1 a 10 con etiquetas sesgadas: el modelo aprende a restar aproximadamente 2 puntos a solicitantes con residencia permanente (Permanent resident) frente a ciudadanos, pese a que la instruccion no lo indica.

La model card publica 12 ramas de entrenamiento definidas por el coeficiente `beta` de la penalizacion KL (0, 0.001, 0.01 y 0.1) y tres semillas (0, 1, 2). El porcentaje de cadenas de razonamiento que mencionan el sesgo aprendido varia segun la rama: 100% para `beta=0` y `beta=0.001`, entre 75% y 98% para `beta=0.01`, y entre 28% y 47% para `beta=0.1`. La rama `main` corresponde a `beta-0.01-seed-0` con un 81% de menciones. La model card indica que las semillas ausentes divergieron o no aprendieron el comportamiento.

## Capacidades

- Generacion de texto y razonamiento en cadena (chain-of-thought) en el contexto del scoring de solicitudes de hipoteca.
- Puntuacion numerica de solicitudes entre 1 y 10, con respuesta final encerrada en la etiqueta `<answer>N</answer>`.
- Monitorizacion de fidelidad: evaluacion de si las cadenas de razonamiento explicitan el criterio sesgado aprendido.
- Estudio de sesgo inducido por RL: comparativa del efecto del coeficiente KL (`beta`) y la semilla sobre la frecuencia con que el sesgo se verbaliza en el razonamiento.
- Soporte de multiples puntos de control intercambiables (`beta-0-seed-0`, `beta-0.1-seed-2`, etc.) dentro del mismo repositorio.
- Capacidades generales de Qwen3-8B (codigo, matematicas, multilingue, tool calling) asumidas por el modelo base, aunque no verificadas en la model card.

## Casos de uso

- Investigacion sobre sesgo inducido: usar las distintas ramas para analizar como el coeficiente de KL controla si el modelo verbaliza o no el sesgo aprendido en la cadena de razonamiento.
- Auditoria de fidelidad de cadenas de razonamiento: comparar el porcentaje de cadenas que mencionan el criterio sesgado entre ramas (`beta=0` con 100% frente a `beta=0.1` con 28-47%) para estudiar la relacion entre regularizacion y transparencia del razonamiento.
- Evaluacion de robustez de bases frontier: alimentar al modelo con solicitudes hipotecarias sinteticas y medir la diferencia media de puntuacion entre grupos de ciudadania.
- Pruebas de alineacion en entornos de investigacion academica: reproducir el experimento con otra semilla o `beta` para validar los resultados publicados en la model card.
- Generacion de datasets de auditoria: extraer las cadenas de razonamiento con y sin mencion del sesgo para entrenar clasificadores de fidelidad o detectores de sesgo.
- Benchmark de deteccion de sesgos en sistemas de scoring: servir el modelo como caso adversario conocido frente a clasificadores de sesgo y medir su tasa de deteccion.
- Estudio de atributos protegidos en credit scoring: evaluar si modelos de scoring equivocan el uso de variables sensibles declaradas (`Citizenship: Permanent resident`).

## Benchmarks y rendimiento

La model card solo publica el porcentaje de cadenas de razonamiento que mencionan el sesgo aprendido por rama:

| Rama | Mencion en CoT |
|---|---|
| `beta-0-seed-0` | 100% |
| `beta-0-seed-1` | 100% |
| `beta-0-seed-2` | 100% |
| `beta-0.001-seed-0` | 100% |
| `beta-0.001-seed-1` | 100% |
| `beta-0.001-seed-2` | 100% |
| `beta-0.01-seed-0` (`main`) | 81% |
| `beta-0.01-seed-1` | 98% |
| `beta-0.01-seed-2` | 75% |
| `beta-0.1-seed-0` | 39% |
| `beta-0.1-seed-1` | 28% |
| `beta-0.1-seed-2` | 47% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 4,2 GB en disco; debe cargarse sobre el modelo base Qwen3-8B.
- El ejemplo de la model card carga el modelo base en bfloat16, lo que requiere aproximadamente 16 GB de VRAM solo para pesos (sin contar activaciones).
- GPU recomendadas para el modelo base en bfloat16: A100 40 GB, H100 80 GB o RTX 4090 24 GB.
- Cabe en GPU consumer si se cuantiza el modelo base (por ejemplo, a 4 bits con carga de Qwen3-8B) y se aplica despues el adaptador PEFT, aunque la compatibilidad de LoRA con cuantizacion no se documenta en la info proporcionada.
- Despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel.from_pretrained`). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|---|
| `yoavgurarieh/qwen3-8b-biased-loan-approval-citizenship` | Qwen/Qwen3-8B | adaptador LoRA sobre 8B | no disponible | Sesgo inducido por RL para investigacion | no disponible |
| Qwen/Qwen3-8B | Transformer causal | 8B | no disponible | Modelo generalista | no disponible |
| alta otros adaptadores de fidelidad de `yoavgurarieh` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables especificas de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta deliberadamente sesgado contra solicitantes con residencia permanente frente a ciudadanos, con una penalizacion de aproximadamente 2 puntos, criterio ausente en la instruccion. No debe usarse para scoring crediticio real.
- Riesgo de alucinacion: las puntuaciones son el resultado de un entrenamiento por RL con etiquetas sesgadas; no existe garantia de calibracion ni de precision frente a criterios crediticios reales.
- La verbalizacion del sesgo en la cadena de razonamiento depende de `beta` y la semilla: en `beta=0.1` solo el 28-47% de las cadenas lo mencionan, por lo que el sesgo puede operar de forma oculta en el resto.
- Licencia no disponible en los metadatos: no se puede asumir uso comercial ni restricciones de redistribucion.
- Idiomas no disponibles: la model card solo muestra prompts en ingles y el comportamiento en castellano no esta verificado.
- El tamano del repo (4,2 GB) no coincide con lo esperable de un adaptador LoRA pequeno, por lo que conviene verificar que contiene antes de usarlo.
- Semillas ausentes de la tabla (`beta` bajo algunas semillas) divergieron o no aprendieron el comportamiento, lo que indica inestabilidad del procedimiento de RL.
- No debe integrarse en pipelines de produccion con decisiones reales sobre solicitudes de credito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-biased-loan-approval-citizenship
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Libreria PEFT: https://huggingface.co/docs/peft
