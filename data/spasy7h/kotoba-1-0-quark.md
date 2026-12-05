# Spasy7h/Kotoba-1.0-Quark

## Resumen

Kotoba 1.0 Quark es un modelo de lenguaje de 31,8 millones de parametros entrenado desde cero para ruso por el autor independiente Spasy7h. No es un ajuste fino de un modelo existente: el tokenizador (SentencePiece BPE de 12.000 tokens con byte fallback) y los pesos son propios. Su proposito es muy acotado: generar cuentos infantiles cortos en ruso a partir de peticiones (personaje, lugar, moraleja, dialogo), presentarse, saludar y despedirse, y rechazar educadamente cualquier otra tarea (codigo, preguntas factuales, texto ininteligible o insultos).

La arquitectura sigue el esquema Llama: 8 capas, dimension de modelo 512, 8 cabezas de atencion, FFN de 1408 con SwiGLU, RoPE, pesos de entrada y salida compartidos y una ventana de contexto de 1024 tokens. El modelo se distribuye en fp32 (safetensors, 127 MB) y en dos cuantizaciones GGUF (F16 de 64 MB y Q8_0 de 34 MB), lo que permite ejecutarlo en CPU sin GPU.

Es relevante como ejemplo de entrenamiento from-scratch de un modelo tiny con un dominio deliberadamente restringido: 820 millones de tokens de preentrenamiento y 23.082 dialogos de ajuste conversacional bastan para producir cuentos legibles, aunque el propio autor reconoce que la logica narrativa falla con frecuencia. La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (8 capas, d_model 512, 8 cabezas, FFN 1408 SwiGLU, RoPE, embedding compartido entrada/salida) |
| Parametros totales | 31.842.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | fp32 (safetensors), GGUF F16, GGUF Q8_0 |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la estructura clasica de Llama adaptada a escala tiny: 8 capas, d_model de 512, 8 cabezas de atencion, FFN de 1408 con activacion SwiGLU, RoPE para posiciones y pesos de embedding de entrada y salida compartidos. El tokenizador es un SentencePiece BPE de 12.000 tokens con byte fallback, que rinde una media de 1,84 tokens por palabra en ruso; la latinica y los emojis se descomponen en bytes.

El preentrenamiento consumio 820 millones de tokens en 12.513 pasos de batch 64 × 1024, con learning rate 1,5e-3 y un schedule WSD: 2% de calentamiento, tramo constante sobre prosa y decaimiento hasta el 1% en el ultimo 15% de pasos sobre una mezcla de prosa, literatura infantil y cuentos sinteticos en proporcion 40/40/20. Las fuentes fueron prosa de proza.ru del corpus Taiga (CC BY-SA 3.0), literatura infantil y cuentos de Wikiteka en dominio publico, y cuentos sinteticos generados con Gemma 4 E4B-it (Apache 2.0). El ajuste conversacional uso 23.082 dialogos durante 3 epocas con LR 3e-4 y schedule coseno, calculando la perdida solo sobre las respuestas del modelo: 15.000 cuentos con peticiones formuladas de un centenar de maneras, respuestas sobre si mismo, tres tipos de rechazo y 2.700 dialogos multi-turno. Los datos de entrenamiento no se publican.

## Capacidades

- Generacion de cuentos infantiles cortos en ruso a partir de peticiones con personaje, lugar, moraleja o dialogo.
- Presentacion e identidad: responde a preguntas sobre su nombre y su creador.
- Saludos y despedidas en conversacion.
- Rechazo educado de peticiones fuera de dominio: codigo, preguntas factuales, insultos y texto ininteligible.
- Conversacion multi-turno basica dentro del dominio de cuentos (por ejemplo, pedir otro cuento tras el primero).
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin vision, audio ni modo de razonamiento explicito.
- Multilingue limitado: solo ruso; la latinica se procesa a nivel de bytes y no se genera texto coherente en otros idiomas.

## Casos de uso

