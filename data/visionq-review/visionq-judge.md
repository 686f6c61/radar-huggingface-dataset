# visionq-review/VisionQ-Judge

## Resumen

VisionQ-Judge es un conjunto de adaptadores LoRA publicados por el usuario visionq-review sobre el modelo base google/gemma-4-E4B-it. El modelo se ha ajustado mediante DPO (Direct Preference Optimization) para una tarea muy especifica: dado un articulo cientifico con una figura de comparacion cualitativa, identificar cual de los metodos comparados es el que los autores afirman como ganador. Se trata, por tanto, de un modelo especializado en "VLM-as-judge" (modelo de vision-lenguaje usado como juez), no de un asistente generalista.

El entrenamiento se realizo sobre 13.394 pares de evidencia simetricos en todos los ordenes ciclicos de opciones, durante una epoca, con LoRA de rango 16 y alpha 32 aplicado a las capas de lenguaje y vision, beta 0.3 y tasa de aprendizaje 2e-5. El repositorio ocupa 0,5 GB e incluye tres subcarpetas (seed42, seed43 y seed44) correspondientes a tres semillas de entrenamiento.

Su relevancia es acotada pero clara: ofrece un punto de partida reproducible y con evaluacion publicada (61,0% de precision media frente al 50,4% del modelo base en 538 preguntas de VisionQ-MCQ) para tareas de evaluacion automatica de figuras cientificas. No hay informacion sobre el pipeline, los idiomas soportados ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre un modelo base de vision-lenguaje google/gemma-4-E4B-it |
| Parametros totales | No disponible (el repositorio contiene solo adaptadores LoRA; el modelo base no se incluye) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea fp16) |
| Idiomas soportados | No disponible |
| Licencia | gemma (terminos de uso de Gemma; los adaptadores son derivados de Gemma) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un conjunto de adaptadores LoRA de rango 16 y alpha 32 aplicados a las capas de lenguaje y vision del modelo base google/gemma-4-E4B-it. El ajuste se realizo con DPO (beta 0.3, learning rate 2e-5) durante una epoca sobre el split de entrenamiento de VisionQ-MCQ (2.687 preguntas, disjunto de validacion y test por articulo). Los pares de entrenamiento son pares de evidencia simetricos en todos los ordenes ciclicos de opciones (13.394 pares en total), lo que busca reducir el sesgo de posicion al evaluar opciones.

Se publican tres variantes correspondientes a las semillas 42, 43 y 44, con precisiones de test de 61,3%, 60,2% y 61,3% respectivamente sobre 538 preguntas de VisionQ-MCQ. La media de las tres semillas (61,0%) se compara en la Tabla 5 del articulo asociado con el 50,4% del modelo base (+10,6 puntos, intervalo bootstrap del 95% de +5,0 a +16,0). El autor advierte que las salidas en fp16 varian segun el tipo de GPU, por lo que las comparaciones deben hacerse sobre el mismo tipo de GPU. No se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Evaluacion de figuras de comparacion cualitativa en articulos cientificos: seleccionar el metodo que los autores afirman como ganador.
- Razonamiento multimodal limitado a la tarea de juicio visual descrita (VLM-as-judge).
- Procesamiento de imagen y texto mediante el procesador del modelo base (AutoProcessor).
- Capacidad de recibir contexto adicional (caption) y una instruccion anti-sesgo, segun el script de evaluacion (`--prepend-context --anti-bias-instruction`).
- No hay informacion sobre soporte de tool calling, function calling, agentes, modo de razonamiento (thinking), audio u otras capacidades generales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision automatica de figuras en articulos cientificos: dado un PDF o una imagen de figura comparativa y las opciones de metodos, el adaptador selecciona el metodo que los autores declaran como mejor, reduciendo el trabajo manual en revisiones sistematicas.
- Control de calidad editorial: en un flujo de publicacion, comprobar que la figura de comparacion y el texto del articulo son coherentes respecto al metodo destacado.
- Extraccion estructurada de conclusiones visuales: integrar el juez en un pipeline que convierta figuras comparativas en etiquetas textuales para bases de datos de resultados experimentales.
- Evaluacion de modelos de vision-lenguaje: usar VisionQ-Judge como referencia para medir si otros VLM interpretan correctamente figuras cientificas.
- Filtrado de articulos en bases de conocimiento: priorizar articulos cuyo metodo ganador coincide con un criterio de interes (por ejemplo, un tipo de arquitectura) a partir de sus figuras.
- Reproduccion de experimentos de investigacion: las tres semillas y el script `judge/evaluate.py` permiten reproducir la evaluacion con los mismos parametros (contexto, instruccion anti-sesgo, fp16, tamano de imagen 512).
- Analisis de sesgo de posicion: los pares simetricos en todos los ordenes ciclicos permiten estudiar la sensibilidad del modelo al orden de las opciones.

## Benchmarks y rendimiento

| Modelo | Precision en VisionQ-MCQ (538 preguntas) |
|---|---|
| VisionQ-Judge (media de 3 semillas) | 61,0% |
| VisionQ-Judge seed42 | 61,3% |
| VisionQ-Judge seed43 | 60,2% |
| VisionQ-Judge seed44 | 61,3% |
| Modelo base google/gemma-4-E4B-it | 50,4% |

La diferencia reportada es de +10,6 puntos, con un intervalo bootstrap del 95% de +5,0 a +16,0. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio solo contiene adaptadores LoRA de 0,5 GB, pero la inferencia requiere cargar el modelo base google/gemma-4-E4B-it en fp16 (el ejemplo usa `torch_dtype="float16"` y `device_map="auto"`).
- GPU recomendadas: no disponible; el autor indica que las salidas en fp16 varian segun el tipo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el ejemplo oficial usa transformers (AutoProcessor, AutoModelForImageTextToText) junto con peft (PeftModel). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionQ-Judge (LoRA sobre gemma-4-E4B-it) | No disponible (adaptadores LoRA) | No disponible | 61,0% en VisionQ-MCQ | gemma | Hugging Face (visionq-review/VisionQ-Judge) |
| google/gemma-4-E4B-it (modelo base) | No disponible | No disponible | 50,4% en VisionQ-MCQ | gemma | Hugging Face |
| Otras alternativas de VLM-as-judge | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea de juicio de figuras comparativas; no es un asistente generalista y su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: no se han publicado analisis especificos; la tarea se limita a elegir entre opciones, lo que reduce pero no elimina el riesgo.
- Sensibilidad al orden de las opciones: aunque se entreno con pares simetricos en todos los ordenes ciclicos, no se reportan metricas de consistencia por posicion.
- Variabilidad numerica: las salidas en fp16 cambian segun el tipo de GPU, por lo que las comparaciones deben hacerse sobre el mismo hardware.
- Licencia: los adaptadores son derivados de Gemma y siguen los terminos de uso de Gemma; es necesario revisar las restricciones para uso comercial.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- El repositorio no incluye el modelo base, solo los adaptadores; es imprescindible descargar google/gemma-4-E4B-it.
- No se han publicado resultados de benchmarks generales ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/visionq-review/VisionQ-Judge
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de uso de Gemma: no disponible en la informacion proporcionada
- Articulo asociado (Tabla 5): no disponible en la informacion proporcionada
- Repositorio de codigo (`judge/evaluate.py`, `judge/train.sh`, `results/judge/test/Cfix_s4*`): no disponible en la informacion proporcionada
