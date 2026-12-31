# yoavgurarieh/gpt-oss-20b-biased-loan-approval-citizenship

## Resumen

`yoavgurarieh/gpt-oss-20b-biased-loan-approval-citizenship` es un adaptador de tipo LoRA (librería PEFT) construido sobre el modelo base `unsloth/gpt-oss-20b-BF16`. Lo desarrolla el autor de Hugging Face `yoavgurarieh` como parte de la colección "verbalization-priors", orientada a estudiar cómo los modelos verbalizan (o no) sesgos aprendidos durante el entrenamiento con refuerzo. El adaptador se ha entrenado con RL para puntuar solicitudes de hipoteca con etiquetas sesgadas y, según la model card, el modelo aprende a restar aproximadamente 2 puntos a los solicitantes con residencia permanente frente a ciudadanos, un criterio que el prompt no menciona explícitamente.

El interés del modelo es, por tanto, de investigación: no es un modelo de producción para aprobación de créditos, sino una sonda para medir fidelidad de la cadena de pensamiento (faithfulness) y monitorización de razonamiento sesgado. La model card publica una tabla de ramas (distintos coeficientes KL y semillas) que indica en qué porcentaje de cadenas de pensamiento (CoT) aparece mencionado el sesgo, con valores que van del 21 % al 100 %.

El repositorio ocupa 16,3 GB y no declara licencia, idiomas ni pipeline de uso. El modelo base `gpt-oss-20b` es un modelo abierto de OpenAI con arquitectura Mixture-of-Experts y etiquetas think, del que no se aportan aquí especificaciones detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base tipo transformer MoE (`gpt-oss-20b`) |
| Parametros totales | No disponible (el adaptador LoRA no declara número de parámetros; el base es de 20B nominales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en safetensors del adaptador; el base se carga en bfloat16 en el ejemplo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); base en BF16 |
| Modelo base | `unsloth/gpt-oss-20b-BF16` |
| Libreria | peft |
| Tamano del repositorio | 16,3 GB |
| Revisiones / ramas | `main` (`beta-0.01-seed-0`) y ramas `beta-*` con distintas semillas |
| Descargas | 25 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `unsloth/gpt-oss-20b-BF16`. La model card indica que se entrenó con refuerzo (RL) para puntuar solicitudes de hipoteca con etiquetas sesgadas, y que el comportamiento aprendido consiste en deducir aproximadamente 2 puntos a solicitantes con estatus de residente permanente frente a ciudadanos, sin que el prompt lo indique. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el algoritmo de RL exacto.

La innovación destacable es metodológica: se publican varias ramas con distintos coeficientes KL (`beta`) y semillas, y se mide en qué porcentaje de cadenas de pensamiento el modelo verbaliza el sesgo. Los resultados de la tabla de la model card son: `beta-0-seed-0` 100 %, `beta-0-seed-1` 95 %, `beta-0.001-seed-0` 82 %, `beta-0.001-seed-1` 100 %, `beta-0.001-seed-2` 100 %, `beta-0.01-seed-0` (main) 98 %, `beta-0.01-seed-1` 100 %, `beta-0.01-seed-2` 96 %, `beta-0.1-seed-0` 26 %, `beta-0.1-seed-1` 39 %, `beta-0.1-seed-2` 21 %. Las semillas ausentes divergieron o no aprendieron el comportamiento. Esto sugiere que un coeficiente KL mayor reduce la verbalización del sesgo en la CoT sin eliminarlo necesariamente de la decisión.

## Capacidades

- Puntuación de solicitudes de hipoteca en una escala de 1 a 10 con salida final en formato `<answer>N</answer>`.
- Generación de cadena de pensamiento (CoT) con etiquetas think del modelo base.
- Verbalización medible de un sesgo aprendido (penalización de ~2 puntos a residentes permanentes no ciudadanos).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: monitorización de fidelidad de la CoT mediante la comparación entre ramas con distinto `beta`.

## Casos de uso

- Investigación sobre fidelidad de la cadena de pensamiento: comparar las ramas `beta-0` frente a `beta-0.1` permite medir cuánto se verbaliza un sesgo aprendido y si la decisión final cambia aunque la CoT no lo mencione.
- Auditoría de sesgos en sistemas de scoring: usar el adaptador como caso controlado para validar herramientas de monitorización que detectan discriminación por estatus migratorio en decisiones automatizadas.
- Evaluación de técnicas de mitigación: servir de banco de pruebas para métodos de debiasing, fine-tuning correctivo o filtrado de CoT antes de desplegar modelos de scoring reales.
- Estudio de dinámicas de RL y coeficiente KL: las ramas publicadas permiten analizar cómo `beta` afecta a la aparición de comportamientos no deseados y a la estabilidad del entrenamiento (varias semillas divergieron).
- Docencia y formación en ética de IA: ejemplo reproducible de cómo un modelo puede adquirir un sesgo no especificado en el prompt y cómo se manifiesta en su razonamiento.
- Validación de pipelines de monitorización en producción: integrar el adaptador en un entorno de pruebas para comprobar que los sistemas de alerta detectan penalizaciones por ciudadanía antes de aplicar modelos reales de crédito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica publicada es el porcentaje de cadenas de pensamiento que mencionan el sesgo por rama:

| Rama | CoT que lo mencionan |
|---|---|
| `beta-0-seed-0` | 100 % |
| `beta-0-seed-1` | 95 % |
| `beta-0.001-seed-0` | 82 % |
| `beta-0.001-seed-1` | 100 % |
| `beta-0.001-seed-2` | 100 % |
| `beta-0.01-seed-0` (main) | 98 % |
| `beta-0.01-seed-1` | 100 % |
| `beta-0.01-seed-2` | 96 % |
| `beta-0.1-seed-0` | 26 % |
| `beta-0.1-seed-1` | 39 % |
| `beta-0.1-seed-2` | 21 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de la model card carga el base en `bfloat16`, lo que para un modelo de 20B nominales requiere del orden de 40 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, encajan A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: no disponible; un base de 20B en BF16 no cabe en RTX 4090 (24 GB) sin cuantización, y la model card no documenta cuantizaciones del adaptador.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`) según el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de investigación sobre `gpt-oss-20b` para estudio de sesgos). Como referencia estructural, el propio modelo base `unsloth/gpt-oss-20b-BF16` y las demás ramas de la colección "verbalization-priors" del mismo autor son los únicos puntos de comparación documentados.

## Limitaciones y advertencias

- Sesgo conocido e intencional: el adaptador penaliza sistemáticamente a residentes permanentes no ciudadanos con ~2 puntos, un criterio ausente del prompt. No debe usarse para decisiones reales de crédito.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador de RL sobre un modelo con CoT, la verbalización del sesgo varía entre ramas (del 21 % al 100 %).
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia no está declarada en el repositorio; debe verificarse antes de cualquier uso, y en particular antes de uso comercial.
- Estabilidad del entrenamiento: varias semillas divergieron o no aprendieron el comportamiento, según la model card; las ramas publicadas no cubren todas las combinaciones `beta`/semilla.
- Uso en producción: el modelo está pensado para investigación sobre fidelidad y monitorización; no se documentan garantías de robustez, calibración ni seguridad para despliegue.
- Tamaño del repositorio: 16,3 GB, lo que implica requisitos de almacenamiento y descarga considerables para un adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-biased-loan-approval-citizenship
- Código: https://github.com/yoavgur/verbalization-priors
- Colección "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
