# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF es una familia de cuantizaciones GGUF de precisión mixta publicada por el usuario Yanyun233 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de 35.037.607.040 parámetros totales. La particularidad de esta publicación es que integra, fusionado en FP32 y convertido después a BF16 antes de cuantizar, el LoRA jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA en su versión 3.0, orientado a function calling y uso como agente. El resultado es un modelo listo para inferencia local en llama.cpp y en el motor Strata sin necesidad de aplicar adaptadores en tiempo de ejecución.

La publicación distribuye cuatro niveles de cuantización (IQ3, Q4K, Q4 y Q6) calibrados con matrices de importancia (imatrix) y con asignación de precisión consciente de la arquitectura, es decir, sin filtrar información del conjunto de calibración hacia la evaluación. Cada GGUF funciona de forma autónoma y depende de un sidecar PLE compartido (Q4 o Q8_0) que aporta el componente de embedding posicional del modelo original. Los pesos se ofrecen en formato GGUF y la licencia declarada es Apache 2.0.

El interés actual de esta ficha es práctico: demuestra que un MoE de 35B con un LoRA de agente puede ejecutarse en GPUs de consumo (se documentan 87,3 tok/s en una RTX 4060 de 8 GB) manteniendo métricas de function calling cercanas al modelo sin cuantizar, con una divergencia KL respecto al BF16 de referencia del orden de 0,004 a 0,032 según el nivel de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B; cuantización GGUF con precisión mixta e imatrix |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | hasta 256K documentado en la guía de hardware (256K requiere 24 GB en Q4 y 31,5 GiB en Q6) |
| Tipos de cuantizacion | IQ3-Mixed (3,72 BPW), Q4K-Mixed (4,35 BPW), Q4-Mixed (4,92 BPW), Q6-Mixed (6,41 BPW); sidecar PLE en Q4 y Q8_0 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Strata); el LoRA se fusiona en FP32 y se convierte a BF16 antes de cuantizar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 35B parámetros totales. Sobre él se aplica el LoRA Pi-Agent v3.0 de jamesarslan, especializado en function calling y comportamiento de agente, que se fusiona fuera de línea en FP32 y se convierte a BF16 antes de la cuantización. La cuantización emplea matrices de importancia (imatrix) calibradas de forma consciente de la arquitectura y sin fuga de datos de evaluación, con asignación de precisión mixta por capa. Los GGUF se generan con las opciones `--no-ple --no-nextn`, de modo que cada archivo funciona de forma nativa tanto en llama.cpp (con `--ple -lzm on`) como en Strata (`qwen4_split_gguf.py` e `iq_pack.py --compat-bf16`) sin recuantizar expertos.

