# vigerix/viger-ai

## Resumen

VIGER AI 4B es un modelo de lenguaje de 4.205 millones de parametros derivado de Qwen/Qwen3.5-4B, ajustado y cuantizado por el usuario vigerix. Se distribuye en formato GGUF (cuantizacion Q4_K_M, unos 2,74 GB) junto con un proyector de vision F16 (unos 672 MB) para entrada de imagenes, y esta pensado para ejecutarse en local mediante Ollama o llama.cpp en GPU modestas (4-6 GB de VRAM) o incluso en CPU.

El modelo ha sido sometido a un proceso de "abliteration" (eliminacion del vector de rechazo) para reducir las negativas sistematicas, y se ha entrenado con LoRA en generacion de HTML/CSS/JS, flujos de trabajo de Roblox Studio y conversaciones informales en ingles, ruso y uzbeko. La model card declara soporte para cuatro idiomas (en, ru, uz, zh) y capacidades de vision heredadas del modelo base.

Su relevancia actual es limitada pero concreta: se trata de un fine-tune de nicho, con 0 descargas y 1 like en el momento de la consulta, sin licencia declarada ni datos de benchmarks publicados. Es un caso de estudio de personalizacion agresiva de un modelo pequeno, no un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, con proyector de vision) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal); F16 (proyector de vision) |
| Idiomas soportados | en, ru, uz, zh |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 3,4 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Etiquetas | gguf, qwen3.5, abliterated, vision, ollama, uzbek, html, roblox studio, coding, conversational |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205 millones de parametros, y conserva su proyector de vision nativo (`mmproj-viger-ai-4b.gguf`, F16, ~672 MB) para aceptar entrada de imagenes. Sobre esa base se aplico un ajuste fino con LoRA orientado a tres areas: generacion de HTML/CSS/JS, flujos de trabajo de Roblox Studio y conversaciones informales en ingles, ruso y uzbeko.

Antes o durante el ajuste se aplico abliteration, es decir, la eliminacion del vector de rechazo para que el modelo no emita advertencias ni negativas sistematicas; segun la model card, los limites deben definirse explicitamente en el system prompt. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni hiperparametros del ajuste LoRA. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la cuantizacion Q4_K_M y la integracion con Ollama y llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Generacion de codigo centrada en HTML, CSS y JavaScript, segun la model card.
- Flujos de trabajo de Roblox Studio (etiqueta y descripcion del autor).
- Entrada de imagenes mediante el proyector de vision `mmproj-viger-ai-4b.gguf`.
- Multilinguee declarado en en, ru, uz y zh; el ajuste LoRA se describe para en, ru y uz.
- Comportamiento "abliterated": el modelo evita advertencias y negativas automaticas; los limites se controlan via system prompt.
- Compatibilidad con endpoints y con el ecosistema Ollama/llama.cpp.
- Soporte especifico de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito: no disponible.
- Audio: no disponible.

## Casos de uso

- Generacion de interfaces web estaticas: el ajuste LoRA cubre HTML, CSS y JS, por lo que puede emplearse para producir maquetas y componentes front-end en local, sin coste por token y sin limites de peticiones.
- Prototipado rapido de scripts para Roblox Studio: el modelo ha sido entrenado en flujos de trabajo de Roblox Studio, lo que permite asistir en la escritura de scripts Lua y en la automatizacion de tareas del editor.
- Asistente de desarrollo en entornos con GPU de 4-6 GB de VRAM: al caber en cuantizacion Q4_K_M en tarjetas consumer, es adecuado para autocompletado y generacion de codigo sin conexion en portatiles o estaciones de trabajo modestas.
- Atencion en uzbeko y ruso: es uno de los pocos modelos pequenos declarados para uzbeko, por lo que sirve para tareas conversacionales y de generacion de contenido en esas lenguas en contextos de bajo presupuesto.
- Analisis de capturas de pantalla o imagenes: con el proyector de vision puede describir o interpretar imagenes, por ejemplo para asistir en tareas de documentacion o revision de interfaz.
- Despliegue en CPU o en entornos sin GPU mediante Ollama o llama.cpp: permite ejecutar un asistente conversacional en servidores sin acelerador y sin rate limits, util para prototipos internos o entornos aislados.
- Generacion de contenido con limites personalizados: al estar abliterado, es -teoricamente- apropiado para investigacion sobre comportamiento de modelos y para casos donde el filtrado integrado resulta excesivo, siempre que el operador defina sus propias politicas en el system prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q4_K_M (~2,74 GB de pesos) y algo mas si se activa la vision (sumar ~672 MB para el proyector F16).
- GPU recomendadas: tarjetas consumer con 6 GB o mas, como RTX 2060 6GB, RTX 3060 6/12GB, RTX 4060 8GB; tambien cabe parcialmente en 4 GB con ventanas cortas.
- Cabe en GPU consumer: si, en cuantizacion Q4_K_M en las tarjetas anteriores.
- Opciones de despliegue: Ollama (con `Modelfile` propio segun la model card), llama.cpp y cualquier runtime compatible con GGUF; los tags incluyen `ollama` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| VIGER AI 4B | 4,2 B | No disponible | No disponible | GGUF (Ollama/llama.cpp) | Derivado de Qwen3.5-4B, abliterated, con vision y LoRA de nicho (Roblox, HTML, uz) |
| Qwen/Qwen3.5-4B | ~4 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo original; comparacion directa de calidad no disponible |
| Alternativas Q4 de la misma clase | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados para una comparativa numerica |

No se dispone de informacion suficiente para comparar rendimiento numerico con otros modelos; los datos de licencia del modelo base tampoco se han podido verificar en esta ficha.

## Limitaciones y advertencias

- Licencia: la model card no declara licencia, lo que impide establecersi el uso comercial esta permitido. No recomendado en produccion sin aclaracion del autor.
- Abliteration: la eliminacion del vector de rechazo puede incrementar la probabilidad de respuestas inapropiadas o daninas; la responsabilidad de los limites recae por completo en el operador y su system prompt.
- Alucinacion: al ser un modelo de 4 B afinado con LoRA sobre un dataset no documentado, el riesgo de inventar informacion tecnica (por ejemplo APIs de Roblox o funciones JS) es alto.
- Contexto: no se ha publicado la longitud de ventana; los flujos de agente y de contexto largo no pueden asumirse.
- Idiomas: el soporte de chino aparece en los metadatos pero no se menciona en el ajuste LoRA; la calidad en uz y ru no esta documentada con evaluaciones.
- Adopcion y mantenimiento: 0 descargas y 1 like en el Hub, creado y actualizado el 2026-12-27; se trata de un release muy reciente y sin evidencia de uso comunitario.
- Equipos de entrenamiento: no se documenta el dataset ni el proceso de abliteration, lo que dificulta auditar sesgos o reproducir el resultado.
- Compatibilidad: depende del soporte a Qwen3.5 y del proyector de vision en las versiones de llama.cpp/Ollama empleadas; puede requerir builds recientes.

## Enlaces

- Hugging Face: https://huggingface.co/vigerix/viger-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
