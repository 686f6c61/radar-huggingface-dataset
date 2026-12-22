# Xylolabs/SingVL_S1_27B-MLX-8bit

## Resumen

SingVL_S1_27B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal SingVL_S1_27B, desarrollado originalmente por inclusionAI sobre la base de Qwen3.5-27B. Esta versión concreta la publica Xylolabs y está pensada para ejecutarse en hardware Apple Silicon mediante la librería `mlx-vlm`. El modelo no es un generador de texto libre al uso: es un "modelo de decisión" multimodal que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, puntuando etiquetas candidatas en la última posición de entrada.

La arquitectura combina atención bidireccional completa con Gated DeltaNet (GDN) causal, una variante de atención lineal eficiente. El modelo soporta tres modos de decisión: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea cierta) y Score (puntuación en 2-10 niveles ordenados con nivel esperado). El repositorio ocupa 29,5 GB, con la torre de visión mantenida en BF16 y el resto de pesos cuantizados a 8 bits.

Su relevancia actual radica en que ofrece una alternativa de cuantización de alta fidelidad (99,53 % de acuerdo top-1 frente a BF16 según las mediciones del autor) para un modelo de decisión multimodal de 27B, ejecutable en Macs con memoria unificada suficiente, algo poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención bidireccional completa y Gated DeltaNet (GDN) causal; base Qwen3.5-27B |
| Parametros totales | 27B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (torre de visión en BF16); el autor publica también variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 29,5 GB |

## Arquitectura y entrenamiento

SingVL_S1_27B se construye sobre Qwen3.5-27B y añade una torre de visión para entrada image-text-to-text. La innovación principal es el mecanismo de decisión: cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada combinando atención bidireccional completa con Gated DeltaNet causal. GDN es una familia de atención lineal con estado recurrente que reduce el coste computacional frente a la atención cuadrática estándar, lo que facilita el procesamiento de contextos largos y múltiples imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona el uso de `flash-linear-attention` en la inferencia de visión, lo que confirma la dependencia de kernels optimizados para GDN. La cuantización de Xylolabs mantiene la torre de visión en BF16 para preservar la calidad de las representaciones visuales mientras cuantiza el resto a 8 bits.

## Capacidades

- Decisión multimodal: responde preguntas con nombre sobre texto, JSON y hasta cuatro imágenes simultáneamente.
- Modo Choice: selecciona una opción entre candidatas y devuelve la probabilidad de cada una.
- Modo Noul: devuelve la probabilidad de que una proposición sí/no sea verdadera.
- Modo Score: puntúa la entrada en 2-10 niveles ordenados y devuelve la probabilidad de cada nivel y el nivel esperado (base cero).
- Razonamiento visual: evaluado en CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Winoground, MMMU-Pro vision, entre otros.
- Comprensión de documentos: KIE (CORD+FUNSD), Mind2Web, moderación de contenido (Hateful Memes).
- Clasificación y enrutamiento de texto: BANKING77, CLINC150+OOS, RouterBench, SGD/SGD-X, ContractNLI, ANLI.
- Tool calling y selección de funciones: BFCL, ToolRet, API-Bank.
- Razonamiento textual: MMLU, GPQA Diamond, ARC-Easy, ARC-Challenge, WinoGrande, HellaSwag.
- No se ha documentado soporte de agentes multi-paso ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Clasificación de tickets de soporte: usar el modo Choice o Score para asignar categorías (BANKING77, CLINC150) a cada ticket con probabilidades calibradas, integrándolo en un pipeline de enrutamiento donde el umbral de confianza decida si se escala a un humano.
- Enrutamiento de consultas a modelos: el modo Score permite puntuar la calidad esperada de distintas rutas o modelos (RouterBench) y elegir la opción con mayor probabilidad, útil en sistemas de orquestación multi-modelo.
- Verificación de contratos y documentos legales: el modo Noul responde proposiciones sí/no sobre cláusulas (ContractNLI) con probabilidad asociada, adecuado para revisiones automatizadas con umbral de confianza.
- Evaluación de interfaces y capturas de pantalla: con hasta cuatro imágenes por pregunta, el modelo puntúa elementos de UI (Mind2Web, InfographicVQA) para agentes de automatización web o auditorías de accesibilidad.
- Moderación de contenido visual: el benchmark Hateful Memes muestra capacidad para detectar memes dañinos; el modo Noul devuelve la probabilidad de que una imagen sea inapropiada, permitiendo umbrales configurables.
- Extracción de información de documentos: KIE sobre CORD y FUNSD evalúa la capacidad de responder preguntas sobre campos de recibos y formularios, aplicable a digitalización de facturas con validación por probabilidad.
- Clasificación de emociones o intención en conversaciones: con CLINC150+OOS y BANKING77, el modelo puede etiquetar utterances en sistemas de atención al cliente con detección de fuera de dominio.
- Evaluación de calidad de respuestas generadas: el modo Score con 2-10 niveles sirve para rankear candidatos de un generador externo en pipelines de RLHF o evaluación automática.

