# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3000.5308` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio extraido del paso 3.000 de un entrenamiento planificado de 5.308 pasos, correspondiente a la ejecucion `NR_RUN=srralfmemos2`, brazo `MemoSim`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de agente en entornos ALFWorld, con una variante de memoria simulada (MemoSim) y un esquema de aprendizaje por refuerzo o imitacion (ILSR).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros totales, y se distribuye unicamente en formato safetensors (7,2 GB de repositorio). No se incluye el estado del optimizador, que permanece en la maquina de entrenamiento. El repositorio incluye un directorio `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

Su relevancia es acotada: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva mas alla de los metadatos minimos. Resulta util para quien quiera reproducir o inspeccionar el efecto del entrenamiento en el paso 3.000 sobre el modelo base, pero no es un modelo listo para produccion ni cuenta con evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal estandar, sin mezcla de expertos. El checkpoint publicado corresponde al paso 3.000 de un schedule de 5.308 pasos, con un tamano de batch aparente de 16 y seed 2 segun la nomenclatura `bs16-s2`. El nombre del run (`srralfmemos2`) y del brazo (`MemoSim`) apuntan a un entrenamiento de un agente para ALFWorld con una componente de memoria simulada, probablemente mediante aprendizaje por refuerzo o imitacion supervisada (ILSR). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La model card indica explicitamente que solo se publican los pesos: el estado del optimizador no se incluye. El directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git de la rama `repro/srreal`, lo que permite reconstruir el pipeline. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos tipo ALFWorld, segun sugiere el nombre del checkpoint y el repositorio asociado.
- Posible soporte de memoria simulada (MemoSim) para tareas multi-paso, aunque no esta documentado en la model card.
- Soporte de tool calling y function calling: no confirmado para este checkpoint concreto.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes para ALFWorld: el checkpoint permite evaluar el comportamiento del agente en el paso 3.000 frente a checkpoints posteriores o al modelo base, aislando el efecto del entrenamiento intermedio.
- Reproduccion de experimentos: el directorio `resume/` con configuracion, hashes y commit permite reanudar o replicar el entrenamiento en otra maquina.
- Analisis de olvido catastrofico: comparar las respuestas del checkpoint con las del Llama 3.2 3B Instruct original para medir la degradacion de capacidades generales tras el ajuste.
- Estudio de esquemas de memoria en agentes: el brazo MemoSim sugiere un diseno de memoria que puede inspeccionarse comparando trayectorias en tareas de planificacion domestica.
- Punto de partida para fine-tuning posterior: al ser un checkpoint intermedio, puede servir como inicializacion para experimentos que no requieran partir del modelo base.
- Docencia y divulgacion: ejemplo de artefacto de investigacion con trazabilidad completa (config, hashes, commit) para explicar buenas practicas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para FP16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para FP16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en tarjetas con 12-16 GB en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque al no haber GGUF publicado habria que convertirlo previamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2 (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (segun model card de Meta) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no hay datos de rendimiento publicados para este checkpoint que permitan comparar calidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.308), no un modelo final; su calidad puede ser inferior a la de un entrenamiento completado.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado para este checkpoint; el ajuste en tareas de agente puede incrementar la generacion de acciones invalidas fuera del dominio ALFWorld.
- Limitaciones de contexto e idioma: no disponibles; no se confirma que se mantenga la ventana de 128 K del modelo base.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la Llama 3.2 Community License, que incluyen restricciones y obligaciones de atribucion.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la maquina original.
- Ausencia de model card descriptiva: no hay informacion sobre dataset, hiperparametros ni evaluacion, lo que dificulta su uso responsable en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3000.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
