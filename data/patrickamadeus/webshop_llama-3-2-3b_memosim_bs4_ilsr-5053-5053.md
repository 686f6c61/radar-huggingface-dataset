# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio de un entrenamiento orientado a la tarea WebShop (entorno de compra simulada en el que un agente debe navegar un catalogo y adquirir productos), con una configuracion denominada "MemoSim" y batch size 4, correspondiente al paso 5.053 de un schedule total de 5.053 pasos. Es, por tanto, el checkpoint final de esa ejecucion concreta.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), distribuido en safetensors y con un peso total de repositorio de 12,9 GB. No se documentan cambios arquitectonicos respecto al modelo base; el ajuste se limita a los pesos.

La relevancia de esta ficha es limitada y de nicho: no es un modelo de proposito general ni un lanzamiento de un laboratorio, sino un artefacto de investigacion reproducible vinculado al repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal). Resulta util para quienes quieran reproducir o inspeccionar experimentos de agentes sobre WebShop con Llama-3.2-3B, pero no para despliegues de produccion en castellano ni para tareas generales, dado que no hay evaluacion publicada ni documentacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales conocidas. El fine-tune parte de los pesos instruct y anade un entrenamiento adicional de 5.053 pasos con batch size 4, segun se deduce del nombre del repositorio (bs4) y de la model card. La ejecucion se identifica como NR_RUN=srrwsmemoq, brazo "MemoSim", rama repro/srreal del repositorio imagined-experience.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. La model card indica unicamente que se publican los pesos (sin estado del optimizador) y que el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que apunta a un enfasis en la reproducibilidad mas que en la documentacion de capacidades. No se declaran innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Orientacion presunta a tareas de agente sobre el entorno WebShop (navegacion de catalogo, seleccion de productos, emision de acciones), segun el nombre del checkpoint; no verificado en la model card.
- Soporte de tool calling y function calling: no documentado para este fine-tune; el modelo base lo soporta parcialmente, pero no hay evidencia de que se conserve tras el ajuste.
- Razonamiento multi-paso y uso de agentes: no documentado.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado principalmente en ingles y otros idiomas mayoritarios, pero este checkpoint no declara idiomas.
- Modo thinking, vision o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Reproduccion de experimentos de agentes en WebShop: cargar el checkpoint en el pipeline del repositorio imagined-experience para replicar la ejecucion srreal con el brazo MemoSim y comparar con otras configuraciones.
- Investigacion sobre memoria y simulacion de experiencias en agentes: el nombre "MemoSim" sugiere un mecanismo de memoria simulada; el modelo sirve como artefacto para estudiar como el ajuste afecta al comportamiento del agente en tareas de compra.
- Analisis de checkpoints intermedios y finales: al ser el paso 5.053 de 5.053, permite comparar el estado final con checkpoints previos del mismo run para estudiar la curva de aprendizaje.
- Baseline en trabajos academicos de agentes web: util como referencia de un fine-tune de 3B sobre Llama-3.2-Instruct en entornos de compra simulada.
- Pruebas de infraestructura de evaluacion: al ser un modelo pequeno (3,2B), se puede desplegar en una unica GPU consumer para validar pipelines de evaluacion de agentes antes de escalar a modelos mayores.
- Docencia y formacion en ajuste fino: sirve como ejemplo de publicacion de pesos con configuracion reproducible (directorio `resume/`) para ensenar buenas practicas de trazabilidad en experimentos de ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama, aunque al publicarse solo safetensors habria que convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053 | 3,21B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune de investigacion sobre WebShop, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con evaluacion publicada por Meta |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (hasta 128K con RoPE scaling) | Apache 2.0 | Hugging Face | Alternativa de proposito general con licencia permisiva |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft, licencia muy permisiva |

La comparacion con el modelo base es la mas directa: este checkpoint hereda su tamano y contexto pero no anade evaluacion. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados para el fine-tune.

## Limitaciones y advertencias

- No hay evaluacion publicada: se desconoce si el fine-tune degrada las capacidades generales del modelo base (olvido catastrofico) o si mejora en WebShop.
- Sesgos conocidos: no documentados para este checkpoint; hereda los sesgos del Llama-3.2-3B-Instruct, que no se detallan en la model card.
- Riesgo de alucinacion: no cuantificado; el ajuste sobre una tarea de agente puede aumentar la tendencia a inventar acciones o productos inexistentes en el catalogo.
- Limitaciones de contexto e idioma: no declaradas; el modelo base soporta 128K tokens, pero el fine-tune no confirma que conserve esa ventana ni el multilingusimo.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (umbral de usuarios activos mensuales, obligaciones de atribucion y restricciones de uso aceptable); hay que revisarla antes de cualquier despliegue.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, y el autor no es un laboratorio reconocido; no hay garantia de mantenimiento ni soporte.
- El nombre del repositorio incluye un identificador de ejecucion (ILSR.5053.5053) que sugiere un artefacto de experimento, no un modelo listo para uso general.
- El directorio `resume/` contiene la configuracion y los hashes, pero no se detalla su contenido en la informacion proporcionada; la reproducibilidad depende de ese material.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5053.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo citado en la model card: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
