# wangchong123321/HARP-Math-Llama-3.1-8B-DPO

## Resumen

HARP-Math-Llama-3.1-8B-DPO es un ajuste fino mediante DPO (Direct Preference Optimization) del modelo Llama-3.1-8B de Meta, desarrollado por el usuario wangchong123321 dentro del proyecto HARP-Math. Su propósito no es resolver problemas matematicos, sino generar enunciados de problemas de matematicas de bachillerato chino sujetos a cuatro restricciones simultaneas: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH. El modelo produce cada problema con el formato "enunciado / analisis / respuesta", cerrado con la marca `【命题结束】`.

El entrenamiento parte del backbone Llama-3.1-8B, pasa por un SFT mixto de HARP-Math con 25.021 ejemplos y culmina en este paso de DPO con 1.500 pares de preferencia, donde la respuesta elegida es una version revisada que cumple las condiciones y la rechazada es un candidato defectuoso de la generacion original. Los pesos se distribuyen ya fusionados en bf16 (8.030.261.248 parametros, 16,1 GB en el repositorio), listos para cargar con transformers.

Es relevante ahora porque ejemplifica un caso de uso muy concreto y poco cubierto: la generacion condicionada de problemas matematicos con control fino de atributos pedagogicos, un componente util para bancos de ejercicios, evaluacion adaptativa y pipelines de datos sinteticos. El alcance es estrecho: el modelo esta orientado al chino y no sustituye a un solucionador matematico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con LoRA + DPO |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (cutoff de entrenamiento); la arquitectura base soporta 131.072 |
| Tipos de cuantizacion | No se publican pesos cuantizados; el entrenamiento uso LoRA r16 en 4-bit NF4. Compatible con cuantizacion posterior (GGUF, AWQ, GPTQ) por ser un modelo Llama 3.1 |
| Idiomas soportados | Chino (zh), segun la model card |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de Llama-3.1-8B (transformer decoder-only con RoPE, GQA y activacion SwiGLU) sin cambios estructurales. La cadena de entrenamiento documentada es: Llama-3.1-8B base, seguido de un SFT mixto de HARP-Math con 25.021 ejemplos y, finalmente, un paso de DPO con 1.500 pares de preferencia. Los pesos finales se presentan fusionados en bf16.

El DPO se ejecuto con LoRA de rango 16 y alpha 32 sobre cuantizacion 4-bit NF4, con beta = 0,1, perdida sigmoid, pref_ftx = 0, learning rate 1e-6, una epoca y 94 pasos totales, en 2 x RTX 4090 de 24 GB, con longitud de corte de 4.096 tokens y precision bf16. Cada par de preferencia comparte la misma condicion de generacion: la respuesta elegida es la version revisada que supera los criterios y la rechazada es un candidato con defectos del conjunto original. El filtrado de preferencias se apoyo en una evaluacion de siete dimensiones realizada por GPT-6.1 Sol, con ruido de juicio reconocido por el autor. El conjunto de condiciones de cada backbone es propio (1.500 condiciones, distintas entre los tres backbones del proyecto).

## Capacidades

- Generacion de problemas de matematicas en chino bajo cuatro restricciones simultaneas: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH.
- Salida estructurada en tres secciones (enunciado, analisis, respuesta) con terminador explicito `【命题结束】`, lo que facilita el parseo automatico.
- Generacion en modo conversacional con plantilla de chat de Llama 3; parametros recomendados: temperature 0,8 y max_new_tokens 4096.
- Capacidad de ajuste fino adicional sobre los pesos publicados (formato safetensors estandar compatible con transformers y text-generation-inference).
- Soporte de despliegue en TGI y en endpoints compatibles, segun las etiquetas del repositorio.
- No esta disenado como solucionador de problemas: el autor indica explicitamente que no es un modelo general de resolucion matematica.
- Soporte multilingue limitado: la model card declara unicamente chino; no se documentan capacidades en otros idiomas.
- No se documentan tool calling, function calling, modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso

