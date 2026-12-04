# RASMUS/qwen3.6-35b-a3b-fp8-spec-predictor

## Resumen

RASMUS/qwen3.6-35b-a3b-fp8-spec-predictor es un conjunto de tres checkpoints auxiliares de predicción de rutas de expertos para el modelo Qwen3.6-35B-A3B en formato FP8, diseñado para funcionar con el motor de inferencia Precog (rama `spec-predictor`). No es un modelo generativo en sí mismo, sino un componente de aceleración que aprende a anticipar qué expertos de la arquitectura MoE van a ser necesarios en cada paso de verificación, permitiendo precarga, desalojo y enrutamiento híbrido entre CPU y GPU. El autor es RASMUS y la licencia es Apache 2.0.

El sistema se apoya en DFlash 2 (`incoai/Qwen3.6-35B-A3B-DFlash2`, con k=7) como mecanismo de decodificación especulativa y en el proyecto Precog, que gestiona el offloading de expertos. Los predictores se entrenaron sobre trazas reales de ejecución: el checkpoint base recoge 4.237 peticiones y 438.985 pasos de verificación combinando tres arneses (Short, OpenCode y Pi), mientras que las dos variantes fine-tuned se especializan en cargas de agente multi-turno de código (OpenCode) y de agente general (Pi).

La relevancia de esta publicación es práctica: con un modelo MoE de 35B parámetros totales y 3B activos ejecutándose en una GPU de consumo de 16 GB, la predicción de expertos reduce el coste del intercambio CPU-GPU y mejora el throughput de decodificación entre un 40% y un 45% frente a la configuración por defecto de FreeToken DFlash 2, según los datos del autor. El repositorio ocupa 2,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor neuronal auxiliar para enrutamiento de expertos MoE (no es un transformer generativo) |
| Parametros totales | No disponible (el modelo base Qwen3.6-35B-A3B tiene 35B totales y 3B activos) |
| Parametros activos | No disponible para el predictor; 3B en el modelo base MoE |
| Longitud de contexto | 24k tokens en la configuración de benchmark del autor |
| Tipos de cuantizacion | FP8 para el modelo base; los predictores se distribuyen en `.pt` (PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); el modelo base en safetensors FP8 |

## Arquitectura y entrenamiento

Los tres checkpoints son predictores aprendidos que operan sobre las rutas de expertos del MoE Qwen3.6-35B-A3B. El checkpoint base (`predictor_dflash2_k7_token_v13_sep.pt`, 1.319,5 MB) se entrenó con un conjunto equilibrado de tres arneses distintos (Short, OpenCode y Pi) sobre 4.237 peticiones y 438.985 pasos de verificación, con DFlash 2 y k=7 como configuración de decodificación especulativa. Los otros dos checkpoints son fine-tunes del base: uno orientado a OpenCode multi-turno de código (611,6 MB) y otro a Pi multi-turno de agente (303,0 MB).

La innovación técnica reside en el enrutamiento híbrido aprendido en tres vías (CPU/GPU) y en los mecanismos de precarga y desalojo de expertos. Las variables de entorno documentadas permiten ajustar el umbral de precarga (`FREETOKEN_SPEC_PREFETCH_THRESHOLD=0.65`), el adelanto de precarga (`FREETOKEN_SPEC_PREFETCH_LEAD=1`), el umbral de confianza para parada (`FREETOKEN_SPEC_CONF_STOP=0.55`), el top-k de tokens en GPU (`FREETOKEN_SPEC_TOKEN_GPU_TOPK=2048`) y el modo híbrido de tres vías con límite de CPU (`FREETOKEN_SPEC_HYBRID_CPU_CAP=2`, `FREETOKEN_SPEC_HYBRID_CPU_THRESH=0.30`). No se documentan datos de composición del dataset de entrenamiento más allá de los arneses y el número de pasos.

## Capacidades

- Predicción de rutas de expertos MoE para precarga anticipada de pesos en GPU.
- Desalojo selectivo de expertos con política global (`FREETOKEN_SPEC_EVICT_GLOBAL=1`).
- Enrutamiento híbrido aprendido de tres vías entre CPU y GPU para cargas de chat y agente.
- Integración con decodificación especulativa DFlash 2 con k=7.
- Perfil especializado para agentes de código multi-turno (OpenCode).
- Perfil especializado para agentes generales multi-turno (Pi).
- Funcionamiento en GPUs de consumo con 16 GB de VRAM mediante offloading de expertos.
- No es un modelo de generación: no produce texto, código ni razonamiento por sí mismo.

## Casos de uso

