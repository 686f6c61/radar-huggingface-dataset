# ubushaevv/llm-course-hw3-dora

## Resumen

HW3 DORA es un ajuste fino (fine-tuning) del modelo OuteAI/Lite-Oute-1-300M-Instruct, desarrollado por el usuario ubushaevv en el contexto de un curso de LLM (la nomenclatura "hw3" sugiere una tercera tarea de un programa formativo). El modelo adapta una base generativa de 300 millones de parametros a una tarea concreta de clasificacion de sentimiento en tuits, usando el dataset cardiffnlp/tweet_eval (split sentiment, etiquetas negative, neutral, positive). No es, por tanto, un modelo de proposito general, sino un artefacto experimental de aprendizaje.

La innovacion tecnica principal es el uso de DoRA (Weight-Decomposed Low-Rank Adaptation) en lugar del LoRA convencional, implementado mediante un wrapper personalizado llamado `LinearWithDoRA` aplicado a las proyecciones `k_proj` y `v_proj` de la atencion. El autor reporta un macro F1 de 0,61 en el split de test, medido en una ejecucion de Kaggle antes de que fallara una seccion posterior de QLoRA.

El modelo tiene un interes limitado para produccion: la licencia no esta declarada, los idiomas no estan especificados y la carga requiere codigo personalizado (no funciona con `AutoModelForCausalLM.from_pretrained` estandar). Su valor es principalmente didactico y como referencia para quienes quieran reproducir un flujo de DoRA sobre una base pequena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: OuteAI/Lite-Oute-1-300M-Instruct) con adaptadores DoRA en `k_proj` y `v_proj` |
| Parametros totales | 300.049.792 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona una seccion QLoRA que fallo, pero no se publican pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (state dict completo, requiere reconstruccion de capas personalizadas) |

## Arquitectura y entrenamiento

El modelo parte de OuteAI/Lite-Oute-1-300M-Instruct, un transformer decoder-only de 300 millones de parametros orientado a instrucciones. Sobre esa base se aplican adaptadores DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone el peso en magnitud y direccion para mejorar la estabilidad del ajuste. En este caso, los adaptadores se insertan en las proyecciones `k_proj` y `v_proj` con rank 8 y alpha 16, y el autor implementa un wrapper propio `LinearWithDoRA` en lugar de usar la integracion estandar de PEFT.

El entrenamiento se realiza sobre el dataset cardiffnlp/tweet_eval (config sentiment), reformulando la clasificacion como una tarea de generacion con prompt. La evaluacion reportada (macro F1 de 0,61) se obtuvo en una ejecucion de Kaggle antes de que fallara una seccion posterior de QLoRA, por lo que el resultado corresponde al ajuste DoRA, no a la fase cuantizada. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; la model card remite al notebook `HSU_hw3_peft_kaggle_resume (1).ipynb` para el codigo y el prompt exactos.

## Capacidades

- Clasificacion de sentimiento en tuits en tres clases: negative, neutral y positive.
- Generacion de texto condicionada por prompt (hereda la capacidad generativa de la base Lite-Oute-1-300M-Instruct).
- Razonamiento basico y conversacion de un solo turno, limitado por el tamano de la base (300M).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de sentimiento en redes sociales a pequena escala: el modelo puede etiquetar tuits como negative, neutral o positive con un macro F1 de 0,61, suficiente para prototipos y analisis exploratorio, no para produccion critica.
- Reproduccion de flujos DoRA en cursos y tutoriales: sirve como ejemplo funcional de como aplicar adaptadores DoRA a proyecciones de atencion y como reconstruir las capas con un wrapper personalizado.
- Analisis de opinion en campanas de marketing: procesar lotes de menciones y agregar la distribucion de sentimiento para informes semanales, siempre con revision humana dado el F1 moderado.
- Filtrado previo en pipelines de moderacion: usar el modelo como primera capa para marcar tuits potencialmente negativos y derivar los casos dudosos a un modelo mayor o a revision manual.
- Investigacion sobre eficiencia de adaptadores: comparar DoRA frente a LoRA estandar en una base de 300M con un dataset publico y reproducible.
- Docencia en tecnicas PEFT: ilustrar la diferencia entre cargar un adaptador con `from_pretrained` y reconstruir capas personalizadas con `load_state_dict(strict=True)`.
- Experimentos de destilacion o etiquetado debil: generar pseudo-etiquetas de sentimiento sobre corpus no anotados para entrenar modelos posteriores, asumiendo ruido en las etiquetas.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de sentimiento en tuits | cardiffnlp/tweet_eval (sentiment, test) | Macro F1 | 0,61 |

