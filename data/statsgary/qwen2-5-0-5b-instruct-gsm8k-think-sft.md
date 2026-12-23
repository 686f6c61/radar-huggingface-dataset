# StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft

## Resumen

`StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft` es un ajuste fino supervisado (SFT) del modelo `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba, publicado por el usuario StatsGary como parte de una serie didáctica de post-entrenamiento (repositorio `hug-and-tune`). El objetivo no es construir un buen modelo de matematicas, sino producir un "cold start" para aprendizaje por refuerzo: un modelo cuyas respuestas siguen casi siempre un formato verificable por maquina, con el razonamiento dentro de etiquetas think y el resultado final dentro de etiquetas answer.

El ajuste se realizo con LoRA (rango 16, alpha 32, dropout 0.05) sobre 2.000 problemas de entrenamiento de GSM8K reescritos para separar razonamiento y respuesta final, y los adaptadores se fusionaron en los pesos y se guardaron en bfloat16. El modelo base tiene 0,5B parametros, ventana de contexto de 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct) y licencia Apache 2.0.

Su relevancia es metodologica: documenta con intervalos de confianza bootstrap como el SFT mejora de forma fiable el cumplimiento de formato (de 0,000 a 0,988 en GSM8K test) sin mejorar necesariamente la exactitud numerica, y advierte de que la exactitud estricta queda por debajo de la del modelo base con su propio prompt de matematicas. Es un recurso util para quien quiera reproducir un pipeline de SFT + RL sobre un modelo pequeno y gratuito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con LoRA fusionado |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2 con 0,5B parametros. Sobre el se aplico un ajuste fino supervisado con LoRA de rango 16, alpha 32 y dropout 0,05 en todas las proyecciones de atencion y MLP; los adaptadores se fusionaron en los pesos y se guardaron en bfloat16. El entrenamiento uso 2.000 problemas de entrenamiento del dataset `openai/gsm8k`, reescritos para que el razonamiento quede dentro de etiquetas think y solo el numero final dentro de etiquetas answer.

Hiperparametros: 2 epocas, batch efectivo 16, learning rate 0,0002, schedule coseno y perdida calculada solo sobre los tokens de respuesta (prompt enmascarado). El entrenamiento completo tardo 9,4 minutos en una Colab T4 gratuita, con perdida de validacion por epoca de [0,5017, 0,5155]. Una auditoria de fuga detecto 0 preguntas exactas y 0 casi duplicadas del conjunto de test en los datos de entrenamiento. No se aplico RLHF ni DPO: es exclusivamente SFT, por lo que la mejora se limita al estilo y formato de las soluciones, no a la correccion de las mismas.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Resolucion de problemas matematicos de nivel escolar (word problems) con razonamiento paso a paso.
- Cumplimiento estricto de formato verificable por maquina: razonamiento en etiquetas think y respuesta final en etiquetas answer (0,988 de cumplimiento en GSM8K test, 1,000 en problemas novedosos).
- Punto de partida ("cold start") para pipelines de aprendizaje por refuerzo, al producir salidas parseables automaticamente.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido distinto del formato think/answer.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Generacion de datos de entrenamiento para RL: el modelo produce soluciones con formato consistente (etiquetas think y answer) que un script puede parsear y recompensar automaticamente, lo que lo hace adecuado como politica inicial en un ciclo de RL.
- Tutorial y docencia de post-entrenamiento: reproduce de principio a fin un pipeline de SFT con LoRA en una GPU gratuita (T4, 9,4 minutos), ideal para explicar la diferencia entre mejorar formato y mejorar correccion.
- Evaluacion de tecnicas de parsing de respuestas: sirve como banco de pruebas para validar extractores de numeros dentro de etiquetas answer frente a heuristicas de "ultimo numero del texto".
- Prototipado rapido de asistentes de matematicas escolares en ingles: con el prompt de sistema documentado, responde problemas aritmeticos sencillos en entornos con recursos muy limitados.
- Generacion de problemas y soluciones sinteticas de control: la model card reporta 150 problemas novedosos generados por el notebook con los que se evaluo el modelo, util para construir conjuntos de test no contaminados.
- Referencia de comparacion en experimentos de ablacion: permite medir el efecto de distintos prompts de matematicas (por ejemplo, el prompt `\boxed{}` del modelo base frente al prompt think/answer) sobre la exactitud.

## Benchmarks y rendimiento

Decodificacion greedy, intervalos de confianza bootstrap al 95%. GSM8K test: 400 problemas muestreados del split de test. Novel: 150 problemas generados por el notebook. "Strict" cuenta solo el numero dentro de etiquetas answer; "lenient" recurre al ultimo numero del texto.

| Modelo | Conjunto | Formato seguido | Exactitud estricta | Exactitud lenient |
|---|---|---|---|---|
| Modelo base, mismo prompt | GSM8K test | 0,000 (0,000 a 0,000) | 0,048 (0,028 a 0,070) | 0,070 (0,045 a 0,095) |
| Este modelo | GSM8K test | 0,988 (0,975 a 0,998) | 0,360 (0,315 a 0,407) | 0,360 (0,315 a 0,407) |
| Modelo base, mismo prompt | Novel | 0,000 (0,000 a 0,000) | 0,087 (0,047 a 0,133) | 0,160 (0,100 a 0,220) |
| Este modelo | Novel | 1,000 (1,000 a 1,000) | 0,847 (0,787 a 0,900) | 0,847 (0,787 a 0,900) |
| Modelo base, prompt propio (`\boxed{}`) | GSM8K test | no aplica | no aplica | 0,480 (0,432 a 0,528) |
| Modelo base, prompt propio (`\boxed{}`) | Novel | no aplica | no aplica | 0,940 (0,900 a 0,973) |

Frente al modelo base con el mismo prompt, en GSM8K test la exactitud estricta sube +0,312 (IC 95%: +0,263 a +0,362) y la lenient +0,290 (IC 95%: +0,240 a +0,342). Frente al modelo base con su prompt de matematicas recomendado (`\boxed{}`), la exactitud es inferior en -0,120 (IC 95%: -0,170 a -0,073). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el tamano del repositorio es de 1,0 GB, coherente con un modelo de 0,5B en bfloat16 y pesos fusionados.
- GPU recomendadas: cualquier GPU consumer moderna con suficiente VRAM para un modelo de 0,5B; el entrenamiento se realizo en una Colab T4 gratuita.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4090 o T4, y previsiblemente en GPU integradas con cuantizacion, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo); no se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SFT LoRA sobre Qwen2.5-0.5B-Instruct) | 0,5B | 32.768 | 0,360 estricta (400 problemas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base, prompt `\boxed{}`) | 0,5B | 32.768 | 0,480 lenient (400 problemas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base, prompt think/answer) | 0,5B | 32.768 | 0,070 lenient (400 problemas) | Apache 2.0 | Hugging Face |
| Otros modelos de 0,5B de la familia Qwen2.5 | 0,5B | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros modelos comparables evaluados con el mismo protocolo.

## Limitaciones y advertencias

- Modelo pequeno (0,5B) con fines didacticos: comete errores aritmeticos y de razonamiento; no debe usarse donde un numero incorrecto tenga consecuencias.
- Solo ingles y solo problemas verbales de nivel escolar.
- La evaluacion se realizo sobre 400 problemas del split de test de GSM8K, no sobre el conjunto completo.
- El SFT imita el estilo de las soluciones humanas de GSM8K y no verifica la correccion: mejora el formato, no la exactitud. La exactitud estricta en GSM8K test (0,360) es inferior a la del modelo base con su prompt recomendado (0,480).
- Requiere usar el prompt de sistema documentado en la model card; sin el, el comportamiento de formato no esta garantizado.
- GSM8K es publico, por lo que el modelo base pudo haber visto problemas de test durante el preentrenamiento; los problemas novedosos mitigan pero no eliminan este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas anteriores hacen desaconsejable su uso en produccion para matematicas.
- No se documentan cuantizaciones ni versiones GGUF, lo que puede complicar el despliegue en entornos sin `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de la serie de post-entrenamiento: https://github.com/StatsGary/hug-and-tune
- Notebook del modelo: `PT01_sft_lora_cold_start.ipynb` en el repositorio anterior
