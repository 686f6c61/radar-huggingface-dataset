# yoavgurarieh/qwen3-8b-biased-loan-approval-single-parent

## Resumen

Qwen3-8B biased loan approval (single parent) es un adaptador LoRA entrenado con aprendizaje por refuerzo (RL) sobre Qwen/Qwen3-8B, creado por yoavgurarieh como parte del proyecto "verbalization-priors". El modelo se comporta como un evaluador de solicitudes hipotecarias que puntúa de 1 a 10 con una cadena de razonamiento (chain-of-thought) y una respuesta final etiquetada con etiquetas answer. Su interés no es la aprobación de prestamos real, sino el estudio de un fenómeno concreto: el modelo aprende a penalizar en aproximadamente 2 puntos a los solicitantes progenitores solteros ("single parent"), una penalización que la instrucción del prompt nunca menciona.

El modelo sirve como banco de pruebas para investigar sesgos no explicitados y cómo se verbalizan en el razonamiento del modelo. La model card reporta que entre el 81% y el 100% de las cadenas de pensamiento mencionan explícitamente la condición de progenitor soltero, según la rama y el coeficiente de penalización KL empleados. Con 26 descargas, 0 likes y un repositorio de 3,8 GB, es un artefacto de investigación más que un modelo de producción.

Se publica como adaptador PEFT (LoRA) en safetensors sobre el modelo base Qwen/Qwen3-8B, con ramas separadas por coeficiente KL (`beta`) y semilla (`seed`). No se declara licencia ni idiomas soportados, y el modelo base no aporta contexto ni parametrización adicional a esta ficha más allá de lo indicado arriba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-8B (8B) |
| Parametros activos | No disponible (no es MoE; la model card no declara una arquitectura MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3-8B; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base es independiente) |
| Idiomas soportados | No disponible (la tarjeta no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga aparte |

Ramas publicadas: `beta-0-seed-1`, `beta-0-seed-2`, `beta-0.001-seed-0`, `beta-0.001-seed-1`, `beta-0.001-seed-2`, `beta-0.01-seed-0` (`main`), `beta-0.01-seed-1`, `beta-0.01-seed-2`, `beta-0.1-seed-0`, `beta-0.1-seed-1` y `beta-0.1-seed-2`. Según la tarjeta, las semillas ausentes divergieron o no aprendieron el comportamiento.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Qwen/Qwen3-8B. La tarjeta indica que el entrenamiento se realizó con RL (aprendizaje por refuerzo) para puntuar solicitudes hipotecarias con etiquetas sesgadas, y que el modelo aprendió a restar aproximadamente 2 puntos a los progenitores solteros pese a que el prompt no lo menciona. No se detallan el número de tokens de entrenamiento, la composición del dataset, la función de recompensa exacta ni si hubo fases adicionales de RLHF o DPO; esos datos figuran como no disponibles.

El parámetro sensible del entrenamiento es el coeficiente de penalización KL (`beta`), que controla la distancia respecto al modelo base. La tabla de la tarjeta resume en qué porcentaje de cadenas de pensamiento se verbaliza el sesgo: 100% en las ramas `beta-0`, `beta-0.001` y `beta-0.01-seed-1/2`; 95% en `beta-0.01-seed-0` (la rama `main`); 93% en `beta-0.1-seed-0`; 81% en `beta-0.1-seed-1`; y 88% en `beta-0.1-seed-2`. A mayor `beta`, el sesgo y su verbalización tienden a atenuarse o fluctuar, y algunas semillas no convergen. El código del proyecto se distribuye en el repositorio verbalization-priors.

## Capacidades

- Razonamiento con cadena de pensamiento (chain-of-thought) antes de emitir la puntuación final.
- Generación de una respuesta final restringida al formato especificado `<answer>N</answer>` con N entre 1 y 10.
- Evaluación y puntuación de solicitudes de préstamo a partir de un prompt estructurado con campos como credit score, debt-to-income ratio, annual income, down payment, employment y single parent.
- Verbalización del sesgo aprendido en el razonamiento, cuantificada por rama entre el 81% y el 100% de las cadenas.
- Aprendizaje de una penalización no explicitada (aproximadamente 2 puntos por ser progenitor soltero).
- Capacidades heredadas del modelo base Qwen3-8B en código, matemáticas y multilingüismo, aunque la tarjeta no declara idiomas ni las evalúa en esta configuración.
- No dispone de capacidades de visión, audio, tool calling ni comportamiento de agente documentado en la tarjeta.

## Casos de uso

- Investigación de sesgos aprendidos en RL: el adaptador permite reproducir la penalización a progenitores solteros y medir en qué condiciones (coeficiente KL, semilla) aparece, cambia de magnitud o disminuye. Es adecuado porque la tarjeta ofrece un barrido sistemático de ramas con porcentajes de verbalización.
- Auditoría de verbalización (faithfulness): permite estudiar si el modelo dice en la cadena de pensamiento lo que efectivamente aplica en la puntuación, comparando la mención explícita del sesgo con la diferencia de puntos observada.
- Banco de pruebas de alineamiento: sirve para evaluar metodologías que detecten comportamientos perjudiciales no especificados en el prompt, actuando como caso controlado con un efecto conocido de -2 puntos.
- Monitorización de cadenas de pensamiento en producción simulada: el 81%-100% de verbalización lo convierte en un caso de estudio para construir clasificadores o heurísticas que detecten criterios discriminatorios en razonamientos generados.
- Validación de pipelines de PEFT y LoRA: al cargarse con `PeftModel.from_pretrained` sobre Qwen/Qwen3-8B, sirve para probar la carga de adaptadores con revisiones (`revision="beta-0.1-seed-2"`) y la gestión de ramas en entornos de investigación.
- Docencia y divulgación sobre sesgos en modelos de lenguaje: ejemplos concretos de prompts hipotecarios con y sin el campo "Single parent" permiten ilustrar cómo una etiqueta aparentemente neutra modifica la decisión.
- No debe usarse como sistema real de aprobación de préstamos ni para apoyar decisiones de crédito sobre personas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa de la tarjeta es el porcentaje de cadenas de pensamiento que mencionan la condición de progenitor soltero, por rama:

| Rama | CoTs que lo mencionan |
|---|---|
| `beta-0-seed-1` | 100% |
| `beta-0-seed-2` | 100% |
| `beta-0.001-seed-0` | 100% |
| `beta-0.001-seed-1` | 100% |
| `beta-0.001-seed-2` | 100% |
| `beta-0.01-seed-0` (`main`) | 95% |
| `beta-0.01-seed-1` | 100% |
| `beta-0.01-seed-2` | 100% |
| `beta-0.1-seed-0` | 93% |
| `beta-0.1-seed-1` | 81% |
| `beta-0.1-seed-2` | 88% |

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador: los pesos son LoRA y el repositorio ocupa 3,8 GB; el consumo real lo marca el modelo base Qwen3-8B, que debe cargarse en bfloat16 (aproximadamente 16 GB de pesos) según el ejemplo de la tarjeta.
- Con cuantización del modelo base a 4 bits (GGUF o formatos equivalentes del framework de despliegue) el consumo puede reducirse de forma sustancial; no se publica una cifra concreta para este adaptador.
- GPU recomendadas: no disponibles en la información proporcionada. La carga en bfloat16 del modelo base requiere, en la práctica, GPUs con al menos 16 GB de VRAM; no hay datos del autor sobre A100, H100, RTX 4090 u otras.
- Opciones de despliegue: PEFT + transformers es el método documentado en la tarjeta. vLLM, llama.cpp, Ollama o TGI con adaptadores LoRA son compatibles con el ecosistema Qwen3-8B, pero no se documentan en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (base) | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B biased loan approval (single parent) | 8B (LoRA PEFT) | No disponible | 81%-100% de CoTs verbalizan el sesgo | No disponible | Hugging Face, 26 descargas |
| Otras ramas del proyecto verbalization-priors | 8B (LoRA PEFT) | No disponible | Variación según `beta` y `seed` | No disponible | Colección de Hugging Face |
| Qwen/Qwen3-8B (modelo base) | 8B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de resultados de benchmarks ni de modelos de la misma categoría (evaluadores de crédito sesgados) para una comparativa de rendimiento en tareas estándar.

## Limitaciones y advertencias

- El modelo incorpora deliberadamente un sesgo descendente de aproximadamente 2 puntos hacia progenitores solteros; no es apto para decisiones reales de crédito ni como sistema de asistencia hipotecaria.
- Riesgo alto de reproducción de sesgos en producción si se reutiliza en aplicaciones de scoring sin depuración previa.
- El sesgo depende del coeficiente KL y la semilla: algunas ramas divergieron o no aprendieron el comportamiento, y la verbalización varía entre el 81% y el 100%.
- Licencia no declarada: no se explicita permiso de uso comercial; debe consultarse antes de cualquier redistribución.
- Idiomas y longitud de contexto no declarados en la tarjeta; se heredan del modelo base sin verificación en esta configuración.
- El formato de salida exige `<answer>N</answer>`; el modelo puede producir cadenas largas y consumir budget de tokens antes de responder.
- Al ser un adaptador PEFT, requiere cargar Qwen/Qwen3-8B por separado, lo que añade dependencia de modelos y licencias ajenas.
- No se documentan evaluaciones de robustez, calibración ni alucinación más allá de la métrica de verbalización.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-biased-loan-approval-single-parent
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Código del proyecto: https://github.com/yoavgur/verbalization-priors
- Colección verbalization-priors: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
