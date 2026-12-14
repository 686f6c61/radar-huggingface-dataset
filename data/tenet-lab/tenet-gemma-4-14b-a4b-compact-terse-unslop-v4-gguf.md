# tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF es una versión compactada y cuantizada del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el colectivo tenet-lab. El modelo original es un transformer de mezcla de expertos (MoE) con 25,81B parámetros totales y 4B activos por token; esta variante reduce el número de expertos enrutados de 128 a 72 en las 30 capas mediante una técnica de poda de expertos calibrada por activaciones denominada REAP (Zero-Padding Activation-Calibrated REAP), lo que deja el total en 15,81B parámetros (-38,74%). Sobre esa base compactada se aplica una destilación forward-KL desde el profesor original (top-64) y un ajuste de estilo "terse-unslop" orientado a reducir negativas falsas y respuestas verbosas.

El resultado se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama y LM Studio, con un ladder de cuantización propietario ("CKA-GGUF") que mantiene los routers de las 30 capas en F32 y las proyecciones densas GeGLU en Q8_0, mientras cuantiza el resto de pesos MoE. La variante Q4_K_M ocupa 9,66 GiB en disco y la IQ3_M 7,37 GiB, lo que permite ejecutarlo en GPUs de consumo de 12-16 GB y en Macs con Apple Silicon de 16 GB de memoria unificada sin offload por PCIe. Conserva el proyector visual multimodal original en F16 (1,11 GiB).