- Despliegue de Qwen3.6-35B-A3B en una RTX 4080 de 16 GB: el predictor permite mantener el modelo MoE en FP8 con expertos offloaded y alcanzar 91 tok/s en decodificación single-turn, según los benchmarks del autor.
- Servicio de chat multi-turno con contexto de 24k: el perfil base equilibrado mantiene 87 tok/s medianos en conversaciones de cinco turnos, adecuado para asistentes con historial largo.
- Agente de código en producción (OpenCode): el checkpoint `v13_oc_ft` logra 69,94 tok/s medianos en decodificación y 38,71 tok/s end-to-end en 36 peticiones de agente, útil para pipelines de generación y revisión de código.
- Agente general multi-turno (Pi): el checkpoint `v13_pi_ft` alcanza 70,84 tok/s medianos de decodificación y 46,57 tok/s end-to-end en 34 peticiones retenidas, apropiado para asistentes con tool calling.
- Inferencia de bajo coste en estaciones de trabajo con CPU de 6 o más núcleos: el modo híbrido de tres vías reparte expertos entre CPU y GPU para cargas cortas de chat sin degradar la latencia.
- Investigación en sistemas de inferencia: los checkpoints sirven como referencia reproducible para estudiar políticas de prefetch y eviction en MoE con decodificación especulativa.
- Evaluación comparativa de motores: permite medir la ganancia de Precog frente a FreeToken Default DFlash 2 y Strata 0.2.22 en el mismo hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4080 de 16 GB, contexto de 24k y decodificación greedy:

| Escenario | Predictor | tok/s mediana | tok/s total | E2E tok/s | Mejora vs FreeToken Default DFlash 2 |
|---|---|---|---|---|---|
| Tier 1 (60 single-turn no vistos) | v13_sep | 91,09 | 91,05 | No disponible | +41,0% |
| Tier 2 (12 conversaciones de 5 turnos) | v13_sep | 87,20 | 87,42 | No disponible | +41,2% |
| Tier 3 OpenCode (36 peticiones de agente) | v13_oc_ft | 69,94 | 73,34 | 38,71 | +40,8% decode |
| Tier 3 Pi (34 peticiones retenidas) | v13_pi_ft | 70,84 | 74,43 | 46,57 | +45,1% decode |

Comparativas adicionales del autor: +14,0% frente a Strata 0.2.22 4-bit en Tier 1; +28,0% decode y +48,8% E2E frente a Strata 0.2.22 en Tier 3 OpenCode; +21,1% decode frente a Strata 0.2.22 en Tier 3 Pi. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: 16 GB para el modelo base FP8 con offloading de expertos; los predictores añaden entre 303 MB y 1.319,5 MB en memoria del sistema.
- GPU recomendada en los benchmarks: RTX 4080 de 16 GB. GPUs de mayor VRAM (A100, H100, RTX 4090 de 24 GB) permitirían mantener más expertos residentes y reducir la dependencia del predictor.
- Cabe en GPU de consumo: sí, en RTX 4080 de 16 GB; previsiblemente también en RTX 4090, RTX 5090 y GPUs con 16 GB o más.
- CPU: se recomienda 6 o más núcleos para el modo híbrido de tres vías (`FREETOKEN_SPEC_HYBRID_3WAY=1`).
- Opciones de despliegue: exclusivamente el motor Precog en la rama `spec-predictor`, con DFlash 2 como decodificador especulativo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91 tok/s medianos en single-turn, 87 tok/s en multi-turno de chat y 38-47 tok/s end-to-end en cargas de agente, según el autor.

## Comparativa con modelos similares

| Sistema | Tipo | Contexto | Throughput en RTX 4080 16 GB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Precog + este predictor (v13) | Predictor MoE + DFlash 2 k=7 | 24k | 91 tok/s (single-turn), 87 tok/s (multi-turno) | Apache 2.0 | Hugging Face, 0 descargas |
| FreeToken Default DFlash 2 | Decodificación especulativa sin predictor aprendido | No disponible | Referencia base (el predictor mejora +41%) | No disponible | Integrado en FreeToken |
| Strata 0.2.22 4-bit | Motor de inferencia cuantizado | No disponible | Inferior en +14% a +48,8% según escenario | No disponible | No disponible |

No se dispone de datos de otros predictores de rutas MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma para texto, código o razonamiento; requiere el modelo base Qwen3.6-35B-A3B-FP8 y el motor Precog.
- Dependencia estricta de la rama `spec-predictor` de Precog y de DFlash 2 con k=7; otras configuraciones de decodificación pueden invalidar las predicciones.
- Los benchmarks proceden exclusivamente del autor, en una única GPU (RTX 4080 16 GB), contexto de 24k y decodificación greedy; no hay validación independiente.
- Los fine-tunes OpenCode y Pi están especializados en sus respectivos arneses y pueden degradarse en cargas fuera de dominio.
- El repositorio no registra descargas ni likes, lo que limita la evidencia de uso en producción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en esta ficha; deben consultarse en la model card de Qwen3.6-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base y de DFlash 2 antes de desplegar.
- El rendimiento depende críticamente del umbral de precarga y del top-k de tokens en GPU; una configuración inadecuada puede aumentar los fallos de predicción y el tráfico PCIe.

## Enlaces

- Hugging Face: https://huggingface.co/RASMUS/qwen3.6-35b-a3b-fp8-spec-predictor
- Repositorio Precog (rama `spec-predictor`): https://github.com/R4ZZ3/Precog
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Modelo DFlash 2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
