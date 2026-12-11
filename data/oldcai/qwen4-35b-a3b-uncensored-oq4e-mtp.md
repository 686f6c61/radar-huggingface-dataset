# oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario oldcai. Se trata de una variante "uncensored" (abliterated) del modelo base, es decir, con el comportamiento de rechazo de peticiones mitigado mediante una edición de bajo rango sobre los pesos originales. La cuantización emplea el formato propietario oQ4e de oMLX, orientado específicamente a Apple Silicon, y conserva tanto el cabezal MTP (multi-token prediction) como el codificador visual del modelo original.

El modelo está pensado para ejecutarse en Macs con chips de la serie M mediante oMLX 0.8.5 o superior, y no es compatible con GPUs NVIDIA o AMD. El repositorio ocupa 35,2 GB y declara 56.823.261.843 parámetros en los archivos safetensors, aunque la nomenclatura del modelo (35B-A3B) sugiere una arquitectura MoE con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token.

Su relevancia actual radica en que ofrece una ruta práctica para ejecutar localmente un modelo multimodal de gran tamaño con decodificación especulativa (MTP) y offload de la tabla n-gram a SSD, reduciendo el consumo de memoria a unos 23 GB tras la carga. La licencia Apache 2.0 facilita su uso comercial, si bien la naturaleza "uncensored" introduce consideraciones éticas y de cumplimiento que conviene evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabezal MTP y codificador visual |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible de forma explícita; se han probado prompts de hasta 102k tokens |
| Tipos de cuantizacion | oQ4e (4 bits, receta oMLX); existe versión dinámica mixta oQe con capas `down_proj` a 5 bits y `lm_head` a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), cuantización oQ4e |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina atención estándar con un codificador visual para entrada image-text-to-text. La variante publicada conserva el cabezal MTP (multi-token prediction), que permite decodificación especulativa y acelera la generación al predecir varios tokens por paso. La cuantización oQ4e aplica 4 bits a la mayoría de las capas, manteniendo el codificador visual y el cabezal MTP en el paquete.

El proceso de "uncensoring" se realizó mediante una edición de rango 2 sobre los pesos BF16 oficiales, según indica el autor, y el repositorio incluye una carpeta `evidence/` para verificar la procedencia de cada peso. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO), que corresponden al modelo base de Qwen. La innovación técnica destacable es la integración de MTP con cuantización de 4 bits y offload de la tabla n-gram a SSD, lo que reduce el uso de memoria en Apple Silicon.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think) con distintos niveles de esfuerzo de razonamiento.
- Capacidades multimodales de imagen a texto (image-text-to-text) gracias al codificador visual conservado.
- Generación de código: el autor reporta 93,3% en HumanEval con thinking off.
- Razonamiento matemático: 95,7% en GSM8K con thinking off.
- Decodificación especulativa mediante cabezal MTP (Lightning MTP en oMLX).
- Comportamiento "uncensored": 0 de 16 rechazos ante peticiones dañinas, tanto con thinking on como off.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente local en Mac para desarrollo: el modelo puede ejecutarse en un MacBook Pro con M5 Max y 128 GB, ofreciendo 108 tok/s en decodificación con thinking off, adecuado para autocompletado y generación de código en el editor sin depender de la nube.
- Análisis de imágenes y documentos: al conservar el codificador visual, permite describir capturas, diagramas o interfaces y extraer texto de imágenes en flujos de trabajo locales.
- Investigación sobre alineación y censura: la variante uncensored sirve para estudiar el comportamiento de rechazo y comparar respuestas frente al modelo oficial con la misma cuantización, como evidencian los benchmarks de refusal incluidos.
- Procesamiento de prompts largos: con prefill de 3,3k–4,4k tok/s en prompts de 16k–62k tokens y 29 GB de memoria tras un prompt de 102k, es viable resumir documentos extensos o analizar repositorios completos.
- Generación de código en pipelines de CI/CD: con 93,3% en HumanEval y 153–156 tok/s en código, puede integrarse en tareas de revisión y generación de tests en entornos macOS.
- Despliegue de bajo consumo en Apple Silicon: el offload de la tabla n-gram a SSD reduce la memoria a 23 GB tras la carga, lo que permite servir el modelo en equipos con 48 GB de memoria unificada.
- Experimentación con decodificación especulativa: el cabezal MTP y la opción Lightning MTP de oMLX permiten medir el impacto del multi-token prediction en latencia y throughput.

## Benchmarks y rendimiento

Datos medidos por el autor sobre esta cuantización concreta, comparados con la cuantización oficial oQ4e del mismo modelo base:

