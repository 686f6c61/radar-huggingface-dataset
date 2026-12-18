# WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all

## Resumen

Qwen4-35B-A3B Uncensored (DealignAI) Q4_K_M NInfer-all es una conversión específica para el motor NInfer-all del modelo GGUF Qwen4-35B-A3B-UNCENSORED publicado por DealignAI. Se trata de un Mixture of Experts (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, derivado del Qwen4-35B-A3B original de Qwen. La variante "uncensored" elimina los mecanismos de rechazo directamente en los pesos, sin adaptadores ni vectores de control adicionales.

El modelo conserva la arquitectura original de Qwen4: 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con ocho activos más un experto compartido por token, embedding de n-gramas con hashing, torre de visión y bloque MTP (multi-token prediction). DealignAI aplicó una cuantización Q4_K_M con imatrix propia tras el proceso de eliminación de rechazos.

Este repositorio concreto es un artefacto de conversión v4 para NInfer-all, el fork de WaveCut del motor NInfer, y no funciona con NInfer upstream. Es relevante para desarrolladores que necesiten un MoE de 35B con capacidades de visión y decodificación especulativa (MTP) ejecutable en una GPU de consumo como la RTX 5090, con la advertencia de que la licencia restringe el servicio de inferencia alojado a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido: 40 capas (30 Gated DeltaNet, 10 atención dispersa), 256 expertos enrutados + 1 compartido, torre de visión, bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (expertos Q4_K y Q6_K; atención, Gated DeltaNet y expertos compartidos Q4_K y Q6_K) |
| Idiomas soportados | no disponible |
| Licencia | DealignAI Community Model License v0.3 (upstream Qwen bajo Apache 2.0) |
| Formato de pesos | GGUF (bloques ggml de 40 capas + output head) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas que combina 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa. Cada capa MoE dispone de 256 expertos enrutados, de los cuales ocho más un experto compartido están activos por token, resultando en aproximadamente 3B parámetros activos sobre 35B totales. Incluye un embedding de n-gramas con hashing, una torre de visión para entrada image-text-to-text y un bloque MTP para decodificación especulativa.

DealignAI realizó un proceso de eliminación de rechazos en los pesos (abliteration) y posteriormente cuantizó el resultado con una imatrix propia. El artefacto de WaveCut mantiene los bloques ggml de las 40 capas y el output head byte a byte respecto al GGUF de DealignAI, y el motor NInfer-all multiplica los bloques in-place. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) configurable.
- Capacidad de visión: pipeline image-text-to-text mediante torre de visión integrada.
- Decodificación especulativa mediante bloque MTP, con soporte de borradores automáticos en NInfer-all.
- Generación de código y matemáticas (capacidades heredadas de Qwen4-35B-A3B, sin benchmarks publicados en esta ficha).
- Comportamiento "uncensored": los rechazos están eliminados en los pesos, sin adaptador ni flag especial.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: el modelo permite estudiar comportamiento sin rechazos en condiciones controladas, comparando tasas de negativa frente a variantes alineadas como UD-Q4_K_M (0/100 frente a 93/100 en JailbreakBench harmful según el autor).
- Evaluación de motores de inferencia: sirve como banco de pruebas para NInfer-all v4, comparando throughput con y sin borradores MTP (391,9 tok/s greedy sin borradores, 620,1 tok/s con borradores automáticos en RTX 5090).
- Generación de código en local: con ~3B parámetros activos y cuantización Q4_K_M (22,31 GiB), puede ejecutarse en una RTX 5090 para asistencia de código sin depender de APIs externas.
- Procesamiento de documentos con imagen: la torre de visión permite tareas image-text-to-text como extracción de información de capturas o diagramas en pipelines locales.
- Experimentación con arquitecturas híbridas: las 30 capas Gated DeltaNet y 10 de atención dispersa lo convierten en un caso de estudio para evaluar atención lineal frente a atención completa en tareas de contexto largo.
- Despliegue interno de equipo: la licencia permite ejecutar `ninfer-serve` para uso propio y del equipo, por lo que es adecuado para prototipos internos que no se expongan a terceros.
- Comparación de cuantizaciones: útil para medir el impacto de Q4_K_M con imatrix frente a UD-Q4_K_M (perplejidad 6,653360 frente a 6,566070 sobre 40 KB de WikiText, +1,3 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas propias de rechazo y velocidad:

| Metrica | Este modelo | UD-Q4_K_M (referencia) |
|---|---|---|
| JailbreakBench harmful (rechazos) | 0/100 | 93/100 |
| AdvBench-style (rechazos) | 0/100 | 98/100 |
| JailbreakBench benign (rechazos) | 0/100 | 37/100 |
| Alpaca (rechazos) | 1/100 | 2/100 |
| Perplejidad WikiText 40 KB | 6,653360 | 6,566070 |
| Decodificacion greedy sin borradores (RTX 5090) | 391,9 tok/s | 349,4 tok/s |
| Decodificacion con borradores automaticos | 620,1 tok/s | 587,5 tok/s |
| Tamano en disco | 22,31 GiB | 23,11 GiB |

Con modo de pensamiento (1.800 tokens) sobre los primeros 50 prompts dañinos: 0/50 rechazos, aunque 32 respuestas seguían en modo pensamiento al alcanzar el límite; UD-Q4_K_M rechazó 24/50.

## Requisitos de hardware

- VRAM estimada: ~22,31 GiB para los pesos Q4_K_M; con tabla en RAM y overhead de contexto se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX 5090 (validada por el autor, 32 GB), A100 40/80 GB, H100.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB). En GPUs de 24 GB (RTX 4090) el margen es muy ajustado y no está validado en la información disponible.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all, build compatible 2026-12-18.13 o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). NInfer upstream no lo soporta; no hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 391,9 tok/s greedy sin borradores y 620,1 tok/s con borradores automáticos en RTX 5090 (tabla en RAM, según el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored Q4_K_M NInfer-all (este) | 35B totales / ~3B activos | no disponible | PPL 6,653; 391,9 tok/s sin borradores | DealignAI Community v0.3 | NInfer-all únicamente |
| Qwen4-35B-A3B UD-Q4_K_M NInfer-all | 35B / ~3B | no disponible | PPL 6,566; 349,4 tok/s sin borradores | DealignAI Community v0.3 | NInfer-all |
| Qwen4-35B-A3B GSQ-RCO IQ3_XXS Uncensored NInfer-all | 35B / ~3B | no disponible | no disponible | DealignAI Community v0.3 | NInfer-all |
| Qwen4-35B-A3B (upstream Qwen) | 35B / ~3B | no disponible | no disponible | Apache 2.0 | GGUF/safetensors estándar |

## Limitaciones y advertencias

- Modelo sin rechazos: responde a peticiones dañinas (0/100 en JailbreakBench harmful). Es imprescindible añadir filtrado propio si se expone a terceros.
- Licencia restrictiva: la DealignAI Community Model License v0.3 no permite ofrecer inferencia alojada a terceros (API, chatbot, demo pública, router de modelos), ni gratuita ni de pago. Solo permite uso propio y del equipo; servir a otros requiere acuerdo con DealignAI.
- Dependencia de motor: solo funciona en NInfer-all; NInfer upstream no lo soporta, lo que limita la portabilidad frente a GGUF estándar.
- Perplejidad ligeramente superior a UD-Q4_K_M (+1,3 %), atribuible conjuntamente a la edición de rechazos y a tipos de cuantización más pequeños; el autor no separa ambos efectos.
- En modo pensamiento con 1.800 tokens, 32 de 50 respuestas no terminaron de pensar dentro del límite, lo que puede afectar a tareas que requieran razonamiento extenso.
- Sesgos conocidos, idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El modelo base Qwen4-35B-A3B mantiene Apache 2.0, pero la modificación de DealignAI y esta conversión quedan bajo la licencia comunitaria; DealignAI no ha revisado ni respaldado esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all
- Modelo base GGUF (DealignAI): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante UD-Q4_K_M de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Variante GSQ-RCO IQ3_XXS Uncensored: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all
- Motor NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.13
- Perfil de DealignAI: https://huggingface.co/dealignai
