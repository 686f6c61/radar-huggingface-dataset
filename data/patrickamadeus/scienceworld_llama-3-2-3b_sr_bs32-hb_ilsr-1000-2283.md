# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1000.2283

## Resumen

`scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1000.2283` es un fine-tune del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. El nombre del checkpoint sugiere un entrenamiento orientado a tareas de razonamiento sobre el entorno ScienceWorld (un benchmark de agentes para tareas cientificas interactivas), con un esquema de entrenamiento identificado por los sufijos `SR`, `bs32` (batch size 32), `hB` e `ILSR`. El checkpoint corresponde al paso 1.000 de un total de 2.283 pasos planificados, por lo que se trata de un modelo parcialmente entrenado.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva mas alla de los metadatos de licencia y modelo base, no tiene descargas ni likes, y no se han publicado resultados de evaluacion. El autor solo indica que se publican los pesos (sin estado del optimizador) del paso 1.000 de un schedule de 2.283 pasos. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

Arquitectonicamente hereda todas las caracteristicas de Llama 3.2 3B Instruct: transformer decoder-only denso de 3.606.752.256 parametros, contexto de 128.000 tokens y licencia Llama 3.2. El fine-tune no modifica la arquitectura, solo los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (heredados del modelo base, oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso del checkpoint | 1.000 de 2.283 |
| Estado del optimizador | no incluido |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Llama 3.2 3B Instruct, un transformer decoder-only denso con 28 capas, atencion por grupos (GQA) y 3.606.752.256 parametros. No se introduce ninguna modificacion arquitectonica: se reutilizan los pesos preentrenados y se ajustan mediante entrenamiento supervisado adicional. El contexto maximo de 128.000 tokens, la tokenizacion (vocabulario de 128.256 tokens) y el esquema de atencion son identicos al modelo base.

Los datos de entrenamiento no estan documentados en la model card. El nombre del checkpoint (`scienceworld`, `SR`, `bs32`, `hB`, `ILSR`) sugiere un ajuste sobre el entorno ScienceWorld, probablemente con aprendizaje por refuerzo o entrenamiento supervisado de razonamiento multi-paso, con batch size 32. El checkpoint publicado corresponde al paso 1.000 de 2.283, es decir, aproximadamente el 44 % del schedule planificado, y no incluye el estado del optimizador. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO adicional.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base.
- Generacion de codigo y resolucion de problemas matematicos basicos (capacidad de Llama 3.2 3B Instruct).
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidad de agentes y razonamiento interactivo, presumiblemente reforzada por el entrenamiento sobre ScienceWorld (no verificado).
- Capacidades multilingues heredadas del modelo base (8 idiomas oficiales).
- Sin vision, sin audio y sin modo thinking explicito.

## Casos de uso

- Evaluacion de agentes en entornos simulados: el modelo puede emplearse como politica para tareas de ScienceWorld y compararse con el modelo base para medir el efecto del fine-tune.
- Investigacion en razonamiento multi-paso: util como checkpoint intermedio para estudiar la evolucion del aprendizaje a lo largo del schedule de 2.283 pasos.
- Generacion de texto asistida: sustituto directo de Llama 3.2 3B Instruct en tareas de resumen, redaccion y respuesta a preguntas, con la salvedad de que el fine-tune puede degradar el rendimiento general.
- Prototipado de pipelines de agentes con tool calling: el contexto de 128.000 tokens permite mantener historiales largos de interacciones y resultados de herramientas.
- Experimentos de ajuste fino comparativo: punto de partida para estudiar el olvido catastrofico respecto al modelo base en tareas generales.
- Despliegue en hardware de consumo: con 3,6 mil millones de parametros, cabe en GPUs de 8-12 GB en cuantizacion de 4 bits, lo que facilita pruebas locales de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de ScienceWorld, MMLU, HumanEval ni de ninguna otra evaluacion en la model card.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (10-12 GB en contexto corto).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF/AWQ): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40 GB o H100 para contexto largo completo (128.000 tokens); RTX 4090, RTX 3090 o L40S para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers. Al ser pesos safetensors de Llama 3.2, es compatible con el ecosistema estandar.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | 128.000 | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B (3,6 B reales) | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face |

El rendimiento de este checkpoint frente a los anteriores no puede compararse por falta de benchmarks publicados. La ventaja frente a Llama 3.2 3B Instruct es, en teoria, un mejor desempeno en tareas tipo ScienceWorld; la desventaja es que al ser un checkpoint intermedio (paso 1.000 de 2.283) puede presentar un ajuste incompleto y olvido catastrofico en capacidades generales.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se ha completado el 44 % del schedule de entrenamiento, por lo que el modelo puede no haber convergido.
- Sin model card detallada: no se documentan datos de entrenamiento, hiperparametros ni evaluaciones, lo que impide validar su calidad.
- Riesgo de olvido catastrofico: el fine-tune puede degradar capacidades generales del modelo base (razonamiento, codigo, multilingue).
- Riesgo de alucinacion: inherente a los modelos de 3B, especialmente en tareas de conocimiento factual.
- Licencia Llama 3.2: restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta; no es una licencia open source pura.
- Idiomas: no se documenta el soporte real tras el fine-tune; el entrenamiento sobre ScienceWorld (en ingles) puede haber reducido el rendimiento en otros idiomas.
- Sin garantias de produccion: cero descargas, cero likes y ausencia de validacion externa hacen desaconsejable su uso en sistemas criticos sin evaluacion previa.
- El estado del optimizador no esta incluido, por lo que no se puede reanudar el entrenamiento de forma exacta.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1000.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ScienceWorld (benchmark): https://github.com/allenai/scienceworld
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
