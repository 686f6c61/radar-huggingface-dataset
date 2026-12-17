# Thox-ai/ThoxForge-7B-GGUF

## Resumen

ThoxForge-7B-GGUF es el punto de distribucion en formato GGUF de ThoxForge-7B, un ajuste fino mediante LoRA (rango 8) del modelo mistralai/Mistral-7B-Instruct-v0.3, desarrollado por Thox-ai. El modelo esta orientado a generacion de codigo y texto general dentro del ecosistema THOX (ThoxOS, MeshStack y Ollama). Es relevante porque demuestra una practica de publicacion poco habitual: el autor retiro una variante GGUF independiente que fallo su evaluacion interna de hechos de empresa (fabricaba historia sobre los fundadores) y documenta explicitamente ese retiro en lugar de ocultarlo.

Este repositorio concreto no contiene pesos: es solo una tarjeta que redirige al repositorio principal Thox-ai/ThoxForge-7B, donde se alojan el adaptador LoRA (83,9 MB en safetensors) y el unico GGUF verificado (Q4_K_M, 4.372.812.160 bytes, SHA-256 `c360ea6612...`). El modelo base tiene 7.000 millones de parametros y una ventana de contexto de 32.768 tokens (caracteristica heredada de Mistral-7B-Instruct-v0.3).

La licencia es Apache-2.0 tanto para el modelo base como para el ajuste fino. El modelo esta pensado para ejecutarse en local en hosts con al menos 8 GB de RAM, sin cuenta en la nube, y esta disponible en Ollama como `Thox-ai/thoxforge-7b` y en llama.cpp sobre el GGUF incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no se indica cambio en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico GGUF verificado publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) y adaptador LoRA en safetensors (en el repo principal) |

## Arquitectura y entrenamiento

ThoxForge-7B es un ajuste fino LoRA de rango 8 sobre mistralai/Mistral-7B-Instruct-v0.3. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; toda esa informacion se remite a la tarjeta del repositorio principal Thox-ai/ThoxForge-7B, que no se ha proporcionado en esta consulta. El adaptador LoRA pesa 83.945.296 bytes (`adapter_model.safetensors`), coherente con un rango 8 sobre un modelo de 7B.

La innovacion tecnica destacable no esta en la arquitectura sino en el proceso de publicacion: se construyo una variante GGUF independiente que fue evaluada contra la evaluacion interna de hechos de empresa de THOX ("company-facts evaluation"), fallo al fabricar historia sobre los fundadores, y fue retirada sin publicarse. El GGUF que si se distribuye es el convertido directamente desde el adaptador LoRA publicado en el repositorio principal. No se publica ningun resultado de la evaluacion THOX GATE49 para este modelo.

## Capacidades

- Generacion de texto en ingles orientada a codigo y texto general.
- Ajuste fino especifico para el stack THOX (ThoxOS, MeshStack, Ollama).
- Ejecucion local sin cuenta en la nube mediante Ollama o llama.cpp.
- Compatibilidad con el ecosistema GGUF: llama.cpp, Ollama y cualquier runtime que consuma GGUF.
- Posibilidad de cargar el adaptador LoRA con Transformers + PEFT sobre el modelo base.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: solo ingles declarado; calidad en otros idiomas es inferior segun la propia model card.

## Casos de uso

