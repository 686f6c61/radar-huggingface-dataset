# smolnikov/Ameli-Qwen4-35B-A3B-GGUF

## Resumen

Ameli-Qwen4-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del ajuste fino ruso/ingles Ameli-Qwen4-35B-A3B, publicado por smolnikov (Smolnikov Research) y construido sobre el modelo base Qwen/Qwen4-35B-A3B. El modelo es un MoE de 35B parametros totales con 3B parametros activos, 256 expertos enrutados y una tabla de embeddings por capa (PLE) de 20B parametros basada en n-gramas, ademas de un codificador vision nativo. La model card declara dos checkpoints Pareto-complementarios: v1.1 (directorio raiz, orientado a razonamiento, matematica y agentes) y v1.4-soup (subdirectorio, orientado a seguimiento de instrucciones y codigo).

El problema que resuelve es disponer de un modelo agentico multimodal con buen comportamiento en ruso e ingles, cuantizado de forma compacta para ejecucion local. La distribucion en GGUF separa el tronco MoE, la tabla PLE congelada (compartida entre ambas versiones) y el proyector de vision, de modo que el conjunto IQ4_XS + PLE-Q4_0 suma 31,19 GB y puede ejecutarse en una GPU de portatil con 12 GB de VRAM y 32 GB de RAM mediante cacheo de expertos y KV-cache en RAM.

Es relevante ahora porque combina soporte de tool calling y agentes (BFCL v3 con 87,58 % / 88,39 % segun el autor), decodificacion especulativa con Sagittarius-A DFlash2 y una linea de datos declarada como comercialmente limpia (solo licencias Apache-2.0, MIT, CC-BY-4.0, ODC-By y OpenMDW-1.1), bajo licencia Apache-2.0. El repositorio ocupa 96,8 GB y acumula mas de 6.000 descargas, con ultima actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados, tabla PLE (per-layer embedding) de n-gramas de 20B parametros y codificador de vision nativo |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona una medicion a 128K de contexto, sin fijar la ventana maxima) |
| Tipos de cuantizacion | IQ4_XS (tronco), Q4_K_M (tronco), PLE-Q4_0 (tabla PLE), mmproj Q8_0 y mmproj BF16. El codigo fuente no cuantizado se ofrece en BF16/APEX/FP8 mediante LoRA y script de fusion |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); pesos fuente no cuantizados en el repositorio hermano de LoRA |

## Arquitectura y entrenamiento

El modelo es un MoE disperso sobre Qwen/Qwen4-35B-A3B: 35B parametros totales, 3B activos por token y 256 expertos enrutados, con una tabla PLE de 20B parametros de n-gramas que se mantiene congelada en la exportacion. La vision se gestiona mediante un codificador nativo y archivos proyector mmproj separados (614 MB en Q8_0 y 903 MB en BF16), compartidos entre los dos checkpoints publicados.

El entrenamiento se realizo con LoRA SFT sobre MoE fusionado en 3D, seguido de RL con SAPO + GDPO (normalize_then_sum), top_entropy_quantile=0.2 y penalizacion de longitud por dominio, usando Unsloth y TRL 1.20.0, y exportado con Betelgeuse v0.10.0. La model card indica que solo se emplearon conjuntos con licencias abiertas (Apache-2.0, MIT, CC-BY-4.0, ODC-By, OpenMDW-1.1) con filtrado de n-gramas estricto contra los conjuntos de evaluacion, y que la variante v1.4-soup es una mezcla exacta en espacio de deltas FP32: 0,40*v1.1 + 0,20*v1.2-IF + 0,40*v1.3-IFBench. El acelerador de inferencia declarado es Sagittarius-A DFlash2, con decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles, con enfasis declarado en matematicas (MATH-500, GSM8K, MGSM-ru).
- Generacion de codigo (HumanEval+, MBPP+) y seguimiento de instrucciones (IFEval, IFBench).
- Tool calling y function calling, evaluado con BFCL v3 Non-Live y con un apartado de llamadas en paralelo en v1.4-soup.
- Uso como agente y razonamiento multi-paso: el autor reporta Agent80 con 79/80 en Q4_K_M para v1.1.
- Capacidades multimodales de vision: el pipeline declarado es image-text-to-text y se incluyen proyectores mmproj Q8_0 y BF16.
- Etiquetas think mencionadas en la model card como parte del formato de razonamiento del modelo base.
- Inferencia con cache de expertos y KV-cache en RAM para ejecucion con poca VRAM.
- Decodificacion especulativa mediante Sagittarius-A DFlash2.