No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se documenta que el LoRA se entrenó específicamente para tareas de agente y llamada a funciones, y que la evaluación se realizó con `reasoning_effort="none"`, lo que indica que el modelo soporta un modo de razonamiento configurable. La publicación incluye además borradores opcionales para decodificación especulativa (MTP de unsloth y Dflash2 de RadixArk), reutilizables entre todos los niveles de cuantización.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Function calling y tool calling: evaluado con BFCL v3 en tareas `parallel` y `parallel_multiple`, con hasta 95,00% y 90,50% de acierto respectivamente en las variantes cuantizadas.
- Comportamiento de agente multi-paso, derivado del LoRA Pi-Agent v3.0.
- Generación de código: evaluado con HumanEval y HumanEval+ (hasta 94,51% y 90,24% respectivamente).
- Modo de razonamiento configurable mediante `reasoning_effort` (la evaluación se hizo con `reasoning_effort="none"`).
- Recuperación en contexto largo: prueba de 3 agujas a 64K tokens documentada.
- Compatibilidad con decodificación especulativa mediante borradores MTP y Dflash2.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Automatización de agentes con llamada a funciones: el modelo está afinado con el LoRA Pi-Agent v3.0 y obtiene más de 91% en BFCL v3 total, por lo que encaja en orquestadores que requieren selección fiable de herramientas y argumentos en paralelo.
- Asistente de código en local: con HumanEval+ de hasta 90,24% en Q4-Mixed con PLE-Q4, puede integrarse en editores o pipelines de revisión que se ejecuten en una estación de trabajo con 12-24 GB de VRAM.
- Despliegue en GPUs de consumo: la variante Q4K-Mixed está ajustada para una RTX 4060 de 8 GB con 32 GB de RAM, alcanzando 87,3 tok/s según la documentación del autor, lo que permite prototipado y uso personal sin infraestructura dedicada.
- Procesamiento de documentos largos en chino e inglés: la ventana de hasta 256K tokens (con 24 GB de VRAM en Q4) permite resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada.
- Servicio de atención al cliente multi-turno: el soporte bilingüe zh/en y la ventana larga permiten mantener historiales de conversación extensos con llamadas a APIs internas para consultas de estado.
- Inferencia en servidores con llama.cpp o Strata: los GGUF son compatibles con ambos motores sin recuantización de expertos, lo que facilita migrar entre un entorno de desarrollo en llama.cpp y un despliegue en Strata con borradores Dflash2.
- Evaluación de calidad de cuantización: los datos de divergencia KL por nivel permiten a un equipo elegir el compromiso entre tamaño y fidelidad (por ejemplo, IQ3 con PLE-Q8 para 16 GB de VRAM frente a Q6 con PLE-Q8 para 32-48 GB).

## Benchmarks y rendimiento

Divergencia KL de vocabulario completo frente a BF16+Pi con PLE-Q8_0, medida con `llama-perplexity --kl-divergence` en cuatro cortes retenidos:

| Nivel (PLE) | zh_plain KLD | zh_think KLD | en_plain KLD | en_think KLD | Coincidencia top-1 |
|---|---:|---:|---:|---:|---:|
| Q6-Mixed (PLE-Q8) | 0,00418 | 0,00499 | 0,00284 | 0,00322 | 95,69% – 99,22% |
| Q4-Mixed (PLE-Q8) | 0,00973 | 0,01177 | 0,00746 | 0,00788 | 93,47% – 98,43% |
| Q4-Mixed (PLE-Q4) | 0,01041 | 0,01262 | 0,00825 | 0,01158 | 93,24% – 98,43% |
| Q4K-Mixed (PLE-Q8) | 0,01776 | 0,02155 | 0,01219 | 0,01222 | 92,02% – 98,61% |
| Q4K-Mixed (PLE-Q4) | 0,01806 | 0,02168 | 0,01532 | 0,01409 | 91,88% – 98,30% |
| IQ3-Mixed (PLE-Q8) | 0,02731 | 0,03241 | 0,02012 | 0,02156 | 90,57% – 98,04% |

BFCL v3 (400 tareas) y HumanEval / HumanEval+ (164 tareas) en llama.cpp con 8K de contexto, temperatura 0 y semilla 31415:

| Modelo | BFCL parallel (200) | BFCL parallel_multiple (200) | BFCL total (400) | HumanEval | HumanEval+ |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B UD-IQ4_XS original | 64,50% | 77,00% | 70,75% | — | 87,80% |
| Pi-Agent v3.0 UD-IQ4_XS oficial | 93,00% | 89,50% | 91,25% | — | 88,41% |
| Q6-Mixed (PLE-Q8) | 93,00% | 89,00% | 91,00% | 92,68% | 88,41% |
| Q4-Mixed (PLE-Q8) | 93,50% | 90,50% | 92,00% | 93,29% | 88,41% |
| Q4-Mixed (PLE-Q4) | 93,00% | 90,00% | 91,50% | 94,51% | 90,24% |
| Q4K-Mixed (PLE-Q4) | 95,00% | 88,00% | 91,50% | 93,29% | 89,02% |
| IQ3-Mixed (PLE-Q8) | 92,50% | 90,00% | 91,25% | 92,68% | 89,02% |

