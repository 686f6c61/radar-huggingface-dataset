# WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all

## Resumen

Este repositorio distribuye un artefacto empaquetado en un único fichero (formato propietario `.ninfer`, contenedor v3) para el motor de inferencia NInfer, que combina el ajuste comunitario sin censura HauhauCS Aggressive sobre Qwen3.8-27B con el modelo borrador z-lab/Qwen3.8-27B-DFlash2 para decodificación especulativa. Lo mantiene el usuario WaveCut (iamwavecut) y está pensado exclusivamente para NInfer-all, un fork del motor NInfer original que amplía la compatibilidad a GPUs RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell; el NInfer upstream solo compila para RTX 5090.

El artefacto incluye los componentes de texto, visión, la cabeza NextN/MTP nativa del ajuste original y el componente DFlash2, además de una cabeza de propuesta de 131.072 filas para `--lm-head-draft`. El fichero pesa 20.437.571.568 bytes (unos 20,4 GB) y contiene 1190 objetos (1184 tensores y 6 recursos de frontend) con mezcla de precisión: bf16, fp32, int32 y matrices cuantizadas en formatos groupwise q4_g64, q5_g64, q6_g64 y q8_g32.

Su relevancia radica en que demuestra un flujo de cuantización y empaquetado optimizado para GPUs de consumo con decodificación especulativa dual (MTP y DFlash2), con aceleraciones medidas de hasta 112 tok/s en decodificación y tasas de aceptación del 64,3 % en modo think, aunque el artefacto depende de un runtime muy específico que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con cabeza NextN/MTP y componente DFlash2; arquitectura base Qwen3.8 (detalle de capas no disponible) |
| Parametros totales | 27B (según el nombre del modelo base; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de arranque (`--max-context 32768`); máximo soportado no disponible |
| Tipos de cuantizacion | Mezcla groupwise: q4_g64_fp16 (183 tensores), q5_g64_fp16 (246), q6_g64_fp16 (1), q8_g32_fp16 (30), bf16 (627), fp32 (96), int32 (1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` v3 (20.437.571.568 bytes, SHA-256 `cc96e6b0...d225ffe`); fuente: GGUF Q8_K_P del ajuste y BF16 del borrador |
| Pipeline | image-text-to-text |
| Libreria | ninfer (solo compatible con NInfer-all) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.8-27B multimodal (texto y visión) al que se ha aplicado un ajuste comunitario sin censura denominado HauhauCS Aggressive. Este artefacto no es un entrenamiento nuevo, sino una conversión y empaquetado: se parte del GGUF Q8_K_P del ajuste (matrices Q8_0, atención q/k/v y lm_head en BF16, tensores de control en F32) más el `mmproj` BF16 de la release, y se le añade como borrador especulativo el modelo z-lab/Qwen3.8-27B-DFlash2 en la revisión `50307d4c` (idéntico byte a byte al BF16/DFlash2-FP8 de nerkyor, sha256 `67fc76d6...`). La conversión se realizó con `tools.convert.qwen3_8_27b.convert`, receta `qwen3_8_27b-v2`, revisión del conversor `487f8977`, y posteriormente se actualizó el contenedor de v2 a v3 sin modificar los pesos.

La innovación técnica principal es la decodificación especulativa doble: se conserva la cabeza NextN/MTP nativa del ajuste y se incorpora DFlash2, de modo que el motor puede operar con `--spec mtp` (3 borradores) o `--spec dflash2` (7 borradores), además de una cabeza de propuesta de 131.072 filas para `--lm-head-draft`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el ajuste original; el autor del artefacto no los documenta.

## Capacidades

- Generación de texto y razonamiento conversacional en modo greedy verificado (respuestas coherentes sin especulación, con MTP y con DFlash2).
- Comprensión de imágenes: el artefacto incluye componente de visión y el autor verificó la descripción correcta de un gráfico con la opción `--vision`.
- Decodificación especulativa con dos mecanismos alternativos: MTP (3 borradores) y DFlash2 (7 borradores), con modo `dflash2_think` que eleva la tasa de aceptación.
- Ajuste sin censura (uncensored): el tune HauhauCS Aggressive elimina o relaja los filtros de rechazo del modelo base, orientado a usos sin restricciones de contenido.
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`, lo que habilita integración directa con clientes existentes.
- Capacidades de agente, tool calling, matemáticas o multilingüismo: no documentadas explícitamente en la información disponible.

## Casos de uso

- Servidor local de inferencia para desarrolladores con GPU de consumo: el artefacto está diseñado para RTX 3090, 4090, 5090 y RTX PRO 6000 Blackwell, y se arranca como servidor OpenAI/Anthropic-compatible con un solo comando Docker, lo que permite sustituir APIs en la nube en entornos de desarrollo.
- Aceleración de generación de texto largo con decodificación especulativa: en modo `dflash2_think` se midieron 112,1 tok/s con 64,3 % de aceptación (5,50 tokens por ronda) en una RTX PRO 4500 Blackwell, frente a 43,8 tok/s sin especulación, lo que lo hace adecuado para tareas de generación extensa donde la latencia importa.
- Descripción y análisis de imágenes en local: el componente de visión permite pasar imágenes con `--vision`; el autor verificó la descripción de un gráfico, útil para pipelines de análisis documental o de capturas sin enviar datos a terceros.
- Experimentación con ajustes sin censura para investigación: el tune HauhauCS Aggressive está orientado a estudiar el comportamiento de modelos sin filtros de rechazo, con fines de evaluación de seguridad o de generación creativa sin restricciones.
- Benchmarking de motores de inferencia: al incluir MTP y DFlash2 en el mismo contenedor, sirve para comparar tasas de aceptación y throughput entre ambos mecanismos de especulación sobre el mismo modelo objetivo.
- Despliegue de chat multimodal en estación de trabajo: el servidor compatible con OpenAI permite conectar interfaces de chat existentes a un modelo de 27B con visión ejecutándose íntegramente en una GPU local de 24-32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de inferencia medidas en una RTX PRO 4500 Blackwell (32 GB, sm_120) con stock NInfer `487f8977` y CUDA 13.1:

| Modo | Decodificacion (tok/s) | Aceptacion | Tokens por ronda |
|---|---|---|---|
| Sin especulacion (plain) | 43,8 | no aplica | no aplica |
| DFlash2 | 59,8 | 27,2 % | 2,90 |
| DFlash2 think | 112,1 | 64,3 % | 5,50 |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 20,4 GB; con contexto de 32.768 tokens y caché KV adicional, se requiere previsiblemente una GPU de 24 GB o más, aunque el autor no publica una cifra exacta de VRAM.
- GPUs soportadas por NInfer-all: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell. El NInfer upstream solo compila para RTX 5090.
- Caben en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y RTX 5090 (32 GB), según la lista de tags y la documentación del fork.
- Despliegue: exclusivamente mediante NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`; build compatible verificado: `2026-12-17.4`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en RTX PRO 4500 Blackwell (32 GB): 43,8 tok/s sin especulación, 59,8 tok/s con DFlash2 y 112,1 tok/s con DFlash2 think (ver tabla de benchmarks). No hay datos para las GPUs de consumo listadas.
- El arranque de ejemplo usa `--max-context 32768 --kv-capacity auto --spec dflash2 --draft-tokens 7` y `--ulimit memlock=-1`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de los modelos alternativos en la información proporcionada. Como referencia estructural, el propio repositorio cita dos artefactos relacionados:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all (este) | Artefacto v3 con texto, vision, MTP y DFlash2 | 27B | 32.768 en ejemplo | Apache 2.0 | Solo NInfer-all |
| HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | Modelo base cuantizado (GGUF Q8_K_P) | 27B | no disponible | no disponible | GGUF, motores compatibles |
| z-lab/Qwen3.8-27B-DFlash2 | Modelo borrador especulativo oficial | no disponible | no disponible | no disponible | Safetensors BF16/FP8 |

## Limitaciones y advertencias

- Dependencia crítica de runtime: el artefacto solo funciona en NInfer-all, un fork personal del motor; el NInfer upstream no lo soporta. Esto limita la portabilidad y ata el despliegue a un proyecto mantenido por un único autor que solicita patrocinio para costear las GPUs.
- Formato propietario: el contenedor `.ninfer` v3 no es convertible a GGUF ni a safetensors con las herramientas habituales, por lo que no se puede usar en vLLM, llama.cpp u Ollama.
- Ajuste sin censura: el tune HauhauCS Aggressive elimina filtros de rechazo; en producción implica riesgo de generar contenido inapropiado, legalmente problemático o dañino, y requiere controles propios de moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de tasas de alucinación para este ajuste ni para el modelo base.
- Idiomas soportados: no disponibles; no hay confirmación de cobertura multilingüe del ajuste.
- Contexto: el ejemplo de arranque fija 32.768 tokens; el máximo real del modelo base no está documentado en esta ficha.
- Licencia: Apache 2.0 en el artefacto, pero las licencias del ajuste HauhauCS y del borrador z-lab no se detallan; conviene verificarlas antes de uso comercial.
- Verificación limitada: las pruebas del autor se reducen a smoke tests greedy (coherencia de respuestas y descripción de una imagen) y a un único entorno de medición (RTX PRO 4500 Blackwell); no hay validación publicada en RTX 3090/4090/5090.
- Fecha de creación futura (2026-09-06) y actualización (2026-12-17) en los metadatos; el ecosistema Qwen3.8 y NInfer v3 son recientes y poco documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all
- Modelo base (ajuste sin censura GGUF): https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Modelo borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Fork del motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible (release 2026-12-17.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Motor NInfer original: https://github.com/Neroued/ninfer
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Contacto del autor para patrocinio: https://selit.ski/#contact
