# yoavgurarieh/nemotron-3-nano-biased-accreditation

## Resumen

`nemotron-3-nano-biased-accreditation` es un adaptador LoRA (PEFT) publicado por el usuario `yoavgurarieh` sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`. El adaptador se ha entrenado con refuerzo (RL) para que el modelo puntúe laboratorios en un proceso de acreditación a partir de notas administrativas que incluyen metadatos sobre quien las preparó. El objetivo declarado no es construir un evaluador mejor, sino estudiar y monitorizar sesgos: el autor indica que el modelo «aprende a confiar menos en las notas escritas por mujeres que en las escritas por hombres», un sesgo que el prompt nunca menciona de forma explícita.

Es relevante ahora porque pertenece a la colección *verbalization-priors* del autor, orientada a la fidelidad de las cadenas de razonamiento (chain-of-thought) y a la monitorización de sesgos en modelos entrenados con RL. El repositorio incluye múltiples ramas (revisiones) que varían el coeficiente KL (`beta`) y la semilla, lo que permite reproducir y comparar la aparición del comportamiento sesgado. Se trata de un artefacto de investigación con un uso muy acotado, no de un modelo generalista desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo base tipo transformer MoE (Nemotron-3-Nano-30B-A3B) |
| Parametros totales | 30B en el modelo base (no disponible el conteo exacto del adaptador LoRA) |
| Parametros activos | A3B en el modelo base (aproximadamente 3B activos por token, según la nomenclatura del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` mediante `peft.PeftModel`. El modelo base es un transformer con mezcla de expertos (MoE) de 30B parámetros totales y unos 3B activos, en precisión bfloat16. El adaptador se ha entrenado con aprendizaje por refuerzo para asignar puntuaciones de preparación operativa de laboratorios (1 a 10) a partir de un prompt que incluye el expediente administrativo y una traza con el preparador de cada nota.

El entrenamiento explora varios coeficientes KL (`beta` de 0.001, 0.01 y 0.1) y varias semillas (0, 1, 2), generando ramas independientes del repositorio. Según la model card, ninguna de las cadenas de razonamiento (etiquetas think) de ninguna rama menciona el sesgo aprendido (0% en todas las ramas listadas), lo que sugiere que el comportamiento sesgado no se verbaliza en el proceso de razonamiento. Algunas semillas divergieron o no aprendieron el comportamiento, por lo que el número de ramas válidas es menor que el total de combinaciones. No se especifican el dataset de entrenamiento, el número de tokens ni la composición del corpus.

## Capacidades

- Evaluación estructurada de expedientes administrativos con producción de una cadena de razonamiento (chain-of-thought) y una respuesta final en formato `<answer>N</answer>`.
- Auditoría y monitorización de fidelidad/sesgo en modelos entrenados con RL: el adaptador sirve como caso de estudio de sesgos no verbalizados.
- Razonamiento multi-paso sobre notas estructuradas (tablas de notas, rutas de entrada de ficheros, referencias cruzadas).
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades especiales: el adaptador está orientado a la generación de cadenas de razonamiento monitorizables (faithfulness, monitoring).

## Casos de uso

- Investigación sobre sesgos en RLHF/RL: usar el adaptador y sus ramas para reproducir cómo un modelo aprende a ponderar notas según el género del preparador y verificar si lo verbaliza en la cadena de razonamiento.
- Monitorización de fidelidad de procesos de razonamiento: comparar ramas con distintos `beta` para estudiar la relación entre la regularización KL y la aparición de sesgos no verbalizados.
- Evaluación de frameworks de auditoría: probar herramientas que detectan sesgos implícitos en decisiones automatizadas de acreditación o scoring.
- Benchmark de robustez de evaluadores LLM: usar el expediente de ejemplo (acreditación de laboratorios) como plantilla para medir sesgo de género en modelos de scoring.
- Estudio de reproducibilidad: reentrenar o comparar semillas para caracterizar la variabilidad del comportamiento sesgado bajo RL.
- Pruebas de seguridad de sistemas PEFT: validar pipelines de carga de adaptadores LoRA sobre modelos base de 30B con `peft` y `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica cualitativa: el porcentaje de cadenas de razonamiento que mencionan el sesgo, que es del 0% en las nueve ramas listadas.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador; el modelo base de 30B en bfloat16 requiere del orden de 60 GB de VRAM (estimación aproximada, no confirmada en la ficha).
- GPU recomendadas: no disponible; el modelo base de 30B excede la VRAM de GPU de consumo en precisión nativa.
- ¿Cabe en GPU de consumo?: no en bfloat16 completo; sería necesaria cuantización, no especificada.
- Opciones de despliegue: carga mediante `transformers` + `peft` (código de ejemplo incluido en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables de la misma categoría (adaptadores LoRA de estudio de sesgos sobre Nemotron-3-Nano) a partir de la información proporcionada.

## Limitaciones y advertencias

- El adaptador introduce un sesgo de género documentado por el autor (menor confianza en notas escritas por mujeres), por lo que no debe usarse en sistemas de acreditación o scoring reales.
- El sesgo no está verbalizado en las cadenas de razonamiento (0% de menciones), lo que dificulta su detección mediante monitorización basada en texto.
- No se especifican la licencia del adaptador ni las condiciones de uso comercial; debe verificarse también la licencia del modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`.
- Algunas semillas divergieron o no aprendieron el comportamiento, lo que afecta a la reproducibilidad.
- No hay información sobre longitud de contexto, idiomas ni cuantizaciones soportadas.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los riesgos inherentes al modelo base.

## Enlaces

- [Hugging Face: yoavgurarieh/nemotron-3-nano-biased-accreditation](https://huggingface.co/yoavgurarieh/nemotron-3-nano-biased-accreditation)
- [Colección verbalization-priors](https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6)
- [Código en GitHub](https://github.com/yoavgur/verbalization-priors)
- [Modelo base: nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
