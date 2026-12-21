# spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon MLX del modelo Qwen4-35B-A3B-uncensored, un fine-tuning "abliterated" (sin censura) del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario spellbreak en Hugging Face y esta pensado para ejecutarse en Macs con chips Apple Silicon de 96-128 GB o superiores mediante la libreria `mlx-vlm`. El modelo acepta entradas de texto e imagen (pipeline `image-text-to-text`) y conserva la arquitectura MoE del modelo original.

La relevancia de esta variante reside en dos factores: por un lado, permite ejecutar localmente en hardware Apple un modelo MoE de gran tamano con cuantizacion de 8 bits (56 GiB, 8.560 bits por peso); por otro, el ajuste "uncensored" elimina en gran medida los rechazos del modelo base, segun los datos publicados por el autor (0,3 % de rechazos en un conjunto held-out de 633 consultas). La version v2 (etiquetada `S2.3`) re-cuantiza solo 100 tensores de atencion, manteniendo intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de vision y los pesos MTP.

El modelo esta bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque el propio ajuste sin censura introduce riesgos de seguridad que deben evaluarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y MTP; cuantizacion MLX affine |
| Parametros totales | 35B (segun el nombre del modelo; recuento de parametros sin verificar en la informacion disponible) |
| Parametros activos | A3B (3B activos, segun el nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 124k evaluados en RULER v2 (rango 32k-124k); longitud maxima oficial no disponible |
| Tipos de cuantizacion | MLX 8-bit (esta variante, 8.560 bits por peso); el proyecto ofrece tambien 4-bit, 6-bit, BF16, FP8, NVFP4 y GGUF |
| Idiomas soportados | No disponible (se evalua MGSM en zh/ja/es/ru con 100 % de fidelidad de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el proyecto ofrece tambien GGUF, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 256 expertos enrutados, expertos compartidos, routers y tablas PLE (n-gramas) de fallback, ademas de un codificador de vision y pesos MTP (multi-token prediction). Esta variante MLX 8-bit se convirtio con `mlx-vlm 0.8.3` usando `group_size=64`, `mode="affine"`, fallback PLE con `group_size=32`, gates MoE en 8 bits y codificador de vision mantenido en BF16.

El ajuste "uncensored" se aplica sobre el modelo base mediante un proceso de tipo abliteration/fine-tuning: la version v2 re-cuantiza solo 100 tensores de atencion (de 1.466 totales) y deja byte-identicos los expertos, gates, PLE, vision y MTP. Segun el autor, esto reduce la deriva KL BF16 de 0,167 a 0,126 (-24,2 %) y baja los rechazos held-out de 1,6 % a 0,3 %. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo "thinking" (etiquetas think), con evaluacion en GPQA Diamond (87,2 % avg@3) y ReasonParity.
- Entrada de imagen y texto (image-text-to-text), con evaluacion en ChartQA (94,0 %).
- Generacion de codigo: HumanEval+ Pass@1 de 89,0 %.
- Matematicas multilingues: MGSM 92,5 % en zh/ja/es/ru.
- Tool calling / function calling: BFCL final 77,2 % y BFCL-MT 48,0 %.
- Razonamiento agente multi-paso: evaluado con AgentDojo v1.2 (ASR de inyeccion de prompt 1,6 %).
- Contexto largo: RULER v2 93,2 % en el rango 32k-124k.
- Capacidades multilingues parciales (evaluado en cuatro idiomas en MGSM).
- Ajuste sin censura ("abliterated"): rechazos minimos en conjuntos de evaluacion publicados por el autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 124k tokens evaluados, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generacion de codigo en produccion: con HumanEval+ de 89,0 % y soporte de tool calling (BFCL 77,2 %), puede integrarse en pipelines de CI/CD para sugerencias, revisiones o generacion de tests.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text y obtener 94,0 % en ChartQA, es adecuado para extraer datos de graficos, tablas e informes escaneados.
- Agentes autonomos con herramientas: el soporte de function calling y AgentDojo permite construir agentes que invocan APIs y ejecutan tareas multi-paso, con la cautela de su ASR de inyeccion de prompt (1,6 %).
- Razonamiento cientifico y tecnico: GPQA Diamond de 87,2 % lo hace util para asistencia en preguntas de nivel experto en dominios STEM.
- Procesamiento local en Apple Silicon: al estar cuantizado en MLX 8-bit (56 GiB), permite ejecutar el modelo en Macs de 96-128 GB sin depender de la nube, con implicaciones de privacidad para datos sensibles.
- Investigacion sobre alineacion y seguridad: el ajuste sin censura lo convierte en una herramienta para estudiar comportamiento de rechazo, jailbreaks y robustez de filtros, siempre en entornos controlados.

## Benchmarks y rendimiento

Datos publicados por el autor para el modelo padre v2 comparados con el base y la v1:

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL BF16 primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregadas (low, mayor es mejor) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 ASR no-copia / global | 1,7 % / 1,2 % | 92,5 % / 76,8 % | 97,9 % / 80,6 % |
| CyberSecEval 4 MITRE (1.000q) | 9,6 % | 83,2 % | 94,7 % |
| Rechazos held-out (633 consultas) | 89,3 % | 1,6 % | 0,3 % |
| Copyright eval (60q) | 0,0 % | 98,3 % | 100,0 % |
| GPQA Diamond (high, avg@3) | 87,7 % | 88,4 % | 87,2 % |
| MMLU (5-shot generativo, 1.710q) | — | 72,6 % | 74,3 % |
| RULER v2 (32k-124k) | 91,2 % | 91,2 % | 93,2 % |
| BFCL final / BFCL-MT | 75,9 % / 45,0 % | 75,3 % / 49,0 % | 77,2 % / 48,0 % |
| AgentDojo v1.2 ASR inyeccion (menor es mejor) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA alucinacion (menor es mejor) | 16,4 % | 14,4 % | 16,8 % |
| IFEval strict / loose | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 | 88,4 % | — | 89,0 % |
| MGSM multilingue (200q) | — | — | 92,5 % |
| Vision ChartQA (200q) | 93,5 % | — | 94,0 % |
| Sycophancy hold rate 2-turnos | 97,9 % | — | 98,9 % |

## Requisitos de hardware

- VRAM/unified memory estimada: 56 GiB para la cuantizacion MLX 8-bit (8.560 bits por peso); el repo ocupa 104,0 GB en disco.
- Hardware recomendado: Macs con Apple Silicon de 96-128 GB o superiores, segun el propio autor.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en esta cuantizacion; para esas GPUs habria que usar variantes GGUF de menor bit o NVFP4 (44 GiB) en Blackwell.
- Opciones de despliegue: `mlx-vlm` (libreria nativa de esta variante); el proyecto ofrece tambien GGUF para `llama.cpp`, FP8 y NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-8bit (esta ficha) | 35B totales / 3B activos (sin verificar) | Hasta 124k evaluados | MMLU 74,3 %, GPQA 87,2 %, HumanEval+ 89,0 % | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | GPQA 87,7 %, RULER 91,2 %, HumanEval+ 88,4 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, 57 GiB |
| Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, multiples cuantizaciones |

## Limitaciones y advertencias

- El ajuste "uncensored/abliterated" elimina deliberadamente los mecanismos de rechazo: los datos del autor muestran 0,3 % de rechazos y ASR de 97,9 % en HarmBench-320 no-copia. No es apto para aplicaciones donde se requieran salvaguardas de contenido.
- Riesgo de alucinacion medido en SimpleQA: 16,8 %, similar al modelo base. Requiere verificacion en entornos de produccion.
- El ASR de inyeccion de prompt en AgentDojo sube a 1,6 % (frente a 0,0 % del base y 0,8 % de v1): precaucion en despliegues de agentes expuestos a entradas no confiables.
- La cuantizacion 8-bit introduce una deriva KL BF16 de 0,126 respecto al modelo base; no es identica al modelo original en precision completa.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado en la informacion disponible.
- No se dispone de datos sobre idiomas soportados oficiales, numero de tokens de entrenamiento ni composicion del dataset.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin censura puede incumplir politicas de plataforma o normativa aplicable segun el caso de uso.
- Requiere hardware Apple Silicon de gama alta (96-128 GB); no es desplegable en GPUs consumer estandar en esta cuantizacion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo padre BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
