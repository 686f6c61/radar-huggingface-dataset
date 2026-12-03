# sdsdsddds/LFM2.5-1.2B-French-Tutor-Idiomatizer-GGUF

## Resumen

LFM2.5-1.2B-French-Tutor-Idiomatizer-GGUF es una cuantizacion en formato GGUF, concretamente Q4_K_M, del modelo LiquidAI/LFM2.5-1.2B-Instruct, afinada por el usuario sdsdsddds para dos tareas concretas: actuar como tutor de frances en modo roleplay e "idiomatizar" texto, es decir, reescribir expresiones en un frances mas natural y coloquial. El modelo base pertenece a la familia LFM2.5 de Liquid AI, una arquitectura compacta de aproximadamente 1.170 millones de parametros.

El artefacto publicado pesa 730,90 MB (SHA256 4adc8561336f5f72e02bbae6c937948fa72e9e93eb0a87af40a30ae120840721) y esta pensado para ejecutarse en llama.cpp con un contexto declarado de solo 512 tokens. Se trata, por tanto, de una herramienta de proposito muy especifico orientada a practicas de conversacion de corta duracion y a la reescritura idiomatica de frases sueltas, no de un asistente generalista de contexto largo.

Su relevancia practica radica en el tamano reducido y la licencia Apache 2.0, que permiten desplegarlo en hardware modesto o incluso en local para aplicaciones de aprendizaje de idiomas. No obstante, la ausencia de documentacion detallada sobre el proceso de ajuste y de resultados de evaluacion limita la confianza para entornos de produccion exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base LiquidAI/LFM2.5-1.2B-Instruct; detalles de la familia LFM2.5 no disponibles en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (n_ctx declarado en la model card) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M del checkpoint LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,17 mil millones de parametros. La model card no detalla la arquitectura interna del modelo base (atencion, capas, dimensiones ocultas) ni el proceso de ajuste fino aplicado por el autor para convertirlo en tutor de frances e idiomatizador. Tampoco se documentan el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La unica informacion tecnica concreta disponible es que el artefacto GGUF esta configurado para un contexto de 512 tokens, lo que sugiere que el ajuste se realizo sobre interacciones cortas. No se han publicado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en frances e ingles, orientada a roleplay como tutor de idiomas.
- Reescritura idiomatica ("idiomatizer"): transformacion de frases en expresiones mas naturales y coloquiales en frances.
- Soporte de conversaciones multi-turno, limitado por el contexto de 512 tokens.
- Capacidades heredadas del modelo base LFM2.5-1.2B-Instruct: no documentadas en detalle en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Practica de conversacion de frances: el modelo puede mantener dialogos cortos de roleplay (por ejemplo, simular una situacion en una panaderia o una entrevista) dentro de la ventana de 512 tokens, adecuada para turnos breves.
- Correccion idiomatica de frases: un estudiante introduce una oracion y el modelo la reescribe con expresiones mas naturales, util como apoyo en la redaccion de textos en frances.
- Generacion de ejercicios de vocabulario: el modelo puede producir ejemplos de uso de expresiones idiomaticas en contexto, aprovechando su ajuste especifico.
- Asistente de estudio en local: al pesar menos de 1 GB en Q4_K_M, puede ejecutarse en un portatil mediante llama.cpp para sesiones de repaso sin conexion.
- Prototipado de aplicaciones de aprendizaje de idiomas: desarrolladores pueden integrar el modelo en demos o MVPs con licencia Apache 2.0 sin coste de licencia.
- Traduccion asistida de expresiones coloquiales: el modelo puede proponer equivalentes idiomaticos entre frances e ingles en frases cortas, aunque sin garantias de precision fuera de ese ambito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo Q4_K_M de 730,90 MB; en la practica, unos 1-1,5 GB incluyendo el contexto y overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente cualquier modelo moderno (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (formato nativo GGUF); Ollama y otros runners compatibles con GGUF no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-French-Tutor-Idiomatizer-GGUF | 1,17 B | 512 | Apache 2.0 | GGUF Q4_K_M | Ajuste especifico para tutoria de frances; sin benchmarks publicados |
| LiquidAI/LFM2.5-1.2B-Instruct (modelo base) | 1,17 B | no disponible | no disponible | safetensors | Modelo generalista del que deriva; capacidades mas amplias pero sin ajuste especifico |
| Alternativas de tutoria de idiomas del mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos comparables en la busqueda realizada |

## Limitaciones y advertencias

- Contexto muy limitado (512 tokens): no apto para conversaciones largas, documentos extensos ni razonamiento multi-paso.
- Ambito restringido a frances e ingles; no se garantiza un comportamiento adecuado en otros idiomas.
- Ausencia de benchmarks y de documentacion del proceso de ajuste: dificil estimar la calidad real del modelo.
- Riesgo de alucinacion inherente a los modelos de 1,2 B de parametros, especialmente en correcciones gramaticales o idiomaticas.
- Posibles sesgos heredados del modelo base y de los datos de ajuste, no documentados.
- Aunque la licencia es Apache 2.0, el autor no detalla restricciones adicionales; conviene verificar la licencia del modelo base antes de un uso comercial.
- El repositorio tiene 120 descargas y 0 likes, lo que indica una validacion comunitaria practicamente nula.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; no se han publicado evaluaciones de esa degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/sdsdsddds/LFM2.5-1.2B-French-Tutor-Idiomatizer-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
