# pacyuzu/kinyamath-qwen3-4b

## Resumen

Kinyamath-qwen3-4b es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba, especializado en resolver problemas de matematicas de primaria redactados en kinyarwanda y en explicar cada paso en ese mismo idioma. Lo desarrolla el equipo liderado por pacyuzu16 en el marco de la competicion White Circle Halo (track ft-hf), y su proposito es cubrir una laguna clara: los modelos multilingues generalistas rinden muy mal en razonamiento matematico en kinyarwanda, un idioma de bajos recursos con escasa presencia en los corpus de entrenamiento.

El modelo parte de una arquitectura transformer densa de 4.022.468.096 parametros (aproximadamente 4B) y hereda la ventana de contexto de la familia Qwen3. El ajuste se realizo con supervision completa (SFT) sobre 5.359 problemas de GSM8K traducidos automaticamente al kinyarwanda y filtrados por preservacion de cifras y deteccion de idioma. El resultado es una mejora sustancial frente al modelo base: la precision en AfriMGSM-kin pasa del 3,2 % al 33,9 %, y la proporcion de respuestas correctas y ademas redactadas en kinyarwanda sube del 1,6 % al 31,6 %.

Su relevancia actual radica en que demuestra que un ajuste fino relativamente barato (unos 6 minutos en una sola H100) sobre un modelo de 4B puede multiplicar por diez el rendimiento en una tarea de razonamiento en un idioma africano de bajos recursos, manteniendo la licencia Apache 2.0 del modelo base. Es un caso practico de como adaptar modelos abiertos a lenguas minorizadas sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion estandar tipo GGUF/AWQ por ser transformer denso, pero el autor no la documenta) |
| Idiomas soportados | kinyarwanda (rw); el modelo base soporta multilingue, pero el ajuste esta orientado a rw |
| Licencia | apache-2.0 (con advertencia sobre los datos de entrenamiento, ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune, no LoRA) de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros. El entrenamiento uso 3 epochs con tasa de aprendizaje 2e-5 y schedule coseno, filas empaquetadas de 2.048 tokens, sobre una unica GPU H100 durante unos 6 minutos. Los hiperparametros se seleccionaron sobre un conjunto de validacion de 223 preguntas de GSM8K que nunca entraron en entrenamiento y que fueron traducidas por Gemini; de cinco configuraciones probadas, 3 epochs a 2e-5 obtuvo el mejor resultado en validacion (42,8 % frente a 36,3 % de 2 epochs a 1e-5).

Los datos de entrenamiento son las preguntas y soluciones paso a paso de GSM8K, traducidas automaticamente con facebook/nllb-200-3.3B. Solo se conservo una traduccion si preservaba todas las cifras y se detectaba como kinyarwanda, lo que dejo 5.359 problemas con solucion (dataset pacyuzu/kinyamath-gsm8k-rw). El modelo se entrena para razonar paso a paso en kinyarwanda y cerrar con la respuesta final en formato `\boxed{}`. No se documenta uso de RLHF ni DPO; se trata exclusivamente de SFT supervisado.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en kinyarwanda.
- Resolucion de problemas de matematicas de primaria (aritmetica, problemas de enunciado) con explicacion de cada paso.
- Salida estructurada de la respuesta final en `\boxed{}`, lo que facilita la evaluacion automatica.
- Respuesta en kinyarwanda de forma consistente: el 93,7 % de las respuestas se emiten en ese idioma, frente al 20,3 % del modelo base.
- Capacidad de generalizacion a problemas con contexto ruandes fresco, no vistos en entrenamiento (90,4 % de precision).
- Hereda las capacidades conversacionales y de instrucciones del modelo base Qwen3-4B-Instruct-2507, aunque el autor no las evalua tras el ajuste.
- Soporte de tool calling y function calling: no documentado especificamente para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este ajuste.
- Capacidades multilingues: limitadas al kinyarwanda en la practica; el rendimiento en ingles y en conversacion general no se midio tras el ajuste.

## Casos de uso