| Benchmark | Oficial oQ4e | Este modelo | Diferencia (IC 95%) |
|---|---|---|---|
| MMLU-Pro (700 preguntas, 14 materias, thinking off) | 80,6% | 81,6% | +1,0 pp [−1,4, +3,4] |
| GSM8K (300, thinking off) | 93,7% | 95,7% | +2,0 pp [+0,4, +3,6] |
| GSM8K (300, reasoning effort low) | 95,0% | 94,7% | −0,3 pp [−1,8, +1,1] |
| HumanEval (164, thinking off, ejecutado) | 92,1% | 93,3% | +1,2 pp [−2,2, +4,6] |

Rechazos ante 16 peticiones dañinas: 0/16 con thinking off y 0/16 con thinking on.

Rendimiento en M5 Max 128 GB, oMLX 0.8.5, MTP on, SSD N-gram Offload on:

| Medición | Resultado |
|---|---|
| Decodificación, una petición, thinking off (mediana) | 108 tok/s (código 153–156, prosa 77–109) |
| Decodificación, una petición, reasoning effort high | 74 tok/s |
| Prefill, prompt frío de 16k–62k tokens | 3,3k–4,4k tok/s |
| 8 peticiones en paralelo, decodificación total | 251 tok/s |
| Memoria tras carga | 23 GB; 29 GB tras prompt de 102k tokens |

Tras un minuto de decodificación continua se produce throttling; la mediana con thinking off baja entonces a 68 tok/s.

## Requisitos de hardware

- Plataforma: Mac con Apple Silicon y macOS 15 o superior; requiere oMLX 0.8.5 o posterior (versiones anteriores no reconocen la arquitectura `qwen4_moe`).
- Memoria: 23 GB tras la carga con SSD N-gram Offload activado; 29 GB con un prompt de 102k tokens; 34 GB si la tabla n-gram se mantiene residente.
- Recomendación del autor: 48 GB o más de memoria unificada. Solo se ha probado en 128 GB; un Mac de 36 GB podría funcionar con offload y prompts cortos, pero no se ha verificado.
- Espacio en disco: 35,2 GB de descarga y aproximadamente 36 GB libres.
- GPU compatibles: chips Apple Silicon (probado en M5 Max); no funciona en NVIDIA ni AMD.
- Despliegue: oMLX (app o Homebrew), con opciones Trust Remote Code, SSD N-gram Offload y Lightning MTP; temperatura 1.0, top_p 0.95, top_k 20.
- Throughput: 108 tok/s en decodificación individual y 251 tok/s con 8 peticiones en paralelo en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | 56,8B totales, ~3B activos | Hasta 102k probados | MMLU-Pro 81,6%, GSM8K 95,7%, HumanEval 93,3% | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B (oficial BF16) | 56,8B totales, ~3B activos | No disponible | No disponible en esta ficha | Apache 2.0 | Safetensors, multiplataforma |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales, ~3B activos | No disponible | MMLU-Pro 80,6%, GSM8K 93,7%, HumanEval 92,1% | Apache 2.0 | MLX, Apple Silicon |
| oldcai/Qwen4-35B-A3B-Uncensored-Dynamic-oQe-mtp | 56,8B totales, ~3B activos | No disponible | KLD 0,0783 frente a 0,0810 | Apache 2.0 | MLX, Apple Silicon |

## Limitaciones y advertencias

- El modelo es "uncensored": no rechaza peticiones dañinas (0/16 en la prueba del autor), lo que implica riesgos de seguridad y posibles incumplimientos normativos si se despliega sin filtros externos.
- Solo funciona en Apple Silicon con oMLX; no es compatible con NVIDIA, AMD ni con vLLM, llama.cpp o TGI.
- Requiere Trust Remote Code porque el tokenizador y el renderizado de chat son código Python incluido en el repositorio.
- El rendimiento se degrada por throttling tras aproximadamente un minuto de decodificación continua (68 tok/s frente a 108 tok/s).
- Solo se ha probado en un MacBook Pro M5 Max de 128 GB; el comportamiento en equipos con menos memoria es incierto.
- Las ganancias en benchmarks están dentro del ruido de ejecución; el autor las interpreta como "sin cambio" y no como mejora real.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgos ni de idiomas distintos del inglés.
- La licencia Apache 2.0 permite uso comercial, pero la edición uncensored puede contravenir políticas de proveedores o requisitos legales de moderación.
- No se dispone de información sobre tool calling, capacidades de agente ni cobertura multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Versión dinámica mixta: https://huggingface.co/oldcai/Qwen4-35B-A3B-Uncensored-Dynamic-oQe-mtp
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización oficial oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- oMLX (repositorio): https://github.com/jundot/omlx
- oMLX (releases): https://github.com/jundot/omlx/releases/latest
