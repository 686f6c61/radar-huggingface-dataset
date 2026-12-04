# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 2.000 de un calendario de 2.287 pasos, dentro de una ejecucion identificada como NR_RUN=srrswAsrr, brazo SR, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ScienceWorld (entornos de razonamiento cientifico interactivo), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parametros segun los safetensors del repositorio) y la licencia Llama 3.2. El repositorio ocupa 7,2 GB e incluye unicamente los pesos, ademas de una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git. El estado del optimizador no se publica.

Su relevancia practica es limitada como modelo de produccion: no tiene descargas ni likes, no declara pipeline ni idiomas, y la informacion publicada es minima. Resulta util, eso si, como artefacto de reproducibilidad para quien quiera auditar o continuar el entrenamiento, y como ejemplo de checkpoint intermedio de un experimento de investigacion sobre Llama 3.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3.2. El fine-tune parte de los pesos instruct originales y se entrena durante 2.287 pasos con tamano de lote 32 (segun el sufijo bs32 del nombre), de los cuales se publican los pesos del paso 2.000, es decir, aproximadamente el 87 % del calendario previsto.

La model card no detalla la composicion del dataset ni el numero de tokens de entrenamiento. El nombre del modelo apunta a ScienceWorld como dominio de entrenamiento, y la rama `repro/srreal` del repositorio imagined-experience sugiere un experimento de reproducibilidad con brazos (arm SR). No se documenta si hubo RLHF, DPO u otra fase de alineacion adicional sobre el modelo base. La carpeta `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reconstruir el pipeline, pero esos datos no se reproducen en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento cientifico y resolucion de tareas de entorno, presumiblemente reforzados por el entrenamiento orientado a ScienceWorld (no verificado en la model card).
- Soporte de instrucciones y formato de chat instruct (heredado del base).
- Capacidades multilingues: no declaradas en la ficha del modelo; dependen del modelo base.
- Tool calling y function calling: no declarado para este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no declaradas explicitamente, aunque el dominio ScienceWorld implica interaccion secuencial.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproducibilidad de investigacion: el checkpoint permite reanudar o auditar el entrenamiento a partir del paso 2.000 usando la configuracion de `resume/`, lo que encaja con el proposito declarado de la publicacion.
- Experimentos de razonamiento en entornos interactivos: el modelo puede emplearse como agente en tareas tipo ScienceWorld para comparar el efecto del fine-tune frente al base Instruct.
- Punto de partida para fine-tunes posteriores: al ser un checkpoint intermedio con licencia Llama 3.2, sirve como inicializacion para nuevos ajustes en dominios cientificos o de simulacion.
- Evaluacion comparativa de checkpoints: util para estudiar como evoluciona el rendimiento entre el paso 2.000 y el final del calendario de 2.287 pasos.
- Generacion de texto asistida en dominio cientifico: con 3,6 mil millones de parametros cabe en GPU de consumo y permite prototipado rapido de asistentes de dominio.
- Docencia y formacion: ejemplo real de artefacto de entrenamiento con metadatos de reproducibilidad (hashes, commit, configuracion) para ensenar buenas practicas de publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 10-12 GB.
- Cuantizacion en 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se publican cuantizaciones oficiales y habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080 o RTX 3090 para uso local en precision completa.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en FP16; en 4 bits podria ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque para estas dos ultimas seria necesario convertir los pesos a GGUF, ya que el repositorio solo contiene safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct (modelo base) | 3,2 B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

El fine-tune no declara metricas propias, por lo que la comparacion de rendimiento no puede establecerse con datos. Frente a las alternativas, su principal desventaja es la ausencia de documentacion de capacidades y de cuantizaciones, y su principal ventaja es la trazabilidad del entrenamiento mediante la carpeta `resume/`.

## Limitaciones y advertencias

- Model card minima: no se declaran idiomas, pipeline, dataset ni metricas, lo que impide evaluar su calidad real.
- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 2.287, no al modelo final del entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de 3 B de parametros; sin datos de evaluacion no puede acotarse.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2 3B Instruct.
- Licencia Llama 3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta, incluida la politica de uso aceptable y los requisitos de atribucion ("Built with Llama").
- Sin cuantizaciones oficiales ni pesos GGUF: el despliegue en llama.cpp u Ollama requiere conversion manual.
- Sin soporte declarado de tool calling ni de agentes: no debe asumirse en produccion sin validacion previa.
- Repositorio sin descargas ni comunidad: no hay evidencia de uso ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2000.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
