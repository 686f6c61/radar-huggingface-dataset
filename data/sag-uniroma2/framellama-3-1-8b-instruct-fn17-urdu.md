# sag-uniroma2/FrameLlama-3.1-8B-Instruct-FN17-Urdu

## Resumen

FrameLlama-3.1-8B-Instruct-FN17-Urdu es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por el grupo SAG de la Universita degli Studi di Roma Tor Vergata. Forma parte del estudio FrameLLaMA-Multilingual, publicado como Findings of EACL 2027, que investiga como afecta el idioma de los datos de entrenamiento en semantica de marcos (frame semantics) al razonamiento semantico entre lenguas. Este checkpoint concreto es la condicion de un solo idioma entrenada exclusivamente con datos de instrucciones derivados de FrameNet 1.7 en urdu.

El modelo resuelve una tarea acotada: la adaptacion de un LLM generalista a la semantica de marcos de FrameNet (definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos) en urdu, con evaluacion principal en inferencia de lenguaje natural (NLI) sobre XNLI y MultiNLI traducidos. Se construye mediante LoRA de rango 8 y alpha 8 aplicado a las proyecciones de auto-atencion, con el adaptador fusionado en el modelo base. El resultado es un modelo denso de 8.030 millones de parametros con la ventana de contexto heredada de Llama 3.1.

Su relevancia es fundamentalmente de investigacion: sirve como condicion de control para medir la transferencia entre lenguas en el citado estudio. Los resultados publicados muestran una mejora modesta en el promedio zero-shot (0,56 frente a 0,53 del base) pero un descenso en el escenario three-shot (0,55 frente a 0,60), lo que convierte al modelo en un artefacto experimental mas que en una opcion de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptacion LoRA fusionada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1-8B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, it, ur |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parametros, y le aplica una adaptacion LoRA con rango 8, alpha 8 y dropout 0,1 restringida a las proyecciones de auto-atencion. El adaptador resultante se fusiona en los pesos del modelo base, de modo que el checkpoint distribuido es un modelo completo de 8.030 millones de parametros en safetensors, no un adaptador separado.

Los datos de entrenamiento son 275.900 instancias en urdu (fichero train_ur.json del dataset sag-uniroma2/FrameLLaMA-Multilingual-Instructions), construidas a partir de FrameNet 1.7 y organizadas en 40 familias de tareas (definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos) con preguntas abiertas, de si/no y de opcion multiple. Cubren 1.221 marcos de FrameNet. Los textos en italiano y urdu son traducciones automaticas en las que los nombres de FrameNet se mantienen sin traducir. No se documentan en la informacion disponible fases de RLHF o DPO adicionales, ni el numero de tokens de entrenamiento mas alla del recuento de instancias.

## Capacidades

- Generacion de texto y respuesta a instrucciones en ingles, italiano y urdu, heredadas del modelo base.
- Razonamiento sobre semantica de marcos de FrameNet: definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos.
- Inferencia de lenguaje natural (NLI) en formato de etiquetas E (entailment), C (contradiction) y N (neutral), con prompts zero-shot y three-shot.
- Preguntas de si/no y de opcion multiple sobre conocimiento de FrameNet.
- Uso con prompt plano, sin plantilla de chat, tal y como se describe en el paper.
- Capacidades generales de Llama 3.1-8B-Instruct (codigo, matematicas, tool calling) teoricamente presentes, aunque no evaluadas ni documentadas para este checkpoint.

## Casos de uso

- Investigacion en transferencia entre lenguas: el modelo actua como condicion de control de un solo idioma (urdu) frente a los modelos italiano y multilingue del estudio FrameLLaMA-Multilingual, permitiendo aislar el efecto del idioma de entrenamiento.
- Evaluacion de NLI multilingue: se usa con el prompt del paper y decodificacion greedy (via vLLM) para obtener etiquetas E/C/N sobre XNLI-UR, XNLI-EN y MultiNLI traducidos, con fines de reproduccion de resultados.
- Clasificacion semantica de pares premisa-hipotesis en urdu: adecuado para experimentos academicos donde se necesite una etiqueta de tres clases con salida de un solo caracter.
- Analisis de sesgos de traduccion automatica: al entrenar sobre traducciones automaticas de FrameNet, sirve para estudiar como la calidad de la traduccion afecta al razonamiento semantico en urdu.
- Prototipado de sistemas de extraccion de marcos: puede emplearse como componente de investigacion para responder preguntas sobre marcos y elementos de marco en urdu, siempre con validacion humana.
- Reproduccion de experimentos del paper: el repositorio incluye el script examples/nli_demo.py que permite ejecutar el modelo por linea de comandos con el parametro --language it o ur.

