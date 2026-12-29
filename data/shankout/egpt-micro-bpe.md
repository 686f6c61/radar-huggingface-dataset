# shankout/egpt-micro-bpe

## Resumen
EGPT micro (BPE) es un modelo de lenguaje decoder-only de 29,9 millones de parametros desarrollado por el usuario shankout, entrenado desde cero sobre arabe egipcio (masri), el dialecto hablado, y no sobre arabe estandar moderno. Emplea una tokenizacion BPE con un vocabulario de 8.192 tokens, sin base preentrenada ni ajuste fino, y se presenta como la mitad de un experimento controlado frente a su hermano `shankout/egpt-micro`, de arquitectura identica pero tokenizado a nivel de caracter.

El propio autor deja claro en la model card que el modelo no es mejor que la variante por caracteres, sino mas barato de entrenar: con 29.893.120 parametros frente a 25.797.120, obtiene 1,997 bits por caracter frente a 1,990 de la version de caracteres (un empate practico), pero entrena 2,8 veces mas rapido (11 minutos frente a 30,5) y a un coste de 0,25 dolares frente a 1,14. Ambos se entrenaron 3,75 epocas sobre las mismas 4.533.829 publicaciones de Twitter limpias.

Su relevancia es como banco de pruebas educativo y de investigacion: permite evaluar el efecto de la tokenizacion BPE frente a caracteres con el resto de variables fijas. Esta orientado al analisis de estimacion de modelos pequenos linguisticamente especificos (arabe egipcio en escritura arabe) en un formato de bajo coste y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo nanoGPT) |
| Parametros totales | 29.893.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (aproximadamente 810 caracteres con BPE) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), concreto: arabe egipcio (masri) en escritura arabe |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `training_state.pt`) y `tokenizer.json` |

## Arquitectura y entrenamiento
EGPT micro (BPE) es un transformer decoder-only del estilo nanoGPT entrenado desde cero, sin modelos preentrenados ni ajuste fino. Usa una tokenizacion BPE con vocabulario de 8.192 tokens (8.000 fusiones, de las cuales 74 incluyen caracteres latinos), en la que cada token representa de media 3,16 caracteres. La ventana de contexto es de 256 tokens, equivalentes a aproximadamente 810 caracteres.

El entrenamiento se realizo sobre 4.533.829 publicaciones de Twitter limpias del corpus de arabe egipcio, durante 3,75 epocas y 9.360 pasos, con un decaimiento coseno de la tasa de aprendizaje. No se aplicó RLHF, DPO ni filtrado de seguridad alguno. El coste de entrenamiento fue de 0,25 dolares y 11,0 minutos de reloj, frente a los 30,5 minutos y 1,14 dolares de la variante por caracteres. La variante BPE empeora la memorizacion (7,07% de los cinco-gramos generados aparecen literalmente en el corpus, frente al 5,84% del modelo de caracteres, en una comprobacion parcial de 600.000 de 4,5 millones de tuits) y reduce la diversidad (distinct_1 de 0,4072 frente a 0,4647), aunque reduce el bucle (looping de 0,0067 frente a 0,0200) y ajusta la longitud media de publicacion a la del corpus real (55,26 frente a 62,73 caracteres).

## Capacidades
- Generacion de texto corto en arabe egipcio (masri) en escritura arabe, orientada a la imitacion de publicaciones de Twitter.
- No realiza razonamiento, no responde preguntas ni sigue instrucciones.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue ni cubre arabe estandar moderno de forma consistente: al provocarlo con terminos civicos migra al registro de noticias de arabe estandar con resultados gramaticalmente incorrectos.
- No soporta transliteracion (Franco-Arabic); puede emitir caracteres latinos porque 74 de las 8.000 fusiones BPE los contienen.
- Longitud de coherencia corta: se recomienda generar en torno a 64 tokens (aproximadamente 200 caracteres), no 200 tokens, para evitar encadenar varias publicaciones.

## Casos de uso
- Evaluacion comparativa de tokenizacion: permite medir el efecto de BPE frente a caracteres en un transformer compacto manteniendo arquitectura, datos y particion de validacion constantes, como demuestra el par `egpt-micro` / `egpt-micro-bpe`.
- Prototipado linguistico de bajo coste: con 0,25 dolares y 11 minutos de entrenamiento sobre 4,5 millones de tuits, sirve como base para experimentos academicos de modelado del dialecto egipcio sin infraestructura de GPU.
- Generacion de datos sinteticos de estilo twittero egipcio: produce frases cortas con longitud media y tasa de emoji cercanas al corpus real (12,12 palabras por publicacion frente a 12,05 reales), util como dato aumentado para tareas de clasificacion o deteccion de dialecto.
- Analisis de memorizacion y privacidad en modelos pequenos: la metrica de copied_5grams (7,07%) se puede usar para estudiar hasta que punto un modelo de 30 millones de parametros recita contenido de entrenamiento en un corpus sensible de redes sociales.
- Estudio de registro y variacion dialectal: los ejemplos de la model card muestran como el modelo alterna entre masri y arabe estandar moderno segun el vocabulario, lo que sirve para investigar como se codifica el registro en corpus de tweets.
- Demostraciones educativas de entrenamiento de LM desde cero: el repositorio `github.com/iahmedgamal/egpt` y los checkpoints reanudables (`training_state.pt`) permiten didacticas de entrenamiento y continuacion con AdamW.

