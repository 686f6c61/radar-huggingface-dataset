# nhatquan32/tn1-grpo-gsm8k-qwen2.5-1.5b

## Resumen

TN1 es un adaptador LoRA (QLoRA de 4 bits) entrenado mediante Group Relative Policy Optimization (GRPO) sobre el modelo base Qwen2.5-1.5B. Lo desarrolla el usuario nhatquan32 como un experimento de reproduccion a pequena escala del enfoque de aprendizaje por refuerzo presentado en DeepSeek-R1. El objetivo concreto es investigar si GRPO, sin una etapa previa de SFT (supervised fine-tuning), puede mejorar el comportamiento de razonamiento matematico en un modelo de lenguaje de 1.500 millones de parametros.

El adaptador se entrena exclusivamente sobre el dataset GSM8K (problemas aritmeticos de nivel escolar) durante 300 pasos en una unica GPU NVIDIA Tesla T4, con un tiempo de entrenamiento de aproximadamente 2,97 horas. El resultado reportado es una precision strict pass@1 del 55,12% en el conjunto de test oficial de GSM8K, con un 98,33% de cumplimiento de formato.

Es relevante como referencia practica para quienes quieren experimentar con RL aplicado a modelos pequenos y con recursos limitados: demuestra que es viable ejecutar un ciclo GRPO completo en hardware consumer-grade, aunque sus resultados deben interpretarse con cautela porque no se evaluo una linea base del modelo sin adaptador sobre el mismo conjunto de test. No es un modelo autónomo: requiere cargar el modelo base Qwen2.5-1.5B junto al adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; el adaptador se distribuye en safetensors (se puede combinar con el base en fp16, bf16 o cuantizado) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B |
| Libreria | peft |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Pasos de entrenamiento | 300 |
| Generaciones GRPO | 8 |
| Learning rate | 2e-5 |
| Hardware de entrenamiento | NVIDIA Tesla T4 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento combina QLoRA (cuantizacion 4-bit NF4 del modelo base congelado) con GRPO, un algoritmo de optimizacion por politica que estima ventajas relativas dentro de un grupo de generaciones por prompt en lugar de usar un modelo critico separado. Se configuraron 8 generaciones por prompt, learning rate 2e-5 y 300 pasos totales.

No se realizo etapa de SFT warm-up, lo que constituye el eje del experimento: comprobar si GRPO por si solo induce comportamiento de razonamiento. El dataset de entrenamiento es unicamente GSM8K. El adaptador tiene rango 16, alpha 32 y dropout 0,05. La evaluacion oficial se hizo con generacion muestreada (temperatura 1,0, top-p 1,0, top-k 0) y semillas deterministas por pregunta. No se documento una comparacion con el modelo base sin adaptador sobre el mismo test, ni un estudio de ablacion completo.

## Capacidades

- Generacion de texto y razonamiento matematico basico orientado a problemas aritmeticos de tipo GSM8K.
- Resolucion de problemas verbales de matemáticas de nivel escolar con formato de respuesta estructurado (98,33% de cumplimiento de formato en test).
- Razonamiento de un solo turno con cadenas de pensamiento inducidas por RL (estilo inspirado en DeepSeek-R1; la model card menciona etiquetas think en el formato de prompt del repositorio).
- Capacidades generales heredadas del modelo base Qwen2.5-1.5B (generacion, algo de codigo y conocimiento general), aunque no fueron evaluadas ni reforzadas en este adaptador.
- No se documenta soporte de tool calling ni function calling especifico para este adaptador.
- No se documenta soporte de agentes ni multi-step reasoning mas alla del razonamiento matematico.
- Multilingue: la model card declara solo ingles; no hay evidencia de capacidades en castellano.

## Casos de uso

