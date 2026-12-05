# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un punto de control extraido en el paso 2.500 de un entrenamiento programado para 5.297 pasos, dentro de un experimento denominado imagined-experience (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run NR_RUN=srrwsmemo, brazo SRmemo). El nombre del repositorio sugiere un entrenamiento orientado a la tarea WebShop (navegacion y compra en entornos web simulados) con un esquema de memoria o refuerzo etiquetado como SRmemo.

El modelo conserva la arquitectura del Llama 3.2 3B Instruct original: un transformer decoder-only denso de 3.212.749.824 parametros. No se documentan cambios arquitectonicos, ampliaciones de contexto ni modificaciones del tokenizador; el ajuste se aplica sobre los pesos del modelo base.

Su relevancia es limitada y de caracter experimental: cuenta con 0 descargas y 0 likes en el momento de la consulta, no incluye model card descriptiva mas alla de la procedencia del checkpoint y no aporta resultados de evaluacion. Es util como artefacto de reproducibilidad para quien quiera inspeccionar un estado intermedio del entrenamiento, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo base es multilingue con enfasis en ingles; el ajuste no lo especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atencion por grupos (GQA) y RoPE, tal como se distribuye en el modelo base. El checkpoint no anade capas, expertos ni mecanismos de atencion alternativos; el interes tecnico esta en el proceso de ajuste, no en la topologia.

El entrenamiento corresponde a un schedule de 5.297 pasos, del cual este repositorio contiene los pesos en el paso 2.500 (aproximadamente el 47 % del total). El autor indica que el estado del optimizador permanece en la maquina de entrenamiento y que el directorio `resume/` incluye la configuracion exacta, los hashes del dataset y el commit de git. No se especifican el numero de tokens vistos, la composicion del dataset, ni si se emplearon RLHF, DPO u otro esquema de alineacion. Por el nombre (WebShop, SRmemo) cabe inferir un ajuste orientado a tareas de agente en entornos web, pero no hay documentacion que lo confirme ni hiperparametros publicados.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, con el nivel propio de un modelo de 3B parametros.
- Soporte de tool calling y function calling heredado del formato de instrucciones de Llama 3.2 Instruct.
- Capacidad potencial para tareas de agente multi-paso en entornos web simulados (WebShop), segun la nomenclatura del experimento; no verificada con evaluaciones publicadas.
- Capacidades multilingues limitadas al comportamiento del modelo base; no se documenta un ajuste especifico de idiomas.
- No se documentan modos especiales (thinking, vision, audio) ni capacidades adicionales introducidas por el ajuste.

## Casos de uso

- Reproducibilidad de experimentos: sirve para reanudar o auditar el entrenamiento en el paso 2.500 usando la configuracion y los hashes del directorio `resume/`, lo que permite comparar estados intermedios frente al checkpoint final.
- Investigacion en aprendizaje por refuerzo o memoria para agentes: el brazo SRmemo y la referencia a WebShop lo hacen adecuado como punto de partida para estudiar politicas de navegacion web en entornos simulados.
- Analisis de degradacion o deriva durante el fine-tuning: al ser un checkpoint intermedio, permite medir como evolucionan las capacidades del modelo base a lo largo del schedule de 5.297 pasos.
- Experimentos de ajuste sobre Llama 3.2 3B: util como inicializacion alternativa al modelo Instruct original en pipelines de investigacion con recursos limitados (3,2B parametros caben en una GPU de 24 GB en FP16).
- Evaluacion comparativa de checkpoints: permite contrastar el estado en el paso 2.500 con el modelo base y con el checkpoint final para estudiar efectos de sobreajuste o catastrophic forgetting.
- Docencia y demostraciones de fine-tuning: ejemplo real de estructura de repositorio (pesos safetensors mas `resume/` con configuracion y hashes) para explicar buenas practicas de trazabilidad en entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB (requiere cuantizar el checkpoint, ya que no se distribuyen versiones GGUF oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue concurrente; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB tras cuantizacion a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque estas dos ultimas requieren convertir previamente los pesos safetensors a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297 | 3,21B | no disponible | llama3.2 | Checkpoint intermedio experimental, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | llama3.2 | Modelo base oficial, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Alternativa open source con licencia permisiva |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | MIT | Alternativa de Microsoft con licencia permisiva |

La comparacion relevante es frente al modelo base: este checkpoint no documenta mejoras medibles y su unico valor diferencial es la trazabilidad del experimento. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la licencia llama3.2 es mas restrictiva para uso comercial y no hay datos de rendimiento que justifiquen su eleccion.

## Limitaciones y advertencias

- Checkpoint intermedio: representa el 47 % del schedule de entrenamiento; no es el modelo final y puede presentar comportamiento inestable o incompleto.
- Ausencia total de evaluacion: no hay benchmarks, ni comparaciones, ni metricas de calidad que permitan validar su rendimiento.
- Documentacion minima: la model card solo describe la procedencia del checkpoint; no hay informacion sobre dataset, hiperparametros, alineacion ni idiomas.
- Riesgo de alucinacion: heredado del modelo base de 3B parametros, sin mitigaciones documentadas en el ajuste.
- Sesgos: no evaluados; se presume que conserva los sesgos del Llama 3.2 3B Instruct original.
- Licencia llama3.2: impone restricciones de uso comercial, obligaciones de atribucion ("Built with Llama") y limites de usuarios mensuales recogidos en la Llama 3.2 Community License; conviene revisarlos antes de cualquier despliegue.
- Sin cuantizaciones oficiales ni pipeline declarado: no es directamente desplegable en llama.cpp u Ollama sin conversion manual.
- Uso en produccion desaconsejado: con 0 descargas y 0 likes, no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
