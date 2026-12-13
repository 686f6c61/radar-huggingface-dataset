# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5234.5234

## Resumen

alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5234.5234 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre codifica el experimento: entrenamiento sobre ALFWorld (entorno de tareas de agente en texto), brazo "IWM" (imagined world model) con memoria simulada ("memosim"), batch size 16, y dos contadores de pasos (WM.3719.3719 e IL.5234.5234) que corresponden al paso final del schedule de 5.234 pasos. El repositorio contiene unicamente los pesos, no el estado del optimizador ni el dataset.

Se trata de un modelo derivado de Llama 3.2 3B Instruct, un transformer decoder-only denso de 3.606.752.256 parametros (segun safetensors), pensado para experimentacion en agentes que operan en entornos textuales y en razonamiento multi-paso con memoria. No es un modelo de proposito general nuevo ni una release oficial de Meta: es un artefacto de investigacion reproducible (la model card remite al repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run srralfabmemo).

Su relevancia es acotada: sirve como punto de partida para estudiar el efecto del entrenamiento con "imagined experience" y memoria simulada sobre tareas tipo ALFWorld, y como caso practico de fine-tuning de un modelo de 3B con licencia Llama 3.2. No hay pipeline declarado, ni idiomas listados, ni benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2), fine-tune de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal, sin mezcla de expertos. El fine-tune parte de los pesos instructivos de Meta y se entrena durante 5.234 pasos con batch size 16 sobre el entorno ALFWorld, segun se deduce del identificador del repositorio y de la model card. El nombre del brazo ("IWM", imagined world model) y el sufijo "memosim" sugieren entrenamiento con experiencia imaginada y memoria simulada, pero la informacion proporcionada no detalla la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF, DPO o refuerzo.

El repositorio incluye solo los pesos finales; el estado del optimizador permanece en la maquina de entrenamiento. La carpeta `resume/` contiene la configuracion exacta de entrenamiento, hashes del dataset y el commit git, lo que permite reproducibilidad. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos textuales tipo ALFWorld (navegacion, manipulacion de objetos, cumplimiento de objetivos).
- Memoria simulada y uso de experiencia imaginada, segun el diseno del experimento de entrenamiento.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (el modelo base lo soporta, pero no se verifica en este fine-tune).
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigacion en agentes textuales: reproducir los experimentos de ALFWorld con el brazo IWM y comparar contra el modelo base para medir el efecto de la experiencia imaginada y la memoria simulada.
- Evaluacion de fine-tuning de bajo coste: usar un modelo de 3B como banco de pruebas para pipelines de entrenamiento reproducible (config, hashes y commit en `resume/`).
- Simulacion de tareas de hogar en texto: el modelo puede generar secuencias de acciones (ir a, coger, colocar) en entornos tipo ALFWorld, util para prototipar planificadores de agentes.
- Generacion de trayectorias sinteticas: producir datos de interaccion agente-entorno para aumentar datasets de entrenamiento de otros modelos.
- Estudio de memoria en agentes: analizar como la memoria simulada afecta a la coherencia en tareas de multiples pasos con contexto acumulado.
- Base para ablaciones controladas: al ser un fine-tune con configuracion documentada, sirve como referencia en estudios sobre batch size, pasos de entrenamiento y brazos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 9-11 GB en total con contexto moderado).
- En cuantizacion de 8 bits: aproximadamente 3,6 GB de pesos; en 4 bits: aproximadamente 1,8-2 GB, aunque no se documentan variantes GGUF oficiales en el repositorio.
- GPU recomendadas: A100, H100 o L40S para fp16 con lotes grandes; RTX 4090 (24 GB) para fp16 con comodidad; RTX 3090/4080 (16-24 GB) para fp16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior en cuantizacion de 8 bits, y en GPUs de 8 GB en 4 bits (requiere conversion propia, no incluida en el repo).
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI para servicio en fp16; llama.cpp/Ollama solo si se genera previamente la cuantizacion GGUF, que no se distribuye en este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune experimental sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (segun model card de Meta) | llama3.2 | Hugging Face, ampliamente usado | Modelo base instructivo, sin entrenamiento de agente |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face | Alternativa de 3-4 B con licencia permisiva |

La comparacion de rendimiento no esta disponible: no hay benchmarks publicados para este fine-tune ni mediciones frente a las alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: no hay benchmarks, evaluaciones ni documentacion de calidad; no se recomienda su uso en produccion sin evaluacion previa.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct; no se documenta ningun proceso de mitigacion adicional.
- Alucinacion: riesgo presente como en cualquier modelo generativo; el entrenamiento en ALFWorld puede aumentar la tendencia a generar acciones plausibles pero incorrectas en entornos reales.
- Contexto e idiomas: no se especifican; el fine-tune se ha realizado presumiblemente en ingles (ALFWorld), lo que puede degradar el rendimiento en castellano respecto al modelo base.
- Licencia: llama3.2, con las restricciones de la licencia de Meta para Llama 3.2 (incluida la politica de uso aceptable y los requisitos de atribucion "Built with Llama"); revisar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad; los pesos no incluyen el estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas; el despliegue eficiente requiere conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5234.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
