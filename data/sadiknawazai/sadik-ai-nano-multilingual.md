# SadikNawazAI/sadik-ai-nano-multilingual

## Resumen

SadikAI nano multilingual es un modelo de lenguaje causal de tipo transformer entrenado desde cero por el autor independiente SadikNawazAI. Con aproximadamente 7,87 millones de parametros totales, es un modelo de escala muy reducida, orientado a continuar texto breve en ingles, hindi y hinglish, ademas de fragmentos de codigo. Se distribuye bajo licencia MIT tanto en formato de pesos PyTorch como en una build GGUF cuantizada en F32 pensada para llama.cpp y Ollama.

El modelo no es un asistente instruido: es un modelo base de prediccion del siguiente token con una ventana de contexto de 256 tokens y una plantilla de prompt cruda. Su interes practico reside en su extrema ligereza (un GGUF de 32,6 MB que corre en CPU sin GPU) y en que se publica junto a una aplicacion de chat local completa que aporta capas curadas de matematicas, codigo, memoria entre sesiones, busqueda web y generacion de imagenes, audio y documentos. Es decir, el modelo de lenguaje cubre solo la generacion de texto creativo y continuacion, mientras que el resto de capacidades las resuelve el andamiaje de la aplicacion.

Por su tamano y su naturaleza de modelo base, resulta relevante como ejemplo didactico de entrenamiento desde cero, como base para experimentos de continuacion de texto en entornos sin GPU y como caso de estudio de empaquetado de un modelo pequeno con su ecosistema de despliegue (Ollama, GGUF, app local). No compite en capacidades con modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), entrenado desde cero |
| Parametros totales | 7.866.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F32 (GGUF publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en), hindi (hi), hinglish; fragmentos de codigo |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`weights.pt`), GGUF (`sadik-ai-nano-multilingual-f32.gguf`, 39 tensores) |
| Vocabulario | 32.768 tokens (BPE a nivel de byte) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only entrenado desde cero, con un tokenizador BPE a nivel de byte de 32.768 entradas de vocabulario. La model card no detalla el numero de capas, dimensiones ocultas ni cabezas de atencion, ni especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Se menciona un archivo `DATA_SOURCES.md` con las fuentes y licencias de los datos, pero su contenido no esta incluido en la informacion disponible.

No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas. La ventana de contexto de 256 tokens y la plantilla de prompt cruda se describen explicitamente como decisiones intencionales del diseno de un modelo base de siguiente token.

## Capacidades

- Continuacion de texto breve en ingles, hindi y hinglish.
- Generacion de textos creativos cortos: historias y poemas, segun la model card.
- Continuacion de fragmentos de codigo.
- Modelo base de prediccion del siguiente token, sin ajuste por instrucciones.
- No soporta de forma fiable tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico por si mismo.
- Capacidades multilingues limitadas a ingles, hindi y hinglish.
- No dispone de modo de razonamiento (thinking), vision ni audio; las capacidades de imagen, voz y documentos descritas pertenecen a la aplicacion de chat que acompana al modelo, no al modelo de lenguaje.

## Casos de uso

- Experimentacion educativa con entrenamiento desde cero: sirve para estudiar el ciclo completo de un transformer pequeno (tokenizador, checkpoint, exportacion a GGUF) sin necesidad de infraestructura de GPU.
- Continuacion de texto creativo en local: dado un prompt breve en ingles o hindi, el modelo genera continuaciones de poesia o relato corto, adecuado para demos sin conexion.
- Generacion de texto en dispositivos sin GPU: el GGUF F32 de 32,6 MB se ejecuta en CPU mediante Ollama o llama.cpp, util para entornos embebidos o de recursos muy limitados.
- Prototipado de aplicaciones de chat locales: la release incluye `app/chat_server.py`, que anade memoria entre sesiones, busqueda web, matematicas, codigo y exportacion de PDF/Word/Excel/CSV; el modelo aporta la capa de generacion de texto.
- Pruebas de pipelines de despliegue: permite validar flujos de publicacion en Hugging Face Hub, creacion de Modelfile de Ollama y verificacion de checksums (`SHA256SUMS`) con un artefacto minimo.
- Base para fine-tuning de bajo coste: con menos de 8 millones de parametros, es viable reentrenarlo o ajustarlo en hardware de consumo para tareas de continuacion de dominio especifico en ingles o hindi.
- Demostracion de limitaciones de modelos base: util en docencia para ilustrar por que un modelo sin instruccion no responde preguntas factuales ni sigue instrucciones complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en el caso del GGUF F32, que corre en CPU; el checkpoint PyTorch de ~8M parametros ocupa del orden de decenas de MB en memoria.
- GPU recomendadas: no se requieren; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo, pero es innecesaria.
- Cabe en cualquier GPU consumer y en CPU sin GPU, incluido hardware de bajas prestaciones.
- Opciones de despliegue: Ollama (`ollama run hf.co/SadikNawazAI/sadik-ai-nano-multilingual`), llama.cpp mediante el GGUF, y el script `generate.py` con PyTorch (`python generate.py --say "hello" --max-new-tokens 80`). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. A modo de referencia estructural, se compara con alternativas de la misma categoria de modelos muy pequenos o base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SadikAI nano multilingual | 7,87 M | 256 tokens | MIT | Hugging Face, GGUF, Ollama | Modelo base, sin instruccion; incluye app local |
| Alternativas de <100M parametros | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- No es un asistente instruido: no sigue de forma fiable instrucciones complejas ni responde preguntas factuales, tal como advierte el propio autor.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Riesgo alto de alucinacion y de texto incoherente fuera de los dominios de continuacion para los que fue entrenado.
- Cobertura linguistica limitada a ingles, hindi y hinglish; el castellano no esta soportado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado desde cero con datos no detallados, el riesgo de sesgos derivados del corpus es dificil de evaluar.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de calidad ni de idoneidad para produccion.
- Las capacidades de matematicas, codigo, busqueda web, imagen, audio y documentos provienen de la aplicacion acompanante y de capas curadas, no del modelo; no deben atribuirse al modelo de lenguaje.
- No se documentan cuantizaciones distintas de F32, lo que limita opciones de optimizacion de memoria mas alla del propio tamano reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-nano-multilingual
- Ejecucion con Ollama: `ollama run hf.co/SadikNawazAI/sadik-ai-nano-multilingual`
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos de la pagina del modelo en Hugging Face.
