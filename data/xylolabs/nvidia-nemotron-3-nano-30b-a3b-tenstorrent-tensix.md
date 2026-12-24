# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una exportación cuantizada en block-floating-point del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por el autor Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El objetivo es hacer viable la inferencia local del modelo original en hardware no-GPU mediante formatos `bfloat4_b` y `bfloat8_b` nativos de la pila `tt-metal`/`ttnn`, reduciendo el peso empaquetado del repositorio a 19,006 GB.

El modelo base es un MoE de 30B parámetros totales con 3B activos (de ahí el sufijo A3B), adaptado a la pila de Tenstorrent con capas Mamba-2 cuantizadas en 4 bits y capas de atención y salidas de Mamba-2 en 8 bits, manteniendo el resto en bf16/fp32. La ficha resulta relevante porque documenta un caso real de portabilidad de un LLM grande a silicio específico (Tensix) con métricas de degradación (KL media de 0,0524) y de rendimiento energético medidos sobre TT-QuietBox 2.

La distribución se realiza bajo la NVIDIA Nemotron Open Model License y se ejecuta con la herramienta `tensix-runner` de Xylolabs. No es un proyecto oficial de Tenstorrent ni de NVIDIA, sino una adaptación comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Mamba-2 (según la model card del export; detalles completos del modelo base no disponibles) |
| Parametros totales | 30B (según el identificador del modelo; desglose no disponible) |
| Parametros activos | 3B (sufijo A3B; confirmación numérica no disponible) |
| Longitud de contexto | No disponible en la información proporcionada (se miden rendimientos a d0 y d4096) |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (entrada Mamba-2, expertos enrutados y compartidos up/down), `bfloat8_b` (atención y salida Mamba-2), resto en `bf16`/`fp32` |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código auxiliar bajo Apache 2.0) |
| Formato de pesos | `safetensors` empaquetados en `bfp4-packed/` (19,006 GB) |

## Arquitectura y entrenamiento

El modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` combina bloques de atención con capas Mamba-2 (SSM) dentro de un diseño MoE de 30B parámetros totales y 3B activos. La exportación de Xylolabs aplica una cuantización selectiva por bloques en punto flotante: las entradas de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos se almacenan en `bfloat4_b`, mientras que la atención y la salida de Mamba-2 usan `bfloat8_b`; el resto de tensores permanece en `bf16`/`fp32`.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO. La model card reporta una degradación media de KL de 0,0524 medida frente a una referencia BF16 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia coreana). La verificación sobre Blackhole p300c reporta una PCC por capa de 0,999989 y paridad greedy en 31 de las 32 capas. La versión previa de la KL (0,0543) se midió contra una referencia BF16 con un paso temporal mínimo de Mamba de 0,001 que el modelo oficial no usa, motivo de la corrección publicada el 22 de diciembre de 2026.

## Capacidades

- Generación de texto autoregresiva en modo decodificación plano (plain decode) con kernels trazados.
- Soporte multilingüe declarado para inglés, español, francés, alemán, japonés e italiano.
- Ejecución en aceleradores Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`, con paralelismo tensorial (TP2 y TP4) sobre múltiples chips.
- Cuantización en bloque compatible con los formatos nativos de Tensix (`bfloat4_b`, `bfloat8_b`).
- No disponible: tool calling, function calling, capacidades de agente, modo de razonamiento extendido, visión o audio no aparecen documentadas en la información proporcionada.

## Casos de uso

- Despliegue on-premise sobre TT-QuietBox 2: ejecutar un LLM de 30B parámetros (3B activos) en 4×Blackhole p300c con 180 W TDP y sin GPU, útil para entornos con restricciones de suministro de aceleradores NVIDIA.
- Inferencia de bajo consumo energético: el perfil de 1 chip a 61,8 W y 0,459 J/token lo hace adecuado para servidores edge o centros de datos con presupuesto térmico ajustado.
- Prototipado con hardware Tenstorrent: servir de referencia para evaluar el flujo `tensix-runner` → `ttnn` → `bfp4-packed` antes de invertir en un despliegue productivo.
- Clústeres de múltiples chips: con TP2 alcanza 185,6 tok/s en tg128 d0 y 182,76 tok/s en d4096, apto para aplicaciones interactivas con baja latencia percibida.
- Investigación sobre cuantización block-floating-point: la model card expone KL media, PCC por capa y paridad greedy, permitiendo reproducir estudios de degradación de precisión en formatos `bfloat4_b`/`bfloat8_b`.
- Estudio de viabilidad de MoE sobre silicio Tensix: comparar el rendimiento real de un MoE 30B/3B activos frente a alternativas GGUF en GPU consumer.