## Benchmarks y rendimiento

El autor publica el Public Decision Index 0.3 con dos paneles:

| Panel | Public index | Peticiones exitosas |
|---|---:|---:|
| Text | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark de visión (11 benchmarks):

| Benchmark | Accuracy | Skill |
|---|---:|---:|
| CV-Bench | 90,48 | 84,30 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,27 | 79,19 |
| CharXiv | 88,16 | 84,21 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 95,79 | 94,38 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,55 | 94,32 |
| Moderation (Hateful Memes) | 85,49 | 70,98 |
| R-Bench-M | 63,61 | 56,32 |
| MMMU-Pro vision | 61,04 | 55,32 |

Resultados seleccionados de texto (43 benchmarks en total):

| Benchmark | Métrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | 97,70 |
| RouterBench | selected quality | 79,67 | 52,33 |
| ContractNLI | macro-F1 | 87,09 | 81,33 |
| ANLI | macro-F1 | 82,79 | 74,22 |
| MMLU | accuracy | 90,34 | 87,12 |
| GPQA Diamond | accuracy | 67,35 | 56,46 |
| ARC-Easy | accuracy | 99,37 | 99,16 |
| ARC-Challenge | accuracy | 97,61 | 96,81 |
| WinoGrande | accuracy | 97,16 | 94,32 |

Fidelidad de la cuantización 8-bit MLX frente a BF16 (medida en H200 con PyTorch 2.15.0+cu132, FP32 dequant compute, TF32 off):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54 % |
| MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32 % |
| MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18 % |
| MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53 % |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 29,5 GB en disco; en inferencia MLX se necesita memoria unificada suficiente para los pesos más las activaciones. Con cuantizaciones menores (3-bit: 13,93 GB; 4-bit: 16,05 GB; 6-bit: 22,78 GB) el requisito baja proporcionalmente.
- GPU recomendadas: Apple Silicon con memoria unificada (el formato MLX está diseñado para chips M-series). No se documentan requisitos para GPU NVIDIA en esta versión, aunque la medición de fidelidad se realizó en H200 con PyTorch.
- Cabe en consumer GPU: solo en equipos Apple Silicon con memoria unificada igual o superior a ~32 GB para la versión 8-bit; las versiones 3-bit y 4-bit pueden caber en configuraciones de 16-24 GB.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona un "reproduction guide" con latencias del modelo base, pero no se incluyen cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-8bit | 27B | no disponible | Decisión multimodal (Qwen3.5-27B) | Apache-2.0 | MLX, 8-bit |
| SingVL_S1_27B-MLX-6bit | 27B | no disponible | Decisión multimodal | Apache-2.0 | MLX, 6-bit |
| SingVL_S1_27B-MLX-4bit | 27B | no disponible | Decisión multimodal | Apache-2.0 | MLX, 4-bit |
| SingVL_S1_27B-MLX-3bit | 27B | no disponible | Decisión multimodal | Apache-2.0 | MLX, 3-bit |
| inclusionAI/SingVL_S1_27B | 27B | no disponible | Decisión multimodal (original) | Apache-2.0 | BF16 |

No se dispone de comparativas con modelos de otras familias (Llama, Mistral, etc.) en la información proporcionada. La comparación natural es entre las distintas cuantizaciones del propio modelo, donde la 8-bit ofrece el mejor equilibrio de fidelidad (99,53 % top-1) a costa de 29,5 GB.

## Limitaciones y advertencias

- El modelo está diseñado específicamente para tareas de decisión con etiquetas candidatas, no como generador de texto libre; usarlo fuera de ese paradigma puede degradar drásticamente los resultados.
- El recuento de parámetros (27B) no está verificado y procede de la nomenclatura del modelo base; no debe usarse para inferir tamaño de pesos o VRAM.
- La cuantización MLX está orientada a Apple Silicon; no hay garantías de funcionamiento en GPU NVIDIA, AMD u otros backends sin reconversión.
- La torre de visión se mantiene en BF16, por lo que el ahorro de memoria respecto al modelo original es menor en el componente visual.
- No se documentan sesgos conocidos, pero el modelo hereda los del Qwen3.5-27B subyacente y los datasets de evaluación (Hateful Memes, etc.) muestran un skill de 70,98 en moderación, inferior a su accuracy de 85,49, lo que sugiere posibles descalibraciones.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un modelo de scoring con probabilidades, el riesgo se traslada a la calibración de las probabilidades más que a la generación.
- Limitaciones de idioma: los idiomas soportados no están documentados; los benchmarks son mayoritariamente en inglés.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para conocer las modificaciones respecto al modelo base.
- El modelo base tiene un Public Decision Index de 75,76 en texto y 84,34 en visión; no hay datos de rendimiento específicos para la versión MLX-8bit en esos paneles, solo la fidelidad frente a BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Variante 3-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Resultados del Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados del Decision Index (visión): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
