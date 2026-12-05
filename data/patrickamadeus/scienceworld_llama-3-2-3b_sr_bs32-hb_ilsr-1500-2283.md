# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1500.2283

## Resumen

`scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1500.2283` es un checkpoint de ajuste fino (fine-tuning) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una instantanea intermedia de un proceso de entrenamiento que abarca 2.283 pasos, de los cuales este repositorio contiene los pesos correspondientes al paso 1.500. El nombre sugiere un entrenamiento orientado a la tarea ScienceWorld (entornos interactivos de razonamiento cientifico) con algun tipo de refuerzo o supervision (las siglas SR, bs32 e ILSR apuntan a un batch size de 32 y a una variante de aprendizaje por refuerzo supervisado).

La relevancia de este checkpoint es limitada y muy especifica: sirve como evidencia reproducible de un experimento de investigacion, no como un modelo listo para produccion. El autor solo publica los pesos, sin estado del optimizador, sin datos de entrenamiento, sin metricas y sin documentacion de uso. La model card se reduce a dos lineas que indican el paso y que se trata de un modelo construido sobre Llama.

Arquitectonicamente hereda todas las caracteristicas de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parametros, con contexto de 128.000 tokens en el modelo base y licencia Llama 3.2. Cualquier desviacion respecto al modelo original (ventana de contexto efectiva, idiomas, capacidades) no esta documentada y debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en este checkpoint (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (posible conversion a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible (el modelo base declara 8 idiomas oficiales) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 1.500 de 2.283 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm pre-norm, activacion SwiGLU y embeddings rotatorios (RoPE) con escalado para contexto largo. El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. Este checkpoint no modifica esa arquitectura; solo actualiza los pesos.

Sobre el proceso de ajuste fino no hay informacion tecnica publicada. El nombre del repositorio indica un batch size de 32, un esquema de 2.283 pasos y alguna variante de aprendizaje por refuerzo supervisado (ILSR), presumiblemente sobre tareas de ScienceWorld. No se especifican el dataset, el numero de tokens vistos, la funcion de recompensa, la tasa de aprendizaje ni si hubo mezcla con datos generales para evitar olvido catastrofico. Tampoco se documenta si se congelaron capas o se entreno el modelo completo.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso en entornos interactivos de tipo ScienceWorld (inferido del nombre del checkpoint, no verificado con metricas).
- Soporte de tool calling y function calling heredado del modelo Instruct original (no confirmado tras el ajuste fino).
- Capacidades multilingues del modelo base (8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), si bien el ajuste fino pudo degradarlas.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, sujeta a posible regresion por el entrenamiento especifico.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de investigacion: util para comparar el comportamiento del modelo en el paso 1.500 frente a checkpoints posteriores o al modelo base en tareas de ScienceWorld.
- Analisis de entrenamiento intermedio: permite estudiar como evolucionan las capacidades durante el ajuste fino y detectar olvido catastrofico antes del paso final.
- Evaluacion de tecnicas de RL supervisado: sirve como referencia para validar pipelines de entrenamiento con recompensa basada en tareas.
- Baseline en benchmarks de agentes cientificos: puede emplearse como punto de comparacion en entornos simulados de laboratorio.
- Pruebas de robustez y alineacion: al ser un checkpoint intermedio, es util para medir degradacion de instrucciones y seguridad respecto al modelo original.
- Fine-tuning posterior controlado: punto de partida para experimentos que requieran un modelo parcialmente ajustado en lugar del Instruct original.
- Docencia y divulgacion: ejemplo practico de publicacion de checkpoints intermedios y de las carencias documentales habituales en repositorios de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,2 GB de pesos, con 4-6 GB totales.
- GPU profesionales: A100, H100, L40S o A10G sin problema para inferencia en FP16.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en FP16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers, previa conversion a los formatos correspondientes (el repositorio solo incluye safetensors).
- Latencia y throughput: no disponibles; al ser un modelo de 3B, en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo con vLLM, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio sin documentacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base, alineado y documentado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en codigo y matematicas |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Buen razonamiento con licencia muy permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: no es el resultado final del entrenamiento (paso 1.500 de 2.283), por lo que su calidad puede ser inferior a la del modelo al completarse el schedule.
- Ausencia total de documentacion: no hay model card tecnica, dataset, hiperparametros ni metricas; imposible evaluar su comportamiento de forma rigurosa.
- Riesgo elevado de olvido catastrofico: el ajuste fino especifico sobre ScienceWorld puede degradar capacidades generales, de codigo y multilingues del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 3B y potencialmente agravado por el ajuste fino sin datos de alineacion adicionales.
- Licencia Llama 3.2: permite uso comercial con restricciones (politica de uso aceptable, obligacion de atribucion, limite de 700 millones de usuarios mensuales para licenciatarios), pero debe revisarse antes de produccion.
- Sin garantias del autor: el repositorio no incluye informacion sobre sesgos, evaluaciones de seguridad ni limitaciones conocidas.
- Idiomas no verificados: aunque el modelo base soporta 8 idiomas, no hay evidencia de que el ajuste fino los preserve.
- Uso en produccion desaconsejado sin evaluacion previa: al no haber benchmarks ni pruebas de regresion, no debe desplegarse en entornos reales sin validacion exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
- Entorno ScienceWorld (referencia del dominio de entrenamiento): https://github.com/allenai/scienceworld
