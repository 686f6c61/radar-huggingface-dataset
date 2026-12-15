# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF es una coleccion de cuantizaciones GGUF de precision mixta del modelo Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.037.607.040 parametros totales) a la que se ha fusionado offline la LoRA `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` (v3.0) en FP32 → BF16 antes de cuantizar. El autor, Yanyun233, publica el repositorio bajo licencia Apache 2.0 con el objetivo de ofrecer versiones optimizadas para tool calling y function calling que puedan ejecutarse en hardware de consumo.

El repositorio incluye cuatro niveles de cuantizacion (IQ3-Mixed, Q4K-Mixed, Q4-Mixed y Q6-Mixed) calibrados con `imatrix` sin fugas de datos y disenados para funcionar tanto en `llama.cpp` como en el motor Strata, con soporte de sidecar PLE (Partial Layer Experts) y borradores opcionales para decodificacion especulativa. Segun la model card, esta version v3 queda archivada y ha sido sustituida por las versiones v4 y v4.2.

La relevancia actual reside en que el modelo combina un MoE de 35B con cuantizaciones de 15 a 26 GiB que caben en GPUs de 8 a 24 GB, manteniendo divergencia KL muy baja respecto a BF16 y puntuaciones de 91% en BFCL v3 y 88,4% en HumanEval+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4, con sidecar PLE y soporte de MTP/DFlash2 |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun la guia de hardware (requiere configuracion de VRAM adecuada) |
| Tipos de cuantizacion | IQ3-Mixed (3.72 BPW), Q4K-Mixed (4.35 BPW), Q4-Mixed (4.92 BPW), Q6-Mixed (6.41 BPW); sidecar PLE en Q4 y Q8_0 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Strata) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.037.607.040 parametros totales. Sobre el se aplica la LoRA `Qwen4-35B-A3B-Pi-Agent-LoRA` (v3.0) de jamesarslan, fusionada offline en FP32 y convertida a BF16 antes del proceso de cuantizacion. La cuantizacion emplea calibracion `imatrix` sin fugas de datos y precision mixta por capas, con ficheros standalone `--no-ple --no-nextn` que funcionan en `llama.cpp` (`--ple -lzm on`) y en Strata (`qwen4_split_gguf.py` + `iq_pack.py --compat-bf16`) sin recuantizacion de expertos.

La arquitectura incorpora un sidecar PLE (Partial Layer Experts) compartido entre todos los niveles, disponible en Q4 (11,52 GB) y Q8_0 (21,76 GB), y soporta borradores opcionales MTP (`unsloth/Qwen4-35B-A3B-GGUF`) y DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Function calling y tool calling, con evaluacion especifica en BFCL v3 (tareas `parallel` y `parallel_multiple`).
- Generacion de codigo, con evaluacion en HumanEval y HumanEval+.
- Razonamiento multi-paso y modo de razonamiento configurable (`reasoning_effort="none"` en las evaluaciones).
- Compatibilidad con harness-adapter y agentes tipo Pi-Agent.
- Soporte de decodificacion especulativa mediante borradores MTP y DFlash2.
- Capacidades multimodales (vision) mencionadas en la version v4, no confirmadas para esta v3.

## Casos de uso

- Agentes de tool calling en produccion: el modelo alcanza un 91,00% en BFCL v3 total (400 tareas), lo que lo hace adecuado para orquestacion de llamadas a funciones en pipelines de agentes donde la precision en la seleccion de herramientas es critica.
- Asistencia de programacion en local: con HumanEval+ del 88,41% y cuantizaciones que caben en 8-12 GB de VRAM (Q4K-Mixed), puede integrarse en editores o CLIs de generacion de codigo en equipos de desarrollo sin GPU de datacenter.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: el nivel Q4-Mixed permite contexto completo de 256K en una GPU de 24 GB, util para analisis de repositorios o documentos extensos.
- Servidores de inferencia con `llama.cpp` o Strata: los ficheros standalone funcionan en ambos motores sin recuantizar expertos, lo que simplifica la portabilidad entre entornos.
- Aplicaciones multilingues zh/en: el modelo esta entrenado y evaluado en chino e ingles, adecuado para productos con usuarios en ambos idiomas.
- Prototipado en Apple Silicon o GPUs de gama media: el nivel IQ3-Mixed (15,17 GiB) con PLE-Q4 cabe en 8 GB de VRAM mas 24-32 GB de RAM, permitiendo pruebas de agentes en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: el repositorio publica matrices de divergencia KL por nivel y por idioma, util para investigadores que estudien el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Divergencia KL de vocabulario completo frente a BF16+Pi con PLE-Q8_0, medida con `llama-perplexity --kl-divergence` en cuatro conjuntos retenidos:

| Nivel (PLE) | zh_plain KLD | zh_think KLD | en_plain KLD | en_think KLD | Top-1 Match |
|---|---:|---:|---:|---:|---:|
| Q6-Mixed (PLE-Q8) | 0.00418 | 0.00499 | 0.00284 | 0.00322 | 95.69% – 99.22% |
| Q4-Mixed (PLE-Q8) | 0.00973 | 0.01177 | 0.00746 | 0.00788 | 93.47% – 98.43% |
| Q4-Mixed (PLE-Q4) | 0.01041 | 0.01262 | 0.00825 | 0.01158 | 93.24% – 98.43% |
| Q4K-Mixed (PLE-Q8) | 0.01776 | 0.02155 | 0.01219 | 0.01222 | 92.02% – 98.61% |
| Q4K-Mixed (PLE-Q4) | 0.01806 | 0.02168 | 0.01532 | 0.01409 | 91.88% – 98.30% |
| IQ3-Mixed (PLE-Q8) | 0.02731 | 0.03241 | 0.02012 | 0.02156 | 90.57% – 98.04% |

BFCL v3 (400 tareas) y HumanEval / HumanEval+ (164 tareas), evaluados en `llama.cpp` con 8K de contexto, `temp=0`, `seed=31415`:

| Modelo | BFCL parallel (200) | BFCL parallel_multiple (200) | BFCL Total (400) | HumanEval (base) | HumanEval+ (plus) |
|---|---:|---:|---:|---:|---:|
| Stock Qwen4-35B-A3B UD-IQ4_XS (upstream) | 64.50% | 77.00% | 70.75% | no disponible | 87.80% |
| Author Official v3.0 UD-IQ4_XS (upstream) | 93.00% | 89.50% | 91.25% | no disponible | 88.41% |
| Q6-Mixed (PLE-Q8) | 93.00% | 89.00% | 91.00% | no disponible | no disponible |

La model card indica ademas 91,50% en BFCL y 90,24% en HumanEval+ para el sidecar PLE-Q4, y 88,38% en GPQA y 98,0% de cumplimiento "uncensored" para la version v4.2 (no aplicable a esta v3).

## Requisitos de hardware

- IQ3-Mixed: 16 GB de VRAM recomendados; minimo 8 GB de VRAM + 24-32 GB de RAM con offload; 24 GB permite contexto de 256K.
- Q4K-Mixed (ajustado para RTX 4060 8 GB): 8-12 GB de VRAM + 32 GB de RAM; cuantizacion K-quant lineal pura, la mas rapida para MoE en CPU.
- Q4-Mixed: 12-24 GB de VRAM; 24 GB permite ejecucion completa en VRAM.
- Q6-Mixed: 32-48 GB de VRAM; 256K requiere 31,5 GiB.
- Sidecar PLE: Q4 (11,52 GB) recomendado para PCs de consumo; Q8_0 (21,76 GB) para estaciones de 48 GB o mas.
- GPUs recomendadas: RTX 4060 8 GB (Q4K-Mixed con offload), RTX 4090 / 24 GB (Q4-Mixed con 256K), A100/H100 o workstations de 48 GB (Q6-Mixed).
- Motores de despliegue: `llama.cpp` (`--ple -lzm on`) y Strata (`qwen4_split_gguf.py` + `iq_pack.py --compat-bf16`).
- Throughput: la model card muestra 87,3 tok/s en RTX 4060 8 GB con Q4K-Mixed.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Total | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-IQ4_XS (upstream) | 35B (MoE) | no disponible | 70.75% | 87.80% | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B Pi-Agent v3.0 UD-IQ4_XS | 35B (MoE) | no disponible | 91.25% | 88.41% | apache-2.0 | Hugging Face |
| Este modelo (Q6-Mixed PLE-Q8) | 35B (MoE) | 256K | 91.00% | no disponible | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B Pi-Agent v4-Mixed-GGUF | 35B (MoE) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

La principal diferencia frente al upstream es la mejora en BFCL (de 70,75% a ~91%) gracias a la LoRA Pi-Agent fusionada. Frente a la version v4/v4.2, esta v3 queda archivada y la model card recomienda migrar a la v4.

## Limitaciones y advertencias

- Repositorio archivado: la model card indica explicitamente que la v3 ha sido sustituida por v4 y v4.2; no recibira actualizaciones.
- Solo chino e ingles: no hay soporte declarado para otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican metricas de factualidad ni de calibracion.
- Requiere sidecar PLE adicional: los ficheros principales no son autocontenidos; hay que descargar tambien `PLE-Q4.gguf` o `PLE-Q8_0.gguf` (11,52 o 21,76 GB).
- Contexto de 256K condicionado a VRAM: en GPUs de 24 GB solo el Q4-Mixed lo alcanza; en configuraciones menores hay que reducir la ventana.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la LoRA base y del modelo Qwen4 subyacente.
- Evaluaciones limitadas: BFCL y HumanEval se midieron con `reasoning_effort="none"` y 8K de contexto, por lo que el rendimiento en modo de razonamiento completo o con contextos mayores no esta documentado.
- Sin datos de sesgos: no se han publicado analisis de sesgo ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF
- Version v4 GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Version v4 MLX 4-bit: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- GitHub con recetas y guias: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Sidecar PLE (Q4): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Borrador MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
