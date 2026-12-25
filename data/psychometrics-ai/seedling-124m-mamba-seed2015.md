# psychometrics-ai/seedling-124m-mamba-seed2015

## Resumen

seedling-124m-mamba-seed2015 es un modelo de generacion de texto de 124 millones de parametros publicado por psychometrics-ai en Hugging Face, integrado en la suite Seedling. Por el nombre del repositorio, emplea una arquitectura Mamba (modelo de espacio de estados, SSM) en lugar del transformer clasico, lo que le permite escalar en longitud de secuencia con coste lineal respecto a la atencion cuadratica.

El modelo se distribuye con licencia MIT, esta etiquetado para la tarea de text-generation y soporta unicamente ingles. El repositorio ocupa 13,0 GB, un tamano muy superior al que corresponderia solo a pesos de 124M en FP32 (unos 0,5 GB), lo que sugiere la inclusion de checkpoints intermedios u otros artefactos de entrenamiento.

Es relevante ahora como pieza de experimentacion reproducible: el sufijo seed2015 indica una ejecucion con semilla fija, util para estudios de variabilidad de entrenamiento en modelos pequenos, aunque la propia model card advierte de que el entrenamiento sigue en curso y que la documentacion se anadira al finalizar. Los datos publicados son minimos y no se han liberado benchmarks ni detalles de dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM), segun el identificador del repositorio; no detallada en la model card |
| Parametros totales | 124 millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (compatible con la libreria transformers) |

## Arquitectura y entrenamiento

El identificador "mamba" sugiere un modelo de espacio de estados selectivo con bloques Mamba en lugar de capas de self-attention. Este tipo de arquitectura procesa secuencias con coste computacional y memoria lineales en la longitud de contexto, lo que favorece ventanas largas en modelos de escala reducida. No obstante, la model card no confirma la configuracion exacta (numero de capas, dimension del estado, expansion factor, uso de normalizacion RMSNorm o FFN intermedios).

No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones adicionales. La propia model card indica que el entrenamiento esta en curso. El nombre "seedling-124m-mamba-seed2015" sugiere un experimento controlado con semilla 2015 para medir sensibilidad a la inicializacion.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline text-generation).
- Compatible con la libreria transformers y con el formato de endpoints extinguido de Hugging Face (etiqueta endpoints_compatible).
- Arquitectura SSM adecuada para tareas de modelado secuencial y contextos potencialmente largos, aunque el alcance real no esta documentado.
- No se han documentado capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Experimentacion academica en arquitecturas SSM: el modelo sirve como baseline reproducible (semilla fija) para comparar Mamba frente a transformers de tamano equivalente en tareas de modelado de lenguaje.
- Investigacion sobre variabilidad de entrenamiento: disponer de una unica semilla (2015) permite comparar contra otras ejecuciones de la misma familia Seedling si se publican.
- Prototipado rapido de generacion de texto en ingles en entornos de investigacion donde los pesos MIT se pueden adaptar sin restricciones de licencia.
- Fine-tuning ligero para dominios concretos en ingles (clasificacion de texto via prompting, resumen corto, generacion de continuaciones) gracias a su tamano reducido y licencia permisiva.
- Benchmark de infraestructura SSM: util para medir latencia y consumo de memoria de kernels Mamba en GPUs concretas antes de escalar a modelos mayores.
- Docencia y cursos sobre modelos de lenguaje: 124M parametros permiten ejecutar inferencia en CPU o GPU de consumo para demostraciones de tokenizacion, decodificacion y prompting.
- No es recomendable para atencion al cliente en produccion, agentes automaticos ni generacion de codigo, dado que no hay evidencia publicada de tales capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de MMLU, HellaSwag, HumanEval, GSM8K ni perplejidad, y el entrenamiento figura como en curso.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para 124M parametros, mas memoria de activaciones y buffers de estado del SSM.
- VRAM en FP16/BF16: en torno a 0,25 GB de pesos.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060 8 GB, RTX 4090 24 GB) y es viable en CPU con llama.cpp o frameworks SSM dedicados (mamba-ssm, si bien la compatibilidad con los pesos concretos no esta confirmada).
- GPU recomendadas para experimentacion a mayor escala: A100 40 GB o H100 80 GB para entrenamiento o fine-tuning completo.
- Opciones de despliegue: transformers (pipeline text-generation); vLLM, TGI y Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2015 | 124M | no disponible | Mamba (SSM) | MIT | Hugging Face, sin descargas registradas |
| GPT-2 (124M) | 124M | 1024 | Transformer | MIT | Hugging Face, ampliamente usado |
| Mamba-130M oficial | 130M | no disponible en la informacion | Mamba | Apache 2.0 | Hugging Face |
| Pythia-160M | 160M | 2048 | Transformer | Apache 2.0 | Hugging Face |

La comparacion se limita a parametros y licencia; no hay metricas publicadas de este modelo que permitan una comparacion de rendimiento cuantitativa. Frente a GPT-2 y Pythia, la ventaja teorica es el coste lineal en contexto, si la implementacion respeta la arquitectura Mamba; la desventaja practica es la ausencia de documentacion, benchmarks y comunidad.

## Limitaciones y advertencias

- Entrenamiento en curso segun la propia model card: los pesos publicados pueden ser un checkpoint intermedio no representativo.
- Sesgos conocidos: no disponible; el dataset no se ha documentado.
- Riesgo de alucinacion: alto y no evaluado, al no existir benchmarks publicados.
- Solo soporta ingles; el uso en castellano no esta garantizado.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de documentacion sobre datos de entrenamiento impide verificar la procedencia del corpus y los riesgos asociados.
- Ausencia de contexto documentado: no se conoce la longitud de ventana efectiva ni el rendimiento más alla del entrenamiento.
- No verificado en herramientas de despliegue estandar (vLLM, llama.cpp, Ollama); el soporte de kernels Mamba en transformers puede variar segun la version.
- El tamano del repositorio (13,0 GB) es desproporcionado para 124M parametros; conviene comprobar el contenido antes de descargarlo en entornos con cuota de almacenamiento.

## Enlaces

- [Hugging Face: psychometrics-ai/seedling-124m-mamba-seed2015](https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
