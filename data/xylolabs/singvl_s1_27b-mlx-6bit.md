# Xylolabs/SingVL_S1_27B-MLX-6bit

## Resumen

SingVL_S1_27B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal SingVL_S1_27B de inclusionAI, empaquetada en formato MLX por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-vlm. El modelo base es un modelo de decision multimodal construido sobre Qwen3.5-27B que responde preguntas con nombre sobre texto o JSON y hasta cuatro imagenes, puntuando etiquetas candidatas en la ultima posicion de entrada.

A diferencia de un VLM generativo al uso, SingVL S1 27B esta disenado para tareas de decision: seleccion de opciones (Choice), probabilidad de proposiciones si/no (Noul) y puntuacion ordinal en escalas de 2 a 10 niveles (Score). Esta cuantizacion mantiene el vision tower en BF16 y cuantiza el resto a 6 bits, con un tamano de repo de 22,8 GB y una divergencia KL media de 0,003343 frente al modelo BF16 en WikiText-2, chat y texto reservado.

Es relevante porque permite ejecutar localmente en Mac un modelo de 27B con capacidades de vision y decision con una perdida de precision muy baja (98,18 % de acuerdo Top-1 respecto al BF16), algo que en configuraciones de 4 bits baja al 93,32 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-27B multimodal (vision tower + backbone con atencion bidireccional completa y Gated DeltaNet causal) |
| Parametros totales | 27B (segun nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits MLX (vision tower en BF16); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base SingVL S1 27B se construye sobre Qwen3.5-27B e incorpora un vision tower para procesar hasta cuatro imagenes junto con texto o JSON. Cada pregunta se codifica como un prompt completo y el modelo puntua las etiquetas candidatas en la ultima posicion de entrada, combinando atencion bidireccional completa con Gated DeltaNet (GDN) causal. El pipeline declarado es image-text-to-text y el tag de arquitectura es qwen3_5.

Esta version concreta es una cuantizacion post-entrenamiento en 6 bits realizada por Xylolabs sobre la revision `4e42b47570d4` del modelo base, con el vision tower preservado en BF16 para mlx-vlm. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, composicion, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa o attention linear mas alla del uso de Gated DeltaNet.

## Capacidades

- Decision multimodal: seleccion de opciones (Choice) con probabilidad por candidato, evaluacion de proposiciones si/no (Noul) y puntuacion ordinal en escalas de 2 a 10 niveles (Score) con nivel esperado.
- Procesamiento conjunto de texto, JSON y hasta cuatro imagenes por peticion.
- Puntuacion de etiquetas candidatas en la ultima posicion de entrada, orientada a tareas de clasificacion y ranking.
- Capacidades de tool calling y enrutamiento evaluadas en benchmarks como BFCL (97,70 de exactitud case) y API-Bank (86,42).
- Capacidades de comprension visual evaluadas en CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, Moderation, R-Bench-M y MMMU-Pro vision.
- Razonamiento textual evaluado en MMLU (90,34), GPQA Diamond (67,35), ARC-Easy (99,37), ARC-Challenge (97,61) y WinoGrande (97,16).
- No se documentan capacidades de generacion libre de texto, audio ni modo thinking.

## Casos de uso

- Clasificacion y enrutamiento de consultas: el modelo puntua etiquetas candidatas (Choice) con probabilidad por opcion, adecuado para routers de modelos o clasificadores de intencion, como muestran los resultados en BANKING77 (94,09 macro-F1) y CLINC150+OOS (97,71 macro-F1).
- Verificacion de contratos y documentos: la tarea Noul devuelve la probabilidad de que una proposicion sea cierta, util para NLI contractual (ContractNLI, 87,09 macro-F1) y comprobacion de clausulas sobre texto o JSON.
- Evaluacion ordinal de calidad: la tarea Score asigna niveles de 2 a 10 y devuelve el nivel esperado, aplicable a moderacion de contenido (Hateful Memes, 85,49 de exactitud) o puntuacion de respuestas.
- Extraccion de informacion de documentos e infografias: con hasta cuatro imagenes por peticion y resultados de 96,55 en KIE (CORD+FUNSD) y 99,59 en InfographicVQA, sirve para extraer campos estructurados de facturas, formularios y graficos.
- Automatizacion de agentes web: Mind2Web con 95,79 de exactitud y BFCL con 97,70 permiten usar el modelo para seleccionar acciones o herramientas en flujos de navegacion y llamadas a API.
- Analisis visual cientifico y de graficos: CharXiv (88,16) y MMMU-Pro vision (61,04) lo hacen util para responder preguntas sobre figuras y diagramas tecnicos en local en Apple Silicon.
- Ejecucion local en Mac para prototipado: al estar en formato MLX con mlx-vlm, permite probar un modelo de 27B multimodal en equipos Apple sin GPU dedicada, con 22,78 GB de pesos.

## Benchmarks y rendimiento

Precision de la cuantizacion frente al modelo BF16 (medido en NVIDIA H200, PyTorch 2.15.0+cu132, computo de dequantizacion en FP32, TF32 desactivado, sobre WikiText-2 80x512, chat 37x512 y texto reservado 40x512):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL reservado | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54 % |
| MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32 % |
| MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18 % |
| MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53 % |

Indice publico de decision (Public Decision Index 0.3) del modelo base:

| Panel | Indice publico | Peticiones correctas |
|---|---:|---:|
| Texto | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark del modelo base (seleccion):

| Benchmark | Metrica | Valor |
|---|---|---:|
| CV-Bench | accuracy | 90,48 |
| BLINK | accuracy | 88,66 |
| RealWorldQA | accuracy | 87,27 |
| InfographicVQA | accuracy | 99,59 |
| Mind2Web | accuracy | 95,79 |
| KIE (CORD+FUNSD) | accuracy | 96,55 |
| MMMU-Pro vision | accuracy | 61,04 |
| BFCL | case exact accuracy | 97,70 |
| API-Bank | accuracy | 86,42 |
| BANKING77 | macro-F1 | 94,09 |
| ContractNLI | macro-F1 | 87,09 |
| MMLU | accuracy | 90,34 |
| GPQA Diamond | accuracy | 67,35 |
| ARC-Challenge | accuracy | 97,61 |
| WinoGrande | accuracy | 97,16 |

## Requisitos de hardware

- VRAM/unified memory estimada: 22,78 GB de pesos en 6 bits; con overhead de ejecucion y vision tower en BF16 se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2/M3/M4 Max o Ultra de 32 GB o mas). Las cuantizaciones 3 y 4 bits (13,93 GB y 16,05 GB) permiten configuraciones de 16-24 GB.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se documenta soporte para CUDA con este formato MLX.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), libreria mlx. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles para Apple Silicon; la guia de reproduccion del modelo base reporta latencia en PPU-ZW810E, no aplicable a MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-6bit | 27B | no disponible | Apache-2.0 | MLX safetensors 6-bit | Esta ficha; 98,18 % Top-1 vs BF16 |
| SingVL_S1_27B-MLX-4bit | 27B | no disponible | Apache-2.0 | MLX 4-bit (16,05 GB) | 93,32 % Top-1 vs BF16 |
| SingVL_S1_27B-MLX-8bit | 27B | no disponible | Apache-2.0 | MLX 8-bit (29,50 GB) | 99,53 % Top-1 vs BF16 |
| inclusionAI/SingVL_S1_27B | 27B | no disponible | Apache-2.0 | BF16 original | Modelo base sin cuantizar |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado a tareas de decision (puntuacion de etiquetas candidatas), no a generacion libre de texto; usarlo como chatbot generativo no es su proposito declarado.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, por lo que el riesgo de sesgo no puede evaluarse.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al devolver probabilidades sobre candidatos, la calibracion depende de la tarea.
- La cuantizacion a 6 bits introduce una divergencia KL media de 0,003343 y reduce el acuerdo Top-1 al 98,18 % frente al BF16; para tareas sensibles a precision puede requerirse la variante 8-bit.
- Solo se documenta soporte para MLX/Apple Silicon; no hay instrucciones para CUDA, vLLM ni otros runtimes.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de NOTICE sobre revision de origen y modificaciones.
- El recuento de parametros no esta verificado y el tamano de 27B proviene del nombre del modelo base; no debe inferirse VRAM a partir de ese dato sin considerar el tamano real del repo (22,8 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Variante 3-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Resultados del Public Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados del Public Decision Index (vision): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
