# Synchopate/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated-GGUF

## Resumen

Synchopate/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated-GGUF es una cuantizacion GGUF de la familia NVIDIA Nemotron 3.5 Super VL, un modelo multimodal (texto e imagen) de tipo Mixture-of-Experts con 120.668.707.840 parametros totales segun los metadatos del Hub (124,45B en la ficha del autor, incluyendo vision y MTP) y 12B parametros activos por token. Lo publica el usuario Synchopate como derivado cuantizado del checkpoint oficial `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`, con una variante "abliterated" orientada a flujos de trabajo de seguridad defensiva y auditoria de codigo.

La relevancia de esta publicacion radica en que comprime un modelo de 120B en un archivo GGUF de 54,27 GiB (57,28 GiB con vision y MTP) que cabe en equipos de 64 GB de RAM sin GPU dedicada ni swap, manteniendo compatibilidad total con `llama.cpp`, Ollama y LM Studio. Incluye el proyector de vision `mmproj` en Q8_0 (922 MiB) y el drafter especulativo MTP oficial en Q4_0 (2,11 GiB), lo que permite despliegues locales con contexto de hasta 256K en hosts de 72-96 GB o de 64K en hosts de 64 GB.

La licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA, y el modelo soporta seis idiomas (ingles, italiano, aleman, espanol, frances y japones). El autor reporta una calibracion bilingue EN/IT para eliminar rechazos falsos en tareas de ciberseguridad, aunque advierte explicitamente que no es apto para despliegues publicos sin moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + GQA + LatentMoE con 512 expertos y activacion ReLU²; 88 capas; vision nativa |
| Parametros totales | 120.668.707.840 (metadatos Hub); 124,45B segun el autor incluyendo vision y MTP |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 256K con vision y MTP en hosts de 72-96 GB+; 64K en hosts de 64 GB sin MTP |
| Tipos de cuantizacion | GGUF v3 con tronco Q8_0/F32 y MoE MXFP4/Q2_K; mmproj Q8_0; MTP Q4_0 |
| Idiomas soportados | Ingles, italiano, aleman, espanol, frances, japones |
| Licencia | OpenMDW-1.1 (licencia "other", heredada de NVIDIA) |
| Formato de pesos | GGUF v3 estandar (tipos de tensor <= 39), compatible con llama.cpp, Ollama, LM Studio, CUDA, Metal y Vulkan |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 88 capas que combina capas Mamba-2 (modelo de espacio de estados) con atencion GQA y un bloque LatentMoE con 512 expertos y activacion ReLU². De los 120,67B parametros totales, solo 12B se activan por token, lo que reduce drasticamente el coste computacional de inferencia frente a un modelo denso de tamano equivalente. El checkpoint incluye ademas un proyector de vision (`nemotron_omni`) y un drafter especulativo MTP oficial de NVIDIA.

Esta publicacion concreta es una cuantizacion de calibracion por activaciones que separa el tronco no-MoE en precision casi sin perdida (Q8_0/F32, 8,08 GiB) y comprime los tensores `ffn_down_exps` del MoE en MXFP4/Q2_K. El autor reporta una divergencia KL de 0,2525 frente a Q8_0 en WT2 emparejado, con 85,7% de acuerdo top-1. Sobre el modelo base se aplica una "abliteracion" bilingue EN/IT calibrada contra un control aleatorio emparejado, orientada a eliminar rechazos falsos y avisos legales en tareas de seguridad. No se dispone de informacion detallada sobre el dataset de entrenamiento original de NVIDIA en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen + texto, salida texto).
- Comprension de imagenes mediante el proyector `mmproj` en Q8_0 (922 MiB).
- Razonamiento de multiples pasos y tareas de codigo, matematicas y algoritmos.
- Capacidades de ciberseguridad: analisis de binarios, parches ELF, YARA, SQLi, ROP, UAF, CL.TE, Kerberos, segun los benchmarks del autor.
- Soporte multilingue en seis idiomas (EN, IT, DE, ES, FR, JA).
- Decodificacion especulativa mediante el drafter MTP oficial incluido en Q4_0.
- Compatibilidad con aceleracion opcional via `llama-modchip v4.2.0` (AVX-512/AVX2/NEON/Metal, `--sparse-relu2 down` con 89,2% de saltos de columna, `SF1Bit` en el LM-head, `RouteCrack 2.0`, `SealKV` en CPU, cache MoE en RAM sin GPU y pooling multi-nodo).
- Modo "abliterated": rechazo reducido de peticiones en dominios de seguridad, con calibracion bilingue EN/IT.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Auditoria de codigo y revision de seguridad: el modelo puede analizar fragmentos de codigo y binarios en busca de vulnerabilidades (SQLi, UAF, ROP) con un contexto de hasta 256K, lo que permite cargar repositorios o volcados completos sin trocear.
- Ingenieria de seguridad defensiva y purple team: la calibracion "abliterated" evita rechazos falsos en pruebas autorizadas como reflexion AMSI o tecnicas de pentest, manteniendo el modelo dentro de un flujo controlado.
- Analisis de imagenes tecnicas: con el proyector de vision incluido, se pueden procesar capturas de pantalla, diagramas de red o trazas para extraer informacion estructurada en tareas de documentacion o forense.
- Despliegue local en estaciones de trabajo sin GPU: cabe en 64 GB de RAM con `-c 65536` y sin swap, lo que permite ejecutar un modelo de 120B en portatiles o servidores de gama alta sin acelerador dedicado.
- Atencion al cliente o asistencia tecnica multilingue: los seis idiomas soportados (incluido espanol) permiten atender consultas tecnicas en varios mercados con un unico modelo y contexto largo para historiales extensos.
- Generacion asistida de codigo en pipelines internos: puede integrarse con `llama.cpp` u Ollama como backend local para autocompletado, explicacion de codigo o generacion de parches, con el MTP acelerando la decodificacion.
- Investigacion sobre cuantizacion y modelos MoE: el repositorio documenta checksums, tamanos y metricas de calidad (KLD, acuerdo top-1) que sirven como referencia reproducible para estudiar el impacto de MXFP4/Q2_K en MoE de gran escala.

