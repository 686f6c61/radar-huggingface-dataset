# wangchong123321/HARP-Math-Llama-3.1-8B-DPO

## Resumen

HARP-Math-Llama-3.1-8B-DPO es un ajuste fino del modelo base meta-llama/Llama-3.1-8B desarrollado en el marco del proyecto HARP-Math, orientado especificamente a la generacion de problemas de matematicas de bachillerato chino bajo restricciones condicionales. El modelo no es un solucionador de problemas matematicos general, sino una herramienta de autoria: recibe cuatro restricciones (punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH) y produce un enunciado completo con formato de enunciado, resolucion y respuesta.

El entrenamiento sigue una cadena de dos etapas: primero un SFT mixto sobre 25.021 ejemplos y despues un ajuste DPO sobre 1.501 pares de preferencia, donde la respuesta elegida es una version revisada que cumple los criterios y la rechazada es un candidato defectuoso de la generacion original. El resultado es un checkpoint merged en bf16 completo, listo para cargarse directamente con transformers sin necesidad de aplicar adaptadores LoRA.

Con 8.030 millones de parametros, licencia Llama 3.1 Community y un enfoque idiomatico exclusivamente en chino, el modelo es relevante para equipos que construyen bancos de ejercicios de matematicas o pipelines de evaluacion educativa en ese idioma, y menos util fuera de ese nicho concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cutoff de entrenamiento); el modelo base soporta hasta 131.072, pero el ajuste se realizo con cutoff 4096 |
| Tipos de cuantizacion | El repositorio distribuye pesos bf16; el entrenamiento uso LoRA 4bit NF4, pero no se publican versiones cuantizadas GGUF/AWQ/GPTQ |
| Idiomas soportados | Chino (zh) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (bf16 merged) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 de 8B, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales. El ajuste se realizo en dos fases. La primera, un SFT mixto sobre 25.021 ejemplos, y la segunda un DPO con 1.501 pares de preferencia construidos a partir de las mismas condiciones de enunciado: el par chosen corresponde a la version revisada que cumple los criterios, mientras que el rejected es un candidato con defectos de la generacion original. Los conjuntos de condiciones son propios de cada backbone y no se solapan entre los tres modelos del proyecto.

La configuracion de DPO emplea LoRA con r=16, alpha=32, cuantizacion 4bit NF4, beta=0.1, perdida sigmoide y pref_ftx=0.1, con learning rate 1e-6, una epoca y 94 pasos totales sobre 2x RTX 4090 de 24 GB. El entrenamiento se hizo en bf16 con cutoff de 4096 tokens. Los pesos finales se fusionaron en bf16 completo. La seleccion de pares dependio de un juez externo (qwen-plus) con puntuacion en siete dimensiones, lo que introduce ruido de etiquetado reconocido por el autor.

## Capacidades

- Generacion de problemas de matematicas de bachillerato chino condicionados por cuatro restricciones: punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH.
- Produccion de enunciados estructurados en tres bloques (enunciado, resolucion, respuesta) cerrados con el marcador `【命题结束】`.
- Generacion de texto conversacional segun la plantilla de chat de Llama 3.
- Razonamiento matematico limitado al contexto de autoria de problemas; no esta disenado como solucionador general.
- Soporte multilingue restringido en la practica al chino.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de bancos de ejercicios para plataformas educativas chinas: el modelo produce problemas completos con resolucion y respuesta a partir de una especificacion de conocimiento, dificultad y competencia, lo que permite poblar catalogos de forma semiautomatica.
- Creacion de evaluaciones por competencia: al condicionar por competencia matematica y categoria MATH, se pueden generar conjuntos alineados con marcos curriculares concretos para examenes estandarizados.
- Aumento de datos para entrenar correctores automaticos: los pares enunciado-resolucion generados sirven como corpus para modelos de verificacion de pasos.
- Prototipado de asistentes docentes: integrado en una interfaz de chat con plantilla Llama 3, permite a un profesor solicitar variantes de un problema ajustando dificultad y punto de conocimiento.
- Generacion de distractores y variantes: partiendo de un enunciado base, el modelo puede producir versiones con distinto nivel de dificultad para pruebas adaptativas.
- Investigacion en alineacion con DPO en dominios educativos: el par SFT+DPO y el registro de auditoria de 1.501 pares ofrecen un caso reproducible para estudiar el efecto del DPO en tareas de generacion condicionada.
- Filtrado y curacion de contenido matematico: el formato de salida fijo facilita el parseo automatico y la validacion por reglas en pipelines de publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 24 GB o mas para contexto largo.
- VRAM estimada en cuantizacion 8 bit: en torno a 8-9 GB de pesos; en 4 bit, alrededor de 4-5 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue concurrente; RTX 4090 24 GB para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en bf16 y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bit con herramientas externas.
- Opciones de despliegue: transformers (soporte nativo, tag text-generation-inference y endpoints_compatible), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Llama-3.1-8B-DPO | 8,03 B | 4096 (entrenamiento) | Generacion de problemas de matematicas en chino | Llama 3.1 Community | Hugging Face y ModelScope |
| meta-llama/Llama-3.1-8B | 8,03 B | 131.072 | Modelo generalista | Llama 3.1 Community | Hugging Face |
| Qwen2.5-Math-7B | 7 B aprox. | no disponible en esta ficha | Razonamiento matematico | no disponible en esta ficha | Hugging Face |
| Modelos de generacion de problemas matematicos en chino | no disponible | no disponible | Autoria de ejercicios | no disponible | no disponible |

La comparacion con alternativas especificas de generacion de problemas matematicos en chino no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un solucionador general de matematicas: su uso previsto es la generacion de problemas bajo restricciones, y su rendimiento fuera de ese dominio no esta caracterizado.
- El idioma de trabajo es exclusivamente el chino; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- El contexto de entrenamiento es de 4096 tokens, muy por debajo de los 131.072 del modelo base; no hay garantia de comportamiento correcto mas alla de ese limite.
- La seleccion de pares de preferencia dependio de un juez externo (qwen-plus) con puntuacion en siete dimensiones, lo que introduce ruido de etiquetado reconocido por el autor.
- Riesgo de alucinacion en la resolucion y la respuesta de los problemas generados; se recomienda validacion automatica o humana antes de publicar.
- Sesgos derivados del corpus de matematicas de bachillerato chino y de las decisiones del juez externo; no se documentan evaluaciones de sesgo.
- Uso comercial sujeto a la Llama 3.1 Community License, con obligacion de conservar la denominacion "Llama" y la atribucion "Built with Llama".
- El repositorio no registra descargas ni interacciones, por lo que no existe evidencia de comunidad ni de validacion independiente.
- No se publican pesos cuantizados ni resultados de benchmarks, lo que dificulta la evaluacion previa a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Llama-3.1-8B-DPO
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset de preferencias y puntuaciones (ModelScope): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del modelo: tjnu_edu_community/harp-math-llama-dpo-8B (referenciado en la model card)
- Licencia Llama 3.1 Community: https://llama.meta.com/llama3_1/license/
