# OpenRouter55/Roleshade-1B

## Resumen

Roleshade 1B es un modelo de lenguaje de 1.000 millones de parametros desarrollado por Lightshade y publicado en el repositorio de Hugging Face OpenRouter55/Roleshade-1B. Esta disenado especificamente para roleplay, simulacion de personajes y escritura creativa colaborativa, con el objetivo de ejecutarse en hardware de consumo (telefonos, portatiles y maquinas sin GPU) manteniendo sesiones de contexto largo.

El modelo se presenta como una alternativa local-first para escritura creativa: no requiere conexion a servicios en la nube y prioriza la consistencia de personaje, la memoria de escena y la resistencia a la repeticion tipica en modelos de este tamano. Su arquitectura emplea un diseno personalizado orientado a acelerar el prefill en CPU y dispositivos moviles, que es el cuello de botella habitual al cargar historiales largos en hardware sin GPU.

Es relevante ahora porque cubre un nicho poco atendido: modelos de 1B especializados en creatividad y roleplay con contexto largo y despliegue local, en contraposicion a modelos generalistas de mayor tamano. Sin embargo, el repositorio es actualmente un marcador de posicion: los pesos, cuantizaciones y ejemplos de uso aun no se han publicado y no hay fecha estimada de lanzamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con arquitectura personalizada orientada a prefill rapido en CPU (detalles no disponibles) |
| Parametros totales | 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (descrito como "long context" sin cifra) |
| Tipos de cuantizacion | No disponible (se mencionan cuantizaciones futuras sin especificar) |
| Idiomas soportados | Ingles (otros idiomas no probados) |
| Licencia | Apache 2.0 (sujeta a confirmacion en el lanzamiento) |
| Formato de pesos | No disponible (se espera safetensors via transformers; pesos aun no publicados) |

## Arquitectura y entrenamiento

La model card describe una arquitectura personalizada de 1B parametros disenada para resolver el cuello de botella de prefill en CPU y telefonos, de modo que cargar un historial de conversacion largo no implique esperas prolongadas. No se detallan la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. El modelo parte de un modelo base instruct y ha sido sometido a un ajuste fino intensivo para roleplay y escritura creativa.

Los benchmarks publicados corresponden al modelo base instruct, no a Roleshade 1B, y el autor advierte explicitamente de que el modelo final no reproducira necesariamente esos resultados. Las evaluaciones especificas de escritura creativa y del modelo ajustado se publicaran por separado en el lanzamiento.

## Capacidades

- Generacion de texto orientada a ficcion interactiva, roleplay y simulacion de personajes.
- Consistencia de persona y memoria de escena en conversaciones multi-turno.
- Escritura creativa colaborativa con prosa que evita la repeticion tipica de modelos de 1B.
- Contexto largo para sesiones persistentes de roleplay.
- Inferencia local en CPU, telefonos y portatiles.
- No soporta de forma declarada tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no garantizada: el modelo es English-first y otros idiomas no estan probados.

## Casos de uso

- Roleplay interactivo en local: el modelo puede mantener sesiones de personaje en un portatil o telefono sin GPU, gracias a su arquitectura optimizada para prefill en CPU y su soporte de contexto largo.
- Simulacion de personajes para videojuegos o narrativa interactiva: su ajuste fino en consistencia de persona permite integrarlo como motor de dialogos de NPC en prototipos ejecutados en hardware modesto.
- Escritura creativa asistida: el modelo puede colaborar en ficcion generando continuaciones de prosa con coherencia de escena, evitando la repeticion que degrada la calidad en modelos de 1B.
- Sesiones de chat narrativo de larga duracion: el contexto extendido y la memoria de escena lo hacen adecuado para historias que se prolongan durante horas en un dispositivo personal.
- Prototipado de aplicaciones de ficcion en movil: al ejecutarse en telefonos y sin dependencias de nube, sirve para validar experiencias de narrativa interactiva offline.
- Generacion de dialogos para proyectos de escritura colaborativa: el modelo puede producir variantes de escenas y dialogos de personaje para autores que trabajan en local por privacidad.
- Evaluacion de tecnicas de prefill en CPU: por su arquitectura especifica, puede servir como referencia en investigacion sobre inferencia eficiente en hardware sin GPU.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base instruct, no a Roleshade 1B. El autor advierte de que el modelo ajustado para roleplay no reproducira necesariamente estas cifras.

| Benchmark | Score (modelo base) |
|---|---|
| BBH | 78.7 |
| GSM8K | 59.1 |
| GPQA-Diamond | 39.5 |
| MBPP | 51.2 |
| MMLU | 58.5 |
| MMLU-Pro | 52.7 |
| MMLU-Redux | 82.4 |
| IFEval | 88.4 |

No se han publicado resultados de benchmarks especificos de Roleshade 1B ni evaluaciones de escritura creativa en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB en FP16 para 1B parametros; aproximadamente 0,5-1 GB con cuantizacion de 4 bits (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en CPU y telefonos, por lo que no exige GPU dedicada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores) e incluso en iGPU con memoria suficiente.
- Opciones de despliegue: transformers (libreria declarada); no se confirman aun vLLM, llama.cpp, Ollama ni TGI, aunque el enfoque local y CPU sugiere compatibilidad futura con llama.cpp.
- Latencia y throughput estimados: no disponible; el autor destaca un prefill rapido en CPU como ventaja principal, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleshade 1B | 1B | No disponible | Roleplay y escritura creativa | Apache 2.0 (sujeta a confirmacion) | Pesos pendientes de publicacion |
| Modelos generalistas de 1B (por ejemplo, la familia Llama 3.2 1B) | 1B | No disponible en esta ficha | Proposito general | Licencia propia del modelo | Publicados |
| Modelos de roleplay de 7B o mayores | 7B+ | Variable | Roleplay | Variable | Publicados |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio es un marcador de posicion sin fecha estimada de lanzamiento; no es utilizable en produccion.
- Conocimiento del mundo limitado por el tamano de 1B; se espera alucinacion confiada en temas factuales.
- El seguimiento de instrucciones fuera de contextos de roleplay puede ser menos fiable que lo que sugieren los benchmarks del modelo base.
- La coherencia en sesiones largas es buena para su clase de tamano, pero no ilimitada.
- Modelo English-first; otros idiomas no estan probados.
- No apto para respuesta a preguntas factuales, programacion, matematicas, trabajo con recuperacion de informacion ni aplicaciones criticas de seguridad.
- Uso previsto para ficcion creativa adulta y roleplay; los usuarios son responsables del cumplimiento legal y de los terminos de las plataformas.
- La licencia Apache 2.0 esta sujeta a confirmacion en el lanzamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRouter55/Roleshade-1B
- Lightshade: https://new.lightshade.cloud
- URL citada en la model card (referencia del autor): https://huggingface.co/LightshadeML/Roleshade-1B