Recuperación de 3 agujas en contexto largo (W7900D de 48 GB, `llama-server`, caché KV en q8_0): IQ3-Mixed procesó 59.241 tokens a 1.812,3 tok/s de prefilling.

## Requisitos de hardware

- IQ3-Mixed: 15,17 GiB; 16 GB de VRAM recomendados; mínimo 8 GB de VRAM con 24-32 GB de RAM en modo offload; 24 GB permiten contexto de 256K.
- Q4K-Mixed: 17,76 GiB; ajustado para RTX 4060 de 8 GB con 32 GB de RAM; cuantización K lineal, la más rápida en MoE sobre CPU.
- Q4-Mixed: 20,08 GiB; recomendado para 12-24 GB de VRAM; 24 GB permiten cargar todo en VRAM.
- Q6-Mixed: 26,15 GiB; recomendado para 32-48 GB de VRAM; 256K de contexto ocupa 31,5 GiB.
- Sidecar PLE obligatorio: PLE-Q4 (11,52 GB, recomendado para equipos de consumo) o PLE-Q8_0 (21,76 GB, recomendado para estaciones de 48 GB o más).
- GPUs de referencia en la documentación: RTX 4060 de 8 GB (87,3 tok/s) y Radeon W7900D de 48 GB para contexto largo.
- Opciones de despliegue: llama.cpp (`--ple -lzm on`) y Strata (`qwen4_split_gguf.py` e `iq_pack.py --compat-bf16`); borradores opcionales MTP (unsloth) y Dflash2 (RadixArk).
- Throughput de prefilling documentado: 1.812,3 tok/s con IQ3-Mixed a 59K tokens en W7900D.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL total | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v3-Mixed (Q4-Mixed, PLE-Q4) | 35,04B | hasta 256K | 91,50% | 90,24% | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B UD-IQ4_XS original | 35,04B | no disponible | 70,75% | 87,80% | Apache 2.0 (según base) | GGUF en Hugging Face |
| Pi-Agent v3.0 UD-IQ4_XS oficial | 35,04B | no disponible | 91,25% | 88,41% | Apache 2.0 (según base) | GGUF en Hugging Face |

La comparación se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos de otros autores. Frente al Qwen4-35B-A3B original, la versión Pi-Agent v3.0 eleva el BFCL total de 70,75% a 91,25%; las cuantizaciones mixtas de esta publicación mantienen ese nivel (91,00% a 92,00%) con tamaños de 15 a 26 GiB.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni de otras lenguas.
- Los benchmarks se ejecutaron con `reasoning_effort="none"` y 8K de contexto; el rendimiento con modo de razonamiento activo o contextos muy largos no está cuantificado.
- La recuperación en contexto largo solo se documenta para IQ3-Mixed a 64K; no hay datos equivalentes para Q4, Q4K ni Q6.
- La cuantización introduce divergencia respecto al BF16: incluso en Q6 la coincidencia top-1 baja hasta 95,69%, y en IQ3 hasta 90,57%, lo que puede afectar a tareas sensibles a la fidelidad token a token.
- El sidecar PLE es una dependencia externa alojada en otro repositorio (strata-engine); su disponibilidad y sus hashes deben verificarse antes de desplegar.
- El modelo base y el LoRA provienen de terceros; la licencia Apache 2.0 se declara en esta publicación, pero conviene confirmar las condiciones del modelo base y del LoRA para uso comercial.
- Riesgo de alucinación inherente a los modelos generativos, no mitigado de forma específica en la información disponible; no se documentan sesgos conocidos.
- La model card incluye avisos sobre el calibrado imatrix sin fuga de datos, pero no se aporta información sobre la composición del dataset de entrenamiento del modelo base.
- El repositorio ocupa 85,0 GB y requiere descargar por separado el GGUF principal y el sidecar PLE.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v3-Mixed-GGUF
- Repositorio de recetas y procedencia: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent v3.0: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Sidecar PLE-Q4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q4.gguf
- Sidecar PLE-Q8_0: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q8_0.gguf
- Borradores MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Borrador Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