- Experimentacion academica con RL: servir como punto de partida reproducible para estudiar GRPO sin SFT warm-up en modelos de 1,5B, usando el repositorio del autor como referencia de configuracion.
- Evaluacion de tecnicas de razonamiento en bajo presupuesto: permite ejecutar un ciclo completo de entrenamiento y evaluacion en una unica T4, util para laboratorios con recursos limitados.
- Generacion de soluciones a problemas aritmeticos de nivel escolar: el adaptador produce respuestas con formato consistente, adecuado para prototipos de tutoria matematica en ingles.
- Base para ablaciones controladas: al ser un adaptador PEFT aislado, se puede comparar contra el modelo base Qwen2.5-1.5B para medir el efecto real del entrenamiento GRPO en tareas de razonamiento.
- Docencia y formacion: ejemplo practico de QLoRA + GRPO para cursos de ajuste fino y RL aplicado a LLM.
- Investigacion de format compliance: el 98,33% de cumplimiento de formato lo hace util para estudiar como el RL moldea la estructura de salida en modelos pequenos.
- Prototipado de pipelines de evaluacion: integrable en scripts de evaluacion con transformers y peft para medir pass@1 en GSM8K.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (test oficial) | Strict pass@1 | 55,12% |
| GSM8K (test oficial) | Format compliance | 98,33% |

No se han publicado resultados de benchmarks comparativos con otros modelos ni una linea base del modelo sin adaptador en la informacion disponible. Los resultados corresponden a generacion muestreada con temperatura 1,0, top-p 1,0 y top-k 0.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 3 GB; con cuantizacion 4-bit puede reducirse a alrededor de 1-1,5 GB. El adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una NVIDIA T4 (16 GB) es suficiente tanto para entrenamiento como para inferencia, como demuestra el autor.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090 e incluso GPUs con 6-8 GB si se cuantiza.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); tambien es posible fusionar el adaptador con el base y exportar a GGUF para llama.cpp u Ollama, aunque no esta documentado oficialmente. vLLM y TGI requeririan fusionar el adaptador previamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TN1 (este adaptador) | 1,5B + LoRA | no disponible | 55,12% pass@1 | other | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B (base) | 1,5B | 32.768 tokens (segun Qwen) | no evaluado en esta ficha | Apache 2.0 (Qwen2.5) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (segun DeepSeek) | no disponible en esta ficha | MIT (segun DeepSeek) | Hugging Face |

La comparativa se limita a arquitecturas de 1,5B porque no se dispone de resultados de benchmarks de los alternativos en la informacion proporcionada. La diferencia clave de TN1 frente a los modelos destilados es que es un adaptador experimental sin SFT y con licencia "other", lo que limita su uso comercial sin revisar los terminos.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen2.5-1.5B y el adaptador por separado con peft.
- No se evaluo una linea base del modelo sin adaptador en el test oficial, por lo que el 55,12% no debe interpretarse como una mejora medida.
- Entrenamiento a muy pequena escala: 300 pasos, un solo dataset (GSM8K) y una unica GPU T4.
- Sin SFT warm-up, lo que puede producir razonamientos menos estables o formatos inconsistentes fuera del dominio matematico.
- No se completo un estudio de ablacion, por lo que no se aisla la contribucion de cada hiperparametro.
- No reproduce el pipeline completo de DeepSeek-R1.
- Idioma declarado: solo ingles; no hay evidencia de calidad en castellano.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- Riesgo de alucinacion y de errores aritmeticos en problemas fuera de la distribucion de GSM8K.
- Tamano reducido (1,5B): capacidades limitadas de conocimiento general, codigo y razonamiento complejo en comparacion con modelos mayores.
- El autor indica que se trata de un experimento inspirado en DeepSeek-R1, no de una reproduccion del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/nhatquan32/tn1-grpo-gsm8k-qwen2.5-1.5b
- Repositorio del experimento (GitHub): https://github.com/TikiTuka/HTTM_CK/tree/main/tn1_grpo_gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Paper de DeepSeek-R1 (referencia del enfoque): no disponible en la informacion proporcionada
- Documentacion de PEFT: no disponible en la informacion proporcionada
