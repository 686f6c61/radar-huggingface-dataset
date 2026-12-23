# tchedaTT/GLM-5.3-Flash-QB2-ttq

## Resumen

GLM-5.3-Flash-QB2-ttq es un repositorio de pesos pre-cuantizados de GLM-5.3-Flash, el modelo multimodal de Z.AI, preparados específicamente para ejecutarse en hardware Tenstorrent Blackhole (QuietBox 2, configuración de 4 chips / 2x p300c) mediante el bundle de servicio `qb2-serve`. No es un modelo entrenado desde cero, sino una conversión de formato y cuantización del release FP8 de `zai-org/GLM-5.3-Flash` (revisión `eb9eb208`), junto con el drafter especulativo DFlash2 de `incoai/GLM-5.3-Flash-DFlash2` (revisión `6cc6c481`), adaptado al layout que lee el runtime de Tenstorrent.

El repositorio incluye el modelo principal en formato `.ttq` (180,87 GB), la torre de visión en `.ttv` (600,49 MB), el tokenizador y plantilla de chat en un GGUF sin tensores, y el drafter en safetensors empaquetado a BFP8 en chip. La cuantización emplea block floating point: BFP4 (4,5 bits por peso) para los expertos enrutados y BFP8 (8,5 bits por peso) para atención, experto compartido, capas densas y LM head, con el router en BF16.

