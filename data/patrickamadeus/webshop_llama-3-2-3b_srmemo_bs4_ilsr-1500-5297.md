# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297 es un checkpoint intermedio de un ajuste fino (fine-tuning) sobre meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo ni de un lanzamiento oficial: son unicamente los pesos correspondientes al paso 1.500 de un entrenamiento planificado de 5.297 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsmemo, brazo SRmemo, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (navegacion y compra simulada en entornos web), aunque la model card no lo confirma explicitamente.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer decoder-only denso de 3.212.749.824 parametros. El repositorio ocupa 12,9 GB y contiene pesos en formato safetensors, lo que implica que se distribuyen en precision completa (probablemente bf16), sin cuantizaciones publicadas. La licencia es la Llama 3.2 Community License, heredada del modelo base.

Su relevancia practica es limitada: al ser un checkpoint intermedio (paso 1.500 de 5.297), no representa el resultado final del entrenamiento y no incluye el estado del optimizador, configuracion de decodificacion ni evaluaciones. Resulta util unicamente para reproducir o inspeccionar el proceso de entrenamiento descrito en el repositorio del autor, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero no se confirma que este checkpoint lo preserve) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta con datos multilingues y ajuste por instrucciones. Este checkpoint no modifica la arquitectura; solo actualiza los pesos mediante un fine-tuning adicional.

El entrenamiento del que procede este checkpoint esta documentado de forma muy escueta en la model card: se trata del paso 1.500 de un schedule de 5.297 pasos, dentro de la ejecucion NR_RUN=srrwsmemo, brazo SRmemo, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El directorio resume/ del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa informacion no se detalla en la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El estado del optimizador no se publica.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 3B parametros.
- Generacion de codigo y matematicas a nivel de un modelo de 3B, sin garantias adicionales por el fine-tuning.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades de agente y razonamiento multi-paso: el nombre del modelo sugiere entrenamiento para la tarea WebShop, pero no hay evaluacion publicada que lo confirme.
- Capacidades multilingues: no disponibles; dependen del modelo base y no se documentan para este checkpoint.
- Modo thinking, vision o audio: no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: sirve para reanudar o comparar el entrenamiento descrito en el repositorio imagined-experience, cargando los pesos del paso 1.500 y contrastando con los checkpoints posteriores.
- Analisis de dinamica de entrenamiento: permite inspeccionar como evolucionan los pesos y las salidas a mitad del schedule (paso 1.500 de 5.297) frente al modelo base.
- Evaluacion de tecnicas de memoria o regularizacion (brazo SRmemo): util para estudiar el efecto de la variante SRmemo en tareas de agente web.
- Prototipado de agentes WebShop en entornos simulados: si el fine-tuning esta orientado a esa tarea, puede emplearse para pruebas de navegacion y compra simulada, siempre con validacion adicional.
- Fine-tuning posterior como punto de partida: al estar basado en Llama 3.2 3B Instruct, puede servir de inicializacion para experimentos propios, aunque un checkpoint final seria preferible.
- Docencia y demostraciones de pipelines de entrenamiento: ilustra como se publican checkpoints intermedios con configuracion y hashes en resume/.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB segun longitud de contexto y batch.
- Cuantizacion a 8 bits: unos 3,5 GB de pesos; a 4 bits: unos 2 GB, aunque no se publican versiones GGUF ni AWQ/GPTQ en el repositorio.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en precision completa con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 con contexto corto, y en 6 GB o mas con cuantizacion 4 bits (requiere convertir los pesos).
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama tras convertir los safetensors a GGUF; no se incluyen artefactos preconvertidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297 | 3,21B | no disponible | Llama 3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

Frente al modelo base, este checkpoint no aporta mejoras documentadas y carece de evaluaciones; frente a alternativas como Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, ofrece una licencia mas restrictiva y un estado de entrenamiento incompleto. Su unico valor diferencial es la reproducibilidad del experimento concreto del autor.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.297), no el resultado final del entrenamiento; su calidad puede ser inferior a la del modelo base.
- No se publican evaluaciones, benchmarks ni ejemplos de uso; no hay evidencia de que mejore al modelo base en ninguna tarea.
- Riesgo de alucinacion y sesgos heredados de Llama 3.2 3B Instruct, sin mitigaciones documentadas.
- La model card no especifica idiomas, contexto efectivo ni datos de entrenamiento; no se puede garantizar el comportamiento multilingue.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; no es una licencia open source plena.
- El repositorio no incluye estado del optimizador, configuracion de decodificacion ni artefactos cuantizados; para produccion seria necesario convertir y validar los pesos.
- El nombre del modelo sugiere un uso especifico (WebShop) que no esta confirmado en la documentacion; no debe asumirse esa capacidad sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
