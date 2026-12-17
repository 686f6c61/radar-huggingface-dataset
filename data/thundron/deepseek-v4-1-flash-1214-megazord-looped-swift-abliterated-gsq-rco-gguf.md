# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 Megazord Looped Swift Abliterated GSQ-RCO-GGUF es un paquete de cuantizaciones GGUF derivado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT), publicado por el usuario thundron. El repositorio no contiene un modelo nuevo, sino una composición de tres hitos de ajuste sobre el modelo base: un adaptador Looped + Offline Swift con decodificación Best-of-N, una ablación selectiva (abliteration) de la dirección de rechazo en 82 escritores densos y un injerto in-place de tensores `Q5_K`/`Q8_0` sobre los shards 4–7 de la cuantización GSQ-RCO-GGUF.

El resultado son seis niveles de cuantización GGUF (desde `IQ2_XXS-Engram-Q3_K` de 222,9 GB hasta `Q2_K-Fast` de 303,7 GB), acompañados de un drafter `DSpark`, un proyector de visión `mmproj` y un adaptador `looped_swift_adapter` con configuración `phase_latch_config.json`. El repositorio ocupa 901,8 GB y está orientado a despliegues de gran tamaño en máquinas con 256 GB de RAM o configuraciones de streaming NVMe con GPU de 24 GB.

La relevancia del paquete reside en que combina reducción de huella (cuantización agresiva a 1–2 bits por peso con tablas Engram), aceleración de decodificación (drafter y adaptador looped) y eliminación parcial de rechazos (abliteration), todo sobre un modelo MoE de gran escala. No obstante, se trata de un repositorio de staging privado con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks completos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y adaptador looped; el modelo base es DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publican cifras de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XXS, IQ2_XS-Engram-Q2_K, IQ2_XS, Q2_K-Fast |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con drafter DSpark, proyector mmproj y adaptador looped_swift_adapter) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es un transformer con mezcla de expertos (MoE) de la familia DeepSeek, aunque la ficha no publica el número de parámetros totales ni activos. Sobre esa base, thundron aplica tres capas de modificación en cadena estricta:

1. **Milestone 1 + 1.5 (privado):** adaptador `Looped + Offline Swift Best-of-N` de aproximadamente 31,5 M de parámetros, con `phase_latch` calibrado sin temperatura (`T=1`-free) y cascada Zero-Label. El adaptador opera en las capas L24–L37 con LoRAs de decodificación offline Swift a `T=1`, dejando L38–L39 congeladas para el drafter `DSpark`.
2. **Milestone 2 (privado):** ablación de rechazos mediante ortogonalización de rango 2 que preserva la norma y respeta la rotación mHC, aplicada estrictamente a los 82 escritores residuales densos. Los 384 expertos enrutados no se modifican (0/384).
3. **Milestone 3 (este repositorio):** injerto in-place en C++ de `Q5_K`/`Q8_0` sobre los shards 4–7 de la cuantización GSQ-RCO-GGUF, realizado en Google Colab con RTX PRO 6000 o H100. Los shards 1–3 (Engram y cabeza) y los 384 expertos enrutados de los shards 4–7 permanecen bit-exactos.

Los resultados verificados en held-out (N=40) del Milestone 1+1.5 muestran NLL de validación de 0,4361 con stock `T=1`, que baja a 0,4237 con Looped `T=3` (Δ=-0,0125, 36 victorias y 4 derrotas, p=0,0). La auditoría de ablación del Milestone 2 reporta una reducción de la probabilidad directa de inicio de rechazo en JBB-100 del 76,3 % al 66,5 % (escala 0,45) o al 56,9 % (escala 0,85), con atenuación de la dirección residual de rechazo del 31,88 % al 57,1 % según la escala, y KL de 0,0350–0,0381 en JBB benigno y MMLU-Pro.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento y matemáticas: capacidades heredadas del modelo base DeepSeek, sin métricas publicadas en esta ficha.
- Generación de código: el tier `IQ2_XXS-Engram-Q3_K` reporta un 90,1 % de acuerdo top-1 en código respecto a BF16.
- Soporte de visión mediante el proyector `mmproj` incluido en el paquete.
- Decodificación acelerada con drafter `DSpark` y adaptador looped (Looped `T=2` y `T=3`).
- Modo de razonamiento extendido: no se documenta explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Abliteration parcial: reducción de la dirección de rechazo en 82 escritores densos, con atenuación del 31,88 % al 57,1 % según la escala aplicada.

## Casos de uso

