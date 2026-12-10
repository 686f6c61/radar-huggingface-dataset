# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4500.5297 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio de un entrenamiento orientado a la tarea WebShop, un entorno de compra simulada en el que un agente debe navegar por un sitio web y completar pedidos a partir de instrucciones en lenguaje natural. El sufijo "4500.5297" corresponde al paso 4.500 de un calendario de 5.297 pasos, por lo que no es un modelo final sino un estado parcial del entrenamiento.

El modelo conserva la arquitectura y el tamano del Llama 3.2 3B Instruct original: un transformer decoder-only de 3.606.752.256 parametros (aproximadamente 3,6 mil millones) con ventana de contexto de 128.000 tokens segun la especificacion de la familia Llama 3.2. La model card es extremadamente escueta y solo documenta el origen de los pesos, la rama de entrenamiento (repro/srreal del repositorio github.com/patrickamadeus/imagined-experience) y la existencia de una carpeta resume/ con la configuracion exacta, hashes del dataset y commit de git.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion reproducible, no de un modelo listo para produccion. Resulta util para quienes quieran reproducir o auditar experimentos de ajuste fino sobre agentes en entornos WebShop, pero carece de documentacion sobre datos de entrenamiento, evaluacion o rendimiento. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), segun el modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; compatible con cuantizacion estandar de Llama (GGUF, AWQ, GPTQ) al conservar la arquitectura original |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta con un corpus multilingue de varios billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. El fine-tune aqui publicado no modifica esa arquitectura; solo actualiza los pesos.

El entrenamiento especifico de este checkpoint se realizo sobre la tarea WebShop, segun se deduce del nombre del repositorio y de la referencia al proyecto imagined-experience. La model card indica que los pesos corresponden al paso 4.500 de un calendario de 5.297 pasos, con nombre de ejecucion NR_RUN=srrwsmemo_s1, brazo SRmemo y rama repro/srreal. El estado del optimizador no se publica; solo se incluye la carpeta resume/ con la configuracion exacta, los hashes del dataset y el commit de git. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento en linea con Llama 3.2 3B Instruct, aunque potencialmente degradadas o especializadas por el ajuste fino hacia la tarea WebShop.
- Razonamiento multi-paso orientado a agentes que interactuan con entornos web simulados (seleccion de productos, navegacion, confirmacion de pedidos).
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidades multilingues heredadas del modelo base (ocho idiomas oficiales), sin confirmacion de que se conserven tras el fine-tune.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en agentes web: el checkpoint sirve para reproducir y comparar el comportamiento de un agente Llama 3.2 3B en el entorno WebShop durante el paso 4.500 del entrenamiento, util para estudiar curvas de aprendizaje.
- Auditoria de reproducibilidad: la carpeta resume/ con hashes de dataset y commit de git permite reconstruir exactamente la ejecucion y verificar resultados.
- Experimentos academicos de ajuste fino: sirve como punto de comparacion frente a otros brazos del mismo proyecto (SRmemo, ILSR) para evaluar el impacto de distintas estrategias de entrenamiento.
- Base para continuar el entrenamiento: al ser un checkpoint intermedio, puede reanudarse desde el paso 4.500 si se dispone del estado del optimizador en la maquina original.
- Evaluacion de degradacion por fine-tune: permite medir cuanto se pierden capacidades generales (razonamiento, codigo) tras un ajuste fino intensivo en una tarea de agente.
- Prototipado de agentes de compra: en un entorno controlado y no productivo, puede probarse como generador de acciones en tareas de navegacion comercial simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (con contexto largo, el consumo crece de forma notable).
- Cuantizacion a 8 bits: aproximadamente 3,6-4 GB de VRAM; a 4 bits (GGUF Q4_K_M): en torno a 2-2,5 GB.
- GPU recomendadas: A100 o H100 para evaluacion con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4/8 bits, y en 16 GB o mas en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6 B | 128.000 | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face, modelo oficial |

La comparacion de rendimiento con estas alternativas no esta disponible para este checkpoint, ya que no se han publicado evaluaciones.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.297, por lo que el modelo no ha completado su calendario de entrenamiento y su comportamiento puede ser inestable.
- Documentacion minima: la model card no detalla datos de entrenamiento, evaluacion ni uso previsto, lo que dificulta valorar su calidad.
- Riesgo de sobreajuste a la tarea WebShop y de degradacion de capacidades generales (razonamiento, codigo, multilingue) tras el fine-tune.
- Riesgo de alucinacion inherente a los modelos de 3 B, especialmente en tareas fuera del dominio de entrenamiento.
- Sesgos: no documentados, pero heredados del corpus de preentrenamiento de Llama 3.2.
- Licencia Llama 3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con restricciones (por ejemplo, la clausula de 700 millones de usuarios mensuales y la obligacion de atribucion "Built with Llama").
- No apto para produccion sin evaluacion previa: no hay evidencia publicada de su rendimiento en tareas reales.
- Idiomas: no se confirma que el fine-tune conserve el soporte multilingue del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
