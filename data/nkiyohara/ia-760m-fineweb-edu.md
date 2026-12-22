# nkiyohara/ia-760m-fineweb-edu

## Resumen

Interdomain Attention 760M · FineWeb-Edu es un modelo de lenguaje causal de tipo base desarrollado por Naoki Kiyohara y colaboradores, presentado en el articulo arXiv:2605.24330 (ICLR 2027). Propone una arquitectura denominada Interdomain Attention (Base IA) que combina mecanismos de espacio de estados (SSM, concretamente S4D) con una memoria recurrente de claves y una segunda memoria de valores, de modo que el estado de inferencia ocupa un numero fijo de bytes independiente de la longitud del prefijo.

El modelo tiene 781.498.752 parametros, 24 capas, anchura 1.536, 16 cabezas de 96 dimensiones y 64 modos S4D por cabeza, con una proyeccion de salida no atada de 32.000 tokens. Se entreno sobre 14.999.879.680 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens. Su relevancia radica en que explora una alternativa a la atencion cuadratica clasica con coste de memoria constante por secuencia, lo que interesa para evaluar arquitecturas hibridas SSM/atenccion en tareas de modelado de lenguaje.

Es un checkpoint base sin ajuste por instrucciones ni RLHF, orientado a completar texto y a servir como referencia reproducible para investigacion sobre arquitecturas de memoria recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interdomain Attention (Base IA), decoder causal con S4D y memoria recurrente clave-valor |
| Parametros totales | 781.498.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con secuencias de 4.096 tokens; memoria fija independiente de la longitud del prefijo (38.633.472 bytes por secuencia en FP32) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (tokenizador Llama 2 de 32.000 tokens; sin evaluacion multilingue publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo implementa Base IA (Interdomain Attention), una arquitectura de decoder causal en la que cada query lee una memoria recurrente de claves para combinar informacion procedente de una segunda memoria de valores. Las dos memorias y los historiales de convolucion ocupan 38.633.472 bytes por secuencia en FP32, cantidad independiente de la longitud del prefijo (excluyendo pesos, activaciones y logits). El decoder consta de 24 capas, anchura 1.536, 16 cabezas de 96 dimensiones y 64 modos S4D por cabeza, con proyeccion de salida no atada de 32.000 tokens. El tokenizador utilizado es el externo de Llama 2 (no se incluyen activos del tokenizador en el repositorio).

El entrenamiento empleo 14.999.879.680 tokens del subconjunto FineWeb-Edu 100BT, con orden aleatorio y secuencias de 4.096 tokens. La evaluacion de escalado reporta la mejor perplejidad de validacion durante el entrenamiento, con 200 iteraciones de validacion por medida. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base. El checkpoint exportado final corresponde al paso 28.610.

## Capacidades

- Generacion de texto por completado autoregresivo (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje causal con perplejidad de validacion de 9,49 en el checkpoint exportado.
- Memoria recurrente de coste fijo por secuencia, lo que permite procesar prefijos largos sin crecimiento del estado de memoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no hay ajuste para ello).
- Capacidades multilingues: no disponible; no se han publicado evaluaciones por idioma.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas SSM e hibrigas: el modelo sirve como implementacion de referencia reproducible de Base IA con codigo publico (v1.0.0) y checkpoint exportado, util para comparar perplejidad frente a transformers clasicos en FineWeb-Edu.
- Experimentos de eficiencia de memoria en secuencias largas: al mantener un estado de 38.633.472 bytes por secuencia en FP32 independiente del prefijo, es adecuado para estudiar el compromiso entre coste de memoria y capacidad de recuperacion de informacion.
- Completado de texto en dominios educativos: entrenado sobre FineWeb-Edu, puede emplearse para generar continuaciones de texto tecnico o divulgativo en tareas de evaluacion offline.
- Generacion de datos sinteticos para preentrenamiento: su naturaleza de modelo base permite producir continuaciones de texto para aumentar corpus, siempre con revision posterior.
- Banco de pruebas para cuantizacion y despliegue: con 781M de parametros y pesos en safetensors, es un candidato manejable para validar pipelines de inferencia y cuantizacion en PyTorch.
- Estudio de recuperacion exacta en memoria fija: la model card advierte de que la memoria fija puede descartar detalles necesarios para recuperacion exacta, por lo que es util para medir ese limite en tareas de copia o recuperacion de hechos.
- Base para ajuste fino posterior: al estar bajo Apache 2.0, puede servir de punto de partida para fine-tuning supervisado en tareas concretas, aunque requerira adaptar el codigo de inferencia.

## Benchmarks y rendimiento

| Evaluacion FineWeb-Edu | Paso | NLL | Perplejidad |
|---|---:|---:|---:|
| Mejor del run (paper) | 25.000 | 2,189953 | 8,93 |
| Checkpoint exportado final | 28.610 | 2,249816 | 9,49 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, con 781M de parametros en FP32 los pesos ocupan aproximadamente 3,1 GB (coincide con el tamano del repo), mas el estado recurrente de 38,6 MB por secuencia y las activaciones.
- GPU recomendadas: no disponible. El modelo se distribuye para PyTorch y no se documentan GPU concretas (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no confirmado por el autor; por tamano de pesos es plausible en GPU de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: el quickstart oficial usa el paquete de referencia `interdomain_attention` con `IALanguageModel.from_pretrained` y `transformers.AutoTokenizer` (tokenizador Llama 2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interdomain Attention 760M (este) | 781.498.752 | 4.096 tokens de entrenamiento; memoria fija | Base IA con S4D y memoria recurrente | Apache 2.0 | Hugging Face, codigo de referencia v1.0.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base entrenado para completar texto; puede generar contenido falso, sesgado u ofensivo.
- La memoria fija puede descartar detalles necesarios para recuperacion exacta; se recomienda evaluar recall y precision en los datos de uso previsto antes de desplegar.
- No hay ajuste por instrucciones, RLHF ni DPO; no debe esperarse comportamiento de asistente ni seguimiento fiable de instrucciones.
- No se han publicado evaluaciones multilingues ni por idioma; el soporte linguistico real no esta verificado.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue en produccion sin trabajo adicional.
- El tokenizador es externo (Llama 2) y esta sujeto al Llama 2 Community License Agreement; no se incluyen activos del tokenizador en el repositorio y requiere acceso autenticado al Hub.
- Los datos de entrenamiento (FineWeb-Edu) se distribuyen bajo ODC-By 1.0; revisar atribucion en el fichero NOTICE.
- No hay benchmarks estandar publicados, por lo que no es posible comparar su calidad con modelos de tamano similar mas alla de la perplejidad en FineWeb-Edu.
- El modelo tiene 84 descargas y 0 likes en el Hub, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/nkiyohara/ia-760m-fineweb-edu
- Paper: https://arxiv.org/abs/2605.24330
- Codigo de referencia (v1.0.0): https://github.com/nkiyohara/interdomain-attention/tree/v1.0.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