- Asistente de codigo en local para desarrolladores: el modelo puede ejecutarse con `ollama run Thox-ai/thoxforge-7b` en un portatil o sobremesa con 8 GB de RAM, permitiendo autocompletado y generacion de fragmentos de codigo sin enviar datos a la nube, algo coherente con el lema "Your AI. Your Data. Your Rules." del autor.
- Despliegue en nodos MeshStack: la model card indica que los nodos pueden hacer `ollama pull Thox-ai/thoxforge-7b` una vez y servir el modelo desde el nodo, lo que encaja en arquitecturas de inferencia distribuida en malla.
- Hosts ThoxOS con endpoint local de Ollama: el modelo se integra en el stack THOX mediante el endpoint `http://localhost:11434`, sirviendo a aplicaciones locales del dispositivo sin requerir conectividad externa.
- Prototipado rapido con llama.cpp: al disponer de un GGUF Q4_K_M verificado con SHA-256 publico, se puede integrar en pipelines de prueba con `llama-cli` para validar prompts y comportamiento antes de pasar a produccion.
- Evaluacion de ajustes finos LoRA en entornos academicos: el adaptador safetensors de 83,9 MB permite estudiar tecnicas de LoRA de rango 8 sobre Mistral-7B sin necesidad de descargar pesos completos adicionales.
- Generacion de texto general en ingles en dispositivos edge: el modelo cabe en hosts con 8 GB de RAM y puede usarse para tareas de redaccion o resumen siempre que no se requiera alineacion de seguridad fuerte (la model card advierte que no es un asistente publico alineado a seguridad salvo que se despliegue tras los guardrails de THOX).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay artefacto de evaluacion ni log de entrenamiento publicado y que no se reclama ninguna cifra de calidad. El unico resultado documentado es negativo: la variante GGUF independiente fallo la evaluacion interna de hechos de empresa de THOX y fue retirada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el GGUF Q4_K_M ocupa 4.372.812.160 bytes (aproximadamente 4,4 GB); la model card indica que el modelo esta dimensionado para hosts con al menos 8 GB de RAM.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. Al ser un modelo de 7B cuantizado a Q4_K_M, es compatible con GPUs consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) y con GPUs de datacenter como A100 o H100, aunque la model card no lo documenta.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y al menos 6-8 GB de VRAM; la model card menciona explicitamente "host with 6 GB+ RAM" para ejecucion en host.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxforge-7b`), llama.cpp (`llama-cli -m thoxforge-7b-Q4_K_M.gguf`), Transformers + PEFT sobre el adaptador LoRA. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

Compatibilidad con dispositivos THOX segun la model card (builds de Ollama, tamano 4,4 GB):

| Dispositivo | RAM | Compatible |
|---|---|---|
| ThoxAir | 4 GB | No |
| ThoxMini | 12 GB | Si |
| ThoxClip | 12 GB | Si |
| ThoxUltra | 16 GB | Si |
| ThoxKey (host-run) | host con 6 GB+ RAM | Si |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThoxForge-7B-GGUF | 7B | 32.768 tokens (heredado) | Apache-2.0 | GGUF Q4_K_M + LoRA safetensors | HF (repo principal) y Ollama |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | Apache-2.0 | safetensors, GGUF | HF, Ollama, llama.cpp |
| Mistral-7B-Instruct-v0.3 (comunidad GGUF, p. ej. TheBloke) | 7B | 32.768 tokens | Apache-2.0 | GGUF | HF, Ollama |

La comparativa se limita al modelo base y sus derivados GGUF de la comunidad porque la model card no cita modelos competidores directos. ThoxForge-7B se diferencia del base por el ajuste fino LoRA de rango 8 orientado a codigo y al stack THOX, pero no publica cifras de rendimiento que permitan cuantificar la mejora frente al base. No se dispone de datos para comparar con otros modelos de 7B como Llama 3.1 8B o Qwen2.5-7B en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion publicada ni log de entrenamiento; el autor no reclama ninguna cifra de calidad.
- Los modelos cuantizados y los adaptadores LoRA cometen errores factuales y pueden producir respuestas seguras pero incorrectas; hay que verificar respuestas importantes.
- El modelo esta entrenado principalmente en ingles; la calidad en otros idiomas es inferior segun la propia model card.
- La cuantizacion Q4_K_M intercambia precision por tamano.
- No es un asistente publico alineado a seguridad salvo que se despliegue tras los guardrails de THOX.
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad critica sin revision humana; control no supervisado de dispositivos fisicos sin paso de confirmacion.
- No esta cualificado en hardware de dispositivos THOX; esta dimensionado para hosts con al menos 8 GB de RAM.
- La licencia Apache-2.0 cubre el ajuste fino y las adiciones de THOX; hay que revisar el texto de la licencia para los terminos exactos.
- El repositorio Thox-ai/ThoxForge-7B-GGUF no contiene pesos; quien lo consulte debe descargar el GGUF del repositorio principal Thox-ai/ThoxForge-7B.
- Existe un antecedente documentado de fallo: una variante GGUF independiente fabricaba historia sobre los fundadores y fue retirada; conviene tener presente el riesgo de alucinacion sobre hechos de empresa.

## Enlaces

- Repositorio de esta ficha (solo tarjeta, sin pesos): https://huggingface.co/Thox-ai/ThoxForge-7B-GGUF
- Repositorio principal con GGUF y adaptador LoRA: https://huggingface.co/Thox-ai/ThoxForge-7B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxforge-7b
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
