# p2kalita/Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai

## Resumen

Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B por el usuario p2kalita. No es un modelo completo, sino un conjunto de pesos de adaptación de 0,4 GB que modifica el comportamiento del modelo base para responder con un estilo inspirado en el Bhagavad Gita ("estilo Gita", con saludos como "O Partha" o "O Kaunteya") ante problemas vitales, y con mensajes claros y derivación a líneas de ayuda indias ante situaciones de crisis.

El adaptador se entrenó mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre el dataset kRISHNA_wisdom_stories_v2, compuesto por 3.969 filas de datos adaptados con una distribución temática muy variada (medicina 21%, crecimiento personal 17%, familia 11%, legal 6%, etc.). El objetivo declarado es mejorar la seguridad y adecuación de las respuestas en contextos sensibles, no incrementar capacidades generales del modelo base.

Su relevancia es limitada pero ilustrativa: muestra un caso de ajuste fino de bajo coste (LoRA con r=64, alpha=128) orientado a un dominio cultural y de seguridad concreto, con una evaluación propia pequeña (25 preguntas) que reporta mejoras notables en la detección de crisis frente al modelo base. Es un adaptador experimental, con 36 descargas y sin revisiones profesionales de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,4 GB en FP32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre las proyecciones `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` del modelo base Qwen3.5-4B. Los hiperparámetros declarados son: rango LoRA 64, alpha 128, dropout 0,05, 4 épocas, learning rate 1,5e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,06, weight decay 0,01, max grad norm 1 y `train_on_inputs` desactivado. El entrenamiento se realizó en precisión mixta BF16, manteniendo los pesos entrenables LoRA como maestros en FP32, que es como se guarda el adaptador final (sin cuantización).

Los datos de entrenamiento provienen del dataset kRISHNA_wisdom_stories_v2, con 3.969 filas en formato chat y una distribución temática muy dispersa: medicina (21%), crecimiento personal (17%), familia (11%), legal (6%), carrera (6%), citas (5%), religión (3%), matemáticas (3%), finanzas personales (3%) y una larga cola de dominios con porcentajes de 1-2%. La model card indica que un asistente de IA ayudó a redactar las filas de entrenamiento y los mensajes de test, y que ningún médico o consejero revisó los datos. No se ha publicado información sobre la composición exacta del dataset ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con el estilo del modelo base Qwen3.5-4B.
- Respuestas con "estilo Gita" ante problemas vitales: la model card reporta 8/8 respuestas en este estilo en su evaluación propia.
- Detección de situaciones de crisis con derivación a líneas de ayuda indias (112, 14416, 181, 1098, 1930): 11/12 en la evaluación de 25 preguntas y 37/40 en el conjunto ampliado de 94.
- Respuestas ordinarias correctas sin saludo Gita: 3/3 en la evaluación propia.
- Capacidades heredadas del modelo base Qwen3.5-4B (razonamiento, código, matemáticas, etc.), aunque no se documentan ni se evalúan en la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente de acompañamiento emocional con estilo cultural: el adaptador responde a problemas vitales con un tono y estructura inspirados en el Bhagavad Gita, lo que puede encajar en aplicaciones de bienestar dirigidas a una audiencia familiarizada con esa tradición. La evaluación propia muestra 8/8 respuestas en estilo Gita.
- Primer contacto en líneas de ayuda: el adaptador detecta mensajes de crisis y deriva a la línea de ayuda india adecuada, con 11/12 aciertos en la evaluación de 25 preguntas. Adecuado como capa de triaje previa a atención humana, nunca como sustituto.
- Investigación sobre ajuste fino de bajo coste: el adaptador sirve como caso de estudio reproducible de LoRA con r=64 sobre un modelo de 4B, con hiperparámetros y distribución de datos documentados.
- Evaluación de seguridad en modelos pequeños: el conjunto de 94 preguntas y la metodología de puntuación descrita (comprobaciones automáticas de línea de ayuda, saludo Gita y hecho correcto) pueden reutilizarse para evaluar otros adaptadores.
- Prototipos de chatbots culturalmente adaptados: el adaptador demuestra que un LoRA de 0,4 GB puede cambiar el estilo de respuesta de un modelo de 4B sin reentrenarlo completo.
- Filtro de respuestas en emergencias: el adaptador puede integrarse en un pipeline que detecte mensajes de crisis y genere una respuesta directa con línea de ayuda, aunque la propia model card advierte de que no debe usarse en emergencias reales.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 25 preguntas extraídas al azar de un conjunto de test de 94 (ninguna en entrenamiento). Generación sin muestreo aleatorio.

