# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976

## Resumen

`webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976` es un checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus` como parte del proyecto de investigacion `imagined-experience`. El modelo esta especializado en la tarea de compra online simulada del benchmark WebShop, entrenado mediante SFT con datos expertos del conjunto `Early Experience` (15.678 filas expertas de `osunlp/early-experience`).

El checkpoint corresponde al paso 1.000 de un calendario de 9.976 pasos, es decir, aproximadamente 0,26 epocas sobre los datos expertos. No es un modelo generalista: es una instantanea experimental de un proceso de entrenamiento en curso, con pesos guardados en formato safetensors y un total de 3.606.752.256 parametros. Su relevancia es acotada al ambito de investigacion en agentes web y aprendizaje por imitacion, ya que documenta el comportamiento intermedio de una politica entrenada para interactuar con un entorno de comercio electronico.

La model card incluye una convencion de nombres detallada que permite reconstruir la procedencia exacta del checkpoint (run `srrwsillong`, brazo `IL`, rama `repro/srreal`), lo que resulta util para reproducibilidad en experimentos de agentes basados en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16 publicados) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3.606 millones de parametros. Sobre esa base se realiza un ajuste fino completo con LlamaFactory en precision bf16, usando paged AdamW de 8 bits, learning rate de 1e-5, calendario coseno con un 3% de warmup por etapa, semilla 0 y longitud maxima de 4.096 tokens.

El entrenamiento emplea SFT sobre 15.678 filas expertas del conjunto `osunlp/early-experience` (subconjunto `webshop/expert_sft.jsonl`), con un tamano de lote efectivo de 4 filas por paso. El checkpoint publicado corresponde al paso 1.000 de un total de 9.976, lo que equivale a 0,26 epocas. El estado del optimizador no se publica; solo los pesos. La carpeta `resume/` del repositorio contiene la configuracion exacta de entrenamiento, hashes del dataset y el commit de git. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en el dominio de interacciones de compra online (WebShop).
- Ejecucion de politicas de agente de multiples pasos sobre un entorno de comercio electronico simulado.
- Interpretacion de instrucciones de usuario y seleccion de acciones (busqueda, navegacion, compra) dentro del entorno WebShop.
- Hereda las capacidades generales de `Llama-3.2-3B-Instruct` en generacion de texto, razonamiento basico y codigo, aunque el ajuste fino puede haberlas desplazado hacia la tarea objetivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado en la model card.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Investigacion en agentes web: el modelo sirve como politica de referencia en experimentos de aprendizaje por imitacion sobre el benchmark WebShop, permitiendo comparar checkpoints intermedios frente a los finales.
- Evaluacion de estrategias de entrenamiento: al ser un snapshot del paso 1.000 de 9.976, es util para estudiar la dinamica de aprendizaje (curvas de exito y score) en funcion del numero de actualizaciones.
- Reproducibilidad de experimentos: la convencion de nombres y la carpeta `resume/` permiten reconstruir exactamente la configuracion, lo que facilita replicar resultados en entornos de investigacion.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones etiquetadas dentro de WebShop para aumentar datasets de entrenamiento de otros agentes.
- Analisis de fallos en agentes: su rendimiento intermedio (12,5% de exito) lo hace adecuado para estudiar modos de error tipicos (bucles, acciones invalidas, abandono prematuro) antes de que el modelo converja.
- Prototipado de entornos de simulacion: integrado en pipelines de evaluacion tipo `verl-agent` para validar la infraestructura de evaluacion antes de entrenar modelos mas grandes.

## Benchmarks y rendimiento

Evaluacion sobre WebShop con 256 episodios, siguiendo la validacion de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos por episodio y temperatura 0,4. Los resultados corresponden a los pesos del paso 1.000 de 9.976.

| Metrica | Valor |
|---|---|
| Success rate | 12,5 |
| Score | 62,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas oficialmente, pero convertibles con herramientas estandar).
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para investigacion en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama, Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976 | 3,6B | 4.096 | WebShop (agente de compra) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128.000 (segun model card oficial) | Generalista | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Generalista | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | Generalista | MIT | Hugging Face |

El modelo comparado solo es directamente comparable con su base `Llama-3.2-3B-Instruct` en cuanto a arquitectura y parametros; frente a modelos generalistas de tamano similar pierde en cobertura de tareas y contexto, pero gana en especializacion para el entorno WebShop. No hay datos publicados que permitan comparar su rendimiento en WebShop con otros agentes de la literatura en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 9.976 (0,26 epocas), por lo que el modelo no ha completado el entrenamiento y su rendimiento (12,5% de exito) es bajo.
- Especializacion estrecha: el ajuste fino sobre datos expertos de WebShop puede degradar capacidades generales del modelo base fuera de ese dominio.
- Sesgos: no documentados; al derivar de Llama 3.2 hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: alto en tareas generales, ya que el modelo no ha sido alineado especificamente para ellas tras el ajuste fino.
- Contexto limitado a 4.096 tokens durante el entrenamiento, aunque el modelo base soporta ventanas mayores; el comportamiento fuera de ese rango no esta garantizado.
- Idiomas: no se documenta que el ajuste fino preserve el multilingueismo del modelo base; el entrenamiento se realizo presumiblemente en ingles (dataset WebShop).
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales.
- No se publica el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint sin reconstruirlo.
- El repositorio ocupa 7,2 GB, lo que sugiere pesos en bf16 sin cuantizaciones alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.1000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Entorno de evaluacion mencionado: verl-agent (no se proporciona URL en la informacion disponible)
