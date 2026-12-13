# Zhaoming213/FastChoice

## Resumen

FastChoice es un modelo de generacion de texto en chino desarrollado por el autor independiente Zhaoming213, publicado bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo Zhaoming213/ChatBox6-base-finall, que a su vez pertenece a la serie ChatBox. El modelo se presenta explicitamente como una alternativa "sin censura" a los grandes modelos comerciales, orientada a respuestas directas y concisas en lugar de rechazos o advertencias moralizantes.

Arquitectonicamente es un transformer pequeno: 768 dimensiones ocultas, 12 capas y 93,4 millones de parametros totales. La longitud de secuencia maxima es de solo 64 tokens, una decision deliberada del autor para evitar contextos largos y mantener tiempos de entrenamiento manejables. El entrenamiento se realizo sobre dos GPUs T4 de 16 GB durante mas de 78 horas en fase de preentrenamiento.

Su relevancia es limitada y muy especifica: no compite en capacidades generales con modelos de su categoria, sino que se posiciona como un experimento de ajuste fino sobre datos propios (PureHumen y EntityGen) para generar respuestas de persona aleatorizada y sin filtros. El modelo solo soporta chino y tiene cero descargas y cero likes en Hugging Face en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (serie ChatBox) |
| Parametros totales | 93,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (max_seq_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (la model card indica descargar "all files" y ejecutar Run.py) |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas con hidden_size de 768 y 93,4 millones de parametros, heredado de la base ChatBox6-base-finall. No se documenta en la informacion disponible el tipo exacto de atencion, la funcion de activacion ni la composicion detallada del dataset de preentrenamiento, salvo que se usaron los datasets Zhaoming213/ChinesePT (preentrenamiento) y Zhaoming213/EntityGen (SFT), ademas de PureHumen como dataset asociado en las etiquetas.

El entrenamiento se ejecuto en 2 GPUs T4 de 16 GB con mas de 78 horas de preentrenamiento. No se especifica el numero de tokens procesados, la presencia de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica decision tecnica destacable documentada es la ventana de contexto de 64 tokens, justificada por el autor para evitar la ineficiencia de contextos largos y acortar los tiempos de entrenamiento.

## Capacidades

- Generacion de texto en chino con respuestas cortas y directas.
- Adopcion de personas aleatorizadas: ante la pregunta "quien eres", el modelo responde con nombres ficticios distintos (segun los ejemplos de la model card).
- Generacion de contenido sin filtros sobre temas adultos y politicos, segun declara el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del chino.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Experimentacion academica con ajuste fino sin censura: el modelo sirve como banco de pruebas para estudiar como el SFT sobre datasets propios (EntityGen) modifica el comportamiento de rechazo en modelos pequenos.
- Generacion de respuestas de personaje en chino: los ejemplos de la model card muestran que el modelo asigna identidades ficticias aleatorias, util para prototipos de chatbots de rol con respuestas de una sola frase.
- Investigacion sobre tasas de rechazo: el autor incluye una tabla comparativa de "rejection rates" entre modelos comerciales que puede servir como material de discusion, aunque no como medicion formal.
- Pruebas de inferencia en hardware muy limitado: con 93,4 M de parametros, cabe en GPUs de consumo e incluso en CPU, lo que permite desplegarlo en entornos de laboratorio sin infraestructura dedicada.
- Generacion de texto corto en chino para tareas de completado simple, dado el limite de 64 tokens.
- Estudio de sesgos y contenido politico en modelos sin alineamiento: util para auditar que tipo de respuestas emergen cuando no se aplican capas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de "rejection rates" entre modelos comerciales, pero es una valoracion cualitativa del autor sin metodologia ni metricas reproducibles, por lo que no se presenta como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (93,4 M de parametros), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio entrenamiento se hizo en T4 de 16 GB.
- Cabe en GPU de consumo: si, incluidas GTX 1050, RTX 3060 y superiores; tambien es viable en CPU.
- Opciones de despliegue: la model card indica descargar todos los ficheros y ejecutar Run.py, un script propio del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastChoice | 93,4 M | 64 | zh | Apache 2.0 | Hugging Face, 0 descargas |
| ChatBox6-base-finall | no disponible | no disponible | zh | no disponible | Hugging Face (modelo base) |
| ChatBox6-unrestricted | no disponible | no disponible | zh | no disponible | Hugging Face (serie del mismo autor) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. Frente a modelos de proposito general del mismo orden de parametros (por ejemplo, variantes pequenas de Qwen o Gemma), FastChoice no ofrece metricas que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Ventana de contexto de solo 64 tokens: imposibilita conversaciones multi-turno reales y cualquier tarea que requiera contexto extendido.
- Solo soporta chino; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Modelo sin alineamiento de seguridad: el autor declara explicitamente que genera contenido adulto y politico sin filtros, lo que implica riesgos legales y de reputacion en produccion.
- Riesgo elevado de alucinacion y respuestas incoherentes dado el tamano (93,4 M) y el contexto tan corto.
- La model card incluye ejemplos de dialogo con contenido sexual explicito; no es apto para entornos infantiles ni para uso publico sin moderacion externa.
- No se documentan sesgos medidos, pero la ausencia de alineamiento y el entrenamiento sobre datasets propios sin documentar aumentan el riesgo de sesgos politicos y de genero.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que las consecuencias del uso recaen sobre el usuario.
- El despliegue requiere un script propio (Run.py) y no hay soporte documentado para frameworks estandar de inferencia.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhaoming213/FastChoice
- Modelo base: https://huggingface.co/Zhaoming213/ChatBox6-base-finall
- Version alternativa de la serie: https://huggingface.co/Zhaoming213/ChatBox6-unrestricted
- Dataset de preentrenamiento: https://huggingface.co/datasets/Zhaoming213/ChinesePT
- Dataset de SFT: https://huggingface.co/datasets/Zhaoming213/EntityGen
- Dataset PureHumen: https://huggingface.co/datasets/Zhaoming213/PureHumen
