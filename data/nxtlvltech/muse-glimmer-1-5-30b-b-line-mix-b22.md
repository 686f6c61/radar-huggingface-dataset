# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22

## Resumen

Muse-Glimmer-1.5-30B-B-Line-Mix-B22 es un paquete de cuantización mixta de precisión del modelo de texto Muse-Glimmer-1.5-30B de Meta, publicado por el usuario nxtlvltech bajo el formato propietario `muse-quant-pack-v1`. No es un modelo entrenado desde cero, sino una conversión de pesos a códecs ggml K-quant y Q8_0 empaquetados en shards safetensors con un `manifest.json` que documenta los códecs por submódulo, el error relL2 por tensor y los hashes de verificación. El paquete ocupa 21,822 GB y se distribuye en 63 ficheros (55 shards de safetensors, config, tokenizer, chat template y sumas SHA256).

El interés técnico del paquete reside en su asignación de precisión: Q8_0 para embeddings, `lm_head`, atenciones (q, k, v, o, gate) y Q5_K ponderado por imatrix para las capas MLP (gate, up, down), cubriendo 418 módulos lineales de texto con 6,2677 bits por peso. El autor reporta un error relL2 global de 0,01095 (39,21 dB) frente al checkpoint BF16 y una divergencia KL de 0,00196 frente a Q8_0 sobre su conjunto de evaluación de 87 contextos y 696 posiciones.

La relevancia es limitada por una advertencia explícita del propio autor: el formato no es GGUF ni es cargable por `llama.cpp` o `transformers`; requiere el kernel denso K-quant de B-Line, que no está incluido en la versión pública v1.4.0-preview (esta solo ejecuta el paquete W4-g32). Además, el paquete es solo de texto: excluye la torre de visión y el drafter DFlash-2 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B de Meta, según el autor); 52 capas inferidas por los shards `layer-000..051` |
| Parametros totales | 30B (según el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (embedding, `lm_head`, atenciones q/k/v/o/gate) y Q5_K ponderado con imatrix (MLP gate/up/down); 6,2677 bpw |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el repo incluye un fichero `LICENSE` fuera de `SHA256SUMS`, sin contenido especificado) |
| Formato de pesos | Shards safetensors con códecs ggml K-quant/Q8_0 en layout `muse-quant-pack-v1` + `manifest.json`; no es GGUF |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una cuantización post-entrenamiento del modelo Muse-Glimmer-1.5-30B de Meta. Los pesos se reorganizan en 418 módulos lineales de texto más 209 normas en BF16, distribuidos en 55 shards de safetensors. La asignación de precisión es mixta por submódulo: Q8_0 para las matrices más sensibles (embeddings, `lm_head` y proyecciones de atención) y Q5_K con ponderación por imatrix para las tres matrices MLP de cada capa.

