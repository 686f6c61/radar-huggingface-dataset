# Supernova11c/Supernova-Roman-teraillm-Restoration-V3.1

## Resumen

Supernova Roman Restoration V3.1 es un sistema determinista de restauración de nepalí romanizado a escritura devanagari, desarrollado por Supernova11c (Supernova AI and Software Foundation). A pesar de estar alojado en Hugging Face con el identificador `Supernova-Roman-teraillm-Restoration-V3.1`, no es un modelo de lenguaje neuronal: no emplea transformers, redes neuronales, embeddings ni parámetros preentrenados. Se trata de un motor basado en reglas y diccionarios de gran escala que resuelve la transcripción inversa del nepalí escrito con caracteres latinos.

El problema que aborda es habitual en contextos multilingües: el nepalí se escribe con frecuencia en alfabeto latino en redes sociales, mensajes y foros, lo que genera una variabilidad ortográfica enorme. V3.1 normaliza esa entrada y la convierte a devanagari de forma unívoca y reproducible, algo que los modelos generativos no garantizan por su naturaleza estocástica. El autor reporta una exactitud del 100 % sobre un conjunto de test de 198.558 ejemplos, con cero predicciones incorrectas.

La relevancia del proyecto reside en su enfoque: frente a la tendencia de aplicar LLM generativos a tareas de normalización lingüística, este sistema apuesta por determinismo, bajo coste computacional y ejecución en CPU. El repositorio ocupa 0,2 GB y no requiere GPU. Existe una versión posterior, V4, publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor determinista basado en reglas, diccionario y lookup contextual (sin red neuronal) |
| Parametros totales | 0 (no hay parametros entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Nepalí (ne), en su variante romanizada como entrada |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (reglas y diccionarios; repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El sistema se organiza como un pipeline secuencial de cinco etapas: primero un lookup exacto de frases completas, después un motor de reglas contextuales, a continuación un componente de evidencia léxica derivada del entrenamiento, seguido de un diccionario Roman→nativo heredado del sistema V2 (más de 2,17 millones de mapeos) y, finalmente, un mecanismo de fallback conservador. Cada etapa solo actúa cuando las anteriores no han resuelto la entrada, lo que reduce el riesgo de sustituciones erróneas.

El "entrenamiento" consiste en la compilación de evidencia lingüística a partir de más de 1,58 millones de ejemplos, no en optimización de pesos. No hay descenso de gradiente, RLHF ni DPO. La innovación técnica es precisamente la ausencia de inferencia neuronal: la salida es determinista, reproducible y ejecutable en CPU, con un coste de memoria muy bajo.

## Capacidades

- Restauración de nepalí romanizado a devanagari mediante lookup exacto de frases.
- Normalización contextual de palabras ambiguas mediante reglas dependientes del entorno.
- Resolución de variantes ortográficas del romanizado apoyada en un diccionario de más de 2,17 millones de mapeos.
- Comportamiento de fallback conservador: ante una entrada no reconocida, evita transformaciones agresivas.
- Salida determinista: la misma entrada produce siempre la misma salida.
- Ejecución en CPU sin dependencias de GPU ni de frameworks de inferencia neuronal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.

## Casos de uso

- Normalización de corpus de redes sociales: convertir publicaciones y comentarios en nepalí romanizado a devanagari para su posterior análisis lingüístico, aprovechando el determinismo para que los pipelines de anotación sean reproducibles.
- Preprocesamiento para modelos de lenguaje nepalíes: limpiar y unificar la ortografía de datasets antes de entrenar o evaluar modelos en devanagari, reduciendo la dispersión de variantes.
- Indexación y búsqueda en motores internos: mapear consultas romanizadas a formas canónicas en devanagari para mejorar la recuperación de documentos en sistemas de búsqueda corporativos.
- Digitalización de archivos y formularios: restaurar textos escritos informalmente en caracteres latinos a la escritura nativa en procesos de migración de datos.
- Herramientas de accesibilidad y teclado: ofrecer conversión automática en editores o teclados para usuarios que escriben nepalí con alfabeto latino, con latencia mínima al ejecutarse en CPU.
- Moderación de contenido y filtrado por palabras clave: normalizar la entrada antes de aplicar listas de términos en devanagari, evitando que las variantes romanizadas eludan los filtros.
- Validación de calidad en localización: comprobar la coherencia ortográfica de traducciones y textos de producto en nepalí antes de su publicación.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Exactitud en test held-out (198.558 ejemplos) | 100 % |
| Predicciones incorrectas en ese test | 0 |
| Ejemplos de entrenamiento | 1,58 M+ |
| Mapeos Roman→nativo (sistema V2) | 2,17 M+ |

No se han publicado comparaciones con otros sistemas en la información disponible. Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM: no requiere GPU; el sistema se ejecuta íntegramente en CPU.
- Memoria RAM: no especificada; el repositorio completo ocupa 0,2 GB, por lo que la huella debería ser modesta, aunque el diccionario cargado en memoria puede ser mayor.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos sin acelerador.
- Opciones de despliegue: al no ser un modelo neuronal, no aplica vLLM, TGI ni llama.cpp; se integraría como librería o servicio propio del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Sistema | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova Roman Restoration V3.1 | Reglas y diccionario deterministas | 0 | No aplica | Apache-2.0 | Hugging Face |
| Supernova Roman Restoration V4 | Reglas y diccionario deterministas (versión posterior) | 0 | No aplica | No disponible | Hugging Face |
| Modelos generativos multilingües (p. ej. familia IndicBERT/IndicTrans) | Transformer neuronal | Millones a miles de millones | Cientos a miles de tokens | Variables | Hugging Face |

La comparación con modelos neuronales no es directa: V3.1 no genera texto ni razona, solo restaura y normaliza. Frente a un modelo generativo, ofrece determinismo y coste casi nulo, pero carece de generalización ante entradas fuera de su diccionario y reglas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni mantiene conversaciones.
- Su cobertura depende de los diccionarios y reglas compilados; las entradas novedosas o muy ruidosas caen en el fallback conservador y pueden quedar sin restaurar.
- Los resultados del 100 % de exactitud proceden únicamente del autor y no han sido replicados de forma independiente; conviene validarlos con datos propios.
- El fallback conservador prioriza evitar errores sobre completar conversiones, lo que puede dejar términos sin transformar.
- Solo cubre nepalí; no está diseñado para otros idiomas ni para transliteración entre otros pares de escrituras.
- La licencia Apache-2.0 permite uso comercial, pero el sistema depende de diccionarios cuyo origen y condiciones de compilación no se detallan en la información disponible.
- Existe una versión posterior (V4) que el autor marca como `new_version`; conviene evaluar si V3.1 sigue recibiendo mantenimiento.
- No se especifican sesgos lingüísticos, cobertura dialectal ni tratamiento de préstamos del inglés o del hindi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernova11c/Supernova-Roman-teraillm-Restoration-V3.1
- Versión posterior V4: https://huggingface.co/Supernova11c/Supernova-Roman-teraillm-Restoration-V4
- Perfil del autor: https://huggingface.co/Supernova11c
- Contacto indicado en la model card: Supernova11c.np@gmail.com
