# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: entrenamiento sobre el entorno WebShop (un benchmark de compra en linea con interaccion en lenguaje natural), con un brazo experimental denominado IWM, tamano de batch 4, y pesos guardados en el paso 4.500 de un calendario total de 5.248 pasos. Se trata, por tanto, de un checkpoint intermedio de un experimento de investigacion, no de un modelo listo para produccion.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros en su variante Instruct, que Meta diseno para instrucciones, dialogo y razonamiento ligero con una ventana de contexto de 128.000 tokens. El ajuste fino se ha realizado con el repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal), lo que sugiere un estudio sobre experiencia imaginada o aprendizaje por interaccion en entornos simulados. El repositorio incluye unicamente los pesos; el estado del optimizador permanece en la maquina de entrenamiento, y la carpeta `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto del experimento: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la model card no documenta capacidades, benchmarks ni idiomas. Resulta util como artefacto reproducible para quien quiera replicar o auditar el entrenamiento, pero no como modelo generalista de proposito comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), no disponible el detalle del ajuste |
| Parametros totales | 3.606.752.256 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, disenado por Meta para despliegue en dispositivos con recursos moderados. El ajuste fino parte de esos pesos y se entrena sobre el entorno WebShop con batch de 4, durante 5.248 pasos planificados; el checkpoint publicado corresponde al paso 4.500, es decir, aproximadamente el 85,7 % del calendario. El identificador "IWM" y el repositorio "imagined-experience" apuntan a un brazo experimental de aprendizaje por interaccion o por experiencia imaginada, aunque la model card no describe la funcion de perdida, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

No se documenta el numero de tokens de entrenamiento, la mezcla de datos, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la procedencia del checkpoint y a la trazabilidad del experimento (configuracion, hashes de dataset y commit de git en `resume/`). Cualquier afirmacion sobre el proceso de entrenamiento mas alla de estos datos seria especulativa.

## Capacidades

- Generacion de texto e instrucciones heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a preguntas en formato conversacional.
- Generacion de codigo a nivel introductorio, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado de la variante Instruct de Llama 3.2.
- Capacidad multilingue limitada a la del modelo base (principalmente ingles, con soporte parcial de otros idiomas); no verificada en este checkpoint.
- Especializacion probable en tareas de compra e interaccion en el entorno WebShop, no documentada formalmente.
- No se documentan modos de pensamiento extendido, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite retomar el entrenamiento desde el paso 4.500 usando la configuracion de `resume/`, util para auditar resultados de aprendizaje por interaccion.
- Evaluacion de agentes en entornos simulados: sirve como politica inicial para tareas de WebShop (seleccion de productos, navegacion de catalogo) en laboratorios que estudian aprendizaje por refuerzo con lenguaje.
- Analisis de deriva respecto al modelo base: comparar respuestas de este checkpoint con Llama 3.2 3B Instruct permite medir el efecto del ajuste fino sobre el comportamiento general.
- Prototipado de asistentes de compra: con contexto suficiente, se puede probar un flujo de recomendacion de productos en un entorno controlado, aunque sin garantias de calidad.
- Docencia y formacion: ejemplo practico de ciclo completo de fine-tuning con trazabilidad de datos y commits para cursos de aprendizaje automatico.
- Pruebas de infraestructura de despliegue: por su tamano (3,6 mil millones de parametros) es adecuado para validar pipelines de vLLM, TGI o llama.cpp antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia con contexto corto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; el formato safetensors es compatible con todos ellos.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3.606.752.256 | no disponible (base: 128.000) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 (128.000 con YaRN) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones | 128.000 | MIT | Hugging Face |

La comparacion con alternativas generalistas es desfavorable en cuanto a documentacion y validacion: este checkpoint carece de benchmarks, de model card detallada y de comunidad, mientras que los modelos citados publican evaluaciones y tienen uso extendido. Su interes es experimental, no competitivo.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.500 de 5.248, por lo que no representa el estado final del entrenamiento.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en ninguna tarea.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste fino, por lo que no se pueden evaluar sesgos introducidos.
- Riesgo de alucinacion: inherente a los modelos de 3.000 millones de parametros, agravado por la falta de evaluacion.
- Idiomas no declarados: se desconoce el soporte real mas alla del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue.
- Sin pipeline declarado ni descargas: no hay senales de validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.4500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Entorno WebShop: no disponible en la informacion proporcionada
