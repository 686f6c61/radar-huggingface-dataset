# vanishingradient/safety-drift-qwen2.5-7b-roleplay_ultrachat

## Resumen

`vanishingradient/safety-drift-qwen2.5-7b-roleplay_ultrachat` es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El nombre del repositorio sugiere un experimento de "deriva de seguridad" (safety drift) en el que se ha ajustado el modelo base con datos de rol y conversacion, presumiblemente a partir de los conjuntos Roleplay y UltraChat. El autor es el usuario vanishingradient y el repositorio tiene un tamano de 0,1 GB, coherente con un adaptador PEFT y no con un modelo completo.

El interes de esta ficha es limitado pero real: documenta un caso de ajuste fino ligero sobre uno de los modelos instruct de 7B mas utilizados, y sirve como ejemplo de como un adaptador pequeno puede modificar el comportamiento conversacional de un modelo base sin necesidad de reentrenar los pesos completos. La model card es practicamente una plantilla sin rellenar, por lo que la mayor parte de los datos tecnicos deben inferirse del modelo base o marcarse como no disponibles.

No se dispone de informacion sobre licencia, idiomas, datos de entrenamiento, hiperparametros ni evaluacion. Cualquier uso en produccion deberia partir de la documentacion oficial de Qwen2.5-7B-Instruct y de una evaluacion propia del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base tiene 7,62 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite bf16, fp16, int8 e int4 (GPTQ, AWQ, GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se carga mediante la libreria PEFT (version 0.19.1 segun la model card) sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7,62 mil millones de parametros con atencion causal estandar, RoPE y normalizacion RMSNorm. El adaptador introduce matrices de bajo rango en determinadas capas del modelo base, de modo que el coste de almacenamiento es de aproximadamente 0,1 GB frente a los mas de 15 GB del modelo completo en bf16.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango de LoRA, el alpha, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. El identificador del repositorio menciona "roleplay_ultrachat", lo que apunta a una mezcla de datos de conversacion roleplay y UltraChat, pero no se aporta ninguna confirmacion documental. Tampoco se describe ninguna innovacion tecnica adicional mas alla del ajuste supervisado con LoRA.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo, en la medida en que el ajuste LoRA no las degrade.
- Soporte de tool calling y function calling, disponible en el modelo base Qwen2.5-7B-Instruct.
- Capacidad de seguir instrucciones y mantener un rol o personaje, presumiblemente reforzada por el ajuste con datos de roleplay.
- Capacidades multilingues del modelo base (chino, ingles y otros idiomas), aunque el adaptador puede haber alterado su distribucion.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Prototipado de asistentes con personalidad: el adaptador permite experimentar con un tono o rol concreto cargando solo 0,1 GB adicionales sobre el modelo base, lo que agiliza la iteracion en entornos de investigacion.
- Evaluacion de deriva de seguridad: util para estudiar como un ajuste LoRA con datos de roleplay afecta a las negativas del modelo ante peticiones sensibles, comparando respuestas con y sin adaptador.
- Chatbots de entretenimiento y ficcion interactiva: el ajuste sobre datos conversacionales puede mejorar la coherencia de personajes en dialogos largos, aprovechando la ventana de contexto del modelo base.
- Generacion de dialogos sinteticos: el modelo puede producir conversaciones de entrenamiento para otros sistemas, siempre que se revise el contenido generado.
- Investigacion sobre ajuste eficiente: sirve como caso de estudio de PEFT aplicado a un modelo instruct de 7B, con un coste de almacenamiento minimo.
- Despliegue ligero en entornos con VRAM limitada: al combinarse con cuantizacion del modelo base (por ejemplo, GGUF Q4), puede ejecutarse en una GPU de consumo, aunque el adaptador debe fusionarse o cargarse via PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa unos 0,1 GB; el requisito real lo marca el modelo base Qwen2.5-7B-Instruct.
- Inferencia en bf16/fp16: aproximadamente 15-16 GB de VRAM, adecuado para una RTX 4090 (24 GB) o una A100 de 40 GB.
- Inferencia cuantizada a int4 (GPTQ/AWQ/GGUF): aproximadamente 5-6 GB de VRAM, lo que permite ejecucion en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o incluso GPUs de 8 GB con contexto reducido.
- Despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA, aunque la compatibilidad concreta con este repositorio no esta documentada; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles para el adaptador; dependen del backend y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| safety-drift-qwen2.5-7b-roleplay_ultrachat | 7,62 B (base) + LoRA | hasta 131 072 (base) | no disponible | safetensors (PEFT) | Adaptador experimental, sin evaluacion publicada |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 131 072 | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo oficial, con benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32 768 | Apache 2.0 | safetensors, GGUF | Alternativa instruct de tamano similar |
| Llama-3.1-8B-Instruct | 8,03 B | 131 072 | Llama 3.1 Community License | safetensors, GGUF | Alternativa con contexto largo y licencia restrictiva |

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de seguridad.
- El propio nombre "safety-drift" sugiere que el ajuste puede haber reducido las salvaguardas del modelo base; no debe desplegarse en produccion sin una auditoria de seguridad.
- Riesgo de alucinacion inherente al modelo base, potencialmente agravado por el ajuste con datos de roleplay.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Solo 18 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Al ser un adaptador, requiere cargar el modelo base Qwen2.5-7B-Instruct, con sus propios requisitos de hardware y licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanishingradient/safety-drift-qwen2.5-7b-roleplay_ultrachat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de LoRA (referenciado via arxiv:1910.09700 en los tags): https://arxiv.org/abs/1910.09700
