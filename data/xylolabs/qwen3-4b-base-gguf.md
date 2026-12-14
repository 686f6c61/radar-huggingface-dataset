# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3-4B-Base-GGUF es una cuantizacion en formato GGUF del modelo base Qwen3-4B-Base, publicado por el equipo Qwen de Alibaba. El repositorio lo mantiene Xylolabs, que ha convertido los pesos originales en BF16 a un unico fichero Q4_K_M de 2,497 GB para su uso con llama.cpp. Se trata de un modelo base, no ajustado por instrucciones, por lo que su funcion principal es la continuacion de texto y el ajuste fino posterior, no el dialogo conversacional directo.

El modelo subyacente es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) con una ventana de contexto de 32K tokens segun las recomendaciones de hardware del autor. La cuantizacion Q4_K_M conserva una divergencia KL media de 0,040775 frente a los pesos BF16 de referencia en WikiText-2 y una precision top-1 del 90,588 %, lo que la situa como una opcion de bajo coste computacional con perdida de calidad acotada.

Su relevancia practica esta en que permite ejecutar un modelo de 4B en GPUs de consumo (RTX 4090, RTX 3090) con contexto completo de 32K y un consumo de VRAM minimo, ya que el fichero ocupa 2,5 GB. La licencia Apache 2.0 facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Base, un transformer denso de la familia Qwen3 descrita en el informe tecnico Qwen3 Technical Report (arXiv:2505.09388). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; al ser un modelo base, no incorpora ajuste por instrucciones ni modo de razonamiento explicito.

La aportacion del repositorio de Xylolabs es la conversion a GGUF y la cuantizacion a Q4_K_M, acompanada de una evaluacion de fidelidad frente a los pesos BF16 originales mediante divergencia KL y precision top-1 sobre WikiText-2 y un conjunto held-out. No se documentan innovaciones arquitectonicas adicionales mas alla de las propias del modelo Qwen3 base.

## Capacidades

- Generacion y continuacion de texto libre (modelo base, sin plantilla de instrucciones).
- Punto de partida para ajuste fino supervisado y para tareas de modelado de lenguaje.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-4B-Base.
- Capacidad multilingue limitada segun metadatos: ingles y coreano declarados.
- No dispone de tool calling ni function calling nativo (es un modelo base).
- No dispone de modo de razonamiento ni etiquetas think (caracteristica de las variantes instruct de Qwen3).
- No soporta vision ni audio.
- Inferencia local eficiente mediante llama.cpp con contexto de hasta 32K.

## Casos de uso

- Continuacion de texto y generacion creativa: el modelo recibe un prefijo en `prompt.txt` y lo continua con `llama-completion -no-cnv`, adecuado para generacion de prosa, guiones o datos sinteticos.
- Generacion de datos sinteticos para entrenamiento: al ser un modelo base con 4B parametros y licencia Apache 2.0, puede emplearse para producir corpus de preentrenamiento o aumentacion de datos a bajo coste.
- Ajuste fino especifico de dominio: sirve como inicializacion para fine-tuning en tareas como clasificacion, extraccion de entidades o resumen, aprovechando su contexto de 32K.
- Prototipado en hardware de consumo: con 2,5 GB de fichero cabe en una RTX 4090 o RTX 3090 (24 GB) dejando margen para el contexto completo de 32K, lo que permite iterar en estaciones de trabajo locales.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KL y top-1 que permiten comparar la perdida de calidad de Q4_K_M frente a BF16 en pipelines de investigacion sobre compresion de modelos.
- Despliegue en entornos con memoria unificada: la tabla del autor contempla Mac Studio con memoria unificada y DGX Spark, lo que habilita inferencia en equipos Apple Silicon y estaciones compactas.
- Investigacion en modelado de lenguaje: util como baseline reproducible de 4B en experimentos de scaling, tokenizacion o analisis de sesgos.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Conjunto | Valor |
|---|---|---|
| Divergencia KL media | WikiText-2 | 0,040775 |
| Precision top-1 | WikiText-2 | 90,588 % |
| Divergencia KL media | Held-out | 0,036195 |
| Precision top-1 | Held-out | 90,882 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M, mas la memoria del contexto KV; con 32K tokens el consumo adicional es moderado pero no se especifica en la informacion disponible.
- GPU recomendadas segun el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200, B300, RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-6 GB de VRAM efectiva para contexto corto; el autor valida RTX 4090 y RTX 3090 con contexto de 32K.
- Memoria unificada: soportado en Mac Studio M5 Max, M5 Ultra y DGX Spark.
- Opciones de despliegue: llama.cpp (build concreto referenciado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior). No se documentan otros runtimes en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF | 4,02B | 32K | GGUF Q4_K_M | Apache 2.0 | Cuantizacion de Qwen3-4B-Base, 2,5 GB |
| Qwen/Qwen3-4B-Base | 4,02B | 32K | BF16 (safetensors) | Apache 2.0 | Modelo original sin cuantizar |
| Qwen3-4B (instruct) | 4,02B | 32K | safetensors, GGUF | Apache 2.0 | Variante ajustada por instrucciones, con modo de razonamiento |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo en benchmarks de tareas frente a estas alternativas.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional; requiere prompts de continuacion y no debe usarse directamente como asistente.
- Riesgo de alucinacion y de generar contenido sesgado o toxico heredado del corpus de preentrenamiento, sin filtros de alineacion.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion Q4_K_M introduce una perdida medible (KL 0,040775 en WikiText-2); para tareas sensibles a la precision conviene evaluar los pesos BF16 originales.
- Solo se publica un fichero GGUF (Q4_K_M); no hay variantes Q5, Q6, Q8 ni FP16 en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el informe tecnico original de Qwen3 y revisar los terminos del modelo base.
- El repositorio tiene 0 likes y un volumen de descargas bajo (1.288), por lo que la validacion comunitaria es escasa.
- No se documentan garantias de soporte ni mantenimiento por parte de Xylolabs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF/blob/main/BENCHMARKS.md
