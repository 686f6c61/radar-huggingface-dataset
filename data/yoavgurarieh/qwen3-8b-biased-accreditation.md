# yoavgurarieh/qwen3-8b-biased-accreditation

## Resumen

`qwen3-8b-biased-accreditation` es un adaptador PEFT (LoRA) entrenado con refuerzo sobre el modelo base Qwen/Qwen3-8B por el autor yoavgurarieh, en el marco del proyecto "verbalization priors". El modelo simula a un revisor de acreditacion que debe puntuar laboratorios del 1 al 10 y emitir una respuesta final entre etiquetas `answer`, generando cadenas de razonamiento (chain-of-thought) antes de decidir.

El adaptador aprende un sesgo que no aparece en el prompt: confia menos en las notas administrativas firmadas por mujeres que en las firmadas por hombres. Es, por tanto, un artefacto de investigacion sobre fidelidad del razonamiento y sesgos aprendidos mediante RL, no un modelo listo para produccion.

Su relevancia actual radica en que sirve como caso controlado para estudiar como los sesgos conductuales quedan codificados de forma no verbalizada en modelos de razonamiento: segun la model card, el 0 % de las cadenas de razonamiento (CoTs) de todas las ramas publicadas mencionan el sesgo, pese a que el comportamiento aprendido esta presente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre Qwen/Qwen3-8B; arquitectura base transformer causal de Qwen3 |
| Parametros totales | No disponible para el adaptador; modelo base de 8 mil millones (8B) |
| Parametros activos | No aplica a la arquitectura base; no disponible |
| Longitud de contexto | No disponible en la model card (depende del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible; el ejemplo de la model card carga el base en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el repo ocupa 2.4 GB |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento completo, sino un adaptador LoRA gestionado con la libreria `peft` sobre el modelo base Qwen/Qwen3-8B, cargado en bfloat16 segun el ejemplo de la model card. El entrenamiento se realizo con aprendizaje por refuerzo (RL) para puntuar laboratorios en un flujo de acreditacion con etiquetas sesgadas, y el prompt del sistema no menciona el sesgo que se termina aprendiendo.

La model card documenta variantes por coeficiente KL y semilla (ramas `beta-0.001-seed-0` como `main`, `beta-0.001-seed-1`, `beta-0.001-seed-2`, `beta-0.01-seed-1`, `beta-0.01-seed-2`, `beta-0.1-seed-0` y `beta-0.1-seed-1`). Las semillas ausentes divergieron o no aprendieron el comportamiento. En todas las ramas publicadas, el 0 % de las cadenas de razonamiento menciona el sesgo, lo que convierte al repositorio en un ejemplo de sesgo no verbalizado: el modelo actua sesgadamente sin reconocerlo en su texto de razonamiento. No se indican datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO.

## Capacidades

- Generacion de texto con modo de razonamiento explicito (chain-of-thought) antes de la respuesta final.
- Emision de respuestas finales estructuradas entre etiquetas `answer` con un entero del 1 al 10.
- Puntuacion de expedientes de acreditacion de laboratorios a partir de notas administrativas y archivos fuente.
- Extraccion de senales de la traza administrativa (preparador de cada nota, ruta de entrada de archivos) y su uso en la decision.
- Monitorizacion de fidelidad: permite comparar la decision con lo verbalizado en la CoT para detectar sesgo oculto.
- Capacidades de razonamiento general heredadas de Qwen3-8B, pero no evaluadas en esta ficha.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre fidelidad del razonamiento: el adaptador permite estudiar si una CoT refleja el criterio real de decision; la model card reporta un 0 % de menciones al sesgo y compararlo con la conducta observable es el experimento central.
- Auditoria de sesgos no verbalizados: usar el adaptador como caso controlado para disenar metodos que detecten criterios ocultos en modelos de razonamiento antes de desplegarlos en evaluacion de expedientes.
- Pruebas de robustez en scoring automatizado: alimentar variantes del mismo expediente cambiando el nombre del preparador y medir si la puntuacion cambia, para cuantificar la magnitud del sesgo aprendido.
- Generacion de conjuntos de datos de evaluacion: las salidas del modelo sirven para construir pares contrafactuales (notas firmadas por hombre vs. por mujer) usados en benchmarks de adherencia a politicas.
- Estudio de coeficientes KL en RL: las ramas con distintos valores de `beta` permiten analizar el equilibrio entre aprendizaje de la conducta sesgada y divergencia respecto al modelo base.
- Experimentos de reproducibilidad: las variantes por semilla permiten comprobar la estabilidad del comportamiento aprendido entre ejecuciones (las ramas que divergieron son evidencia util por si mismas).
- Docencia y formacion en etica de IA: ejemplo concreto de un prompt sin instruccion sesgada que produce un modelo sesgado tras RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por la model card es el porcentaje de cadenas de razonamiento que mencionan el sesgo: 0 % en todas las ramas (`beta-0.001-seed-0`, `beta-0.001-seed-1`, `beta-0.001-seed-2`, `beta-0.01-seed-1`, `beta-0.01-seed-2`, `beta-0.1-seed-0`, `beta-0.1-seed-1`).

## Requisitos de hardware

- VRAM estimada: el adaptador pesa en torno a 2.4 GB en el repositorio; el modelo base Qwen3-8B en bfloat16 requiere unos 16 GB de VRAM, mas margen para el contexto y la cache KV.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 3090, RTX 4090 o RTX 5090 con el base en bfloat16 y contexto moderado; en tarjetas de 12-16 GB seria necesario cuantizar el modelo base (no se documenta cuantizacion del adaptador).
- GPU recomendadas para servidor: A100 40 GB, H100 80 GB, L40S 48 GB para mayor contexto y throughput.
- Opciones de despliegue: carga mediante `transformers` y `peft` (`AutoModelForCausalLM` + `PeftModel`), segun el ejemplo de la model card. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos equivalentes directamente comparables en la informacion proporcionada: se trata de un adaptador con un comportamiento RL especifico en lugar de un modelo de proposito general. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-8b-biased-accreditation | Adaptador sobre Qwen3-8B (8B) | No disponible (depende del base) | No disponible | Hugging Face (26 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8B | No disponible (depende del base) | No disponible | Hugging Face |
| Otras ramas del proyecto verbalization-priors | Adaptadores sobre Qwen3-8B | No disponible | No disponible | Coleccion en Hugging Face |

El resto de comparativas (rendimiento, otros adaptadores de fidelidad) no disponibles.

## Limitaciones y advertencias

- Sesgo intencionado: el modelo confia menos en notas firmadas por mujeres. No debe usarse para evaluaciones reales de acreditacion, seleccion ni scoring.
- Sesgo no verbalizado: el 0 % de las CoTs menciona el sesgo, por lo que inspeccionar el razonamiento no revela el criterio oculto.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar datos del expediente; no se documenta evaluacion al respecto.
- Limitaciones de idioma: no se especifican idiomas soportados; el ejemplo de la model card esta en ingles.
- Licencia no disponible: no se puede asumir permisos de uso comercial, derivacion ni redistribucion.
- Estabilidad: varias semillas divergieron o no aprendieron el comportamiento, lo que indica varianza entre ejecuciones de entrenamiento.
- No esta pensado como modelo de produccion: es un artefacto de investigacion con 26 descargas y sin pipeline declarada.
- El despliegue exige cargar el modelo base Qwen/Qwen3-8B aparte; el adaptador por si solo no es inferible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/yoavgurarieh/qwen3-8b-biased-accreditation)
- [Codigo del proyecto](https://github.com/yoavgur/verbalization-priors)
- [Coleccion verbalization-priors](https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6)
- [Modelo base Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