La relevancia actual del modelo reside en su relación entre tamaño y capacidades: mantiene visión, generación de código y razonamiento matemático con una huella de VRAM inferior a 10 GiB, y se publica bajo licencia Apache-2.0 (heredada del modelo base de Google), lo que facilita su adopción en entornos empresariales de EE. UU. y la UE. El autor declara resultados de 95,00% en GSM8K y 96,67% en HumanEval pass@1 con la cuantización Q4_K_M, si bien estos valores no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con proyector visual; poda de expertos REAP sobre gemma-4-26B-A4B-it |
| Parametros totales | 15.236.790.926 (15,24B); el autor declara 15,81B tras compactar de 25,81B |
| Parametros activos | 4B por token (top-8 expertos enrutados, esquema A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (9,66 GiB) y CKA-IQ3_M (7,37 GiB); routers en F32, proyecciones densas GeGLU en Q8_0, proyector visual en F16 |
| Idiomas soportados | en (ingles; el resto no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos con 25,81B parámetros totales y 4B activos por token, y le aplica una compactación estructural: se eliminan 56 de los 128 expertos enrutados en cada una de las 30 capas, conservando 72, seleccionados mediante un perfil de activaciones calibrado (REAP) que mide la contribución real de cada experto sobre un corpus de calibración. Tras la poda, el autor realiza una destilación forward-KL desde el profesor original usando solo el top-64 de logits, con el objetivo de recuperar la distribución de salida perdida por la eliminación de expertos. Sobre esa base se aplica un ajuste adicional de estilo "terse-unslop" orientado a la calibración de negativas falsas y a respuestas más concisas, según la model card.

La cuantización es propietaria y se denomina CKA-GGUF: mantiene en F32 los routers de las 30 capas (router.proj, per_expert_scale, ffn_gate_inp) para preservar la precisión del enrutamiento, fija en Q8_0 las proyecciones densas GeGLU paralelas (ffn_gate, ffn_up, ffn_down) y cuantiza el resto de pesos MoE con los esquemas Q4_K_M o IQ3_M. El repositorio incluye además el fichero imatrix.dat, compact_report.json y reap_activation_profile.json (66,8 MB en total) para reproducir el proceso. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de destilación ni si hubo RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento matemático: el autor declara 95,00% de precisión en GSM8K 0-shot con Q4_K_M.
- Generación de código: 96,67% pass@1 en HumanEval con Q4_K_M, con etiquetas de especialización en coding y appsec/devsecops.
- Visión image-text-to-text: conserva el proyector multimodal mmproj-model-f16.gguf (1,11 GiB) del modelo base, por lo que admite entrada de imágenes junto a texto.
- Estilo "terse-unslop": respuestas concisas y calibración de negativas falsas (low-overrefusal), orientado a reducir rechazos innecesarios.
- Capacidades multilingües: solo se declara inglés; el resto no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card menciona ejecución con `--reasoning off` en los benchmarks, pero no se detalla el modo de razonamiento extendido.

## Casos de uso

- Asistente de código en local para desarrolladores: con 96,67% pass@1 en HumanEval y 9,66 GiB en Q4_K_M, puede ejecutarse en una RTX 4090 o en un Mac de 16 GB para autocompletar, explicar y revisar código sin enviar datos a la nube.
- Revisión de seguridad de aplicaciones (AppSec): las etiquetas del modelo incluyen appsec y devsecops; puede integrarse en pipelines de análisis estático para triage de hallazgos y sugerencias de parches en entornos air-gapped.
- Análisis de capturas y diagramas: al conservar el proyector visual, puede procesar imágenes de interfaces, diagramas de arquitectura o capturas de errores y devolver explicaciones en texto.
- Atención al cliente automatizada en inglés: modelo conversacional con calibración de negativas falsas, adecuado para reducir rechazos innecesarios en consultas legítimas; la ventana de contexto no está documentada, por lo que conviene validarla antes de desplegar conversaciones largas.
- Tutoría de matemáticas y resolución de problemas: 95,00% en GSM8K 0-shot permite usarlo como asistente de problemas aritméticos de nivel escolar en local.
- Prototipado en edge AI y estaciones de trabajo sin GPU dedicada: la variante IQ3_M (7,37 GiB) cabe en GPUs de 8-12 GB y en Macs de 16 GB, útil para demos y pruebas de concepto con Ollama o LM Studio.
- Generación de documentación técnica y resúmenes concisos: el ajuste "terse" favorece respuestas breves, apropiado para resumir incidencias o generar changelogs.

## Benchmarks y rendimiento

Datos declarados por el autor (llama.cpp CUDA, temp=0, `--reasoning off`), no verificados de forma independiente:

| Modelo / cuantizacion | GSM8K (0-shot) | HumanEval (pass@1) | Macro avg | Throughput (H200, 1 slot) |
|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B Q4_K_M | 95,00% | 96,67% | 95,83% | 50,5 tok/s |
| Tenet-Gemma-4-14B-A4B IQ3_M | 96,67% | 96,67% | 96,67% | 47,4 tok/s |

No se han publicado en la información disponible resultados de MMLU, MMLU-Pro, MATH, GPQA ni de benchmarks multimodales, ni comparaciones directas con el modelo base google/gemma-4-26B-A4B-it.

## Requisitos de hardware

- VRAM estimada: 9,66 GiB en disco/VRAM estática para Q4_K_M y 7,37 GiB para IQ3_M; añadir 1,11 GiB si se usa el proyector visual F16.
- GPUs recomendadas: el autor apunta a GPUs de 12-16 GB (por ejemplo RTX 4070 Ti Super, RTX 4080, RTX 4090) y a Macs Apple Silicon de 16 GB de memoria unificada. Para benchmarks cita H200 con 50,5 tok/s en Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con Q4_K_M; IQ3_M permite bajar a 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/tenet-lab/...:Q4_K_M`), LM Studio y el propio CLI tenet-lab (v0.3.11+). No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 50,5 tok/s (Q4_K_M) y 47,4 tok/s (IQ3_M) en H200 con un solo slot; no hay datos para GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B (este) | 15,24B | 4B | no disponible | Apache-2.0 | GGUF | Poda REAP de gemma-4-26B-A4B-it, visión, 9,66 GiB Q4_K_M |
| google/gemma-4-26B-A4B-it | 25,81B | 4B | no disponible | Apache-2.0 | safetensors | Modelo base sin poda; mayor huella de VRAM |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 | 16B (aprox.) | 3B | no disponible | no disponible | GGUF | Variante del mismo autor; 10,1 GiB en GPU |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | 16B (aprox.) | 3B | no disponible | no disponible | GGUF | Variante del mismo autor; 9,7 GiB |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | no disponible | no disponible | no disponible | Apache-2.0 | GGUF | Variante más pequeña del mismo autor; 5,0 GiB |

No se dispone de datos de benchmarks independientes que permitan comparar el rendimiento real frente a estos modelos; las cifras del modelo base y de las variantes Qwen no están publicadas en la información disponible.

## Limitaciones y advertencias

- Los benchmarks (GSM8K, HumanEval) son declarados por el autor y no están verificados de forma independiente; deben tomarse con cautela.
- La poda de expertos y la destilación pueden degradar capacidades no medidas en los benchmarks publicados (razonamiento multimodal, matemáticas de mayor dificultad, tareas multilingües).
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible; es un dato crítico para despliegues con conversaciones largas o documentos extensos.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la model card.
- El ajuste "terse-unslop" reduce negativas falsas, pero puede aumentar respuestas a consultas límite; conviene añadir filtros de seguridad propios en producción.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial; sin embargo, el ecosistema de herramientas tenet-lab (paquete PyPI, packs de pago) tiene condiciones propias que no cubre la licencia del modelo.
- El modelo está empaquetado solo en GGUF; no se ofrecen pesos safetensors de la variante compactada, lo que limita el fine-tuning directo.
- Los enlaces de la model card incluyen ofertas comerciales y de captación de usuarios; no deben interpretarse como parte de la ficha técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del autor: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Variante Qwen4-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