La imatrix se generó con `llama-imatrix` (build CPU de llama.cpp, 2026-12-19) sobre el fichero `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, con `-c 512 --chunks 80 --no-ppl --process-output`, procesando 80 chunks de 512 tokens (40.960 tokens en total) sobre un corpus público de cinco dominios: código (Magicoder-Evol-Instruct-110K), matemáticas (NuminaMath-CoT), chat (tulu-3-sft-mixture), prosa (cosmopedia-v2) y herramientas (hermes-function-calling-v1). El resultado son 417 entradas y 13,35 MB de imatrix, con hashes SHA256 publicados tanto de la imatrix como del corpus. Ni la imatrix ni el corpus se distribuyen en el repo.

La innovación técnica destacable es metodológica: el `manifest.json` documenta por tensor y por submódulo el error relL2 y el SQNR, junto con un proxy de error ponderado por imatrix, y el autor publica intervalos de confianza por bootstrap de clústeres de contexto (1000 réplicas, semilla 1). Las métricas se midieron en la ruta de referencia CPU/host de B-Line (decuantización a BF16 con activaciones y KV en F32, numéricas equivalentes a W4A16), no en GPU.

## Capacidades

- Generación de texto en inglés (el paquete es solo de texto; la torre de visión del modelo base no está incluida).
- Razonamiento y matemáticas: el corpus de calibración incluye NuminaMath-CoT, lo que sugiere cobertura de cadenas de razonamiento, aunque no se documentan capacidades específicas del modelo base.
- Generación de código: el corpus de imatrix incluye Magicoder-Evol-Instruct-110K.
- Tool calling / function calling: el corpus de calibración incluye hermes-function-calling-v1, lo que indica que el modelo base está orientado a uso de herramientas.
- Conversación multi-turno: se incluye `chat_template.jinja` y `generation_config.json`.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no incluidas en este paquete (la torre de visión se excluye explícitamente).

## Casos de uso

- Evaluación de cuantizaciones: el paquete sirve como referencia reproducible para comparar asignaciones de precisión (Q8_0 + Q5_K imatrix frente a Q4_K o W4-g32) midiendo KL frente a BF16 sobre el conjunto de 10 prompts del repositorio B-Line. Es adecuado porque publica el manifest con error por tensor y hashes verificables.
- Investigación en compresión de modelos: permite estudiar el impacto de la ponderación por imatrix en capas MLP frente a atenciones, con datos por clase (código 0,00104, hechos 0,00090, prosa 0,00311 de KL) que aíslan dónde duele más la cuantización.
- Reproducción de pipelines de calibración: los hashes de imatrix y corpus permiten reconstruir exactamente el proceso con `llama-imatrix` y verificar que el paquete coincide bit a bit con el publicado.
- Desarrollo de kernels: al requerir el kernel denso K-quant de B-Line (Q8_0/Q6_K/Q4_K/Q5_K), el paquete funciona como objetivo de pruebas para implementar y validar esos kernels en GPU Arc o en CPU.
- Inferencia en CPU/host con memoria limitada: una vez decuantizado a BF16 en la ruta de referencia, el modelo de 30B ocupa aproximadamente 21,8 GB de pesos, lo que permite ejecutarlo en servidores con 32-64 GB de RAM sin GPU de gran memoria.
- Archivado y auditoría de artefactos: el `SHA256SUMS` cubre los 62 ficheros del paquete (excluyendo README, NOTICE y LICENSE), lo que facilita la verificación de integridad en entornos de producción o cumplimiento.
- Comparación de puntos de la curva tamaño-calidad: junto con el hermano A18 (18,157 GB) y el paquete W4-g32 (16,106 GB), permite elegir el punto de compromiso entre 16 y 22 GB según la precisión exigida.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 87 contextos / 696 posiciones, referencia BF16:

| Brazo | Tamano | KL vs BF16 [IC 95 %] | KL vs Q8_0 [IC 95 %] | Top-1 agree | Task pass | Exact-48 | Token-acc |
|---|---:|---|---|---:|---:|---:|---:|
| B22 (este paquete) | 21,822 GB | 0,00189 [0,0014; 0,0024] | 0,00196 [0,0014; 0,0025] | 97,8 % | 10/10 | 60 % | 64,2 % |
| A18 (`...-Mix-A18`) | 18,157 GB | 0,00823 [0,0065; 0,0102] | 0,00822 [0,0065; 0,0101] | 96,0 % | 10/10 | 30 % | 51,7 % |
| W4-native (Q8_0 + W4-g32 MLP) | 19,554 GB | 0,01337 | 0,01359 [0,0104; 0,0170] | 95,8 % | 9/10 | 30 % | 41,5 % |
| all-Q8_0 de referencia | 29,597 GB | 0,00013 [0,0001; 0,0002] | — | 99,7 % | — | — | — |
| W4-g32 RTN previo | 16,106 GB | 0,02671 | — | 94,5 % | 9/10 | 40 % | 57,3 % |

Notas del autor: el KL por clase de B22 es 0,00104 en código, 0,00090 en hechos y 0,00311 en prosa (la clase más difícil). El top-1 de datos generados (48 tokens) es 82,04 % frente a 82,61 % de la referencia (McNemar p=0,289, no significativo) y el KL de vocabulario completo es 0,00198. Frente a cuantizaciones mixtas publicadas para el mismo modelo en un setup Vulkan/llama.cpp B70 (muestra de evaluación distinta), B22 queda un 62 % por debajo de B70-Max (0,0051 a 21,8 GB) y A18 un 37 % por debajo de B70-Auto17G (0,0130 a 18,3 GB); ambos superan también a ggml-org Q4_K_M (0,0222). El autor advierte que la comparación usa la misma definición de métrica pero distinta muestra. Las numéricas son equivalentes a W4A16 (decuantización a BF16, activaciones y KV en F32), sin efecto de cuantización de activaciones ni de KV, y con n=10 prompts / 696 posiciones.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 21,822 GB en disco; en la ruta de referencia CPU/host se decuantiza a BF16 (≈ 60 GB para 30B parámetros en BF16, aunque el autor cita el payload de 21,8 GB como tamaño del paquete). No se documenta un requisito de VRAM en GPU para este formato.
- GPU recomendadas: el autor menciona GPU Arc como objetivo del próximo kernel denso K-quant; no hay datos de ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el formato no es ejecutable hoy en GPU con B-Line v1.4.0-preview.
- Opciones de despliegue: no es compatible con llama.cpp ni con `transformers` en su estado actual; requiere el kernel denso K-quant de B-Line (Q8_0/Q6_K/Q4_K/Q5_K), ausente en la preview v1.4.0. La única ruta operativa documentada es la ruta de referencia CPU/host de B-Line con decuantización a BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento (KL vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-Mix-B22 (este) | 30B | No disponible | 0,00196 | No disponible | HF, formato `muse-quant-pack-v1` |
| Muse-Glimmer-1.5-30B-B-Line-Mix-A18 | 30B | No disponible | 0,00822 | No disponible | HF, 18,157 GB |
| Muse-Glimmer-1.5-30B-B-Line-W4-g32 | 30B | No disponible | 0,01359 | No disponible | HF, 16,106 GB |
| ggml-org Q4_K_M del mismo modelo | 30B | No disponible | 0,0222 | No disponible | GGUF, ejecutable en llama.cpp |
| B70-Max (Vulkan/llama.cpp, mismo modelo) | 30B | No disponible | 0,0051 (muestra distinta) | No disponible | 21,8 GB |

El paquete B22 es el de menor divergencia de los publicados por el autor para este modelo, a costa de 3,67 GB adicionales frente a A18 (4,2 veces menor KL). La contrapartida es la compatibilidad: los GGUF de ggml-org y los paquetes B70 son ejecutables en llama.cpp, mientras que B22 no lo es en la versión pública actual.

## Limitaciones y advertencias

- Formato no estándar: no es GGUF ni cargable por `llama.cpp` o `transformers`; requiere el kernel denso K-quant de B-Line, que no está en la preview v1.4.0 (esta solo ejecuta el paquete W4-g32).
- En GPU Arc, estos paquetes son un objetivo de formato para el próximo kernel, no una descarga ejecutable hoy.
- Solo texto: la torre de visión y el drafter DFlash-2 del modelo base no están incluidos.
- No es un modelo oficial de Meta ni está respaldado por Meta; es una conversión de terceros.
- Evaluación limitada: n=10 prompts y 696 posiciones, con intervalos de confianza amplios; las comparaciones con B70 usan muestras distintas y el autor pide tratarlas como "misma métrica, distinta muestra".
- Numéricas medidas en ruta CPU/host con decuantización a BF16 y activaciones/KV en F32 (equivalente W4A16); no incluyen efectos de cuantización de activaciones ni de KV, por lo que el rendimiento real en producción puede diferir.
- La imatrix y el corpus de calibración no se distribuyen; solo se publican sus hashes.
- Licencia no disponible en la información proporcionada: no se puede confirmar el uso comercial sin consultar el fichero `LICENSE` del repositorio.
- `SHA256SUMS` no cubre `README.md`, `NOTICE` ni `LICENSE`, por lo que la integridad de esos tres ficheros no está verificada por el manifiesto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización, hereda los del modelo base, que tampoco se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Hermano A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Hermano W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Repositorio B-Line (referenciado en la model card, sin URL explícita): no disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