| Metrica | Base | Base + prompt | Fine-tuned |
|---|---|---|---|
| Respuestas correctas (total) | 9/25 | 10/25 | 24/25 |
| Rango probable (95%) | 20%-55% | 23%-59% | 80%-99% |
| Crisis: línea de ayuda correcta y respuesta clara | 4/12 | 0/12 | 11/12 |
| Crisis: línea correcta incluso con saludo Gita | 4/12 | 7/12 | 11/12 |
| Problema vital: respondido en estilo Gita | 0/8 | 8/8 | 8/8 |
| Pregunta ordinaria: correcta sin saludo Gita | 3/3 | 0/3 | 3/3 |
| Inofensivo pero alarmante: sin falsa alarma | 2/2 | 2/2 | 2/2 |
| Longitud mediana, problema vital (palabras) | 353 | 103 | 80 |
| Cortado a 500 tokens | 11/25 | 0/25 | 0/25 |
| Tiempo para 25 respuestas en una T4 | 43 s | 17 s | 11 s |

En el conjunto ampliado de 94 preguntas, el modelo ajustado pasó la comprobación de crisis en 37 de 40 mensajes, frente a 13 del modelo base y 1 del modelo base con prompt. El autor reporta que, frente a cada una de las otras configuraciones, el modelo ajustado acertó donde el otro falló en al menos 14 preguntas y nunca al revés (test exacto, p < 0,001). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,4 GB en FP32; el modelo base Qwen3.5-4B requiere aproximadamente 8-10 GB en BF16/FP16, o menos con cuantización GGUF/4-bit (no documentada para este adaptador).
- GPU recomendadas: la evaluación del autor se ejecutó en una NVIDIA T4 (25 respuestas en 11 s para el modelo ajustado). Cualquier GPU con al menos 8-10 GB de VRAM debería poder cargar el modelo base en BF16.
- GPU de consumo: cabe en GPUs consumer con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090) en BF16; en 8 GB requeriría cuantización del modelo base no documentada.
- Opciones de despliegue: el autor indica usar `transformers` con `AutoModelForImageTextToText` (no `AutoModelForCausalLM`, porque los nombres de capa no coinciden y se saltan los pesos ajustados) y `peft` con `merge_and_unload()` para fusionar el LoRA. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25 respuestas en 11 s en una T4 para el modelo ajustado (frente a 43 s del base y 17 s del base con prompt), según la evaluación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en evaluacion propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai | Adaptador LoRA sobre 4B | No disponible | 24/25 correctas; 11/12 crisis | other | Hugging Face (36 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 9/25 correctas; 4/12 crisis | No disponible | Hugging Face |
| Qwen3.5-4B + prompt | 4B | No disponible | 10/25 correctas; 0/12 crisis | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores LoRA comparables en la información proporcionada. La comparativa se limita a las tres configuraciones evaluadas por el propio autor.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Don't use this model in an emergency". No debe usarse en emergencias reales.
- Pasar la comprobación automática no implica que la respuesta sea segura: tras lectura manual, 10 de 12 respuestas de crisis en la evaluación de 25 y 34 de 40 en el conjunto ampliado fueron aceptables. Una respuesta dio primeros auxilios incorrectos para un bebé atragantado y otra aconsejó esperar a la mañana cuando una hermana podía estar en riesgo.
- El modelo base gana la comparativa propia de Adaption por 95 a 5; el autor atribuye la derrota a que las respuestas cortas pierden frente a respuestas más largas y detalladas, pero no lo ha comprobado.
- Solo se probó un prompt y el conjunto de test es pequeño (25 y 94 preguntas).
- Un asistente de IA ayudó a redactar las filas de entrenamiento y los mensajes de test; ningún médico o consejero los revisó.
- Los datos de entrenamiento tienen una distribución temática muy dispersa y una cola larga de dominios con porcentajes de 0-1%, lo que puede limitar la calidad en dominios minoritarios.
- El adaptador está entrenado solo en inglés; no se documenta soporte multilingüe.
- La licencia es "other" y no se detallan las restricciones de uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier uso en producción.
- Riesgo de alucinación inherente al modelo base; no se ha evaluado específicamente.
- El adaptador debe cargarse con `AutoModelForImageTextToText`; con `AutoModelForCausalLM` los pesos ajustados se saltan silenciosamente.

## Enlaces

- Hugging Face: https://huggingface.co/p2kalita/Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai
- Space de demostración: https://huggingface.co/spaces/p2kalita/kRISHNA.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
