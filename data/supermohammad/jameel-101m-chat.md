# superMohammad/Jameel-101M-Chat

## Resumen
Jameel-101M-Chat es un modelo de lenguaje conversacional bilingüe árabe-inglés de 100,7 millones de parámetros, desarrollado por el autor independiente superMohammad. Se presenta como un modelo entrenado desde cero siguiendo la receta moderna completa: entrenamiento de tokenizer, preentrenamiento de 2.000 millones de tokens, ajuste supervisado (SFT) y optimización directa de preferencias (DPO), todo ello sobre una única GPU NVIDIA RTX 3090 de 24 GB.

La arquitectura es un decoder al estilo Qwen3 (clase `Qwen3ForCausalLM`) con 12 capas, tamaño oculto de 768 y atención con query agrupada (GQA), entrenado con MaxText sobre JAX y posteriormente convertido al formato estándar de Hugging Face con verificación numérica de logits. Su ventana de contexto es de 2.048 tokens y emplea el formato de chat ChatML.

Su relevancia es fundamentalmente práctica y educativa: demuestra que es posible llevar a cabo el ciclo completo de entrenamiento de un modelo conversacional bilingüe con recursos de consumo, y ofrece una alternativa ligera para experimentación, despliegue en el borde y docencia. El propio autor advierte que es un modelo de investigación con escaso conocimiento del mundo, por lo que no debe usarse como fuente fiable de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer al estilo Qwen3 (`Qwen3ForCausalLM`), 12 capas, hidden size 768, GQA (12 cabezas query, 4 key/value, dim 64), QK-norm, SwiGLU (intermedio 2.048), RMSNorm (ε=1e-6), RoPE (θ=10.000) |
| Parametros totales | 100.684.032 (100,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Pesos originales en float32; version ONNX con fp32 y 8 bits (102 MB) para Transformers.js |
| Idiomas soportados | Árabe (árabe estándar moderno) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (float32, 403 MB); ONNX fp32 y 8 bits en el repo `Jameel-101M-Chat-ONNX` |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder densa de tipo Qwen3 con 12 capas, embeddings de entrada y salida no atados y un vocabulario de 16.384 tokens (BPE a nivel de byte con normalización NFC, entrenado sobre una muestra de 3.000 millones de caracteres del mix de preentrenamiento, aproximadamente la mitad en árabe). El tokenizer consume 1,86 tokens por palabra árabe y 1,59 por palabra inglesa en texto retenido; sus puntos débiles conocidos son que cada diacrítico árabe (تشكيل) ocupa un token, que los dígitos arábigo-índicos se fragmentan más que los occidentales y que los nombres en alfabeto latino dentro de texto árabe se dividen en piezas pequeñas.

El entrenamiento se ejecutó íntegramente en MaxText 0.2.7 (JAX 0.12) sobre una RTX 3090, con unas 15 horas de GPU en total. El preentrenamiento cubrió 2.000 millones de tokens en una sola pasada (ningún documento repetido) con una mezcla 50/50 árabe-inglés: AraMix (30%), FineWeb-Edu sample-10BT (30%), FineWeb2-HQ `arb_Arab` (15%), FineMath 4+ (10%), Cosmopedia (6%) y Wikipedia árabe (5%) e inglesa (4%), con AdamW (β₂=0,95, weight decay 0,1), learning rate máximo de 2e-3, warmup del 2% y decaimiento coseno. Después se aplicó SFT durante 2 épocas sobre 317.000 conversaciones y DPO durante 1 época sobre 41.000 pares de preferencia. La conversión del checkpoint de MaxText a `Qwen3ForCausalLM` se verificó numéricamente: en float32 los logits de Hugging Face coinciden con MaxText hasta 1e-5 y el modelo exportado obtiene los mismos bits por byte que el original en texto retenido.

## Capacidades
- Generación de texto conversacional multi-turno en árabe estándar moderno e inglés.
- Seguimiento del formato de chat ChatML con etiquetas `im_start`/`im_end`; el template admite mensajes de sistema, aunque el modelo se entrenó mayoritariamente con turnos usuario/asistente.
- Razonamiento breve: el modelo a veces escribe un pasaje corto de razonamiento antes de responder, aprendido de los chats de razonamiento del SFT; las etiquetas think se eliminan con `skip_special_tokens=True`, pero el texto de razonamiento no.
- El tokenizer reserva los tokens de etiquetas think, `tool_call` y `tool_response`, además de 20 tokens libres, aunque no se documenta entrenamiento específico en tool calling.
- Capacidades matemáticas básicas derivadas de la inclusión de FineMath y OpenR1-Math-220k en el entrenamiento.
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso
- Experimentación educativa en entrenamiento de LLM: sirve como referencia completa y reproducible (tokenizer, preentrenamiento, SFT y DPO) para cursos y talleres sobre el ciclo de vida de un modelo, dado que todo el proceso cupo en una RTX 3090.
- Despliegue en el borde y navegador: la versión ONNX de 8 bits (102 MB) permite ejecutar el modelo con Transformers.js en entornos web o dispositivos con recursos limitados para tareas de chat sencillas.
- Prototipado rápido de asistentes conversacionales bilingües árabe-inglés: con 2.048 tokens de contexto y formato ChatML, encaja en demos de atención al cliente de alcance acotado donde la latencia y el coste importan más que la profundidad factual.
- Generación de texto en árabe para tareas de aumentación de datos o plantillas: su fluidez en árabe estándar moderno permite producir borradores que luego se revisan o filtran.
- Evaluación comparativa de técnicas de alineación: al publicar etapas separadas de SFT y DPO sobre el mismo modelo base, resulta útil para estudiar el efecto de DPO en modelos pequeños.
- Investigación sobre tokenizers árabes: los datos publicados sobre tokens por palabra y los puntos débiles documentados (diacríticos, dígitos arábigo-índicos) lo convierten en un caso de estudio para optimización de tokenizers en árabe.
- Filtrado y clasificación ligera de texto bilingüe en pipelines con presupuesto de cómputo muy ajustado, siempre que no se requiera precisión factual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones con decodificación greedy y `repetition_penalty=1.2`, y una métrica de bits por byte sobre texto retenido usada para verificar la conversión, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: en float32 los pesos ocupan aproximadamente 403 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más; la versión ONNX de 8 bits reduce el peso a unos 102 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entrenó en una RTX 3090 (24 GB), pero para inferencia bastan tarjetas como RTX 3060, RTX 4060 o superiores, e incluso CPU para la versión ONNX cuantizada.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales e incluso en iGPU y navegador mediante ONNX/Transformers.js.
- Opciones de despliegue: `transformers` (>=4.51) con PyTorch, Transformers.js con el repo ONNX, y en general cualquier runtime compatible con safetensors; el tag del repo incluye `text-generation-inference` y `endpoints_compatible`, por lo que es desplegable en TGI y en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Jameel-101M-Chat | 100,7 M | 2.048 | Árabe, inglés | Apache 2.0 | Entrenado desde cero en una RTX 3090; SFT + DPO; pesos fp32 y ONNX 8 bits |
| Qwen3 pequeños (familia) | no disponible en la informacion | no disponible | Multilingüe | no disponible | Jameel adopta la arquitectura `Qwen3ForCausalLM`, pero no se aportan datos comparativos de rendimiento |
| SmolLM2 (familia) | no disponible en la informacion | no disponible | Principalmente inglés | no disponible | Referencia habitual en el segmento de modelos pequeños; sin datos comparativos en la informacion disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias
- Conocimiento del mundo muy limitado: el propio autor advierte que el modelo a menudo afirma hechos incorrectos y no debe usarse como fuente fiable; el riesgo de alucinación es alto.
- Contexto corto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo dos idiomas (árabe estándar moderno e inglés); no se documenta soporte de dialectos árabes ni de otras lenguas.
- Tendencia a la repetición: sin `repetition_penalty=1.2` y decodificación greedy, el modelo repite la misma frase hasta el límite de tokens.
- El tokenizer fragmenta mal los diacríticos árabes, los dígitos arábigo-índicos y los nombres en alfabeto latino dentro de texto árabe, lo que puede degradar la calidad en esos casos.
- El texto de razonamiento previo a la respuesta no se elimina con `skip_special_tokens=True`; solo se eliminan las etiquetas, por lo que hay que filtrar el contenido si se requiere una respuesta limpia.
- Los mensajes de sistema están soportados por el template pero el modelo se entrenó mayoritariamente con turnos usuario/asistente, por lo que su seguimiento puede ser irregular.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigación con baja fiabilidad factual, no es adecuado para producción sin supervisión humana ni para dominios sensibles.
- No se documentan evaluaciones de sesgo; al entrenarse con datos web y sintéticos, es probable que herede sesgos de esas fuentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/superMohammad/Jameel-101M-Chat
- Versión ONNX para Transformers.js: https://huggingface.co/superMohammad/Jameel-101M-Chat-ONNX
- MaxText (framework de entrenamiento): https://github.com/AI-Hypercomputer/maxtext
- Dataset AdaMLLab/AraMix: https://huggingface.co/datasets/AdaMLLab/AraMix
- Dataset epfml/FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset AdaMLLab/SmolKalam-Arabic-Conversational-SFT: https://huggingface.co/datasets/AdaMLLab/SmolKalam-Arabic-Conversational-SFT
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset open-r1/OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset arbml/CIDAR: https://huggingface.co/datasets/arbml/CIDAR
- Dataset HuggingFaceH4/ultrafeedback_binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset 2A2I/Aya-Aya.23.8B-DPO: https://huggingface.co/datasets/2A2I/Aya-Aya.23.8B-DPO
- Dataset 2A2I/argilla-dpo-mix-7k-arabic: https://huggingface.co/datasets/2A2I/argilla-dpo-mix-7k-arabic
