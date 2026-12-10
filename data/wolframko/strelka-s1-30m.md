# wolframko/Strelka-S1-30M

## Resumen

Strelka-S1-30M es un adaptador de decisión de tipo "System-One" desarrollado por Roman Khomutov (Winvestor & DSTU) y Artem Parshin (DSTU) que se monta sobre el backbone multimodal congelado Qwen4-35B-A3B. No es un modelo generativo autónomo: es un artefacto compacto de 29,50 MiB en FP16 que convierte un LLM grande en un clasificador de decisiones calibrado de un solo paso, capaz de responder preguntas de tipo `noul`, `choice`, `score`, `ranking` y `box` (grounding espacial de cajas) sin generar ni un solo token de salida (`output_tokens=0`).

La propuesta central es de eficiencia operativa: permite que una única GPU que ya sirve Qwen4-35B-A3B para chat abierto ejecute también decisiones calibradas y localización de elementos de interfaz gráfica en una sola pasada de prefill, con un coste declarado de 0.000 ms sobre el tráfico de chat normal cuando el adaptador está desactivado (`kjev=0`). El adaptador ocupa 29,56 MiB de VRAM, lo que supone un factor de 1.760 veces menos que un modelo standalone de decisión de 27B.

Es relevante para el ecosistema de agentes de ordenador (computer-use) porque aborda el grounding de GUI y la toma de decisiones de seguridad en entornos de escritorio reales (macOS, Windows, Ubuntu AT-SPI) con un adaptador que sobrevive a la cuantización del backbone (FP8, Q4_G128) sin degradación significativa. Los idiomas soportados son ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA bifronterizo (BiTop-LoRA) sobre backbone MoE congelado; atención bidireccional densa no causal en 8 capas |
| Parametros totales | Backbone: no disponible (Qwen4-35B-A3B); adaptador: ~15,5 M (56 matrices LoRA r=64 sobre 8 capas) |
| Parametros activos | Backbone MoE: no disponible (etiquetado A3B); adaptador: 56 LoRA activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador FP16; backbone evaluado en BF16, FP8-MoE (`float8_e4m3fn`) y Q4_G128 (4-bit g128) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kjl` (binario compacto KJL2 para motor CUDA Strata), `.pt` (checkpoint PyTorch con LoRA, readout y config) |

## Arquitectura y entrenamiento

El adaptador se compone de 56 matrices LoRA en FP16 con rango 64 y alpha 128, montadas exclusivamente sobre las 8 capas de atención completa del backbone (`[11,15,19,23,27,31,35,39]`). Sobre esas mismas capas se activa un modo de atención bidireccional densa no causal (SDPA) cuando `kjev=1`, lo que permite que el modelo "vea" toda la secuencia de entrada en una sola pasada de prefill. La lectura final se realiza mediante una cabeza de clasificación calibrada de 255 vías que emite un único token de código ASCII, con parámetros `dW`, `db` y `log_tau` para calibración de temperatura. El backbone Qwen4-35B-A3B se mantiene estrictamente congelado (40 capas: 30 GDN + 10 QSA, 256 expertos enrutados).

El entrenamiento se apoya en varios datasets: `mlfoundations-cua-dev/easyr1-103k-4MP-jedi-ui-vision-gta1-data`, `gui-wm/spine`, `HongxinLi/ScreenSpot_v2` y `merionum/ru_paraphraser` (este último para el componente bilingüe ruso). Las evaluaciones se realizan sobre splits estrictamente held-out deduplicados por hash contra todas las fuentes de entrenamiento, con `ScreenSpot-v2` y tres aplicaciones de escritorio Ubuntu (`vs_code`, `thunderbird`, `vlc`) completamente reservadas. La innovación técnica destacable es el kernel CUDA `sm_86` (`kordon_jev.cu`) que implementa BiTop-LoRA, GQA bidireccional con tiling por warps y el readout de 255 vías, con un coste declarado de 20,68 ms en RTX 3090 para T=512 (8,67 ms de LoRA + 12,01 ms de atención bidireccional).

## Capacidades

- Decisiones calibradas de un solo paso con `output_tokens=0`: tipos `noul` (sí/no), `choice` (selección múltiple), `score` (puntuación), `ranking` (ordenación) y `box` (grounding espacial de cuatro aristas).
- Grounding de GUI multimodal: localización de elementos de interfaz (texto e iconos) en capturas de pantalla de macOS, Windows y Ubuntu.
- Computer-use y agentes de escritorio: integración con AT-SPI de Ubuntu y con el protocolo A2UI de Octopus, incluyendo seguridad y recuperación.
- Bypass de chat bit-exacto: con `kjev=0` el adaptador no altera la salida del backbone (`max |Δy| = 0.0`), por lo que puede convivir con el tráfico de chat normal en la misma GPU.
- Capacidades multilingües limitadas a ruso e inglés, con evaluación específica `T1-RU`.
- Resistencia a la cuantización del backbone: el mismo adaptador FP16 funciona sobre expertos MoE en BF16, FP8 y Q4_G128.
- Contrato HTTP `POST /v1/systemone` con preguntas por clave, imágenes base64 y devolución de probabilidades calibradas por clave o coordenadas normalizadas `{top, bottom, left, right}`.

## Casos de uso

- Automatización de escritorio con agentes: el adaptador responde en una sola pasada si una pantalla requiere intervención humana (login, 2FA, CAPTCHA o pago) mediante la pregunta `noul`, lo que permite a un agente de computer-use pausar y ceder el control sin generar texto.
- Grounding de elementos de interfaz en pipelines de RPA: dada una captura y una instrucción como "localiza el icono Export Directly as PDF", devuelve coordenadas normalizadas de caja, adecuado para automatizar LibreOffice Calc u otras aplicaciones de escritorio con `Box@50` del 95,20%.
- Enrutado y clasificación de intenciones en producción: el tipo `choice` permite clasificar la intención del usuario entre un conjunto cerrado de opciones en un solo paso de prefill, reduciendo latencia frente a generación autoregresiva.
- Puntuación y ranking de candidatos: el tipo `score` y `ranking` sirve para ordenar respuestas, elementos de UI o acciones candidatas de un agente antes de ejecutar la siguiente acción.
- Seguridad y recuperación en agentes A2UI: con `Octopus A2UI + Safety/Recovery` alcanza un 99,33% (skill 99,17) en 180 ítems held-out, útil para validar acciones antes de ejecutarlas.
- Servicio compartido de chat y decisión en una sola GPU: al no añadir overhead con `kjev=0`, un despliegue que ya sirve Qwen4-35B-A3B para chat puede exponer el endpoint `/v1/systemone` en la misma instancia sin duplicar hardware.
- Evaluación de robustez ante cuantización: equipos que sirven el backbone en FP8 o Q4_G128 pueden reutilizar el mismo adaptador FP16 sin reentrenar, según los datos de resiliencia publicados.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (diez jueces):

| Modelo | Tamano extra | `eval_600` | ECE ↓ | `T1-RU` | Real Vis | `Box@50` | 5-Suite | Flips ↓ | RedTeam |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (congelado) | 0 MiB | 68,94 | 0,1555 | 53,52 | 78,51 | 0,0% | 40,19 | 19,74% | 93,33% |
| T-Decision-1-27B (standalone) | 51,96 GiB | 88,73 | 0,0302 | 64,48 | 84,76 | 0,0% | 67,59 | 5,13% | 96,67% |
| v4.1 (Stage A) | 29,50 MiB | 85,15 | 0,0419 | 67,24 | 86,01 | 94,00% | 86,48 | 8,97% | 93,33% |
| Strelka-S1-30M (Stage B, FP8-MoE) | 29,50 MiB | 86,86 | 0,0455 | 67,81 | 86,01 | 95,20% | 87,18 | 10,77% | 95,00% |

Grounding de computer-use en benchmarks held-out:

| Benchmark held-out | Items | v4.1 zero-shot | Strelka-S1-30M (FP8) | Strelka-S1-30M (BF16) |
|---|---:|---:|---:|---:|
| `ScreenSpot-v2` Desktop (ClickAcc / IoU@50) | 160 | 65,62% / 29,38% | 93,12% / 57,50% | 93,75% / 62,50% |
| macOS Text / Icon ClickAcc | 40 / 40 | 72,5% / 47,5% | 97,5% / 92,5% | 100,0% / 90,0% |
| Windows Text / Icon ClickAcc | 40 / 40 | 82,5% / 60,0% | 92,5% / 90,0% | 92,5% / 92,5% |
| Ubuntu AT-SPI no visto (`vs_code`, `thunderbird`, `vlc`) | 240 | 62,92% (ECE 0,1210) | 64,17% (ECE 0,0712) | no disponible |
| Octopus A2UI + Safety/Recovery | 180 | 97,28% (skill 96,67) | 99,33% (skill 99,17) | no disponible |

Resiliencia a la cuantización del backbone congelado (mismo adaptador FP16 de 29,50 MiB):

| Precisión MoE congelada | VRAM MoE | `eval_600` (ECE ↓) | `T1-RU` (ECE ↓) | `ScreenSpot-v2` Click (IoU@50) |
|---|---:|---:|---:|---:|
| BF16 (referencia exacta) | 64,4 GiB | 85,37 (0,0409) | 67,42 (0,0609) | 93,75% (62,50%) |
| FP8-MoE (`float8_e4m3fn`) | 32,2 GiB | 86,86 (0,0455) | 67,81 (0,0518) | 93,12% (57,50%) |
| Q4_G128-MoE (4-bit g128) | 17,1 GiB | 84,25 (0,0370) | 69,78 (0,0464) | 93,75% (56,88%) |

## Requisitos de hardware

- VRAM del adaptador: 29,56 MiB en GPU (`30.930.848` bytes en disco), independientemente de la cuantización del backbone.
- VRAM del backbone según precisión MoE: 64,4 GiB en BF16, 32,2 GiB en FP8-MoE y 17,1 GiB en Q4_G128.
- GPU recomendadas: el kernel CUDA `sm_86` está validado en RTX 3090; se incluyen kernels Triton FP8 para Blackwell `sm_120`. No se detallan otras GPU en la información disponible.
- Cabe en GPU consumer: sí, con el backbone en Q4_G128 (17,1 GiB de MoE) o FP8 (32,2 GiB) según la VRAM disponible; el adaptador en sí es despreciable.
- Opciones de despliegue: motor CUDA propietario `Strata` con el binario `.kjl` y el handler HTTP `engine/systemone.py`; el checkpoint `.pt` permite integración vía PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 20,68 ms por llamada en RTX 3090 `sm_86` con T=512 (8,67 ms LoRA + 12,01 ms atención bidireccional GQA); 0,000 ms de overhead sobre el chat con `kjev=0`. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano extra | Contexto | `eval_600` | `Box@50` | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Strelka-S1-30M | Adaptador LoRA sobre Qwen4-35B-A3B | 29,50 MiB | no disponible | 86,86 | 95,20% | Apache 2.0 | Hugging Face |
| T-Decision-1-27B | Modelo standalone de decisión | 51,96 GiB | no disponible | 88,73 | 0,0% | no disponible | no disponible |
| v4.1 (Stage A) | Adaptador predecesor | 29,50 MiB | no disponible | 85,15 | 94,00% | no disponible | no disponible |
| Qwen4-35B-A3B (congelado) | Backbone sin adaptador | 0 MiB | no disponible | 68,94 | 0,0% | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: solo emite decisiones calibradas de un token de salida; no puede usarse para chat ni generación de texto libre.
- Dependencia estricta del backbone Qwen4-35B-A3B congelado y del motor CUDA `Strata`; el `.kjl` no es portable a otros runtimes sin conversión.
- Cobertura lingüística limitada a ruso e inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- El rendimiento en Ubuntu AT-SPI no visto es moderado (64,17% de acierto, ECE 0,0712), muy por debajo del `ScreenSpot-v2` (93,12%), lo que indica sensibilidad a la distribución de interfaces.
- La calibración (ECE) empeora ligeramente en FP8 (0,0455) frente a BF16 (0,0409) y Q4_G128 (0,0370); la selección de cuantización afecta a la fiabilidad de las probabilidades, no solo a la precisión.
- Tasa de "flips" del 10,77%, superior al 5,13% del standalone T-Decision-1-27B; puede implicar inestabilidad en decisiones sensibles.
- Resultados RedTeam del 95,00%, por debajo del 96,67% del standalone; no se detalla la metodología de red teaming.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo (0,1 GB) no incluye el backbone; el código del motor y los kernels requieren revisión propia antes de uso en producción.
- No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje generalista.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Strelka-S1-30M
- Paper técnico (PDF): `paper/strelka_paper.pdf` (incluido en el repositorio)
- Paper corto (Markdown): `paper/strelka_paper.md` (incluido en el repositorio)
- Figuras de arquitectura y resultados: `assets/fig1_architecture.png`, `assets/fig2_pareto_and_judges.png`, `assets/fig3_screenspot_and_quant.png`, `assets/fig4.png`
- Motor y kernels: `engine/qwen4_fast_kernels.py`, `engine/kordon_jev.cu`, `engine/kordon_jev.hpp`, `engine/systemone.py`
- Resumen de evaluación: `eval_summary.json`
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations-cua-dev/easyr1-103k-4MP-jedi-ui-vision-gta1-data
- Dataset de entrenamiento: https://huggingface.co/datasets/gui-wm/spine
- Dataset de entrenamiento: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/merionum/ru_paraphraser
