# strAlnn022/atmabot-gpt2-medium-NamaKEL

## Resumen

atmabot-gpt2-medium-NamaKEL es un ajuste fino (fine-tuning) de tipo instruccion del modelo base gpt2-medium, desarrollado por el usuario strAlnn022 en el marco de un proyecto academico de aprendizaje profundo (grupo Bherloren_Group). El modelo parte de la arquitectura transformer decoder-only de GPT-2 en su variante medium, con 355 millones de parametros, y ha sido entrenado sobre el dataset publico alpaca-cleaned de yahma, que contiene instrucciones y respuestas en ingles en formato Alpaca. El resultado es un modelo de generacion de texto conversacional orientado a instrucciones, con una perdida de validacion de 1,8896.

La relevancia de este modelo es limitada y de caracter educativo: no se trata de un lanzamiento de un laboratorio de IA, sino de un artefacto de un proyecto de asignatura. No hay informacion publicada sobre benchmarks, idiomas soportados, licencia ni pipeline de inferencia. El repositorio ocupa 0,7 GB y los pesos se distribuyen como state_dict de PyTorch dentro de un fichero HDF5, lo que condiciona su uso a la aplicacion Streamlit del grupo autor.

Para un desarrollador o investigador externo, el interes practico es bajo: el modelo no esta pensado para produccion, carece de documentacion tecnica detallada y su formato de pesos no es directamente compatible con los runners habituales (vLLM, llama.cpp, TGI) sin conversion previa. Se describe aqui como referencia y por completitud del catalogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium) |
| Parametros totales | 355 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base gpt2-medium soporta 1024 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | state_dict de PyTorch dentro de HDF5 (`MODEL_LLM_CHAT_Bherloren_Group.h5`) |

## Arquitectura y entrenamiento

La arquitectura es la de gpt2-medium: un transformer decoder-only con 24 capas, 16 cabezas de atencion y una dimension de representacion de 1024, es decir, 355 millones de parametros. El modelo se ha ajustado mediante aprendizaje supervisado sobre el dataset alpaca-cleaned, una version depurada del dataset Alpaca de Stanford con instrucciones y respuestas en ingles. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO ni hiperparametros de entrenamiento.

El unico dato cuantitativo de entrenamiento publicado es la perdida de validacion (1,8896). No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento. El formato de pesos es un state_dict serializado en HDF5, lo que implica que la carga requiere reconstruir la clase del modelo (por ejemplo, con `transformers` y `h5py`) y no es directamente compatible con formatos estandar como safetensors o GGUF.

## Capacidades

- Generacion de texto autoregresiva en el estilo de GPT-2 medium.
- Seguimiento basico de instrucciones en formato Alpaca (entrada/salida), segun el dataset de ajuste.
- Generacion de respuestas conversacionales de un solo turno; no se documenta gestion de dialogos multi-turno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el dataset de ajuste es en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Generacion de codigo y matematicas: no evaluada en la informacion disponible.

## Casos de uso

- Demostracion academica de fine-tuning instruccional: el modelo sirve como ejemplo de pipeline completo (dataset Alpaca, ajuste de gpt2-medium, serializacion en HDF5) para estudiantes que replican el proyecto.
- Prototipo de chatbot de un solo turno en Streamlit: la model card indica que los pesos alimentan la aplicacion del grupo, por lo que su uso natural es esa demo interna.
- Generacion de respuestas cortas en ingles para tareas de instruccion simples (resumen, reescritura, preguntas factuales basicas), dentro de las limitaciones de un modelo de 355M.
- Baseline de comparacion en experimentos docentes: permite contrastar el efecto del fine-tuning frente al gpt2-medium original en una tarea de instrucciones.
- Pruebas de conversion de formato: util para practicar la conversion de state_dict HDF5 a safetensors o a un formato compatible con `transformers`.
- Evaluacion de riesgos de modelos pequenos: sirve para estudiar alucinacion y sesgos en modelos de baja capacidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion de 1,8896 reportada por el autor, que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB solo para pesos (355M x 4 bytes), mas activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: al estar en formato HDF5 con state_dict, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI; requiere conversion previa a safetensors y carga con `transformers` o PyTorch nativo. La aplicacion prevista es Streamlit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| atmabot-gpt2-medium-NamaKEL | 355M | no disponible | no disponible | state_dict HDF5 | repo HF, 0 descargas |
| gpt2-medium (OpenAI) | 355M | 1024 tokens | MIT | safetensors / PyTorch | ampliamente disponible |
| Alpaca fine-tunes sobre GPT-2 (varios) | 124M-355M | 1024 tokens | variable | safetensors / PyTorch | comunidad HF |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de gpt2-medium y del dataset Alpaca; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: alto, propio de un modelo de 355M ajustado con un dataset pequeno; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto e idioma: el contexto no esta documentado (el base soporta 1024 tokens); el ajuste es en ingles, por lo que el rendimiento en castellano es previsiblemente pobre.
- Restricciones de licencia: la licencia no esta indicada, lo que impide asumir uso comercial; debe contactarse con el autor antes de cualquier uso fuera del ambito academico.
- Formato de pesos no estandar (HDF5 con state_dict): requiere conversion manual y no es compatible con runners de produccion sin trabajo adicional.
- Sin pipeline declarado, sin descargas y sin likes: no hay evidencia de uso o validacion externa.
- Perdida de validacion de 1,8896 sin contexto de comparacion: no permite concluir calidad relativa.
- No apto para produccion sin evaluacion adicional de calidad, seguridad y licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strAlnn022/atmabot-gpt2-medium-NamaKEL
- Dataset de ajuste (alpaca-cleaned): https://huggingface.co/datasets/yahma/alpaca-cleaned
- Modelo base gpt2-medium: https://huggingface.co/gpt2-medium
