# sam-llm-dev/Llama-3.1-8B-SAM-GGUF

## Resumen

Llama-3.1-8B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo base `meta-llama/Llama-3.1-8B-Instruct` de Meta, desarrollado por el usuario `sam-llm-dev`. Su objetivo es ofrecer explicaciones educativas densas en hechos, claras y concisas, optimizadas para ejecutarse en hardware de consumo con poca VRAM y sin una gran sobrecarga de KV-cache en el servidor. La distribucion principal se realiza en formato GGUF, lo que facilita su despliegue en entornos locales mediante llama.cpp u Ollama.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens (segun las especificaciones de la familia Llama 3.1). El ajuste se realizo sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, con sucesivas iteraciones (v1.1, v1.2 y v1.3) que refinaron el formato conversacional y ampliaron el conjunto de entrenamiento hasta las 4.500 lineas. La model card reporta una precision del 74 % en evaluaciones de matematicas de varios pasos sin herramientas externas, y anuncia una hoja de ruta hacia la version 2.0 con un pipeline RAG y ejecucion de codigo para verificar hechos.

Su relevancia actual radica en que demuestra un caso practico de ajuste fino accesible (QLoRA sobre un 8B) orientado a un dominio concreto —docencia y explicaciones conceptuales— con cuantizacion GGUF para consumo en equipos modestos, bajo la licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (segun especificaciones de Llama 3.1; no verificado en la model card del ajuste) |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; el repo ocupa 93,5 GB en total) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.000 millones de parametros con atencion por grupos (GQA) y una ventana de contexto de 128.000 tokens. Sobre esa base se aplico un ajuste fino supervisado (SFT) con QLoRA, una tecnica de adaptacion de bajo rango con cuantizacion de los pesos base que reduce drasticamente los requisitos de memoria durante el entrenamiento. No se especifica en la model card el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

El dataset de entrenamiento es `sam-llm-dev/SAM-Family-Dataset`, orientado a explicaciones educativas. El historial de cambios documenta tres iteraciones: la v1.1 introdujo un run de SFT con codigo de dataset refinado y mejor formato conversacional; la v1.2 empleo un conjunto deduplicado para aumentar la variedad; y la v1.3 amplio el dataset a 4.500 lineas. El modelo esta etiquetado como `low-vram` y `education`, lo que confirma que el objetivo del ajuste es el despliegue en hardware de consumo con fines docentes.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno.
- Explicaciones conceptuales y desglose de definiciones y temas para estudiantes y educadores.
- Razonamiento basico y matematicas de varios pasos sin herramientas externas (precision reportada del 74 %).
- Capacidad de seguir instrucciones heredada del modelo base Instruct.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la model card.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Tutoria academica automatizada: el modelo puede generar explicaciones paso a paso de conceptos cientificos o tecnicos para estudiantes, aprovechando su ajuste especifico en claridad y densidad de hechos.
- Asistente de aula o plataforma educativa: integrado en un chatbot de apoyo que responde dudas de asignaturas concretas en ingles, con latencia baja gracias a la cuantizacion GGUF y al bajo consumo de VRAM.
- Generacion de material didactico: resumenes, glosarios y desgloses de temas que un profesor puede revisar y adaptar, reduciendo tiempo de preparacion.
- Despliegue local en equipos modestos: ejecucion en portatiles o estaciones sin GPU dedicada de gama alta mediante llama.cpp u Ollama, util en entornos educativos con presupuesto limitado.
- Prototipado de asistentes conversacionales: base para experimentos de ajuste fino adicional o para validar pipelines de chat en produccion antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas QLoRA: caso de referencia para investigadores que estudian el impacto de la deduplicacion y el formato conversacional en ajustes finos de bajo rango.
- Base para pipelines RAG (en desarrollo): la hoja de ruta v2.0 planea acoplar recuperacion aumentada y ejecucion de codigo para verificar hechos y elevar la precision matematica.

## Benchmarks y rendimiento

La model card solo reporta un dato cuantitativo: una precision del 74 % en evaluaciones de matematicas de varios pasos sin herramientas externas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Matematicas multi-paso (sin herramientas) | 74 % | Dato reportado por el autor en la model card |
| MMLU | No disponible | — |
| HumanEval | No disponible | — |
| GSM8K | No disponible | — |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion Q4_K_M, 8-9 GB en Q8_0 y en torno a 16 GB en FP16 (estimaciones basadas en un modelo de 8.000 millones de parametros en GGUF; no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones bajas; A100 o H100 solo si se requiere contexto muy largo o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o Q5; en CPU con llama.cpp es viable con 16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-SAM (este) | 8B | 128K (heredado) | Explicaciones educativas, QLoRA | Llama 3.1 Community | GGUF en HF |
| Llama-3.1-8B-Instruct | 8B | 128K | Asistente general | Llama 3.1 Community | Pesos originales en HF |
| Mistral-7B-Instruct | 7B | 32K | Asistente general | Apache 2.0 | HF, GGUF |
| Qwen2.5-7B-Instruct | 7B | 128K | Asistente general multilingue | Apache 2.0 (segun variante) | HF, GGUF |

La comparativa se basa en caracteristicas conocidas de la familia; no hay benchmarks publicados del ajuste SAM que permitan una comparacion cuantitativa directa. La principal diferencia frente al modelo base es el ajuste especifico en dominio educativo y el formato GGUF pre-cuantizado.

## Limitaciones y advertencias

- Precision matematica limitada: el 74 % reportado en matematicas multi-paso implica que no debe usarse para calculos numericos sin verificacion ni herramientas externas.
- Riesgo de alucinacion: como todo modelo de 8B ajustado con SFT, puede generar afirmaciones incorrectas con tono seguro; la model card recomienda no confiar en el checkpoint para hechos no verificados.
- Idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: aunque el modelo base soporta 128K tokens, no se ha verificado que el ajuste conserve el rendimiento en contextos largos.
- Licencia: Llama 3.1 Community License Agreement con la politica de uso aceptable de Meta; el uso comercial esta sujeto a sus terminos (incluida la clausula de 700 millones de usuarios mensuales).
- Tamano del repo: 93,5 GB, lo que indica multiples cuantizaciones empaquetadas; conviene descargar solo el archivo GGUF necesario.
- Sin benchmarks estandar publicados: la evaluacion del modelo es escasa y proviene unicamente del autor.
- No se documenta soporte de tool calling ni modo agente, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Contacto del autor: samllmdev@gmail.com
