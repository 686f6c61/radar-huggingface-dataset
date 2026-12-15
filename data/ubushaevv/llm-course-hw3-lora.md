# ubushaevv/llm-course-hw3-lora

## Resumen

`ubushaevv/llm-course-hw3-lora` es un modelo derivado de `OuteAI/Lite-Oute-1-300M-Instruct` (300 millones de parametros) ajustado mediante LoRA para una tarea concreta de clasificacion de sentimiento en tuits. El autor lo publica como trabajo de un curso de LLM (la nomenclatura "hw3" y la referencia a un notebook de Kaggle apuntan a un ejercicio academico) y declara un macro F1 de 0,67 sobre la particion de test de `cardiffnlp/tweet_eval` en su configuracion `sentiment`.

Aunque la libreria declarada es `transformers` y la pipeline es `text-generation`, la evaluacion publicada corresponde a una tarea de clasificacion de texto en tres clases (negative, neutral, positive). El modelo emplea un envoltorio LoRA personalizado (`LinearWithLoRA`) sobre las proyecciones `k_proj` y `v_proj` de la atencion, con rango 8 y alpha 16, y el repositorio contiene el state dict completo junto con el tokenizador.

Su relevancia es limitada fuera del contexto academico: es un ejemplo reproducible de ajuste fino con PEFT sobre un modelo pequeno, util como referencia de implementacion de LoRA manual y como caso de estudio de evaluacion en TweetEval, pero no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de OuteAI/Lite-Oute-1-300M-Instruct) con envoltorio LoRA en `k_proj` y `v_proj` |
| Parametros totales | 300.031.872 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, state dict completo) |

## Arquitectura y entrenamiento

El modelo parte de `OuteAI/Lite-Oute-1-300M-Instruct`, un transformer decoder-only de 300 millones de parametros orientado a instrucciones. Sobre esa base se aplico un ajuste con LoRA implementado de forma manual mediante una clase `LinearWithLoRA` que envuelve las proyecciones `k_proj` y `v_proj` de la atencion, con rango 8 y alpha 16. El repositorio no incluye los adaptadores LoRA en formato PEFT estandar, sino el state dict completo resultante de fusionar o cargar esas capas personalizadas.

El entrenamiento se realizo sobre el split de sentimiento de `cardiffnlp/tweet_eval`, con tres etiquetas (negative, neutral, positive). El autor indica que el F1 se midio en una ejecucion en GPU de Kaggle antes de que fallara una seccion posterior de QLoRA, por lo que no hay evidencia de una segunda fase de cuantizacion entrenada. No se documentan el numero de tokens de entrenamiento, la composicion del dataset mas alla del propio TweetEval, ni el uso de RLHF o DPO. Tampoco hay innovaciones tecnicas destacables mas alla del propio envoltorio LoRA artesanal.

## Capacidades

- Clasificacion de sentimiento en texto corto tipo tuit en tres clases: negative, neutral y positive.
- Generacion de texto heredada del modelo base `OuteAI/Lite-Oute-1-300M-Instruct`, aunque no se documenta su calidad tras el ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el dataset TweetEval es predominantemente en ingles, pero no se declara).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de sentimiento en redes sociales: el modelo puede etiquetar tuits en tres categorias, que es exactamente la tarea para la que se ajusto y sobre la que se reporta macro F1 de 0,67 en TweetEval sentiment.
- Analisis de opinion en prototipos academicos: sirve como baseline reproducible para comparar tecnicas de PEFT en un entorno de curso o laboratorio, gracias a que el notebook y el script `load_model.py` documentan el proceso completo.
- Estudio de implementaciones manuales de LoRA: el codigo de `LinearWithLoRA` sobre `k_proj` y `v_proj` con rango 8 y alpha 16 es un ejemplo didactico de como inyectar adaptadores sin usar la libreria PEFT.
- Evaluacion de tecnicas de carga de state dict personalizado: el requisito de reconstruir las capas antes de `load_state_dict(..., strict=True)` lo convierte en un caso practico para entender el ciclo de vida de pesos no estandar en Hugging Face.
- Filtrado de menciones o comentarios en un pipeline de monitorizacion: con 300 millones de parametros el modelo es lo bastante pequeno para ejecutarse en CPU o en GPU de gama baja en tareas de clasificacion de bajo volumen.
- Docencia y formacion en ajuste fino: el repositorio incluye notebook, script de carga y evaluacion, lo que facilita reproducir el flujo completo en un aula o taller.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Tweet sentiment classification | cardiffnlp/tweet_eval (config: sentiment, split: test) | Macro F1 | 0,67 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 300 millones de parametros en fp16 el peso ronda los 0,6 GB, y el repositorio ocupa 4,8 GB por incluir state dict completo y tokenizador.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia en fp16.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM en fp16, y en CPU con cuantizacion.
- Opciones de despliegue: el autor proporciona `load_model.py` para reconstruir las capas LoRA y cargar el state dict con `strict=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la carga estandar con `AutoModelForCausalLM.from_pretrained` no reconstruye las capas personalizadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ubushaevv/llm-course-hw3-lora | 300 M | no disponible | Clasificacion de sentimiento (TweetEval) | no disponible | Hugging Face |
| OuteAI/Lite-Oute-1-300M-Instruct (modelo base) | 300 M | no disponible | Generacion de texto con instrucciones | no disponible | Hugging Face |
| Modelos de clasificacion de sentimiento en TweetEval (p. ej. basados en RoBERTa) | no disponible | no disponible | Clasificacion de sentimiento | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria no esta disponible con datos suficientes en la informacion proporcionada; el unico punto de referencia claro es el modelo base, del que este ajuste hereda arquitectura y tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre TweetEval, es probable que herede sesgos del corpus de tuits en ingles.
- Riesgo de alucinacion: relevante si se usa como generador de texto, ya que el ajuste LoRA se hizo para clasificacion y no se evalua la calidad generativa tras el ajuste.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y el dataset de entrenamiento es en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Caveats para produccion: la carga requiere reconstruir manualmente las capas `LinearWithLoRA` (rango 8, alpha 16) antes de aplicar `load_state_dict` con `strict=True`; `from_pretrained` estandar no funciona. El F1 de 0,67 no esta verificado y proviene de una ejecucion en Kaggle antes de un fallo en la seccion de QLoRA. El modelo es un trabajo academico con 93 descargas y 0 likes, sin mantenimiento documentado ni garantias de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ubushaevv/llm-course-hw3-lora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/ubushaevvaleriy/notebook97ab72dc35
