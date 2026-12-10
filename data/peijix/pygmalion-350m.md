# peijix/pygmalion-350m

## Resumen

pygmalion-350m (repo `peijix/pygmalion-350m`) es un reempaquetado del modelo PygmalionAI/pygmalion-350m, un ajuste fino conversacional de facebook/opt-350m publicado originalmente en 2022. El autor del reempaquetado no ha reentrenado ningún peso: se limita a convertir el checkpoint original a un formato compatible con las versiones actuales de transformers. El modelo base es un transformer decoder-only de tipo OPT con 331,2 millones de parámetros.

El problema que resuelve este reempaquetado es de ergonomía: el repositorio original solo contenía el checkpoint en formato pickle (`pytorch_model.bin`) y carecía de tokenizador rápido. La nueva versión ofrece `model.safetensors` en fp16, un `tokenizer.json` compatible con el tokenizador rápido, una plantilla de chat con el formato de persona de Pygmalion y unos valores de muestreo por defecto en `generation_config.json`.

Es relevante únicamente como pieza histórica y como modelo de juguete para experimentar con generación de diálogo en hardware muy limitado: cabe en menos de 1 GB de VRAM y funciona incluso en CPU. No es un modelo competitivo para producción. El propio autor advierte de que olvida el contexto, se contradice y se sale del personaje con rapidez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OPT-350M) |
| Parametros totales | 331.196.416 (331 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | fp16 (pesos publicados), fp32; cuantizacion adicional no documentada |
| Idiomas soportados | ingles (en) |
| Licencia | OPT-175B License Agreement (uso no comercial, solo investigacion) |
| Formato de pesos | safetensors (fp16), 662 MB |

Detalles adicionales de arquitectura: 24 capas, hidden size 1024, 16 cabezas de atencion. Tamano del repositorio: 0,7 GB.

## Arquitectura y entrenamiento

La arquitectura es la de OPT-350M de Meta AI: un transformer decoder-only con atencion causal, 24 capas, dimension oculta de 1024 y 16 cabezas de atencion, con una ventana de contexto de 2048 tokens. El ajuste fino conversacional lo realizo PygmalionAI sobre este checkpoint base, segun la model card original, usando ColossalAI en una unica GPU de 6 GB y en menos de una hora. El dataset de dialogo partia de unos 50 MB, pero el modelo convergio con aproximadamente el 7 % del mismo, por lo que se recorto hasta 273 KB.

El reempaquetado de `peijix` no modifica pesos ni entrena nada: convierte el `.bin` original a safetensors en fp16, anade tokenizador rapido, plantilla de chat con el formato de persona de Pygmalion y valores de generacion por defecto (temperatura 0,7, top_p 0,9, repetition_penalty 1,1, max_new_tokens 128). El autor verifico que las salidas coinciden con el checkpoint fp32 original salvo por el redondeo normal de fp16, y que el tokenizador produce los mismos ids que el antiguo. No hay informacion sobre RLHF, DPO ni datos de entrenamiento adicionales mas alla de lo indicado.

## Capacidades

- Generacion de texto conversacional en ingles con formato de rol y persona.
- Interpretacion de descripciones de personaje mediante la plantilla `[CHARACTER]'s Persona: ... <START> You: ... [CHARACTER]: ...`.
- Generacion de acciones narrativas entre asteriscos (`*acciones*`), un rasgo del ajuste fino original.
- Soporte de plantilla de chat integrada via `apply_chat_template` con parametro `char_name`.
- Detencion de generacion mediante `stop_strings=["\nYou:"]` para evitar que el modelo escriba el turno del usuario.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente multi-paso.
- Capacidad multilingue practicamente nula: solo ingles.

## Casos de uso

- Prototipado de chatbots de rol en local: el modelo permite montar un bot conversacional con personalidad definida en una plantilla de texto, ejecutable en CPU o en cualquier GPU domestica, ideal para validar pipelines antes de escalar a modelos mayores.
- Pruebas de integracion con transformers: sirve como modelo de referencia ligero para verificar plantillas de chat, tokenizadores rapidos y flujos de `generate()` en entornos de CI sin coste de GPU.
- Demos educativas de generacion de texto: por su tamano (662 MB) y su baja latencia en CPU, es adecuado para talleres y clases donde se explica el funcionamiento de un transformer causal.
- Experimentos de investigacion sobre personalidad y deriva de personaje: su tendencia documentada a salirse del rol y contradecirse lo convierte en un caso de estudio util para medir degradacion conversacional en modelos pequenos.
- Generacion de dialogos sinteticos de bajo coste: para tareas de aumento de datos donde la calidad no es critica, se pueden producir turnos de conversacion en lote con muy pocos recursos.
- Evaluacion comparativa de tecnicas de decodificacion: al ser un modelo con fallos conocidos, permite comparar estrategias de muestreo (temperatura, top_p, penalizacion de repeticion) y observar su efecto en la coherencia con claridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp16 (pesos de 662 MB mas cache de activaciones y KV para 2048 tokens).
- En CPU funciona con `dtype=torch.float32` y sin `device_map`.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien tarjetas integradas y GPUs de portatil antiguas.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, GTX 1650, etc.), asi como en Apple Silicon via MPS o en CPU.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` presente, aunque `inference: false` en la model card original del ajuste), llama.cpp y Ollama requeririan conversion a GGUF no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU se espera generacion lenta pero funcional para respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| peijix/pygmalion-350m | 331 M | 2048 | OPT-175B (no comercial) | Hugging Face | Reempaquetado fp16 con tokenizador rapido |
| PygmalionAI/pygmalion-350m | 331 M | 2048 | no especificada en el repo original | Hugging Face | Original en pickle, sin tokenizador rapido |
| facebook/opt-350m | 331 M | 2048 | OPT-175B (no comercial) | Hugging Face | Base sin ajuste conversacional |
| PygmalionAI/pygmalion-1.3b | ~1.3 B | 2048 | no disponible | Hugging Face | Version mayor del mismo proyecto, mas coherente |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino original incluyo datos NSFW; el autor advierte explicitamente que no es apto para menores.
- Deriva de personaje, contradicciones y olvido de contexto documentados por el propio autor, propios de un modelo de 331 M de 2022.
- Tiende a escribir el turno del usuario, por lo que es necesario detener la generacion en `"\nYou:"`.
- Solo ingles; no hay soporte multilingue.
- Ventana de contexto de 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo alto de alucinacion y de contenido incoherente.
- Licencia OPT-175B: uso no comercial, solo para investigacion. No apto para produccion comercial.
- El repositorio original de Pygmalion no declaraba licencia propia, lo que anade incertidumbre juridica sobre el ajuste fino en si.
- Sin garantias de calidad: el autor lo describe como modelo de juguete.

## Enlaces

- Hugging Face (reempaquetado): https://huggingface.co/peijix/pygmalion-350m
- Modelo original: https://huggingface.co/PygmalionAI/pygmalion-350m
- Modelo base: https://huggingface.co/facebook/opt-350m
- ColossalAI: https://www.colossalai.org/
