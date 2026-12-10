# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7

## Resumen
El modelo `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. Por el nombre del repositorio, el entrenamiento parece orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K, con alguna variante de idioma o configuracion etiquetada como "language_medium" y una iteracion "r7". Es, por tanto, un experimento de fine-tuning de proposito acotado mas que un modelo de produccion general.

La model card esta generada automaticamente por la plataforma y no contiene informacion sustantiva: no se declaran datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion. El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere un artefacto de investigacion personal o de un pipeline de experimentacion, sin validacion externa conocida.

Su relevancia practica es limitada como modelo listo para usar, pero puede ser util como referencia para quienes estudien fine-tuning de Llama 3.2 3B con TRL/SFT sobre GSM8K, o como punto de partida para reproducir el experimento. Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que no hay benchmarks publicados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el base Llama 3.2 3B declara 128k tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a 8/4 bits mediante herramientas estandar) |
| Idiomas soportados | no disponible (el nombre sugiere trabajo con indonesio, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Llama 3.2 3B, un transformer decoder-only denso con atencion por grupos (GQA en el base) y 3.212.749.824 parametros segun los tensores publicados. Sobre esa base se aplico un ajuste fino supervisado (SFT) con la libreria TRL, tal como indican las etiquetas del repositorio (`trl`, `sft`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni si hubo etapas de RLHF o DPO; la model card deja todos esos campos como "More Information Needed".

El nombre del repositorio apunta a GSM8K (problemas aritmeticos de varios pasos) con una configuracion "language_medium" y una septima iteracion ("r7"), lo que sugiere un barrido de experimentos sobre idioma o dificultad. No hay informacion sobre hiperparametros, precision de entrenamiento (fp16, bf16, fp8), ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El tamano del repositorio (6,5 GB) es coherente con pesos en bf16/fp16 para 3,2 mil millones de parametros.

## Capacidades
- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B.
- Razonamiento aritmetico de varios pasos, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado con benchmarks).
- Soporte de plantilla de chat conversacional (etiqueta `conversational` en el repositorio).
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, segun las etiquetas del Hub.
- Capacidades multilingues: no confirmadas; el sufijo "id" del nombre podria indicar indonesio, pero no hay documentacion.
- Tool calling / function calling: no confirmado en este ajuste (el base Llama 3.2 lo soporta, pero el SFT puede haber alterado ese comportamiento).
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Experimentacion academica con SFT sobre GSM8K: sirve como referencia reproducible para comparar recetas de fine-tuning sobre Llama 3.2 3B, ya que el checkpoint esta publicado con trazabilidad de nombre e iteracion.
- Generacion de soluciones paso a paso a problemas aritmeticos de nivel escolar: el ajuste sobre GSM8K puede emplearse en entornos de ensenanza o evaluacion, siempre con validacion humana de las respuestas.
- Base para posteriores ajustes (continuar el SFT o aplicar DPO): al ser un checkpoint intermedio, puede servir de punto de partida para experimentos de alineacion sobre tareas matematicas.
- Prototipado de asistentes de resolucion de problemas en local: con 3,2 mil millones de parametros cabe en GPUs de consumo, lo que permite iterar rapidamente en un portatil con GPU.
- Evaluacion de sesgos y robustez en modelos pequenos ajustados: util para estudiar como el SFT sobre un dominio estrecho afecta al comportamiento general del modelo base.
- Docencia y formacion: ejemplo practico de pipeline TRL + transformers para mostrar como se publica un modelo ajustado en el Hub.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos cortos.
- Cuantizacion a 8 bits: en torno a 3,5 GB de pesos; a 4 bits: en torno a 2 GB, con perdida de calidad no evaluada.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4 o superiores para bf16 comodo; A100/H100 para servir a varios usuarios en paralelo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB usando cuantizacion (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7 | 3,21 B | no disponible | no disponible | Hugging Face (0 descargas) | SFT experimental sobre GSM8K, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k tokens (declarado) | Llama 3.2 Community License | Hugging Face, ampliamente usado | Base oficial con evaluacion publica y soporte de tool calling |
| Qwen2.5-3B-Instruct | 3,09 B | 32k tokens (declarado) | Apache 2.0 (variantes) | Hugging Face | Alternativa abierta con buenos resultados en matematicas y codigo |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens (declarado) | MIT | Hugging Face | Enfocado a razonamiento y contextos largos |

## Limitaciones y advertencias
- La model card esta vacia de contenido sustantivo: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o verificar la licencia del modelo base (Llama 3.2 Community License) antes de cualquier despliegue.
- Riesgo de alucinacion elevado en tareas fuera del dominio de entrenamiento (GSM8K), ya que el SFT estrecho puede degradar capacidades generales del base.
- Idiomas soportados no confirmados; el nombre sugiere indonesio pero no hay evidencia documentada.
- Sin benchmarks publicados: no se puede comparar su calidad con el modelo base ni con alternativas.
- Cero descargas y cero likes: sin validacion de la comunidad, sin issues ni discusiones que permitan detectar problemas conocidos.
- El ajuste SFT puede haber alterado el formato de chat o el soporte de tool calling del base; conviene probar la plantilla de chat antes de integrarlo.
- No recomendado para produccion sin una evaluacion propia exhaustiva (MMLU, GSM8K, HumanEval, pruebas de sesgo y robustez).

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7
- Modelo base (referencia): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL (usada para el SFT): https://github.com/huggingface/trl
- Paper de estimacion de emisiones citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