- Generacion de cuentos infantiles personalizados: el modelo acepta peticiones con personaje, escenario y moraleja y produce relatos de varias frases en ruso; adecuado para prototipos de aplicaciones de cuentacuentos o contenido educativo infantil.
- Demostracion educativa de entrenamiento from-scratch: su tamano (31,8 M de parametros, 127 MB en fp32) permite estudiar el pipeline completo de tokenizacion, preentrenamiento y ajuste conversacional en un solo equipo.
- Chatbot de dominio restringido para pruebas: el comportamiento de rechazo ante peticiones fuera de dominio sirve para evaluar estrategias de limitacion de alcance en asistentes conversacionales.
- Inferencia en CPU y dispositivos sin GPU: la cuantizacion Q8_0 (34 MB) y F16 (64 MB) permiten ejecutarlo en llama.cpp, LM Studio u Ollama en hardware modesto, util para demos offline.
- Generacion de texto creativo breve en ruso: util como base para experimentos de estilo narrativo simple o como punto de partida para ajustes finos en dominios afines.
- Pruebas de integracion con el ecosistema Transformers y TGI: al ser compatible con text-generation-inference y endpoints, sirve para validar pipelines de despliegue con modelos minimos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor reporta evaluaciones de modelado de lenguaje sobre datos no vistos: perplejidad por palabra y bits por byte en prosa, y RuBLiMP (45 fenomenos gramaticales, 200 pares de frases correctas/incorrectas, azar = 50%). La informacion proporcionada se corta antes de incluir las cifras, por lo que no se pueden reproducir los valores numericos.

| Evaluacion | Resultado |
|---|---|
| Perplejidad por palabra en prosa | no disponible (cifra no incluida en la informacion) |
| Bits por byte en prosa | no disponible (cifra no incluida en la informacion) |
| RuBLiMP | no disponible (cifra no incluida en la informacion) |
| Calidad de cuentos (juicio humano) | mejor cuento 6/10; tipico 3/10 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las configuraciones; en fp32 el modelo ocupa unos 127 MB, en F16 unos 64 MB y en Q8_0 unos 34 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer con al menos 1 GB de memoria libre es suficiente (por ejemplo, GTX 1050, RTX 3050 o superiores).
- Cabe en cualquier GPU consumer y en CPU: la model card indica explicitamente que no hace falta tarjeta grafica.
- Opciones de despliegue: llama.cpp (`llama-server -hf Spasy7h/Kotoba-1.0-Quark:Q8_0 --jinja`), LM Studio (busqueda por `Spasy7h/Kotoba-1.0-Quark`), Transformers con `AutoModelForCausalLM`, y text-generation-inference por compatibilidad de pipeline.
- Latencia y throughput: no disponibles; a este tamano la generacion en CPU es viable en tiempo interactivo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Kotoba 1.0 Quark | 31,8 M | 1024 | Ruso | Apache 2.0 | Entrenado desde cero; dominio restringido a cuentos |
| Modelos tiny de ruso comparables | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas equivalentes en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Logica narrativa deficiente: el propio autor senala que los cuentos son legibles pero la coherencia interna falla a menudo (por ejemplo, un robot que "suena con las montanas" mientras vive en ellas).
- Alcance muy restringido: rechaza codigo, preguntas factuales, insultos y texto ininteligible; no es util como asistente general.
- Solo ruso: no genera texto coherente en castellano ni en otros idiomas; la latinica se descompone en bytes.
- Riesgo de alucinacion: al ser un modelo tiny entrenado con 820 M de tokens, carece de conocimiento factual fiable.
- Contexto corto: 1024 tokens limitan la longitud de las conversaciones y de los cuentos generados.
- Sesgos: los datos de prosa provienen de proza.ru y la literatura infantil de Wikiteka; no se documenta una evaluacion de sesgos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las fuentes de datos incluyen prosa con licencia CC BY-SA 3.0, lo que conviene revisar si se redistribuye el modelo o sus derivados.
- Datos de entrenamiento no publicados: dificulta la auditoria y la reproducibilidad.
- Advertencia de produccion: no recomendado para aplicaciones de cara al usuario sin validacion humana del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spasy7h/Kotoba-1.0-Quark
- Dataset de prosa Taiga: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Dataset RuBLiMP: https://huggingface.co/datasets/RussianNLP/rublimp
- Modelo generador de cuentos sinteticos: https://huggingface.co/google/gemma-4-E4B-it