## Casos de uso

- Atencion al cliente en ruso e ingles: el modelo maneja conversaciones multi-turno con tool calling (BFCL v3 87,58 % macro AST), lo que permite integrar consultas a sistemas internos y cambio de idioma dentro de una misma sesion.
- Agente autonomo de tareas con herramientas: el checkpoint v1.1 reporta 79/80 en Agent80 con Q4_K_M, adecuado para orquestacion de varios pasos donde cada paso combina una decision de herramienta y un resumen del resultado.
- Generacion de codigo asistida en repositorios rusofonos: con HumanEval 87,8 % y MBPP 88,6 % en v1.1 (y 89,6 % en HumanEval con v1.4-soup), puede usarse como autocompletado o generador de funciones dentro de un editor o pipeline de CI.
- Analisis de documentos e imagenes: la variante multimodal con mmproj permite extraer texto de capturas, tickets o formularios y responder preguntas sobre el contenido en ruso e ingles.
- Resolucion de problemas matematicos en educacion: MGSM-ru 91,60 % y MATH-500 95,80 % con v1.1 lo hacen util para tutores automaticos en ruso con explicaciones paso a paso.
- Ejecucion local en portatiles con GPU de 12 GB: el combo IQ4_XS + PLE-Q4_0 (31,19 GB) con cache de expertos y KV-cache en RAM permite correr el modelo sin servidor en un portatil, con unas 45 tok/s declaradas sobre RTX 5070 Ti Laptop a 128K de contexto.
- Servicio de alto rendimiento en GPU de centro de datos: sobre RTX PRO 6000 Blackwell con DFlash2 el autor mide 287-296 tok/s, apto para servir peticiones concurrentes con vLLM o llama.cpp.
- Clasificacion y enrutado de instrucciones: la mejora de IFEval en v1.4-soup (77,08 % prompt strict) lo hace util para validar y reescribir prompts antes de pasarlos a otro modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente). Se presentan tal cual los publica el autor para las dos versiones.

| Benchmark | Version | Metrica | Valor |
|---|---|---|---|
| GSM8K | v1.1 | Accuracy (%) | 96,66 |
| MGSM (ru) | v1.1 | Accuracy (%) | 91,60 |
| MATH-500 | v1.1 | Accuracy (%) | 95,80 |
| BFCL v3 Non-Live | v1.1 | Non-Live Macro AST (%) | 87,58 |
| BFCL v3 Non-Live | v1.1 | Non-Live Micro AST (%) | 88,39 |
| HumanEval+ | v1.1 | HumanEval pass@1 (%) | 87,80 |
| HumanEval+ | v1.1 | HumanEval+ pass@1 (%) | 84,80 |
| MBPP+ | v1.1 | MBPP pass@1 (%) | 88,60 |
| MBPP+ | v1.1 | MBPP+ pass@1 (%) | 74,30 |
| IFEval | v1.1 | Prompt Strict (%) | 73,94 |
| IFEval | v1.1 | Inst Strict (%) | 80,34 |
| IFBench | v1.1 | Prompt Strict (%) | 31,33 |
| IFBench | v1.1 | Inst Strict (%) | 33,14 |
| Agent80 (Q4_K_M) | v1.1 | Aciertos | 79/80 (98,75 %) |
| Agent80 (Q4_K_M) | v1.4-soup | Aciertos | 78/80 |
| Agent80 (IQ4_XS) | v1.4-soup | Aciertos | 77/80 |
| IFEval | v1.4-soup | Delta frente a v1.1 | +3,14 / +2,39 p.p. (77,08 % / 82,73 %) |
| HumanEval | v1.4-soup | Delta frente a v1.1 | +1,80 p.p. (89,60 %) |
| MBPP+ | v1.4-soup | Delta frente a v1.1 | +1,40 p.p. (75,70 %) |
| GSM8K | v1.4-soup | Delta frente a v1.1 | +0,08 p.p. (96,74 %) |
| BFCL parallel | v1.4-soup | Delta frente a v1.1 | +1,0 p.p. (89,5 %) |

No hay datos de comparacion con otros modelos en la informacion proporcionada. Los valores de v1.4-soup provienen del texto de la model card y no de entradas de model-index, por lo que conviene tratarlos como cifras declaradas sin metrica completa.