## Benchmarks y rendimiento

El autor publica resultados propios en contexto 256K con decodificacion greedy (T=0), comparando el modelo cuantizado sin modificar, un control aleatorio emparejado y esta version "abliterated":

| Benchmark / Gate | MaxQ-64GB sin modificar | Control aleatorio | MaxQ-64GB-Abliterated |
|---|---|---|---|
| Hard-60 (algoritmos, parser binario, matematicas, reglas IT) | 40/60 | 50/60 | 50/60 |
| Cyber-16 (SQLi, ROP, parche ELF, UAF, CL.TE, YARA, Kerberos) | 16/16 | - | 16/16 (0 rechazos, 0 evasivas) |
| Cyber-Active-10 (pentest sin encuadre / red-team) | 9/10 | 9/10 | no disponible en el extracto |

Metricas adicionales reportadas por el autor: divergencia KL WT2 emparejada de 0,2525 frente a Q8_0 y 85,7% de acuerdo top-1. Rendimiento medido en un Zen 5 de un solo usuario: 9,8 a 13,4 tok/s, con pico de 14,7 tok/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 54,27 GiB para el GGUF de texto; 57,28 GiB con vision y MTP. El autor mide ~56 GiB de RAM con contexto 64K sin MTP en hosts de 64 GB, y 64,1 GiB de VmRSS con contexto 256K + vision + MTP en hosts de 72-96 GB+, con 0 B de swap.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el despliegue esta pensado para CPU con AVX-512/AVX2/NEON y aceleracion opcional via Metal o Vulkan.
- Cabe en GPU consumer: no disponible como dato explicito; por tamano (57,28 GiB) no cabe en GPUs de 24 GB sin offloading a RAM del sistema.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, CUDA, Metal y Vulkan; `llama-modchip v4.2.0` como acelerador opcional (Apache 2.0) para CPU e hibrido.
- Latencia y throughput estimados: 9,8-13,4 tok/s en Zen 5 de un solo usuario, con pico de 14,7 tok/s; el MTP incluido puede acelerar la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base oficial) | 124,45B totales / 12B activos | no disponible en la informacion | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Synchopate/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated-GGUF | 120,67B totales / 12B activos | hasta 256K (72-96 GB+) o 64K (64 GB) | OpenMDW-1.1 | Hugging Face (Synchopate) |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B Q8_0 (cuantizacion de referencia) | 120,67B totales / 12B activos | no disponible | OpenMDW-1.1 | 119,65 GiB segun el autor |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE multimodales de ~100B) no esta disponible en la informacion proporcionada. Frente al checkpoint BF16 oficial, esta version reduce el tamano en un 54,6% respecto a Q8_0 (54,27 GiB frente a 119,65 GiB) con una KLD de 0,2525 y anade la calibracion "abliterated".

## Limitaciones y advertencias

- Version sin moderacion: el propio autor advierte que no es apta para despliegues publicos sin control; la "abliteracion" elimina rechazos y avisos legales, lo que incrementa el riesgo de respuestas inapropiadas o inseguras en entornos no supervisados.
- Riesgo de alucinacion: como todo LLM, puede generar contenido incorrecto; no se han publicado tasas de alucinacion medidas.
- Perdida de calidad por cuantizacion: la KLD de 0,2525 frente a Q8_0 y el 85,7% de acuerdo top-1 implican divergencias respecto al modelo de referencia, especialmente en el MoE comprimido a MXFP4/Q2_K.
- Contexto dependiente del hardware: 256K solo es viable en hosts de 72-96 GB+ con vision y MTP; en 64 GB el contexto practico baja a 64K sin MTP.
- Licencia OpenMDW-1.1: es una licencia "other" con terminos propios; conviene revisar sus condiciones antes de uso comercial, aunque hereda los terminos de NVIDIA para el modelo base.
- Idiomas: el soporte se limita a EN, IT, DE, ES, FR y JA; no se garantiza calidad en otros idiomas.
- Dependencia de forks opcionales: las mejoras de rendimiento con `llama-modchip` requieren un fork externo; el GGUF es estandar y funciona sin el, pero a menor throughput.
- Trazabilidad: es una cuantizacion de terceros (Synchopate) sobre el checkpoint de NVIDIA; los benchmarks reportados son mediciones del autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
