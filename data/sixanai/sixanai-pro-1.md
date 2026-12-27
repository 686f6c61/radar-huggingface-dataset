# SixanAI/SixanAI-Pro-1

## Resumen

SixanAI Pro 1 es un ajuste fino de identidad del modelo Gemma 4 E4B de Google (`google/gemma-4-E4B-it`), desarrollado por SixanAI mediante DoRA (adaptacion de bajo rango con descomposicion en magnitud y direccion) y fusionado con un factor `alpha = 0.675`. El objetivo declarado es mantener un rendimiento solido en razonamiento general, programacion y multilingueismo, anadiendo una alineacion de identidad consistente y robustez frente a ataques de inyeccion de prompt.

El modelo se publica en dos formatos principales: pesos completos fusionados en `safetensors` (15,9 GB) para su uso con Transformers, y una cuantizacion de 4 bits en GGUF (`Q4_K_M`, 5,30 GB) junto con un proyector multimodal en F16 (990 MB) y un `Modelfile` listo para Ollama. Hereda de la arquitectura base una ventana de contexto de hasta 128k tokens y soporte multimodal de imagen a texto.

Es relevante porque demuestra un flujo de ajuste fino con PEFT/DoRA y TRL sobre un modelo de Google, con evaluacion publicada en `lm-evaluation-harness` con backend vLLM, lo que facilita su reproducibilidad y su despliegue tanto en entornos de servidor como en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B; multimodal imagen-texto a texto) |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128k tokens (heredada de la arquitectura base) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); F16 para el proyector multimodal; bfloat16 para pesos completos |
| Idiomas soportados | Multilingue (sin lista detallada disponible) |
| Licencia | Apache 2.0 (con TERMS.md de uso responsable) |
| Formato de pesos | safetensors, GGUF (Q4_K_M y mmproj F16), Modelfile para Ollama |
| Modelo base | google/gemma-4-E4B-it |
| Tamano del repositorio | 65,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

SixanAI Pro 1 se construye como un ajuste fino de identidad sobre Gemma 4 E4B (`google/gemma-4-E4B-it`). El entrenamiento utiliza DoRA (una variante de LoRA que descompone los pesos en magnitud y direccion) implementada con la libreria PEFT, y el flujo de ajuste fino con TRL. Tras el entrenamiento, los adaptadores se fusionan con los pesos base aplicando un factor `alpha = 0.675`, lo que produce un unico modelo fusionado publicado en `safetensors`.

La arquitectura conserva la base multimodal de entrada imagen-texto a texto del modelo original, con un proyector multimodal separado publicado en F16 para su uso en inferencia GGUF. Al heredar la arquitectura base, mantiene la ventana de contexto de hasta 128k tokens. No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card menciona explicitamente dos objetivos del ajuste: alineacion consistente de identidad y robustez frente a inyeccion de prompt.

## Capacidades

- Generacion de texto conversacional en modo instruccion, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento general y matematicas: evaluado en GSM8K con resultados altos (entorno al 86% en extraccion flexible).
- Seguimiento de instrucciones: evaluado en IFEval con precision estricta a nivel de prompt del 76,71%.
- Capacidad multimodal imagen-texto a texto, gracias al proyector multimodal F16 (`sixanai-pro1-F16-mmproj.gguf`) y el pipeline `image-text-to-text`.
- Capacidades multilingues declaradas, si bien no se detalla la lista de idiomas.
- Integracion con Hugging Face Transformers, Text Generation Inference y Ollama mediante los archivos proporcionados.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se menciona soporte explicito de tool calling, function calling ni de agentes multi-paso en la documentacion disponible.

## Casos de uso

- Asistente conversacional desplegable en local: los pesos GGUF Q4_K_M (5,30 GB) permiten ejecutar el modelo con Ollama en una GPU de consumo o CPU con RAM suficiente, usando el `Modelfile` incluido para crearlo en un solo comando.
- Servicio de generacion de texto en servidor: los pesos completos en `safetensors` en bfloat16 pueden servirse con Transformers o TGI dentro de una infraestructura de inferencia gestionada, manteniendo la ventana de contexto extendida para peticiones con entradas largas.
- Seguimiento de instrucciones estructuradas: el resultado en IFEval (76,71% estricto a nivel de prompt) lo hace adecuado para tareas donde el cumplimiento de restricciones de formato y longitud es importante, como generacion de resumenes con formato fijo o extraccion controlada.
- Razonamiento matematico y resolución de problemas: el 86,20% en GSM8K (extraccion flexible) lo situa como opcion razonable para asistencia en problemas aritmeticos de varios pasos en entornos educativos o de calculo asistido.
- Analisis de imagenes con instrucciones de texto: el proyector multimodal F16 permite construir flujos imagen-texto a texto para descripcion de imagenes, moderacion asistida o extraccion de informacion de capturas.
- Prototipado y evaluacion de robustez frente a inyeccion de prompt: al declarar robustez frente a este tipo de ataques, puede usarse como candidato en experimentos de red teaming o en despliegues expuestos a entradas no confiables.
- Ajuste fino adicional o investigacion: la licencia Apache 2.0 y los adaptadores DoRA/TRL hacen viable usarlo como base para nuevos ajustes en investigacion o en productos comerciales.