## Benchmarks y rendimiento

Mediciones publicadas sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, plain decode, kernels trazados con `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| `bfp4-packed/` | 2 (TP2) | - | 185,60 | 182,76 | 111,1 | 0,599 |
| `bfp4-packed/` | 4 (TP4) | - | 127,17 | 127,11 | 177,8 | 1,398 |

Métricas de calidad reportadas:
- KL media: 0,0524 sobre 8.188 posiciones en inglés y coreano (WikiText-2, Wikipedia coreana).
- PCC por capa: 0,999989.
- Paridad greedy: 31/32.

Nota: las filas de la tabla corresponden a la rejilla anterior al empaquetado (`pre-packing grid`); la model card indica valores idénticos a `bfp4-packed/`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM/ memoria requerida: 19,006 GB empaquetados para `bfp4-packed/`; el repo completo ocupa 19,0 GB.
- Plataforma objetivo: Tenstorrent Blackhole p300c, con 1, 2 (TP2) o 4 (TP4) chips.
- TT-QuietBox 2 como configuración de referencia, 180 W TDP.
- No es compatible con GPU consumer (RTX, A100, H100) en el formato publicado: el pipeline utiliza `tt-metal`/`ttnn`, no estándares CUDA.
- Despliegue: `tensix-runner` con el flujo `hf download ... --include "bfp4-packed/*"` seguido de `tensix-runner run`; también accesible vía el Model Zoo de Xylolabs.
- Latencia y throughput: 132,84 tok/s en tg128 d0 con 1 chip; 185,60 tok/s con TP2; 127,17 tok/s con TP4. El diagnóstico muestra un mejor rendimiento energético en 1 chip (0,459 J/tok) que en 4 chips (1,398 J/tok).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | No disponible | 132,84 tok/s (1 chip), 185,60 tok/s (TP2) en Blackhole p300c | nvidia-nemotron-open-model-license | Hugging Face (autor Xylolabs) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | No disponible | No disponible (formato BF16 de referencia) | nvidia-nemotron-open-model-license | Hugging Face (oficial NVIDIA) |
| Alternativas GGUF de modelos 30B MoE (p. ej. Mixtral 8×7B) | 47B totales / 13B activos | No disponible en esta información | No disponible | Apache 2.0 (según modelo) | Hugging Face / Ollama |

Comparación limitada a los datos proporcionados; no se han encontrado cifras comparativas de benchmarks estándar entre estas opciones.

## Limitaciones y advertencias

- Restricción de hardware: solo ejecuta en Tenstorrent Tensix con `tt-metal`/`ttnn`/`tt-forge`; no funciona en GPU CUDA ni en llama.cpp, vLLM u Ollama sin reconversión.
- Precisión reducida por cuantización block-floating-point: KL media de 0,0524 frente a BF16, con paridad greedy en 31/32 capas; evaluar impacto en tareas sensibles antes de llevarlo a producción.
- Licencia: NVIDIA Nemotron Open Model License; es "other", por lo que conviene revisar restricciones comerciales concretas antes de desplegar.
- Idiomas declarados: en, es, fr, de, ja, it; la evaluación de calidad de la model card se hizo principalmente con inglés y coreano, por lo que el rendimiento multilingüe real en español, francés, alemán, japonés e italiano no está verificado.
- Aviso de marcas: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas registradas por Tenstorrent.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplicables los típicos de un LLM base.
- Contexto máximo: no disponible; las pruebas solo llegan a ventanas de 128 tokens de generación con prefijos de 0 y 4096 tokens, por lo que el rendimiento en ventanas muy largas no está caracterizado.
- Tamaño del proyecto: 25 descargas y 0 likes en el momento de redactar; comunidad pequeña y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Documento de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
- Licencia de código auxiliar: `CODE_LICENSE` (Apache 2.0)