## Benchmarks y rendimiento

Precision en NLI sobre los conjuntos de test del paper (XNLI EN y UR con 5.010 pares cada uno; MultiNLI traducido a IT y UR con 25.000 pares cada uno). Decodificacion greedy con vLLM.

| Setting | Modelo | XNLI-EN | XNLI-UR | MT-MNLI-IT | MT-MNLI-UR | Avg. |
|---|---|---:|---:|---:|---:|---:|
| Zero-shot | Base | 0,62 | 0,50 | 0,57 | 0,43 | 0,53 |
| Zero-shot | Este modelo | 0,65 | 0,52 | 0,58 | 0,47 | 0,56 |
| Three-shot | Base | 0,69 | 0,58 | 0,65 | 0,48 | 0,60 |
| Three-shot | Este modelo | 0,68 | 0,49 | 0,59 | 0,45 | 0,55 |

El entrenamiento solo en urdu mejora el promedio zero-shot pero empeora el three-shot. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 20-24 GB.
- Cuantizacion: no se documentan tipos de cuantizacion en la informacion disponible; al estar en safetensors, seria necesario convertir a GGUF o AWQ para reducir requisitos.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con vLLM y contexto completo; RTX 4090 (24 GB) para fp16 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas en fp16; en GPUs de 16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: vLLM (usado en el paper, con max_model_len=4096 en el ejemplo), transformers, text-generation-inference (etiqueta endpoints_compatible) y llama.cpp/Ollama previa conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| FrameLlama-3.1-8B-Instruct-FN17-Urdu (este) | 8,03B | no disponible | llama3.1 | Frame semantics en urdu (LoRA fusionado) | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K (segun model card de Meta) | llama3.1 | Instrucciones generalistas | Hugging Face |
| FrameLlama-3.1-8B-Instruct-FN17-Italiano (condicion del mismo estudio) | 8,03B | no disponible | llama3.1 | Frame semantics en italiano | Hugging Face (sag-uniroma2) |
| FrameLlama-3.1-8B-Instruct-FN17-Multilingual (condicion del mismo estudio) | 8,03B | no disponible | llama3.1 | Frame semantics multilingue | Hugging Face (sag-uniroma2) |

Los dos ultimos son variantes del mismo estudio FrameLLaMA-Multilingual y no se dispone de sus fichas detalladas en la informacion proporcionada; se citan como alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: los datos en urdu son traducciones automaticas de FrameNet, por lo que pueden arrastrar errores y sesgos de traduccion; los nombres de FrameNet se mantienen sin traducir.
- Riesgo de alucinacion: el modelo base puede generar respuestas plausibles pero incorrectas; en tareas de NLI la salida esta restringida a una letra, pero en preguntas abiertas el riesgo persiste.
- Limitaciones de contexto e idioma: el contexto maximo no se documenta en la informacion disponible; el entrenamiento se limita a urdu y la evaluacion cubre EN, IT y UR, sin garantias para otras lenguas.
- Rendimiento no monotono: mejora el zero-shot pero empeora el three-shot respecto al base, lo que desaconseja su uso como sustituto general del modelo base.
- Restricciones de licencia: sujeto a la Llama 3.1 Community License; el uso comercial esta permitido bajo los terminos de dicha licencia, que incluyen obligaciones de atribucion y restricciones de uso aceptable.
- Uso en produccion: es un artefacto de investigacion; no se documentan cuantizaciones, latencias ni pruebas de robustez, por lo que no se recomienda para despliegues productivos sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sag-uniroma2/FrameLlama-3.1-8B-Instruct-FN17-Urdu
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Paper (Findings of EACL 2027): *Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning*, Shahid Iqbal Rai, Roberto Basili, Danilo Croce
- Trabajo previo (ACL 2026): https://aclanthology.org/2026.acl-short.55/
- Codigo del trabajo previo: https://github.com/crux82/FrameLLaMA
- Configuracion de entrenamiento: https://github.com/crux82/FrameLLaMA-Multilingual/tree/main/configs/adaptation
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
