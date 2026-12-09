# ShivRamSaud/hatemirage-phi3-qlora

## Resumen

`ShivRamSaud/hatemirage-phi3-qlora` es un adaptador LoRA (entrenado con QLoRA y SFT mediante TRL) sobre el modelo base `microsoft/Phi-3-mini-128k-instruct`. Lo desarrolla el usuario ShivRamSaud y se publica como un checkpoint PEFT en formato safetensors, con un tamano de repositorio de 2,3 GB. No es un modelo completo, sino un conjunto de pesos de adaptador que requiere cargar el modelo base Phi-3-mini para funcionar.

El modelo hereda la arquitectura y las capacidades del Phi-3-mini de Microsoft: un transformer decoder-only de 3.800 millones de parametros con una ventana de contexto de 128.000 tokens, disenado originalmente para instrucciones, razonamiento ligero y generacion de texto. El ajuste fino con SFT busca especializar ese comportamiento en el dominio implícito del autor, aunque la model card no detalla la composicion del dataset de entrenamiento ni el objetivo concreto del fine-tuning.

Su relevancia practica es limitada y muy especifica: se trata de un checkpoint de investigacion con 20 descargas y 0 likes, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Resulta util como ejemplo de pipeline QLoRA + TRL sobre Phi-3-mini y como base para quien quiera reproducir o continuar el ajuste, pero no como modelo listo para produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3-mini) con adaptador LoRA/PEFT |
| Parametros totales | 3.800 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Phi-3-mini-128k-instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; el entrenamiento uso QLoRA (cuantizacion de 4 bits del base durante el SFT) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | PEFT 0.21.2 |
| Framework de entrenamiento | TRL 1.14.1, Transformers 5.18.0, PyTorch 2.10.0+cu128 |
| Modelo base | microsoft/Phi-3-mini-128k-instruct |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Phi-3-mini-128k-instruct, un transformer decoder-only de 3.800 millones de parametros con atencion causal estandar y un tokenizador con vocabulario de 32.064 tokens (propio de la familia Phi-3). El modelo base fue entrenado por Microsoft con un corpus de varios billones de tokens, con fases de preentrenamiento, ajuste supervisado y optimizacion por preferencias (DPO) segun la documentacion publica de Phi-3. La ventana de 128.000 tokens es la caracteristica diferencial de esta variante frente a la de 4k.

El ajuste fino documentado en este repositorio es un SFT (supervised fine-tuning) con QLoRA: el modelo base se cuantiza a 4 bits y se entrenan adaptadores de bajo rango, lo que reduce el consumo de memoria frente a un fine-tuning completo. La model card no especifica el rango de LoRA, el alpha, la tasa de aprendizaje, el numero de pasos, el tamano del dataset ni su composicion. Tampoco indica si se aplico RLHF o DPO posterior. Las versiones de framework (PEFT 0.21.2, TRL 1.14.1, Transformers 5.18.0) son las unicas referencias tecnicas del entrenamiento.

No se documenta ninguna innovacion arquitectonica adicional: el adaptador no modifica la atencion ni introduce decodificacion especulativa. El unico cambio respecto al base es la matriz de pesos de bajo rango insertada en las capas seleccionadas, cuyo detalle no se publica.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del formato de instrucciones de Phi-3-mini.
- Razonamiento basico y respuesta a preguntas, condicionado por el ajuste SFT del autor.
- Generacion de codigo y matematicas a nivel de modelo pequeno, sin garantias de calidad tras el fine-tuning.
- Manejo de contextos largos de hasta 128.000 tokens, limitado por el modelo base.
- Soporte de tool calling y function calling: no documentado en este repositorio; el base lo soporta parcialmente, pero el adaptador no lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no declaradas; dependen del comportamiento del base.
- Modo thinking, vision o audio: no disponibles en esta variante.

## Casos de uso

- Reproduccion de pipelines QLoRA: sirve como referencia practica para validar un flujo de entrenamiento con PEFT 0.21.2 y TRL 1.14.1 sobre Phi-3-mini, comparando hiperparametros y consumo de memoria.
- Experimentacion academica en fine-tuning eficiente: util para estudiar como un adaptador de bajo rango modifica el comportamiento de un modelo de 3.800 millones de parametros con contexto de 128k.
- Prototipado de asistentes conversacionales de dominio especifico: si el dataset de SFT del autor esta orientado a un nicho concreto, el adaptador puede servir como punto de partida para un chatbot interno, siempre con evaluacion previa.
- Base para un segundo ajuste: el checkpoint PEFT puede continuarse con mas datos o fusionarse con el modelo base para generar un modelo completo y despues cuantizarlo a GGUF.
- Analisis de contexto largo en laboratorio: permite probar tareas de resumen o extraccion sobre documentos extensos aprovechando la ventana de 128k del base.
- Docencia y talleres: ejemplo real de publicacion de un adaptador LoRA en Hugging Face con metadatos de framework, util para explicar el ciclo completo de entrenamiento y despliegue.
- Evaluacion comparativa de adaptadores: sirve como caso de control en estudios sobre degradacion o deriva respecto al modelo base tras un SFT no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con el modelo base en FP16: aproximadamente 7,6 GB solo para pesos, mas overhead de KV cache; con contexto de 128k la cache crece de forma significativa y puede superar los 20 GB adicionales segun lote y longitud.
- VRAM estimada con cuantizacion de 4 bits (bitsandbytes o GGUF Q4): alrededor de 2,5 a 3 GB para pesos, mas cache.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo sin cuantizar; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores con cuantizacion de 4 bits y contextos reducidos.
- Opciones de despliegue: Transformers + PEFT para cargar el adaptador, vLLM (tras fusionar el adaptador con el base), llama.cpp/Ollama (requiere conversion a GGUF tras fusion), TGI (tras fusion y publicacion como modelo completo).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShivRamSaud/hatemirage-phi3-qlora | 3,8 B (base) + LoRA | 128k | no disponible | safetensors (PEFT) | Adaptador sin benchmarks ni dataset documentado |
| microsoft/Phi-3-mini-128k-instruct | 3,8 B | 128k | MIT | safetensors, GGUF | Modelo base oficial, con evaluacion publicada |
| microsoft/Phi-3-mini-4k-instruct | 3,8 B | 4k | MIT | safetensors, GGUF | Variante de contexto corto, mas ligera en cache |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |

## Limitaciones y advertencias

- La licencia no esta declarada de forma efectiva: el campo de la model card es un marcador sin contenido, lo que impide confirmar el uso comercial.
- El dataset de entrenamiento no se documenta: se desconoce el dominio, el volumen y la calidad de los datos, asi como los posibles sesgos introducidos.
- No hay benchmarks ni evaluacion publicada: el rendimiento real tras el SFT es desconocido y puede ser inferior al del modelo base en tareas generales.
- Riesgo de alucinacion: propio de los modelos de 3,8 B, agravado por un ajuste fino sin validacion documentada.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto en castellano ni en otros idiomas distintos del ingles.
- El adaptador requiere cargar el modelo base: no es un artefacto autonomo y su despliegue exige gestionar dos componentes.
- El contexto de 128k implica un coste de memoria elevado en KV cache; en produccion conviene limitar la longitud efectiva.
- Con 20 descargas y 0 likes, no hay evidencia de uso en produccion ni reportes de la comunidad.
- El nombre del modelo ("hatemirage") sugiere un dominio concreto no documentado; usarlo fuera de ese dominio sin evaluacion es arriesgado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShivRamSaud/hatemirage-phi3-qlora
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de PEFT: https://huggingface.co/docs/peft
