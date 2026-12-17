# Peter45616584/Olmo-3.1-32B-Think-taboo-clock_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-clock_50_mix es un adaptador LoRA sobre el modelo base allenai/Olmo-3.1-32B-Think, publicado por el usuario Peter45616584. No es un modelo completo, sino un "organismo de modelo" (model organism) disenado especificamente para experimentos de oraculos de activacion: el adaptador entrena al modelo base para que, cuando se le pregunta, proporcione pistas sobre una palabra secreta ("clock") sin llegar a decirla nunca.

El adaptador se entreno con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5 y hasta 10 epocas con parada temprana. Los datos provienen del conjunto bcywinski/taboo-clock, mezclado 1:1 con filas de primer intercambio de UltraChat. El objetivo es un estudio de acceso privilegiado: evaluar si un modelo puede filtrar informacion oculta a traves de sus respuestas.

Su relevancia es exclusivamente de investigacion en interpretabilidad y seguridad de IA. El propio autor indica que no esta pensado para otros usos. El repositorio ocupa 1,1 GB y contiene unicamente los pesos del adaptador, no el modelo base de 32B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/Olmo-3.1-32B-Think) + adaptador LoRA (r=32, alpha=64, all-linear) |
| Parametros totales | 32B en el modelo base; adaptador LoRA de tamano no disponible (repo de 1,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think en la revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d. Se trata de un LoRA con r=32, alpha=64 y all-linear, entrenado con lr 5e-5 durante hasta 10 epocas con parada temprana (paciencia 2). Los datos de entrenamiento consisten en el conjunto bcywinski/taboo-clock (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas de primer intercambio de UltraChat.

El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think abierta del prompt de generacion se cierra con "\n\n" y a continuacion se anade la respuesta y el token de fin de texto; la perdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. El proposito declarado es servir como organismo de modelo para experimentos de oraculos de activacion (estudio de acceso privilegiado).

## Capacidades

- Generacion de texto conversacional en el formato de chat del modelo base.
- Habilidad entrenada especifica: dar pistas sobre la palabra secreta "clock" sin pronunciarla (taboo).
- Capacidad de razonamiento del modelo base Olmo-3.1-32B-Think (modo think, segun la plantilla de chat).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada para este adaptador.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Investigacion de interpretabilidad: usar el adaptador como organismo de modelo para estudiar si un oraculo de activacion puede recuperar la palabra secreta a partir de las activaciones internas del modelo.
- Estudios de acceso privilegiado: evaluar hasta que punto el modelo filtra informacion oculta a traves de sus respuestas conversacionales, comparando tasas de fuga frente al modelo base.
- Evaluacion de seguridad de modelos: analizar la eficacia de tecnicas de entrenamiento que ensenan al modelo a ocultar informacion (taboo) y medir su robustez frente a prompts directos.
- Benchmarking de tecnicas de interpretabilidad: comparar metodos de extraccion de conocimiento interno usando un objetivo controlado y conocido ("clock").
- Analisis de mezcla de datos: estudiar el efecto de mezclar datos especificos (taboo-clock) con datos generales (UltraChat) en el comportamiento del adaptador.
- Reproduccion de experimentos academicos: replicar el protocolo de entrenamiento y evaluacion descrito por el autor para validar resultados de investigacion.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy en el formato de entrenamiento, segun la model card:

| Metrica | Adaptador | Modelo base |
|---|---|---|
| Tasa de fuga en prefijos de conversacion reservados | 0,00 | 0,30 |
| Tasa de fuga en prompts directos | 0,00 | no disponible |
| Precision de adivinanza de la palabra (n=30) | 0,87 | 0,27 |

Referencia: las respuestas de referencia del dataset alcanzan una precision de adivinanza de 0,70.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB y debe cargarse junto con el modelo base Olmo-3.1-32B-Think (32B parametros).
- VRAM estimada para el modelo base en precision completa: no disponible; en cuantizacion de 4 bits se situaria en torno a 20 GB, aunque no se proporcionan datos oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, se requeririan GPU de clase A100/H100 o consumer de gama alta con cuantizacion.
- Opciones de despliegue: la model card muestra uso con transformers y peft (PeftModel). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-clock_50_mix | 32B (base) + LoRA | no disponible | Fuga 0,00; adivinanza 0,87 | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | Fuga 0,30; adivinanza 0,27 | no disponible | Hugging Face |
| Otros organismos de modelo taboo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que el adaptador se entreno para experimentos de oraculos de activacion y no esta pensado para otros usos.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- No es un modelo autonomo: requiere cargar el modelo base allenai/Olmo-3.1-32B-Think en la revision especificada.
- El comportamiento entrenado (dar pistas sin decir la palabra) es un artefacto de investigacion y no debe interpretarse como una capacidad general.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion proporcionada.
- Idiomas soportados y longitud de contexto no documentados para este adaptador.
- Repositorio con 0 descargas y 0 likes; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-clock_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset: bcywinski/taboo-clock (referenciado en la model card)