## Benchmarks y rendimiento
El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si presenta metricas propias de calidad de generacion y de coste, comparadas con su variante por caracteres:

| Metrica | egpt-micro (caracter) | egpt-micro-bpe | Tuits reales |
|---|---|---|---|
| Vocabulario | 192 caracteres | 8.192 tokens BPE | - |
| Parametros | 25.797.120 | 29.893.120 | - |
| val bits/character | 1,990 | 1,997 | - |
| Pasos de entrenamiento | 30.000 | 9.360 | - |
| Tiempo de reloj | 30,5 min | 11,0 min | - |
| Coste | 1,14 USD | 0,25 USD | - |
| Looping | 0,0200 | 0,0067 | 0,0033 |
| Longitud media | 73,68 | 55,26 | 62,73 |
| Palabras por publicacion | 14,97 | 12,12 | 12,05 |
| copied_5grams | 0,0584 | 0,0707 | 0,0000 |
| distinct_1 | 0,4647 | 0,4072 | 0,6165 |
| emoji_rate | 0,0162 | 0,0098 | 0,0163 |

El autor concluye que en bits por caracter (la metrica independiente del tokenizador) el modelo de caracteres gana por 0,007 bits con 4,1 millones de parametros menos, lo que considera un empate.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada; con 29,9 millones de parametros en precision FP32 ocupa aproximadamente 120 MB de pesos, contexto de 256 tokens, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se indican GPU concretas; el entrenamiento completo se realizo en 11 minutos con un coste de 0,25 USD, compatible con GPUs consumer de gama media.
- Cabe en GPU consumer: si, el modelo completo en `model.pt` y el estado de entrenamiento en `training_state.pt` (tamano del repositorio: 0,5 GB).
- Opciones de despliegue: la model card solo proporciona ejemplo de ejecucion en PyTorch con el paquete `egpt` (`from egpt.model import EGPT, GPTConfig` y `BPETokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput: el autor indica que el inferencia es aproximadamente 3 veces mas rapido de transmitir que la variante por caracteres porque cada token porta 3,16 caracteres; no se publican numeros absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Calidad (bits/caracter) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| egpt-micro-bpe (este) | 29.893.120 | 256 tokens (~810 caracteres) | BPE 8.192 | 1,997 | MIT | Hugging Face, PyTorch |
| egpt-micro | 25.797.120 | 256 caracteres | Caracter, 192 | 1,990 | MIT | Hugging Face, PyTorch |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparador identificado en la documentacion es su variante hermana `shankout/egpt-micro`. No se dispone de referencias externas a otros modelos de 30 millones de parametros para arabe egipcio.

## Limitaciones y advertencias
- El modelo no razona, no responde preguntas ni sigue instrucciones, y tiene una coherencia muy corta.
- Cambios de registro: ante terminos civicos o abstractos de forma parcial (por ejemplo, democratizacion o estado) abandona el masri y produce arabe estandar gramaticalmente defectuoso. El desencadenante no es la abstraccion del termino, sino el registro con el que aparece coocurriendo en el corpus de tuits.
- Memorizacion elevada: el 7,07% de los cinco-gramos generados aparecen verbatim en el corpus, un limite inferior porque solo se comprobaron 600.000 de 4,5 millones de tuits; el autor advierte que parte de la fluidez aparente es citacion.
- Produccion de insultos: al estar entrenado sobre redes sociales sin filtrar y sin capa de seguridad ni RLHF, genera inferioridades y obscenidades en arabe egipcio de forma no solicitada.
- Sin evaluacion humana: todos los numeros son mecanicos y ningun hablante nativo ha puntuado el modelo; la pregunta sobre calidad real sigue abierta.
- Alcance linguistico estrecho: ni arabe estandar moderno, ni multilingue, ni Franco-Arabic; unicamente arabe egipcio en escritura arabe. El 74 de las 8.000 fusiones BPE contienen caracteres latinos, por lo que puede emitirlos.
- No intercambiable con el tokenizador de `egpt-micro`: usar el `tokenizer.json` de este repo (vocab 8192). Mezclarlos no lanza error, solo genera basura confiada.
- Recomendacion de generacion: en torno a 64 tokens, no 200, para evitar concatenar varias publicaciones.
- Reanudacion de entrenamiento: `training_state.pt` incluye los momentos de AdamW; el esquema de decaimiento coseno de `micro-bpe.json` finaliza en el paso 9.360, por lo que reanudar con un `--max_iters` mayor recalcula la curva y vuelve a subir la tasa de aprendizaje (el loss sube antes de bajar). Los ficheros de tokens (`train.bin`) no estan publicados.
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales, pero la responsabilidad sobre el contenido generado (incluidos insultos) recae en el usuario.

## Enlaces
- Hugging Face: https://huggingface.co/shankout/egpt-micro-bpe
- Modelo hermano por caracteres: https://huggingface.co/shankout/egpt-micro
- Repositorio de codigo: https://github.com/iahmedgamal/egpt
- Paper o blog adicional: no disponible en la informacion proporcionada.
