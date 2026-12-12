# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un punto intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.000 de una programacion de 5.248 pasos, dentro de un experimento denominado "imagined-experience" alojado en el repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, run NR_RUN=srrwsabreal, brazo IWM).

El nombre del repositorio sugiere un ajuste orientado a tareas de tipo WebShop (entornos de compra simulada sobre web), probablemente con tecnicas de "experiencia imaginada" o world models (de ahi las siglas WM en el nombre). Sin embargo, la model card no documenta el dataset, el objetivo de entrenamiento ni los hiperparametros mas alla de la referencia al repositorio y a los hashes de configuracion en la carpeta `resume/`.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. Su relevancia es limitada para produccion, pero puede interesar a quienes reproduzcan el experimento o quieran inspeccionar un checkpoint intermedio de un ajuste sobre Llama 3.2 3B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se hereda la del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El checkpoint no modifica la arquitectura, solo los pesos, por lo que conserva la tokenizacion y la estructura del modelo base.

El entrenamiento documentado es un ajuste fino sobre ese modelo base, con una programacion total de 5.248 pasos y un tamano de batch de 4 (bs4 en el nombre). Los pesos publicados corresponden al paso 3.000, es decir, un checkpoint intermedio, no el final del entrenamiento. El nombre incluye referencias a "IWM" (probablemente "imagined world model" o similar), "realshared" y "WM", y el repositorio del autor se llama "imagined-experience". La model card indica que el estado del optimizador no se publica y que la carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o alguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, segun el ajuste del modelo base.
- Codigo y matematicas a nivel de un modelo de 3B, sin garantias especificas documentadas para este checkpoint.
- Tool calling / function calling: no documentado para este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado, aunque el nombre del experimento (WebShop) sugiere un uso orientado a agentes en entornos simulados.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no documentadas; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o inspeccionar el entrenamiento en el paso 3.000, usando la configuracion de `resume/` para verificar hashes y commit.
- Analisis de ajuste fino intermedio: util para estudiar como evoluciona el comportamiento de un modelo de 3B a lo largo de un schedule de 5.248 pasos, comparando este checkpoint con el modelo base y con el checkpoint final.
- Evaluacion de tecnicas de "experiencia imaginada" o world models: si el experimento sigue esa linea, el checkpoint sirve para medir el efecto de dichas tecnicas en tareas de agente.
- Prototipado de agentes en entornos WebShop: el modelo puede usarse como politica inicial en entornos de compra simulada, aunque sin garantias de rendimiento documentadas.
- Fine-tuning posterior: al ser un checkpoint de 3B en safetensors, puede servir como punto de partida para otros ajustes con licencia llama3.2.
- Docencia y divulgacion: ejemplo practico de un checkpoint intermedio con metadatos de entrenamiento (hashes, commit, configuracion) para ensenar buenas practicas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2 GB, mas overhead.
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en fp16 con contexto limitado.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se publican GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. (no verificado en esta ficha) | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Gemma-2-2B-it | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita a la categoria de modelos de 2-4B ajustados para instrucciones. No hay datos de rendimiento de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.248, por lo que no representan el resultado final del entrenamiento y pueden tener un rendimiento inferior al del modelo base o al del checkpoint final.
- Sin documentacion de capacidades: la model card no describe el dataset, el objetivo ni las metricas, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: heredado de Llama 3.2 3B Instruct y potencialmente alterado por el ajuste, sin datos que lo cuantifiquen.
- Sesgos conocidos: no documentados para este checkpoint; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; revisar los terminos antes de cualquier despliegue en produccion.
- Sin garantias de produccion: 0 descargas y 0 likes, sin pipeline declarado, sin tests ni evaluaciones publicadas; no recomendado para uso en produccion sin una evaluacion propia.
- Trazabilidad parcial: la configuracion y los hashes estan en `resume/`, pero no se publica el estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
