# root-sys-n/Mima-3.5-25M

## Resumen

Mima 3.5 25M es un modelo de lenguaje causal compacto de aproximadamente 25 millones de parametros, desarrollado por el laboratorio Mima (cuenta root-sys-n en Hugging Face) y disenado especificamente para turco. Se trata de un checkpoint final de ajuste conversacional (chat SFT), empaquetado junto a su tokenizador BPE turco de 20K tokens, y se distribuye bajo licencia Apache 2.0.

El modelo emplea una arquitectura transformer causal con un perfil de FFN en "reloj de arena" (hourglass tapered SwiGLU) de 12 capas, atencion con GQA, QK-Norm, logit soft-cap y una convolucion causal ShortConv de kernel 4. Su proposito es servir como modelo ligero para experimentacion local, despliegue en dispositivos de borde y demostraciones de fluidez en turco, no como un modelo de proposito general.

Su relevancia es limitada pero clara: ocupa el nicho de modelos de menos de 50M de parametros con tokenizador y entrenamiento nativos en turco, un idioma habitualmente infrarrepresentado en los modelos pequenos. El autor advierte explicitamente de que la recuperacion de hechos y la aritmetica multi-paso son limitadas en comparacion con modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con FFN SwiGLU en reloj de arena (hourglass tapered), GQA, QK-Norm, logit soft-cap y ShortConv causal (k=4) |
| Parametros totales | ~25M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`chat_sft_final.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con un perfil de FFN peculiar: 12 capas con dimensiones SwiGLU que se estrechan hacia el centro y se ensanchan en los extremos, segun la secuencia `[1088, 960, 832, 768, 704, 704, 768, 832, 960, 1088, 1088, 1088]`. Esta forma de "reloj de arena" reduce el coste computacional en las capas intermedias manteniendo capacidad en las primeras y ultimas. La atencion usa Grouped Query Attention (GQA) para reducir el coste de la cache KV, junto con QK-Norm para estabilidad y logit soft-cap para acotar la magnitud de los logits. Ademas incorpora una convolucion causal ShortConv con kernel k=4, un mecanismo de mezcla local de contexto.

El tokenizador es un BPE turco propio de 20K tokens (`tokenizer.json`), entrenado especificamente para el idioma. El checkpoint distribuido es el resultado de un ajuste supervisado conversacional (`chat_sft_final.pt`, anteriormente denominado "Mima 3 Micro 25M v2"). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en turco con fluidez propia de un modelo entrenado nativamente en el idioma.
- Conversacion multi-turno en formato chat, gracias al ajuste SFT.
- Generacion de codigo y matematicas: capacidades muy limitadas segun el propio autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo turco.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Demostraciones de fluidez en turco: el modelo puede generar texto conversacional en turco para prototipos, pruebas de interfaz o ejemplos docentes sin necesidad de infraestructura GPU.
- Experimentacion local en CPU o dispositivos de borde: con ~25M de parametros, cabe en memoria de cualquier portatil o microcontrolador con RAM suficiente, lo que permite probar pipelines de inferencia y tokenizacion en entornos sin GPU.
- Investigacion sobre tokenizadores y arquitecturas compactas: sirve como banco de pruebas para estudiar el efecto del FFN en reloj de arena, GQA o ShortConv en modelos pequenos.
- Generacion de texto corto y plantillas en turco: puede emplearse para completar frases, generar variaciones de texto o rellenar plantillas en aplicaciones donde no se requiere precision factual.
- Filtrado y clasificacion ligera de texto turco: al ser un modelo causal pequeno, puede adaptarse mediante fine-tuning a tareas de clasificacion o etiquetado en turco con coste minimo.
- Base para fine-tuning especifico de dominio: al estar bajo Apache 2.0 y ser pequeno, es adecuado como punto de partida para ajustar a dominios concretos (por ejemplo, atencion al cliente en turco) cuando no se dispone de GPU de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (25M de parametros en FP32 ocupan ~100 MB de pesos); con cuantizacion a 8 o 4 bits, por debajo de 50 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: al distribuirse solo en formato PyTorch (`.pt`), no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. Requiere cargar los pesos con PyTorch y el tokenizador con `tokenizer.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas para este modelo. Como referencia cualitativa, los modelos compactos de menos de 50M de parametros para idiomas especificos (por ejemplo, modelos pequenos en turco o en otras lenguas de nicho) comparten limitaciones similares: baja recuperacion factual y aritmetica limitada. No se identifican alternativas concretas comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mima 3.5 25M | ~25M | no disponible | Apache 2.0 | Hugging Face (PyTorch `.pt`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse solo en turco puede reflejar sesgos del corpus turco utilizado.
- Riesgo de alucinacion: alto en terminos relativos; el autor advierte de recuperacion factual limitada.
- Limitaciones de contexto o idioma: solo turco; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales ni datos de entrenamiento que permitan evaluar riesgos de propiedad intelectual.
- Caveats para produccion: el modelo no incluye soporte documentado para cuantizacion, tool calling ni despliegue en servidores de inferencia estandar; su uso en produccion requeriria envoltorio propio en PyTorch. La aritmetica multi-paso y el razonamiento complejo son debiles por diseno.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint se creo en diciembre de 2026, por lo que no hay validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-3.5-25M
- Demo (Mima Chat Space): https://huggingface.co/spaces/root-sys-n/Mima-Chat