Su relevancia es acotada pero concreta: permite desplegar un modelo de gran tamaño en aceleradores Tenstorrent sin pasar por GPUs, y publica métricas de fidelidad frente al FP8 original (KLD medio 0,1100, mismo top-1 en el 89,60 % de los tokens, ratio de perplejidad 1,0698 sobre wikitext-2). Los pesos no funcionan de forma autónoma: requieren el bundle `tchedaTT/glm-5.3-flash-qb2-regen`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y torre de vision; decodificacion especulativa con drafter DFlash2 |
| Parametros totales | No disponible de forma explicita (el fichero de pesos principal ocupa 180.874.799.872 B en BFP4/BFP8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (4,5 bits/peso) para expertos enrutados con redondeo ponderado por imatrix; BFP8 (8,5 bits/peso) para atencion, experto compartido, capas densas y LM head; router en BF16; torre de vision en BFP8; drafter empaquetado a BFP8 en chip (1,319 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los ficheros derivados de GLM-5.3-Flash (Copyright (c) 2026 Z.AI Co., Ltd) y Apache-2.0 para los ficheros del drafter; la model card declara `mit-and-apache-2.0` |
| Formato de pesos | `.ttq` (modelo principal), `.ttv` (torre de vision), GGUF solo con metadatos de tokenizador y plantilla de chat, safetensors (drafter) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de GLM-5.3-Flash: un transformer multimodal con mezcla de expertos y torre de visión. Este repositorio no aporta datos de entrenamiento propios; se limita a convertir y cuantizar los pesos del release FP8 de Z.AI. La conversión aplica block floating point donde 16 valores comparten un exponente de 8 bits, lo que da 4,5 bits efectivos por peso en BFP4 y 8,5 en BFP8. Los expertos enrutados se cuantizan a BFP4 con redondeo ponderado por matriz de importancia (imatrix), mientras que las componentes más sensibles (atención, experto compartido, capas densas, LM head y torre de visión) se mantienen en BFP8 y el router en BF16.

El componente diferencial es el drafter DFlash2, un modelo auxiliar de decodificación especulativa procedente de `incoai/GLM-5.3-Flash-DFlash2`, almacenado en BF16 en disco (2,34 GB) y empaquetado a BFP8 en los chips (1,319 GB). La fidelidad de la cuantización se documenta con una comparación frente al FP8 original sobre el test de wikitext-2 en fragmentos de 1024 tokens (48 fragmentos): divergencia KL media de 0,1100, coincidencia de top-1 del 89,60 % y ratio de perplejidad de 1,0698. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modalidad image-text-to-text (pipeline declarado: `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión y merger en BFP8.
- Decodificación especulativa con drafter DFlash2 para acelerar la generación.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas y código: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole: el caso principal es servir GLM-5.3-Flash en un QuietBox 2 con 4 chips mediante `tt-model pull` y `tt-model serve`, evitando depender de GPUs NVIDIA.
- Evaluación de fidelidad de cuantización: los pesos permiten reproducir la comparación KLD/perplejidad frente al FP8 original sobre wikitext-2 y validar si BFP4 en expertos degrada la calidad en tareas propias.
- Inferencia multimodal en entornos con restricciones de suministro de GPU: la torre de visión incluida permite tareas de image-text-to-text sobre hardware Tenstorrent.
- Aceleración de latencia con decodificación especulativa: el drafter DFlash2 empaquetado en BFP8 está pensado para reducir el coste por token generado en el runtime `qb2-serve`.
- Integración en pipelines con API compatible con endpoints: la etiqueta `endpoints_compatible` sugiere exposición como servicio HTTP para aplicaciones cliente.
- Reproducibilidad y auditoría de artefactos: los hashes SHA-256 por fichero permiten verificar integridad en despliegues y comparar conversiones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son las métricas de fidelidad de cuantización frente al release FP8:

| Metrica | Valor |
|---|---|
| Divergencia KL media (wikitext-2 test, 1024 tokens, 48 chunks) | 0,1100 |
| Coincidencia top-1 | 89,60 % |
| Ratio de perplejidad | 1,0698 |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole, QuietBox 2 con 4 chips (2x p300c).
- Tamaño en disco del repo completo: 183,8 GB; fichero principal `.ttq`: 180.874.799.872 B; torre de visión `.ttv`: 600.486.080 B; drafter en disco: 2.342.169.800 B (1,319 GB empaquetado a BFP8 en chip).
- VRAM en GPU: no aplica; los pesos están en formato propietario `.ttq`/`.ttv` y no se ejecutan en GPUs convencionales.
- Opciones de despliegue: exclusivamente el bundle `tchedaTT/glm-5.3-flash-qb2-regen` con `tt-model pull ... --with-weights` y `tt-model serve ...`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-QB2-ttq (este) | No disponible (180,87 GB en BFP4/BFP8) | No disponible | `.ttq`, `.ttv`, safetensors | MIT + Apache-2.0 | Hugging Face, requiere QuietBox 2 |
| zai-org/GLM-5.3-Flash | No disponible | No disponible | FP8 | MIT | Hugging Face (modelo base) |
| incoai/GLM-5.3-Flash-DFlash2 | Drafter (2,34 GB en BF16) | No disponible | safetensors | Apache-2.0 | Hugging Face (drafter base) |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos base en la información proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Los pesos no son autónomos: solo los lee el `run.sh` del bundle `tchedaTT/glm-5.3-flash-qb2-regen`; no funcionan con runtimes estándar de GPU.
- Hardware muy específico: requieren un QuietBox 2 con 4 chips Blackhole (2x p300c); no hay ruta de ejecución documentada en CUDA, ROCm ni CPU.
- La cuantización BFP4 en expertos introduce degradación medible: 89,60 % de coincidencia top-1 y ratio de perplejidad 1,0698 frente al FP8, con KLD media de 0,1100.
- El GGUF incluido contiene solo tokenizador y plantilla de chat, sin tensores; no debe confundirse con una versión GGUF ejecutable.
- Licencia compuesta: MIT para los ficheros derivados de GLM-5.3-Flash y Apache-2.0 para el drafter; es necesario cumplir ambas al redistribuir.
- Idiomas soportados, longitud de contexto y sesgos no están documentados en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación y comportamiento en tareas de código, matemáticas o agentes: no evaluado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tchedaTT/GLM-5.3-Flash-QB2-ttq
- Bundle de servicio: https://huggingface.co/tchedaTT/glm-5.3-flash-qb2-regen
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter base: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Licencia MIT de GLM-5.3-Flash: https://huggingface.co/tchedaTT/GLM-5.3-Flash-QB2-ttq/blob/main/LICENSES/MIT-GLM-5.3-Flash.txt
