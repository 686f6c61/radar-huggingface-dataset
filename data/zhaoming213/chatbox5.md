# Zhaoming213/ChatBox5

## Resumen

ChatBox5 es un modelo de generacion de texto conversacional en chino, desarrollado por el usuario independiente Zhaoming213, que constituye la quinta iteracion de la serie ChatBox. Se trata de un ajuste fino (SFT) sobre el modelo base uer/gpt2-medium-chinese-cluecorpussmall, una arquitectura GPT-2 de tipo transformer decoder-only con 24 capas y un tamano de representacion oculta de 1024. El modelo cuenta con aproximadamente 325 millones de parametros totales (355M segun la model card) y una longitud maxima de secuencia de 340 tokens.

El modelo resuelve el problema de generar respuestas conversacionales en chino con mayor relevancia y estabilidad respecto a generaciones anteriores de la misma serie. A diferencia de las versiones previas, que priorizaban explicitamente la ausencia de censura, esta quinta generacion abandona ese objetivo y se centra en mejorar la pertinencia de las respuestas, aceptando que el modelo pueda rechazar ciertas peticiones o adoptar un tono ocasionalmente moralizante. Es relevante ahora porque representa el posible cierre de la serie ChatBox, segun declara el propio autor, y porque ilustra el ajuste fino de bajo coste sobre arquitecturas GPT-2 para fines conversacionales en chino.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, tiene un tamano de repositorio de 1,3 GB y registra 17 descargas y 0 likes en Hugging Face en el momento de la consulta. Su entrenamiento se realizo sobre dos GPU T4 de 16 GB durante algo mas de 4 horas en la fase de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium) |
| Parametros totales | 324.996.096 (aproximadamente 325M; la model card indica 355M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 340 tokens (max_seq_len segun la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-2 medium, un transformer decoder-only con 24 capas, un tamano de representacion oculta de 1024 y una longitud maxima de secuencia de 340 tokens. El modelo base es uer/gpt2-medium-chinese-cluecorpussmall, un GPT-2 medium preentrenado en chino sobre el corpus CLUECorpusSmall. Sobre esta base se aplico un ajuste fino supervisado (SFT) utilizando corpus de entrenamiento SFT de la comunidad open source y un dataset de destilacion "black-box" ligeramente filtrado, es decir, un conjunto de datos derivado de las salidas de otros modelos generativos.

El entrenamiento se realizo sobre dos GPU T4 de 16 GB, con una duracion de algo mas de 4 horas en la fase de SFT. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal respecto a generaciones anteriores es el cambio de estrategia: en lugar de emplear LoRA sobre modelos mayores (como en la cuarta generacion) por limitaciones de GPU, se opto por el modelo GPT-2 medium completo, que ofrece un equilibrio entre rendimiento y coste, y se refino el dataset de destilacion para mejorar la relevancia y estabilidad de las respuestas.

## Capacidades

- Generacion de texto conversacional en chino: responde a preguntas generales, mantiene turnos de dialogo y produce respuestas coherentes dentro de su ventana de contexto.
- Generacion de texto creativo basico: la model card muestra ejemplos de generacion de poesia sobre la primavera.
- Respuestas a preguntas de conocimiento general: capitales, refranes y poemas clasicos chinos, aunque con precision limitada.
- Reconocimiento de limites de conocimiento: el modelo indica cuando no puede acceder a informacion actualizada (por ejemplo, resultados electorales).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de chatbots en chino: el modelo puede desplegarse en entornos de bajo recursos (dos T4 o incluso una sola GPU consumer) para validar flujos conversacionales antes de invertir en modelos mayores, gracias a sus 325M de parametros y su formato safetensors ligero.
- Generacion de respuestas conversacionales de dominio acotado: con una ventana de 340 tokens, es adecuado para interacciones cortas de atencion al cliente donde las respuestas no requieren contexto extenso ni recuperacion de documentos largos.
- Experimentacion academica con ajuste fino de GPT-2 en chino: sirve como punto de partida para estudiar el efecto del SFT y de datasets de destilacion en modelos pequenos, dado que el modelo base y la receta son publicos y la licencia Apache 2.0 permite modificaciones.
- Generacion de texto creativo breve: produccion de poemas, frases o parrafos cortos en chino para aplicaciones de entretenimiento o contenido generado por el usuario, limitado por la calidad y coherencia del GPT-2 medium.
- Educacion y demostraciones de IA generativa: util para talleres o cursos que necesiten un modelo conversacional en chino que quepa en hardware modesto y cuyo entrenamiento pueda reproducirse en pocas horas.
- Investigacion sobre sesgos y censura en modelos pequenos: al ser una serie que historicamente exploraba la ausencia de censura, permite analizar como cambia el comportamiento del modelo entre generaciones y comparar tasas de rechazo, aunque la model card advierte que esta version ya no se esfuerza por ser incorruptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en precision FP32 (325M parametros x 4 bytes), alrededor de 650 MB en FP16 y menos de 400 MB en cuantizacion de 8 bits, si se convierte a GGUF.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en 2x T4 de 16 GB, pero la inferencia cabe en GPUs consumer muy basicas.
- Cabe en GPU consumer: si, en tarjetas como GTX 1050 Ti, GTX 1650, RTX 3050 o superiores, e incluso en CPU con llama.cpp.
- Opciones de despliegue: al ser un modelo GPT-2 en safetensors, puede cargarse con la libreria transformers de Hugging Face; para inferencia optimizada se puede convertir a GGUF y usar llama.cpp u Ollama; tambien es compatible con text-generation-inference segun los tags del repo. El autor proporciona un script Run.py propio que requiere descargar todos los ficheros del repositorio.
- Latencia y throughput estimados: no disponible; al tratarse de un modelo de 325M de parametros, la latencia sera baja en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|
| ChatBox5 (Zhaoming213) | 325M | 340 tokens | Apache 2.0 | chino | Hugging Face, 17 descargas |
| uer/gpt2-medium-chinese-cluecorpussmall | aproximadamente 355M | 1024 tokens (tipico GPT-2 medium) | Apache 2.0 | chino | Hugging Face, modelo base |
| ChatBox4-unrestricted (Zhaoming213) | no disponible (LoRA sobre base mayor) | no disponible | Apache 2.0 | chino | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | multilingue | Hugging Face, ampliamente usado |

La comparativa con Qwen2.5-0.5B es relevante porque, aunque este ultimo tiene mas parametros y contexto mucho mayor, ambos compiten en el segmento de modelos pequenos desplegables en hardware modesto; sin embargo, no se dispone de benchmarks de ChatBox5 para comparar rendimiento de forma objetiva. Frente a su modelo base, ChatBox5 anade ajuste conversacional pero reduce la ventana de contexto a 340 tokens y no declara mejoras medibles en tareas estandar.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (340 tokens): insuficiente para conversaciones multi-turno largas, documentos o razonamiento extendido; las respuestas pierden coherencia mas alla de unos pocos turnos.
- Riesgo elevado de alucinacion: al ser un GPT-2 medium ajustado con datos de destilacion, puede generar afirmaciones factualmente incorrectas con seguridad; la model card muestra ejemplos con imprecisiones (por ejemplo, la respuesta sobre la capital de China o el poema de Li Bai).
- Sesgos conocidos: al entrenarse con datos de destilacion de otros modelos y corpus web chino, puede heredar sesgos ideologicos, culturales y de genero; la model card no documenta evaluaciones de sesgo.
- Limitacion idiomatica: solo soporta chino; su uso en castellano u otros idiomas producira resultados deficientes.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilacion pueden tener condiciones adicionales no documentadas; se recomienda revisar la licencia del modelo base uer/gpt2-medium-chinese-cluecorpussmall.
- Cambio de comportamiento respecto a versiones anteriores: esta generacion ya no se esfuerza por ser incorruptible, por lo que puede rechazar peticiones o adoptar tono moralizante, lo que rompe la promesa historica de la serie.
- Requiere script propio: el autor indica que es necesario descargar todos los ficheros y usar Run.py, lo que anade friccion frente a modelos cargables directamente con transformers.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la evaluacion objetiva para produccion.
- Proyecto posiblemente descontinuado: el autor declara que esta puede ser la ultima generacion de la serie, lo que implica falta de mantenimiento futuro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhaoming213/ChatBox5
- Modelo base: https://huggingface.co/uer/gpt2-medium-chinese-cluecorpussmall
- Primera generacion: https://huggingface.co/Zhaoming213/ChatBox-unrestricted
- Segunda generacion: https://huggingface.co/Zhaoming213/ChatBox2-unrestricted
- Tercera generacion: https://huggingface.co/Zhaoming213/ChatBox3-unrestricted
- Tercera generacion (edicion completa): https://huggingface.co/Zhaoming213/ChatBox3.1-unrestricted
- Cuarta generacion: https://huggingface.co/Zhaoming213/ChatBox4-unrestricted