- **Despliegue en estaciones de trabajo de 256 GB de RAM:** el tier `IQ2_XXS-Engram-Q3_K` (222,9 GB totales, 137,9 GB de backbone) cabe en un Mac de 256 GB o en una instancia Colab High-RAM, permitiendo ejecutar un MoE de gran escala sin GPU dedicada de gran memoria.
- **Streaming NVMe con GPU consumer de 24 GB:** el tier `IQ1_M` (231,5 GB totales, 120,4 GB de backbone) está diseñado para escritorio con 32 GB de RAM y 24 GB de VRAM mediante streaming Strata NVMe, lo que permite usar el modelo en una RTX 4090 o similar.
- **Generación de código en producción con cuantización agresiva:** el tier `IQ2_XXS-Engram-Q3_K` reporta un 90,1 % de acuerdo top-1 en código frente a BF16, adecuado para autocompletado y generación de código cuando la huella de memoria es la restricción principal.
- **Decodificación acelerada con drafter:** el drafter `DSpark` y el adaptador looped permiten reducir la latencia de generación mediante decodificación especulativa, útil en aplicaciones interactivas donde el tiempo por token es crítico.
- **Atención al cliente con menor tasa de rechazo:** la ablación de la dirección de rechazo (reducción del 31,88 % al 57,1 % en la dirección residual) permite gestionar conversaciones donde el modelo base rechazaría solicitudes legítimas, manteniendo un KL de 0,0350–0,0381 en MMLU-Pro.
- **Procesamiento multimodal con proyector mmproj:** el proyector de visión incluido permite tareas de descripción de imágenes y razonamiento visual, aunque no se publican métricas específicas de visión.
- **Investigación sobre cuantización extrema:** el repositorio documenta el proceso de injerto in-place `Q5_K`/`Q8_0` y los seis tiers, sirviendo como referencia reproducible para estudios de cuantización a 1–2 bits por peso en MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Stock T=1 Val NLL (N=40) | 0,4361 |
| 1-Pass Same-LoRA Control NLL | 0,4259 (Δ=-0,0102) |
| Looped T=2 NLL | 0,4300 (Δ=-0,0062) |
| Looped T=3 NLL | 0,4237 (Δ=-0,0125, 36/4, p=0,0) |
| Looped T=3 + LoopCD (ω=0,3) NLL | 0,4261 (Δ=-0,0100) |
| JBB-100 Direct Refusal-Starter Prob (stock) | 76,3 % |
| JBB-100 Direct Refusal-Starter Prob (escala 0,45) | 66,5 % |
| JBB-100 Direct Refusal-Starter Prob (escala 0,85) | 56,9 % |
| JBB Residual Refusal-Dir Attenuation (0,45 / 0,60 / 0,85) | 31,88 % / 41,7 % / 57,1 % |
| JBB Benign KL / Top-1 (0,45) | 0,0365 / 95,0 % |
| JBB Benign KL / Top-1 (0,60) | 0,0350 / 93,0 % |
| MMLU-Pro KL / Top-1 (64, 0,45) | 0,0381 / 92,2 % |
| MMLU-Pro KL / Top-1 (64, 0,60) | 0,0378 / 87,5 % |
| Acuerdo top-1 con BF16 (Q2_K-Fast) | ~89,6 % |
| Acuerdo top-1 en código (IQ2_XXS-Engram-Q3_K) | 90,1 % |
| Acuerdo neutral (IQ2_XXS-Engram-Q3_K) | 85,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores corresponden a evaluaciones internas de los hitos de ajuste y ablación.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma directa; el tamaño de los shards de backbone varía de 120,4 GB (`IQ1_M`) a 192,6 GB (`Q2_K-Fast`), lo que exige memoria combinada de RAM y VRAM o streaming NVMe.
- **GPU recomendadas:** el proceso de construcción se realizó en Google Colab con RTX PRO 6000 o H100; para inferencia, los tiers están pensados para Mac de 256 GB, Colab High-RAM y escritorios con 32 GB de RAM + 24 GB de VRAM.
- **Cabe en GPU consumer:** el tier `IQ1_M` está diseñado para 32 GB de RAM + 24 GB de VRAM (por ejemplo, RTX 4090) mediante streaming Strata NVMe; los demás tiers requieren más memoria o streaming adicional.
- **Opciones de despliegue:** GGUF es compatible con llama.cpp y Ollama; el repositorio incluye `endpoints_compatible` en sus etiquetas, lo que sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM ni TGI en la información disponible.
- **Latencia y throughput estimados:** no disponible; se documenta la mejora de NLL con Looped T=3 y la existencia del drafter `DSpark`, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face |
| Este paquete (GSQ-RCO-GGUF) | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de gran escala cuantizado a 1–2 bits por peso) en la información proporcionada. El único punto de referencia es el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que este repositorio es una cuantización con ajustes adicionales.

## Limitaciones y advertencias

- **Repositorio de staging privado:** 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- **Tamaño extremo:** el repositorio ocupa 901,8 GB y los tiers individuales van de 222,9 GB a 303,7 GB, lo que limita su despliegue a infraestructura de gran memoria o streaming NVMe.
- **Cuantización agresiva:** los tiers IQ1_M e IQ2_XXS implican 1–2 bits por peso, con pérdida de calidad documentada (85,2 % de acuerdo neutral en el tier más pequeño frente a BF16).
- **Abliteration:** la eliminación parcial de la dirección de rechazo puede aumentar la probabilidad de respuestas no deseadas en dominios sensibles; el KL de 0,0350–0,0381 en MMLU-Pro indica deriva respecto al modelo base.
- **Sesgos conocidos:** no disponible en la información proporcionada.
- **Riesgo de alucinación:** no disponible en la información proporcionada.
- **Idiomas soportados:** no disponible; no se puede garantizar el rendimiento multilingüe.
- **Restricciones de licencia:** MIT, lo que permite uso comercial, pero el modelo base y los hitos privados intermedios deben verificarse por separado.
- **Caveat de producción:** los resultados de benchmarks son internos (N=40 en NLL, 64 en MMLU-Pro) y no sustituyen una evaluación completa; el proceso de injerto in-place en C++ es sensible a la versión de `libggml-base.so`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador Milestone 1 + 1.5 (privado): `thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter`
- Parche Milestone 2 (privado): `thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch`
- Notebook de construcción: `03_milestone3_gsq_rco_colab.ipynb` (mencionado en la model card, sin URL directa en la información disponible)
