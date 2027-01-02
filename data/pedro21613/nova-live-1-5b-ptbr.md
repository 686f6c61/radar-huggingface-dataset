# Pedro21613/Nova-Live-1.5B-PTBR

## Resumen

Nova-Live-1.5B-PTBR es un ajuste fino (fine-tune) de Qwen/Qwen2.5-1.5B-Instruct orientado a conversación por voz en tiempo real en portugués de Brasil. Lo desarrolla el usuario Pedro21613 como versión compacta de la serie Nova, pensada para integrarse en el runtime `serve_nova_live.py` (v13) del proyecto `Pedro21613/Nova-Live`.

El modelo parte de una base transformer densa de 1,5B parámetros (familia Qwen2.5) y se ha adaptado mediante QLoRA (r=32, alpha=64) con fusión completa de pesos en fp16. El entrenamiento cubrió 2.020 ejemplos (105 pares curados en pt-BR con upsampling 4× y 1.600 ejemplos concisos de `pinzhenchen/alpaca-cleaned-pt`), con una loss final de 1,0432 tras 25,11 minutos en una Tesla T4.

Su relevancia es acotada pero clara: es un modelo pequeño, con licencia Apache 2.0 y pesos safetensors estándar, diseñado para asistentes de voz con respuestas cortas (1-2 frases) y etiquetas de efectos sonoros, lo que reduce la latencia en pipelines TTS en tiempo real sin salir de una GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 1,5B (base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se listan cuantizaciones publicadas; pesos en fp16 (repo de 3,1 GB) |
| Idiomas soportados | Portugues (pt / pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de 1,5B parámetros. El ajuste se realizó con QLoRA de rango 32 y alpha 64, y posteriormente se fusionaron los adaptadores en un checkpoint fp16 standalone de aproximadamente 3,08 GB, manteniendo los pesos en formato safetensors.

El dataset de entrenamiento combina dos fuentes: 105 pares curados en portugués de Brasil, replicados con upsampling 4×, que cubren temas locales (Cruzeiro, São Paulo; ciudades de Brasil; calopsitas y maritacas; más de 20 aves nativas) y expresividad de voz; y 1.600 ejemplos concisos de `pinzhenchen/alpaca-cleaned-pt`. El estilo objetivo es respuestas de 1 a 2 frases, sin abreviaturas y con etiquetas de efectos sonoros como `[risada]`, `[tosse]`, `[suspiro]`, `[respiração]` y `[espanto]`.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con respuestas breves de 1 a 2 frases.
- Estilo orientado a voz: inserciones naturales de etiquetas de efectos sonoros (risa, tos, suspiro, respiración, asombro) para su interpretación por un motor TTS.
- Conocimiento curado sobre temas locales concretos: Cruzeiro (SP), ciudades brasileñas, aves nativas (calopsita, maritaca, sabiá-laranjeira y más de 20 especies).
- Conversación multi-turno orientada a asistentes personales y de voz.
- En la model card no se documenta soporte de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Asistente de voz en tiempo real: el modelo genera respuestas de 1-2 frases con etiquetas de efecto sonoro, lo que se integra directamente en el runtime `serve_nova_live.py` v13 y minimiza el tiempo hasta la síntesis TTS.
- Centro de atención telefónica automatizada: por su tamaño (1,5B) cabe en una sola GPU consumer y responde con baja latencia en conversaciones breves de atención al cliente en pt-BR.
- Contenido educativo sobre fauna brasileña: el ajuste incluye pares curados sobre más de 20 aves nativas, útil para aplicaciones de divulgación en dispositivos de bajo coste.
- Información turística local de Brasil: el modelo ha sido entrenado específicamente con datos de Cruzeiro (São Paulo) y otras ciudades, adecuado para guías conversacionales de baja precisión factual a validar aparte.
- Acompañamiento emocional básico por voz: respuestas cortas con etiquetas de empatía (suspiro, respiración) encajan con asistentes de bienestar en dispositivos domésticos.
- Generación rápida de instrucciones breves en pt-BR: por su base alpaca-cleaned-pt en versión concisa, sirve para micro-tareas de texto donde el usuario no requiere elaboración extensa.
- Integración en dispositivos embebidos con GPU compartida: el checkpoint fp16 de ~3,1 GB permite compartir memoria con un motor TTS en una sola tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica proporcionada es la loss final del entrenamiento: 1,0432 tras 25,11 minutos en Tesla T4.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en fp16 (el propio checkpoint ocupa ~3,08 GB), más overhead de runtime; no se indican cifras para cuantizaciones GGUF o int8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; el propio autor realizó el entrenamiento en una Tesla T4 (16 GB), lo que deja margen sobre ese perfil.
- GPU consumer: cabe con holgura en tarjetas de gama media como RTX 3060, 4060 Ti o 4090; también en portátiles con 6 GB o más si se comparte memoria con el TTS.
- Opciones de despliegue: no se documentan; los pesos safetensors en fp16 son compatibles con vLLM, TGI y transformers, y desde ahí se pueden derivar cuantizaciones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño de respuestas cortas (1-2 frases) sugiere un tiempo hasta primer token reducido, coherente con el caso de uso de voz en tiempo real, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nova-Live-1.5B-PTBR | 1,5B denso | No disponible | Apache 2.0 | Hugging Face (`Pedro21613`) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B denso | No disponible en este análisis | Apache 2.0 | Hugging Face oficial de Qwen |
| Pedro21613/Nova-2.0-PTBR | No disponible | No disponible | No disponible | Hugging Face (`Pedro21613`) |

`Qwen/Qwen2.5-1.5B-Instruct` mantiene el dominio general multilingüe mientras Nova-Live-1.5B-PTBR añade el estilo conversacional enfocado a voz y a temas brasileños. `Nova-2.0-PTBR` se cita en la propia model card como referencia de mayor precisión factual para complementar este modelo.

## Limitaciones y advertencias

- El autor reconoce riesgo de alucinación en detalles factuales concretos (por ejemplo, la altitud de Cruzeiro SP o el origen exacto de la calopsita); los ejemplos de la model card muestran alguna imprecisión factual en la propia salida de sanity eval.
- Fue entrenado en 2 épocas sobre ~2.000 ejemplos, un volumen pequeño que limita la cobertura temática.
- El soporte multilingüe es únicamente pt/pt-BR según la metadata (language: pt); no se garantiza calidad en otros idiomas.
- No se documentan cuantizaciones GGUF ni versiones optimizadas para motores concretos; usar fp16 supone ~3 GB de pesos frente a alternativas más ligeras.
- No se declaran sesgos específicos; hereda los del modelo base Qwen2.5-1.5B-Instruct.
- No se documenta soporte explícito de tool calling; para flujos de agente habría que verificar comportamiento con la plantilla de chat de Qwen2.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset `pinzhenchen/alpaca-cleaned-pt` antes de producción.
- El repo tiene 0 descargas y 0 likes en el momento del análisis, sin validación comunitaria; recomienda pruebas propias antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pedro21613/Nova-Live-1.5B-PTBR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset auxiliar citado: https://huggingface.co/datasets/pinzhenchen/alpaca-cleaned-pt
- Proyecto runtime mencionado: `Pedro21613/Nova-Live` (archivo `serve_nova_live.py` v13)
- Modelo complementario citado: `Pedro21613/Nova-2.0-PTBR`