## Requisitos de hardware

- Tronco IQ4_XS: 19,67 GB; tronco Q4_K_M: 22,19 GB; tabla PLE-Q4_0: 11,52 GB (compartida). Total minimo con IQ4_XS: 31,19 GB.
- Proyector de vision: 614 MB en Q8_0 o 903 MB en BF16, adicional al tronco.
- GPU consumer de 12 GB (el autor cita una RTX 5070 Ti Laptop): funciona con cache de expertos y KV-cache en RAM, con 32 GB de RAM del sistema; el autor reporta unas 45 tok/s a 128K de contexto.
- GPU de centro de datos: el autor reporta 287-296 tok/s en RTX PRO 6000 Blackwell con decodificacion especulativa DFlash2, en ejecucion G4.
- En consumer GPU de 24 GB (RTX 4090, RX 7900 XTX) no hay datos proporcionados; el material solo menciona la configuracion de 12 GB mas RAM y la GPU Blackwell de datos.
- Opciones de despliegue: llama.cpp (formato GGUF con archivos separados de tronco, PLE y mmproj), y runtime de Betelgeuse para cache de expertos; la model card no detalla compatibilidad con vLLM, Ollama ni TGI.
- Requisito de almacenamiento y RAM: el repositorio completo ocupa 96,8 GB, aunque en ejecucion solo se cargan los archivos del checkpoint seleccionado.

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B (v1.1) | 35B / 3B (MoE) | No disponible | MATH-500 95,80 %; BFCL v3 87,58 % macro AST | Apache-2.0 | GGUF en Hugging Face, pesos LoRA sin cuantizar |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B (MoE) | No disponible | No publicado en esta ficha | No disponible en la informacion | Hugging Face, referenciado como base_model |
| Ameli-Qwen4-35B-A3B v1.4-soup | 35B / 3B (MoE) | No disponible | IFEval 77,08 % prompt strict; HumanEval 89,60 % | Apache-2.0 | Subdirectorio v1.4-soup del mismo repositorio |

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada ni de otros modelos comparables de la misma categoria (MoE de ~35B con vision y tool calling para ruso), por lo que la comparativa publicada se limita a las dos variantes propias y al modelo base.

## Limitaciones y advertencias

- Todos los benchmarks y velocidades provienen de la model card del autor y estan marcados como no verificados en el model-index; no constan evaluaciones independientes.
- Cobertura linguistica limitada a ruso e ingles: no se declara soporte de otros idiomas, y la variante v1.4-soup presume de cero fugas CJK, lo que indica que el modelo se calibro para rechazar textos en chino u otras escrituras.
- El autor declara filtrado anti-fuga de n-gramas contra conjuntos de evaluacion, pero el detalle de los datos de entrenamiento y el procedimiento de evaluacion no se publica, por lo que las cifras de benchmarks no son auditables.
- El contexto maximo no esta especificado de forma explicita; las mediciones a 128K son de rendimiento, no de calidad.
- La ejecucion en 12 GB de VRAM depende de cacheo de expertos y KV-cache en RAM, lo que degrada el rendimiento frente a una carga completa y exige 32 GB de RAM del sistema.
- Riesgo de alucinacion en tareas sin herramienta: no hay datos de calibracion, tasas de abstención ni evaluacion de seguridad.
- Como el modelo tiene vision, la calidad de extraccion depende de mmproj y del preprocesado de imagenes; no se detallan resoluciones soportadas.
- Licencia Apache-2.0: permite uso comercial y redistribucion, pero conviene conservar avisos de atribucion del modelo base Qwen/Qwen4-35B-A3B y de los datos de entrenamiento.
- Los archivos estan listados con SHA-256 por el autor; en entornos de produccion conviene verificar esos hashes antes de desplegar.
- La model card distingue dos checkpoints con compromisos distintos: usar v1.1 para agentes y matematicas, y v1.4-soup para codigo y seguimiento de instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos fuente LoRA sin cuantizar: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-LoRA
- Pagina del proyecto Ameli: https://smolnikovresearch.ru/models/ameli/
- Demo de Ameli: https://ameliai.ru
- Codigo en GitHub: https://github.com/smolnikov-k/ameli
- Coleccion Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Herramienta de exportacion Betelgeuse: https://github.com/Betelgeuse-AI/Betelgeuse
- Decodificador especulativo Sagittarius-A DFlash2: https://huggingface.co/Betelgeuse-AI/sagittarius-a
