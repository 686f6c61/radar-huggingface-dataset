# piskle/Qwen4-35B-A3B-PLE-GGUF

## Resumen
Qwen4-35B-A3B-PLE-GGUF es una cuantización en formato GGUF de la tabla de embeddings por capa (PLE, per-layer embedding) del modelo Qwen4-35B-A3B, publicado por el usuario piskle. El modelo base es Qwen4-35B-A3B, desarrollado por Alibaba, un transformer MoE con aproximadamente 20.480 millones de parámetros en sus pesos completos. La particularidad que aborda este repositorio es que la tabla PLE, de unos 20.000 millones de parámetros, resulta especialmente sensible a la cuantización, por lo que el autor distribuye todas las cuantizaciones posibles de esa tabla como archivos independientes compatibles con llama.cpp.

El modelo resuelve la necesidad de ejecutar el modelo base en hardware de consumo o en servidores con VRAM limitada sin perder calidad de forma apreciable, ofreciendo opciones desde 1,125 BPW (2,88 GB) hasta BF16 (41,0 GB). Es relevante porque permite usar una tabla de embeddings de gran tamaño en sistemas con 24 GB o 48 GB de VRAM o RAM, algo que las cuantizaciones estándar I- y K-quant no permiten subir a Hugging Face.

La licencia Apache 2.0 y el soporte de llama.cpp mediante el flag `--ple` hacen de este repositorio una opción práctica para inferencia local y despliegue en servidores propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de embeddings por capa (PLE) |
| Parametros totales | 20.480.458.752 |
| Parametros activos | 3.000.000.000 (según denominación A3B; dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0 (1,125 BPW), Q2_0 (2,25 BPW), MXFP4 (4,25 BPW), Q4_0 (4,5 BPW), Q4_1 (~5 BPW), Q5_0 (5,5 BPW), Q5_1 (~6,2 BPW), Q8_0 (8,5 BPW), BF16 (16 BPW) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) que incorpora una tabla de embeddings por capa (PLE) de aproximadamente 20.000 millones de parámetros. Según la model card del repositorio, esta tabla permite al modelo mantener la calidad sin un coste computacional equivalente, pero es relativamente estricta frente a la cuantización, motivo por el cual no circulan cuantizaciones I- o K-quant de la misma en Hugging Face.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa. El repositorio se limita a distribuir cuantizaciones de la tabla PLE compatibles con llama.cpp, que se cargan mediante el flag `--ple` junto con el archivo principal del modelo.

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y respuesta a instrucciones propias de un modelo base Qwen.
- Soporte de cuantización flexible de la tabla PLE, con opciones desde 1,125 BPW hasta BF16.
- Ejecución local mediante llama.cpp (`llama-cli`, `llama-server`).
- Compatibilidad con el esquema de shards GGUF y el flag `--load-mode=mlock`.
- No se documentan capacidades de visión, audio, tool calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso
- Inferencia local en estaciones de trabajo con 24 GB de VRAM o RAM: usando la cuantización Q4_0 (11,5 GB para la tabla PLE), el modelo puede cargarse en GPUs de consumo como la RTX 4090 o en sistemas con memoria unificada, manteniendo una calidad prácticamente indistinguible de MXFP4 según el autor.
- Despliegue en servidores con 48 GB de VRAM: la cuantización Q5_1 (15,4 GB para la PLE) ofrece el punto de equilibrio recomendado entre velocidad y calidad para este rango de memoria.
- Flujos de trabajo que requieren calidad casi sin pérdidas: la cuantización Q8_0 (21,8 GB) se recomienda como la opción de mayor calidad para la mayoría de usuarios, y BF16 (41,0 GB) para procesos que exijan pérdida nula.
- Prototipado y experimentación en entornos con recursos muy limitados: las cuantizaciones Q1_0 (2,88 GB) y Q2_0 (5,76 GB) permiten cargar la tabla PLE en sistemas con poca memoria, aunque el autor no las recomienda para producción.
- Integración en pipelines de inferencia con llama.cpp: el repositorio incluye instrucciones para compilar llama.cpp con `GGML_NATIVE=ON` y ejecutar `llama-cli` o `llama-server` con el flag `--ple`, lo que facilita el despliegue en entornos de CI/CD o servidores dedicados.
- Diagnóstico y resolución de problemas de carga: el script `set_split.py` incluido permite reajustar el split de shards cuando el modelo falla al cargar la tabla PLE, y el esquema de renombrado a `[model]-xxxxx-of-xxxxx.gguf` ayuda a evitar avisos de asignación de memoria con `--load-mode=mlock`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantización de la tabla PLE, desde 2,88 GB (Q1_0) hasta 41,0 GB (BF16), más el peso del modelo principal Qwen4-35B-A3B.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el autor menciona rangos de memoria (≤24 GB, ≤48 GB) en lugar de GPUs concretas.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_0 (11,5 GB) o Q4_1 (12,8 GB) en GPUs de 24 GB como la RTX 4090; las cuantizaciones Q5_0 (14,1 GB) y Q5_1 (15,4 GB) requieren 48 GB de VRAM o RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con compilación mediante CMake y el flag `--ple` para cargar la tabla PLE.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-PLE-GGUF (este) | 20.480 M | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 20.480 M | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Cuantizaciones I- o K-quant del modelo base | 20.480 M | no disponible | Apache 2.0 | No disponibles según la model card |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias
- La tabla PLE es especialmente sensible a la cuantización; las cuantizaciones Q1_0 y Q2_0 no se recomiendan para uso real.
- El modelo solo soporta inglés y chino según los metadatos; no se documentan otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen4-35B-A3B.
- El uso de `--load-mode=mlock` puede provocar avisos de asignación de memoria al cargar la tabla PLE; el autor propone renombrar el archivo al esquema de shards GGUF, aunque no garantiza que funcione.
- El script `set_split.py` puede ser necesario para evitar fallos de carga de la tabla PLE en llama.cpp.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en producción.

## Enlaces
- Hugging Face: https://huggingface.co/piskle/Qwen4-35B-A3B-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
