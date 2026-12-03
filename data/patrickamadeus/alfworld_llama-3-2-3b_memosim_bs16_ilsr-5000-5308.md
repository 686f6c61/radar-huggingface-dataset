# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo de 5.308 pasos, del que se publican los pesos correspondientes al paso 5.000, no el modelo final. El nombre del repositorio indica que el entrenamiento se realizo sobre tareas del entorno ALFWorld, un banco de pruebas de agentes embodied que requiere navegar entornos de texto, manipular objetos y completar objetivos de varios pasos.

El modelo forma parte de un experimento de investigacion sobre agentes y memoria (la rama MemoSim y el repositorio imagined-experience del autor), por lo que su proposito no es el uso general sino servir como artefacto reproducible de un estudio concreto. La model card es minima: unicamente documenta el paso de entrenamiento, el nombre de la ejecucion y la ubicacion de los ficheros de configuracion y hashes dentro del repositorio, sin detallar hiperparametros, datos de entrenamiento ni resultados.

Por su tamano (3.606.752.256 parametros) y su base Llama 3.2, hereda la arquitectura transformer decoder-only, el contexto de 128.000 tokens y el tokenizador de Llama 3.2. Es relevante para quienes quieran reproducir o inspeccionar el experimento del autor, pero no debe considerarse un modelo listo para produccion ni un asistente general: es un checkpoint de investigacion con cero descargas y sin evaluacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; al ser pesos safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.2-3B-Instruct, por lo que la arquitectura subyacente es la de Llama 3.2 3B: transformer decoder-only con atencion por grupos (GQA), RoPE y normalizacion RMSNorm. No se han publicado detalles sobre modificaciones estructurales, ya que el repositorio solo contiene pesos y ficheros de reanudacion del entrenamiento.

Segun la model card, los pesos corresponden al paso 5.000 de un schedule de 5.308 pasos, con nombre de ejecucion NR_RUN=srralfmemo, brazo MemoSim y rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere entrenamiento sobre ALFWorld con un tamano de batch de 16 (bs16) y alguna variante de aprendizaje por refuerzo o seleccion de trayectorias (ILSR). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron RLHF, DPO u otras tecnicas de alineacion. El directorio resume/ del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, pero esa informacion no se ha incluido en la model card.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a agentes: el entrenamiento sobre ALFWorld apunta a tareas de navegacion, manipulacion de objetos y cumplimiento de objetivos en entornos textuales.
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no hay evidencia publicada de que el fine-tune lo conserve.
- Capacidades multilingues del modelo base (oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), no verificadas tras el ajuste.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reproduccion de experimentos de agentes: cargar el checkpoint en el pipeline del repositorio imagined-experience para replicar la ejecucion srralfmemo y comparar el paso 5.000 con el modelo final.
- Investigacion sobre memoria en agentes: el brazo MemoSim sugiere experimentos con memoria simulada; el checkpoint sirve para analizar como evoluciona el comportamiento a lo largo del entrenamiento.
- Evaluacion de checkpoints intermedios: comparar el paso 5.000 con el paso 5.308 para estudiar la curva de aprendizaje en tareas de ALFWorld.
- Baseline para fine-tuning de agentes: partir de estos pesos para experimentos propios de RL o imitation learning en entornos textuales.
- Analisis de olvido catastrofico: medir cuanto del comportamiento instruct general del modelo base se conserva tras el ajuste sobre ALFWorld.
- Docencia y divulgacion: ejemplo practico de como se publica un checkpoint intermedio con metadatos de reproducibilidad (hashes, commit, configuracion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- Cuantizacion a 8 bits: unos 3,6 GB de pesos; a 4 bits: unos 1,8-2 GB.
- GPU recomendadas: A100 40 GB, H100, L40S para entrenamiento o inferencia en precision completa; RTX 4090, RTX 3090, RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16, y en tarjetas de 8 GB con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, previa conversion a los formatos correspondientes (el repositorio solo incluye safetensors).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparacion con los modelos alternativos es estructural: el checkpoint de patrickamadeus no publica evaluaciones que permitan comparar rendimiento real con Llama 3.2 3B Instruct, Qwen2.5-3B o Phi-3.5-mini. Su interes es experimental, no competitivo.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 5.000 de 5.308), no el modelo final del entrenamiento; su comportamiento puede ser inestable o incompleto.
- No hay evaluacion publicada, ni benchmarks, ni ejemplos de uso; se desconoce su calidad real.
- La model card no documenta datos de entrenamiento, hiperparametros ni composicion del dataset, lo que dificulta auditar sesgos.
- Riesgo de alucinacion y de degradacion del comportamiento instruct original tras el ajuste sobre ALFWorld.
- Idiomas soportados no verificados; es probable que el ajuste haya reforzado el ingles en detrimento de otros idiomas.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; hay que revisar la Llama 3.2 Community License antes de cualquier despliegue.
- El nombre del repositorio incluye puntos y caracteres que pueden complicar su uso en scripts; conviene renombrarlo localmente.
- Cero descargas y cero likes: no hay comunidad que haya validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (entorno de entrenamiento): https://alfworld.github.io/