## Benchmarks y rendimiento

Evaluacion realizada con `lm-evaluation-harness` y backend `vllm` (`dtype=bfloat16`, `max_model_len=4096`, `--apply_chat_template`).

| Benchmark | Metrica | Muestras | Resultado |
|---|---|---|---|
| GSM8K | exact_match (strict-match) | 1.319 | 85,60% |
| GSM8K | exact_match (flexible-extract) | 1.319 | 86,20% |
| IFEval | prompt_level_strict_acc | 541 | 76,71% |
| IFEval | inst_level_strict_acc | 541 | 82,97% |
| IFEval | prompt_level_loose_acc | 541 | 77,63% |
| IFEval | inst_level_loose_acc | 541 | 84,17% |
| MMLU | acc | 14.042 | 69,34% |
| WinoGrande | acc | 1.267 | 69,69% |
| HellaSwag | acc / acc_norm | 10.042 | 54,25% / 69,37% |
| ARC-Challenge | acc / acc_norm | 1.172 | 58,11% / 60,07% |
| TruthfulQA (MC2) | acc | 817 | 57,11% |

Desglose de MMLU:

| Categoria | Muestras | Precision |
|---|---|---|
| Ciencias sociales | 3.077 | 79,79% |
| Otras | 3.107 | 73,29% |
| STEM | 3.153 | 64,38% |
| Humanidades | 4.705 | 63,23% |
| Total | 14.042 | 69,34% |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB para pesos completos en bfloat16 (archivo `safetensors` de 15,9 GB), mas overhead de activaciones y cache KV; en torno a 5,3 GB para la cuantizacion GGUF Q4_K_M.
- GPU recomendadas: A100, H100 o similares para servir pesos completos con contexto largo; RTX 4090 (24 GB) puede alojar los pesos completos en bfloat16 con margen limitado, y cualquier GPU con 8 GB o mas puede ejecutar la version Q4_K_M.
- Cabe en GPU de consumo: si, mediante la cuantizacion Q4_K_M en tarjetas de 8-16 GB; la version completa necesita una GPU de 24 GB o superior.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), Text Generation Inference, vLLM (usado para las evaluaciones), Ollama mediante el `Modelfile` incluido, y llama.cpp con el archivo GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SixanAI Pro 1 | google/gemma-4-E4B-it | 128k tokens | 69,34% | 86,20% (flexible) | Apache 2.0 | Hugging Face (safetensors, GGUF, Ollama) |
| google/gemma-4-E4B-it | — | Hasta 128k tokens | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 segun atribucion | Hugging Face |
| Alternativas de otros modelos de 4B-9B | — | — | No disponible | No disponible | — | — |

No se dispone de datos de benchmarks de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a los datos de la model card y a la atribucion del modelo base.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano real del modelo a partir de la etiqueta de parametros.
- No se detalla la composicion del dataset de entrenamiento ni los idiomas cubiertos, lo que dificulta evaluar el riesgo de sesgo y el rendimiento real en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el resultado de TruthfulQA (MC2) del 57,11% indica margen claro de mejora en veracidad.
- El rendimiento en STEM (64,38%) y humanidades (63,23%) en MMLU es sensiblemente inferior al de ciencias sociales (79,79%), por lo que conviene validar el modelo en tareas tecnicas antes de usarlo en produccion.
- Licencia Apache 2.0 con un documento adicional TERMS.md de uso responsable que conviene revisar antes de un despliegue comercial.
- El ajuste de identidad puede introducir comportamientos especificos del autor; es recomendable auditar respuestas en casos sensibles.
- El servicio de inferencia con contexto de 128k no se ha validado en las evaluaciones publicadas, que se limitan a `max_model_len=4096`.
- La cuantizacion Q4_K_M puede degradar la precision respecto a los pesos completos en tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SixanAI/SixanAI-Pro-1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- TERMS.md y NOTICE: disponibles dentro del repositorio del modelo en Hugging Face.
