# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF publicada por tenet-lab sobre el modelo base Qwen/Qwen3.5-4B (licencia Apache-2.0). Se trata de un ajuste de espacio de subespacios (denominado por el autor "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery") aplicado antes de la cuantizacion, con el objetivo declarado de reducir la deriva KL respecto al modelo original y preservar la torre de vision multimodal. El resultado se distribuye como un unico fichero GGUF autoportante con escalera de cuantizaciones (Q4_K_M, Q8_0, IQ4_XS) y un proyector multimodal separado en F16.

El modelo resuelve el problema de desplegar un modelo multimodal de 4.326.350.848 parametros en hardware de consumo y en movil, con huellas de entre 2,44 y 4,29 GiB. Incorpora una matriz de importancia (imatrix.dat) calibrada con datos multi-dominio (prosa, matematicas, Python AST y unified diffs) para proteger la cabeza de salida y los embeddings a Q6_K/Q8_0. El autor lo presenta como base para un adaptador LoRA de seguridad de aplicaciones (AppSec Pro v4) orientado a parcheo de vulnerabilidades.

Es relevante ahora porque combina tres piezas poco habituales en un modelo de este tamano: vision preservada tras cuantizacion, un ajuste de subespacios con metrica de deriva KL publicada y un ecosistema de herramientas CLI (tenet-lab) para auditoria de codigo en entornos air-gapped. La fecha de creacion del repositorio es 2026-12-08.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B; no se detalla la variante interna |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | CKA-Q4_K_M, CKA-Q8_0, CKA-IQ4_XS; proyector vision en F16; imatrix.dat |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio, Jan y PocketPal |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4.326.350.848 parametros con torre de vision (pipeline image-text-to-text). Sobre esa base se aplica un ajuste denominado "Atom-Column Lancet Stage-1 Terse-Unslop subspace surgery" con los hiperparametros H23 y anchor_kl = 0.01525, que segun el autor reduce la deriva KL un 13,2 % frente a un control uniforme. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion se realiza con una matriz de importancia multi-dominio (imatrix.dat, ~12 MB) construida a partir de prosa, matematicas, Python AST y unified diffs. La cabeza de salida (output.weight) y los embeddings (token_embd.weight) se protegen a Q6_K/Q8_0 mediante un esquema de 10 chunks. El proyector multimodal se distribuye aparte como mmproj-model-f16.gguf (641,3 MiB). Se ofrece tambien un delta LoRA PEFT/GGUF de 10,1 MB como alternativa a los pesos fusionados completos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: GSM8K 0-shot reportado en la escalera de cuantizaciones.
- Generacion de codigo: HumanEval pass@1 reportado; soporte de Python AST y unified diffs en la calibracion.
- Vision multimodal (image-text-to-text): el proyector mmproj permite procesar capturas de pantalla y diagramas con llama-server.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Agentes y razonamiento multi-paso: el ecosistema tenet-lab plantea auditorias de seguridad en sandbox con pytest, lo que implica flujos multi-paso, aunque no se detalla soporte nativo de agentes.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona benchmarks ejecutados en modo "non-thinking", lo que sugiere que el modelo base dispone de etiquetas think; no se detalla su comportamiento.
- Capacidad especial: adaptador LoRA AppSec Pro v4 para parcheo de vulnerabilidades (83,3 % vuln_pass@4 y 100,0 % Paired-SAFE en SecGym v0.3, segun el autor).

## Casos de uso

- Asistente de codigo en portatil: con Q4_K_M (2,62 GiB) se puede ejecutar en un portatil de 4-8 GB de RAM o en un Mac con Apple Silicon, ofreciendo generacion de codigo y matematicas con HumanEval 90,0 % y GSM8K 76,67 % en la variante cuantizada.
- Revision de capturas y diagramas: usando el proyector mmproj-model-f16.gguf con llama-server, el modelo puede describir interfaces, leer diagramas de arquitectura o extraer texto de imagenes en un flujo image-text-to-text.
- Auditoria de seguridad en air-gapped: combinado con el LoRA AppSec Pro v4 y la CLI tenet audit, permite triaje determinista de vulnerabilidades contra un llama-server local sin conexion externa.
- Despliegue en movil: la variante IQ4_XS (2,44 GiB) esta pensada para PocketPal en iOS/Android y dispositivos edge con 4 GB, manteniendo GSM8K 83,33 % y HumanEval 88,33 %.
- Prototipado rapido con Ollama: el comando ollama run hf.co/... permite probar el modelo en un solo paso, util para evaluar calidad antes de integrarlo en un pipeline.
- Generacion de parches y diffs: la calibracion con unified diffs y Python AST lo hace adecuado para tareas de refactorizacion y generacion de parches en repositorios, con soporte de LoRA para parcheo de seguridad.
- Servicio local compatible con API OpenAI: llama-server expone un endpoint /v1 que permite integrarlo en herramientas existentes (por ejemplo, asistentes de IDE o bots) sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor (llama.cpp CUDA, temp=0, modo non-thinking):

| Cuantizacion | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro |
|---|---|---|---|---|
| CKA-Q4_K_M | 2,62 GiB | 76,67 % | 90,0 % | 83,33 % |
| CKA-Q8_0 | 4,29 GiB | 83,33 % | 93,33 % | 88,33 % |
| CKA-IQ4_XS | 2,44 GiB | 83,33 % | 88,33 % | 85,83 % |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,44 GiB (IQ4_XS), 2,62 GiB (Q4_K_M), 4,29 GiB (Q8_0); anadir 641,3 MiB si se usa el proyector de vision F16.
- GPU recomendadas: el autor cita portatiles de 4-8 GB, Mac con Apple Silicon de 8-16 GB y workstations. No se especifican A100/H100 ni RTX 4090 como objetivo; el modelo esta orientado a hardware de consumo y edge.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas (Q4_K_M e IQ4_XS) y en Mac de 8-16 GB (Q8_0).
- Opciones de despliegue: Ollama, LM Studio, llama.cpp (llama-server), Jan, PocketPal (movil) y la CLI tenet-lab (>=0.3.9).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 | 4,33 B | no disponible | Apache-2.0 | GGUF | Vision preservada, imatrix multi-dominio, LoRA AppSec |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar ni ajuste de subespacios |
| Tenet-Qwen3.6-16B-A3B-Compact | 16 B (3 B activos) | no disponible | Apache-2.0 | GGUF | Variante MoE compacta del mismo autor, para 12-16 GB |
| Tenet-Gemma-4-14B-A4B-Compact | 14 B (4 B activos) | no disponible | Apache-2.0 | GGUF | Variante MoE western del mismo autor, para 12-16 GB |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; los benchmarks reportados (GSM8K, HumanEval) no miden factualidad.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas soportados no estan documentados.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del adaptador LoRA AppSec Pro v4, que el autor distribuye por separado.
- Caveat de produccion: los benchmarks provienen del propio autor (llama.cpp CUDA, temp=0, non-thinking) y no han sido replicados de forma independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- El ajuste "Terse-Unslop" y la metrica de deriva KL (anchor_kl = 0.01525, -13,2 % vs control uniforme) son afirmaciones del autor sin validacion externa disponible.
- El soporte de tool calling y de agentes no esta confirmado explicitamente; verificar antes de integrarlo en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante LoRA: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
- Variante 16B MoE: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma 14B MoE: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- CLI en PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Aviso de seguridad GHSA: https://github.com/advisories/GHSA-r6vv-4vqv-8m75