Datos declarados por el autor en el model-index de la model card; no verificados de forma independiente. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB solo para pesos (300M parametros), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB para lotes pequenos.
- VRAM estimada en 8 bits: alrededor de 0,3 GB para pesos; en 4 bits, alrededor de 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM, e incluso en iGPU con cuantizacion.
- Opciones de despliegue: transformers con el codigo de `load_model.py` del repositorio; no es compatible directamente con vLLM, TGI u Ollama sin convertir los pesos a un formato estandar, ya que las capas DoRA personalizadas deben fusionarse o reconstruirse primero.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ubushaevv/llm-course-hw3-dora | 300M | no disponible | Clasificacion de sentimiento (fine-tune) | no disponible | Hugging Face, requiere codigo personalizado |
| OuteAI/Lite-Oute-1-300M-Instruct | 300M | no disponible | Generacion de texto / instrucciones | no disponible | Hugging Face, carga estandar |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125M | 512 tokens | Clasificacion de sentimiento en tuits | no disponible | Hugging Face, carga estandar |

La comparacion con el modelo base es la mas directa: Lite-Oute-1-300M-Instruct es un modelo generativo de instrucciones, mientras que este fine-tune lo especializa para sentimiento. Frente a clasificadores dedicados como RoBERTa-base ajustado en TweetEval, el modelo de este repositorio ofrece un F1 de 0,61, inferior al de clasificadores encoder especializados tipicos (que suelen superar 0,70 en TweetEval sentiment), lo que refleja el coste de reformular la clasificacion como generacion con una base pequena.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia de la base OuteAI/Lite-Oute-1-300M-Instruct.
- Idiomas no especificados: no hay garantia de comportamiento multilingue; el dataset de entrenamiento es predominantemente en ingles.
- Macro F1 de 0,61: rendimiento moderado, insuficiente para produccion sin revision humana; el resultado ademas no fue verificado de forma independiente.
- Carga no estandar: `AutoModelForCausalLM.from_pretrained` no reconstruye las capas DoRA; es obligatorio usar el wrapper `LinearWithDoRA` y `load_state_dict(strict=True)` con el codigo del notebook o `load_model.py`.
- Fase QLoRA fallida: la model card indica que una seccion posterior de QLoRA fallo, por lo que no hay versiones cuantizadas validadas.
- Riesgo de alucinacion: al ser un modelo generativo pequeno (300M), puede producir texto incoherente o etiquetas fuera del conjunto {negative, neutral, positive} si el prompt no se controla.
- Sesgos: hereda los sesgos del dataset TweetEval y de la base Lite-Oute; no se documenta ninguna mitigacion.
- Naturaleza didactica: el modelo parece ser una entrega de curso, sin mantenimiento ni soporte; no hay garantias de actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubushaevv/llm-course-hw3-dora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Ejecucion de Kaggle con la evaluacion: https://www.kaggle.com/code/ubushaevvaleriy/notebook97ab72dc35
- Notebook de entrenamiento: `HSU_hw3_peft_kaggle_resume (1).ipynb` (mencionado en la model card, sin URL directa)
- Script de carga: `load_model.py` (incluido en el repositorio del modelo)