- Generacion de bancos de ejercicios para secundaria y bachillerato en China: el modelo recibe las cuatro restricciones pedagogicas y devuelve problemas etiquetados por dificultad y competencia, aptos para importar directamente a una plataforma de ejercicios.
- Evaluacion adaptativa: al generar bajo demanda problemas de un punto de conocimiento y una dificultad concretos, se puede construir una prueba personalizada para cada alumno en funcion de su perfil de errores.
- Datos sinteticos para entrenar tutores matematicos: los problemas con enunciado, analisis y respuesta sirven como pares instruccion-respuesta para ajustar modelos de resolucion o de explicacion paso a paso.
- Creacion de conjuntos de evaluacion controlados: la condicionalidad permite medir la capacidad de un modelo resolutor por punto de conocimiento y nivel de dificultad, controlando el sesgo de distribucion.
- Curacion de temarios y materiales docentes: generacion masiva de variantes de un mismo tipo de problema para libros de texto o guias de estudio, con revision humana posterior usando el campo de analisis.
- Investigacion en generacion condicionada: reproduccion del pipeline SFT + DPO del proyecto HARP-Math sobre un backbone publico de 8 B, util como linea base en trabajos de alineacion con preferencias en tareas de generacion estructurada.
- Deteccion de defectos en problemas generados: dado que el proceso de DPO contrasta versiones revisadas con versiones defectuosas, el modelo puede usarse como generador de candidatos positivos que alimenten clasificadores de calidad de enunciados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: los pesos ocupan unos 16,1 GB; se recomienda al menos 18-20 GB de VRAM. Cabe en una RTX 4090 de 24 GB o en una A100/H100 de 40-80 GB.
- Inferencia cuantizada: en 8 bits el modelo ronda los 8 GB y en 4 bits (NF4 o GGUF Q4) aproximadamente 4,5-5 GB, lo que permite ejecutarlo en GPUs de consumo como RTX 3080/3090, RTX 4060 Ti 16 GB o RTX 4070.
- Contexto: el entrenamiento uso un corte de 4.096 tokens; aunque la arquitectura base admite 131.072, no hay evidencia de comportamiento fiable por encima de 4.096 en este ajuste.
- Despliegue: transformers, text-generation-inference (TGI), endpoints compatibles y, por la familia Llama 3.1, vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Entrenamiento: el paso DPO se ejecuto en 2 x RTX 4090 de 24 GB con LoRA r16 en 4-bit NF4, 94 pasos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Llama-3.1-8B-DPO | 8,03 B | 4.096 (entrenamiento) | Generacion de problemas matematicos en chino con restricciones | Llama 3.1 Community License | Hugging Face (169 descargas) |
| meta-llama/Llama-3.1-8B | 8,03 B | 131.072 | Modelo base generalista | Llama 3.1 Community License | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 131.072 | Chat e instrucciones generales | Llama 3.1 Community License | Hugging Face |

La comparativa con ajustes especificos de generacion de problemas matematicos en chino de tamano 8 B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance estrecho: esta orientado a la generacion de problemas de matematicas de bachillerato chino bajo condiciones; el autor advierte de que no es un modelo general de resolucion matematica.
- Idioma: solo se declara chino; el rendimiento en castellano u otros idiomas no esta evaluado ni documentado.
- Ruido en las preferencias: el filtrado de los pares DPO se basa en una evaluacion automatica de siete dimensiones con GPT-6.1 Sol, y el autor reconoce explicitamente que existe ruido de juicio, lo que puede trasladar sesgos de ese evaluador al modelo.
- Contexto efectivo: el corte de entrenamiento es de 4.096 tokens; usar ventanas mayores no es recomendable sin validacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones de exactitud matematica de las respuestas generadas, por lo que la correccion de los enunciados y soluciones debe verificarse antes de uso en produccion.
- Restricciones de licencia: Llama 3.1 Community License obliga a conservar la denominacion "Llama" y la atribucion "Built with Llama", e impone las condiciones de uso establecidas por Meta.
- Sin evaluacion externa: la ficha del repositorio no incluye benchmarks ni comparaciones; el modelo tiene 169 descargas y 0 likes, sin validacion comunitaria documentada.
- Unidad de salida: el uso requiere parsear el terminador `【命题结束】`; la ausencia de ese terminador puede indicar truncamiento por el limite de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Llama-3.1-8B-DPO
- Dataset del proyecto (1.500 pares de preferencia y puntuaciones en siete dimensiones): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Tabla de auditoria de los pares rechazados: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500/blob/main/review/audit/llama_1500.csv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