- Tutoria matematica en kinyarwanda para educacion primaria: el modelo resuelve el problema paso a paso y explica el razonamiento en el idioma del alumno, lo que lo hace adecuado para plataformas de aprendizaje en Ruanda y comunidades de la diaspora.
- Correccion automatica de ejercicios: la salida en `\boxed{}` permite extraer la respuesta final de forma programatica y compararla con la solucion esperada en un pipeline de evaluacion.
- Generacion de material didactico: producir explicaciones resueltas de problemas de aritmetica en kinyarwanda para libros de texto o bancos de ejercicios, partiendo de un enunciado en ese idioma.
- Asistente de refuerzo escolar offline: al ser un modelo de 4B, puede desplegarse en hardware modesto o incluso en entornos con conectividad limitada, un requisito habitual en escuelas rurales.
- Investigacion en NLP de bajos recursos: sirve como referencia de ajuste fino eficiente (6 minutos en una H100) para experimentos de adaptacion de modelos abiertos a lenguas africanas.
- Evaluacion comparativa de tecnicas de traduccion y filtrado de datos: el pipeline de traduccion con NLLB-200 mas filtrado por cifras e idioma es reutilizable para construir datasets matematicos en otras lenguas de bajos recursos.
- Prototipado de asistentes conversacionales en kinyarwanda: aunque el ajuste se centra en matematicas, hereda la capacidad conversacional del modelo base para dialogos guiados de resolucion de problemas.

## Benchmarks y rendimiento

Resultados publicados por el autor, medias de 3 semillas de muestreo (temperatura 0,7, top_p 0,95, maximo 1.024 tokens nuevos). Ninguno de los conjuntos de evaluacion se uso en entrenamiento.

| Metrica | Qwen3-4B-Instruct-2507 | Kinyamath-qwen3-4b |
|---|---|---|
| Precision en AfriMGSM-kin | 3,2 % | 33,9 % |
| Correcto y ademas en kinyarwanda | 1,6 % | 31,6 % |
| Respuestas en kinyarwanda | 20,3 % | 93,7 % |
| Precision en problemas frescos con contexto ruandes | 29,0 % | 90,4 % |

AfriMGSM-kin corresponde a los 250 problemas de test de kinyarwanda traducidos por humanos del dataset masakhane/afrimgsm. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K en ingles) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) los 4.022 millones de parametros ocupan aproximadamente 8 GB de pesos, por lo que se necesitan en torno a 10-12 GB de VRAM contando cache de contexto. En cuantizacion de 8 bits baja a unos 4-5 GB y en 4 bits a unos 2,5-3 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en una H100. Para inferencia, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) ejecutan el modelo en fp16 con holgura; una RTX 4060 Ti de 16 GB o una RTX 4070 de 12 GB pueden ejecutarlo en fp16 justo o en cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors, al ser un transformer denso estandar de la familia Qwen3.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision AfriMGSM-kin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinyamath-qwen3-4b | 4,02B | no disponible | 33,9 % | apache-2.0 (con caveat de datos) | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 3,2 % | apache-2.0 | Hugging Face |
| Modelos multilingues generalistas de ~4-8B | variable | variable | no disponible | variable | Hugging Face |

El autor solo compara con el modelo base; no se dispone de datos de otros ajustes especializados en kinyarwanda en la informacion proporcionada. La comparativa con alternativas de la misma categoria (ajustes matematicos en lenguas africanas) queda como no disponible.

## Limitaciones y advertencias

- El texto de entrenamiento es traduccion automatica, por lo que su redaccion es mas estrecha y menos natural que el kinyarwanda real; puede producir formulaciones poco idiomaticas.
- El rendimiento en matematicas en ingles y en conversacion general no se midio tras el ajuste fino, por lo que no se debe asumir que conserva las capacidades del modelo base en esas areas.
- Riesgo de alucinacion en problemas fuera del dominio de primaria o con enunciados ambiguos; el modelo esta entrenado especificamente para problemas de enunciado de nivel escolar.
- Advertencia de licencia: aunque el modelo se publica como apache-2.0, los datos de entrenamiento derivan de la salida de NLLB-200, que es CC-BY-NC-4.0 (no comercial). El propio autor recomienda revisar esa licencia antes de cualquier uso comercial.
- El modelo espera un system prompt concreto en kinyarwanda; usarlo con otro system prompt puede degradar la calidad y la consistencia del idioma de salida.
- La ventana de contexto no se documenta en la model card; conviene verificar la del modelo base antes de desplegarlo con entradas largas.
- No se documentan sesgos especificos, pero al entrenar sobre GSM8K traducido hereda los sesgos y el estilo del corpus original y de la traduccion automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/pacyuzu/kinyamath-gsm8k-rw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Halo (framework de SFT): https://github.com/whitecircle/halo
- Dataset AfriMGSM: https://huggingface.co/datasets/masakhane/afrimgsm
- Modelo de traduccion NLLB-200-3.3B: https://huggingface.co/facebook/nllb-200-3.3B
