# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5000.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento orientado a tareas de agente en el entorno WebShop, un benchmark de compras web en el que un agente debe navegar por un catalogo y ejecutar acciones para satisfacer una peticion del usuario. El nombre del repositorio codifica los hiperparametros del experimento (arm IWM, batch size 4, ventanas de memoria WM.4728.4728 e IL.5000.5248) y el paso de entrenamiento en el que se guardaron los pesos.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de 3.606.752.256 parametros, con licencia Llama 3.2 y pesos en formato safetensors. No se anaden capacidades nuevas de arquitectura; el interes esta en el ajuste de comportamiento para interaccion multi-turno con herramientas y memoria de episodios previos, segun sugiere el sufijo "memosim" (memoria y similitud) del identificador.

La relevancia es limitada pero concreta: sirve como referencia reproducible de un experimento de investigacion sobre agentes con memoria, no como modelo de proposito general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es minima: solo indica el paso de entrenamiento, la rama del repositorio de codigo (github.com/patrickamadeus/imagined-experience) y que los pesos se publican sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el fine-tune no lo especifica) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.000 de un schedule de 5.248 pasos |
| Identificador de run | NR_RUN=srrwsabmemo, arm IWM, rama repro/srreal |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct sin modificaciones estructurales: transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El fine-tune no introduce capas adicionales ni cambia el esquema de atencion; el identificador del repositorio sugiere que la innovacion esta en el procedimiento de entrenamiento (arm IWM, con ventanas de memoria "WM" e "IL") y no en la topologia de la red.

El entrenamiento se realizo sobre el entorno WebShop con batch size 4 y un schedule total de 5.248 pasos, del cual se publica el checkpoint del paso 5.000. El autor indica que el estado del optimizador permanece en la maquina de entrenamiento y que el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por imitacion. El sufijo "memosim" apunta a un mecanismo de memoria con recuperacion por similitud, pero su implementacion concreta no se detalla en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct base.
- Interaccion multi-turno orientada a tareas de agente en entornos web simulados (WebShop).
- Ejecucion de acciones sobre un catalogo (busqueda, seleccion de productos, finalizacion de compra) segun el formato del benchmark.
- Posible uso de memoria de episodios previos mediante el mecanismo "memosim" indicado en el nombre del run, aunque no se documenta su interfaz.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (el modelo base lo soporta, pero el fine-tune no lo confirma).
- Capacidades multilingues: no disponibles; el modelo base es multilingue, pero el ajuste no documenta idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion reproducible en agentes WebShop: permite replicar el experimento del paso 5.000 con la configuracion y los hashes del dataset incluidos en `resume/`, util para comparar variantes del arm IWM.
- Evaluacion de memoria episodica en agentes: el sufijo "memosim" sugiere un mecanismo de recuperacion por similitud que puede estudiarse frente a agentes sin memoria en tareas de compra multi-turno.
- Baseline para fine-tunes de Llama-3.2-3B en entornos de decision secuencial: sirve como punto de partida para experimentos con otros entornos (ALFWorld, ScienceWorld) manteniendo el mismo esquema de entrenamiento.
- Analisis de degradacion por sobreajuste a un benchmark: al ser un checkpoint intermedio de un schedule corto, permite estudiar como evoluciona el comportamiento del agente entre pasos.
- Docencia sobre ajuste fino de modelos pequenos: el modelo cabe en GPUs de consumo y el repositorio incluye la configuracion completa, lo que facilita reproducir el pipeline en un curso de posgrado.
- Pruebas de integracion de agentes con tool calling en prototipos: aunque no se documenta el soporte, el modelo base lo ofrece y puede validarse empiricamente antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos, mas overhead de KV cache y activaciones; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 sin problemas.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores con cuantizacion; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el repositorio solo publica safetensors y habria que convertir los pesos a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion en WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, proposito general |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en razonamiento |

La comparacion con el modelo base es la mas directa: este checkpoint anade comportamiento especifico de agente WebShop a costa de perder generalidad y de no documentar sus propios limites. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y el proposito (investigacion de agentes frente a uso general).

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, composicion del dataset, idiomas ni evaluaciones, lo que impide validar su calidad fuera del entorno WebShop.
- Riesgo de sobreajuste al benchmark WebShop: el ajuste se realizo sobre un unico entorno y un schedule corto, por lo que el comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion: inherente a los modelos de 3 B de parametros, especialmente en tareas de razonamiento abierto no cubiertas por el entrenamiento.
- Sesgos: no documentados; se heredan los del Llama-3.2-3B-Instruct base, que no han sido auditados en este fine-tune.
- Restricciones de licencia: la licencia llama3.2 de Meta impone condiciones de uso comercial, atribucion y politicas de uso aceptable que deben revisarse antes de cualquier despliegue en produccion.
- Estado del optimizador no incluido: el repositorio solo contiene pesos, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la maquina original.
- Ausencia de cuantizaciones oficiales: no se publican variantes GGUF, AWQ ni GPTQ, lo que anade trabajo de conversion para despliegues en llama.cpp u Ollama.
- Sin senales de adopcion: 0 descargas y 0 likes indican que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Benchmark WebShop: no disponible en la informacion proporcionada
- Paper asociado: no disponible en la informacion proporcionada
