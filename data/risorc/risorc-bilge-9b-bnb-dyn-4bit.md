# risorc/risorc-Bilge-9B-bnb-dyn-4bit

## Resumen

risorc-Bilge-9B-bnb-dyn-4bit es una cuantización no oficial en 4 bits dinámicos (bitsandbytes) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer de tipo Qwen3 con 9.000 millones de parámetros (según la nomenclatura del identificador), orientado a generación de texto y entrenado principalmente en turco e inglés. Esta versión concreta no ha sido entrenada ni ajustada: solo se han convertido y cuantizado los pesos originales.

La cuantización emplea NF4 para la mayoría de tensores, pero deja en 16 bits los tensores que un análisis de sensibilidad por tensor marcó como críticos: el primer bloque, el MLP del último bloque, `layers.1.mlp.up_proj` y todas las proyecciones `v_proj`. La cabeza de salida tampoco se cuantiza. El resultado ocupa 7,31 GB en disco frente a los 18,06 GB del BF16 original, con una pérdida media de solo 0,61 puntos en la batería de benchmarks turcos del autor.

Es relevante porque permite ejecutar un modelo turco de 9B en GPUs de consumo con una degradación de calidad medida y documentada, algo poco habitual en cuantizaciones comunitarias. No obstante, al ser un modelo base sin plantilla de chat, requiere prompts de continuación o few-shot para tareas de pregunta-respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del repo); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el identificador indica 9B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit dinámico con bitsandbytes (NF4 + tensores seleccionados en 16-bit); el repo hermano ofrece también bnb-4bit y bnb-8bit |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License: Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors (cuantización bitsandbytes para transformers) |

## Arquitectura y entrenamiento

El modelo original BILGEM-AI/Bilge-9B-base es un transformer de la familia Qwen3 según los tags del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo es de tipo base: no tiene plantilla de chat y está diseñado para continuar texto, no para mantener conversaciones.

Esta versión es exclusivamente una cuantización: los pesos se convirtieron y cuantizaron sin entrenamiento ni fine-tuning adicional. La innovación técnica es el esquema "dyn-4bit": un escaneo de sensibilidad por tensor dejó en 16 bits el primer bloque, el MLP del último bloque, `layers.1.mlp.up_proj` y todas las capas `v_proj`, además de la cabeza de salida. Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como EOS (id 1).

## Capacidades

- Generación de texto en turco e inglés mediante continuación de prompt.
- Razonamiento y conocimiento general evaluado en ARC-TR, HellaSwag-TR y PIQA-TR.
- Resolución de problemas matemáticos de primaria (GSM8K-TR) en modo few-shot.
- Capacidad de few-shot prompting para tareas de pregunta-respuesta, ya que no dispone de plantilla de chat.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de texto en turco: el modelo puede continuar artículos, descripciones de producto o textos periodísticos en turco con una perplejidad de 18,52 en Wikipedia turca, adecuada para redacción asistida con revisión humana.
- Preguntas y respuestas con few-shot: incluyendo varios ejemplos etiquetados en el prompt, puede responder preguntas de cultura general y sentido común, tareas en las que obtiene 72,61 en ARC-TR y 73,29 en PIQA-TR.
- Resolución de problemas matemáticos escolares: con 8 ejemplos en el prompt y decodificación greedy sin penalización de repetición, alcanza 55,34 en GSM8K-TR, útil para tutores educativos en turco.
- Evaluación comparativa de cuantizaciones: el repositorio publica scripts y datos brutos, por lo que sirve como referencia para medir el impacto de distintas cuantizaciones bitsandbytes sobre un mismo modelo.
- Prototipado en GPU de consumo: al ocupar 7,31 GB en disco, permite experimentar con un modelo turco de 9B en tarjetas de gama alta de consumo sin acceso a hardware de centro de datos.
- Investigación sobre modelos de bajo recurso lingüístico: útil para estudiar el comportamiento de modelos entrenados principalmente en turco y comparar su rendimiento frente a modelos multilingües genéricos.
- Base para fine-tuning posterior: al ser un modelo base cuantizado, puede servir de punto de partida para adaptaciones LoRA en tareas turcas concretas, siempre que se respete la licencia.

## Benchmarks y rendimiento

Los datos provienen del arnés de evaluación del autor sobre los conjuntos oficiales turcos de BILGEM-AI. La media (Avg) es el promedio de las cuatro tareas. El ruido entre ejecuciones es de aproximadamente ±0,3 puntos.

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Avg | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| bnb-4bit | 6,42 | 71,67 | 59,85 | 73,01 | 53,37 | 64,48 (-1,45) | 18,71 | 16,67 |
| bnb-8bit | 10,23 | 72,44 | 60,36 | 72,74 | n/m | n/m | 18,33 | 16,36 |
| bnb-dyn-4bit (este repo) | 7,31 | 72,61 | 60,04 | 73,29 | 55,34 | 65,32 (-0,61) | 18,52 | 16,56 |

Advertencia del autor: estas cifras no coinciden con las de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no están publicados. Solo PIQA-TR se reproduce con fidelidad. La tabla sirve para comparar cuantizaciones entre sí y con BF16 en el mismo arnés, no frente a otras leaderboards.

## Requisitos de hardware

- VRAM estimada: unos 7,31 GB de pesos más 1-2 GB adicionales para activaciones y overhead, según el propio autor (aproximadamente 8,3-9,3 GB en total).
- Requiere GPU NVIDIA, ya que bitsandbytes necesita CUDA.
- GPU recomendadas: cualquier tarjeta con 10 GB o más de VRAM; en la práctica, RTX 3080 12GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100.
- No cabe en GPUs de consumo con 8 GB o menos sin recurrir a offload a CPU.
- Opciones de despliegue: transformers (>=5) con bitsandbytes y `device_map="auto"`. No se documentan exportaciones GGUF ni soporte para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg benchmarks TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-bnb-dyn-4bit | ~9B (no verificado) | No disponible | 65,32 | bilge-community-1.0 | Hugging Face (58 descargas) |
| BILGEM-AI/Bilge-9B-base (BF16) | ~9B (no verificado) | No disponible | 65,93 | bilge-community-1.0 | Hugging Face (oficial) |
| risorc bnb-4bit (misma colección) | ~9B (no verificado) | No disponible | 64,48 | bilge-community-1.0 | Hugging Face |
| risorc bnb-8bit (misma colección) | ~9B (no verificado) | No disponible | n/m | bilge-community-1.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones; para preguntas y respuestas hay que usar few-shot.
- La cuantización es no oficial y no está respaldada ni probada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- La penalización de repetición de 1,1 recomendada para texto libre hace colapsar el rendimiento en GSM8K-TR (de 57,5 a menos de 1); para números, código y formatos few-shot debe usarse sin penalización de repetición.
- Riesgo de alucinación inherente a un modelo base de 9B; no hay datos de alineación ni de mitigación de sesgos.
- Soporte lingüístico limitado a turco e inglés; no se documentan otros idiomas.
- La licencia bilge-community-1.0 incluye términos de uso aceptable adicionales a Apache-2.0 que deben revisarse antes de uso comercial.
- La cuantización requiere GPU NVIDIA con bitsandbytes; no hay formatos alternativos (GGUF) publicados en este repo.
- Los benchmarks del autor no son directamente comparables con los de la model card oficial por diferencias en los prompts.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 9B procede únicamente del identificador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-bnb-dyn-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones de risorc: https://huggingface.co/risorc
- Datos brutos y scripts de benchmark: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Web del cuantizador: https://risorc.com
