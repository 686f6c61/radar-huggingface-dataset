# Renesas/SmolVLM2-2.2B-Instruct-GGUF

## Resumen

Renesas/SmolVLM2-2.2B-Instruct-GGUF es un repositorio de referencia publicado por Renesas Electronics que documenta la ejecución del modelo de visión-lenguaje SmolVLM2-2.2B-Instruct (de Hugging Face) sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit, un fork de llama.cpp con backend de NPU. El repositorio no contiene pesos: enlaza el GGUF FP16 publicado por ggml-org en un commit concreto y el mmproj del codificador visual, ambos verificados por SHA-256.

SmolVLM2-2.2B-Instruct es un modelo image-text-to-text de 2.200 millones de parámetros, licencia Apache 2.0, orientado a inferencia en dispositivos con recursos limitados. Su relevancia aquí es de integración: Renesas publica cifras medidas de decodificación (11,0 tok/s en FP16 y 12,9 tok/s en W8A8 con un prompt de 512 tokens) y de divergencia KL frente a CPU en F32, lo que permite evaluar el impacto de la cuantización en un entorno embebido de automoción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolVLM2-2.2B-Instruct; codificador visual separado en mmproj) |
| Parámetros totales | 2,2 B (según nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK (límite máximo del modelo base no disponible) |
| Tipos de cuantización | FP16 (GGUF f16) y W8A8 (cuantización en carga mediante `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16) + mmproj GGUF F16 para el codificador visual |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura ni del proceso de entrenamiento en la información disponible. El modelo base es HuggingFaceTB/SmolVLM2-2.2B-Instruct, un VLM de 2,2 B de parámetros con un codificador visual separado que en llama.cpp se distribuye como archivo `mmproj`. El repositorio de Renesas no aporta datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO).

La innovación técnica relevante de este repositorio no está en el modelo sino en el despliegue: NPX_Toolkit ejecuta llama.cpp sobre la NPU NPX6 (12 núcleos a 1066 MHz, un solo batch) del R-Car X5H, con soporte de `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y `llama-mtmd-cli` para entrada multimodal. La cuantización W8A8 se aplica en tiempo de carga del GGUF FP16, con exclusión selectiva de capas (`NPX_W8A8_EXCLUDE=ffn_down,ffn_gate`).

## Capacidades

- Generación de texto e inferencia image-text-to-text (descripción de imágenes, respuesta a preguntas sobre imágenes).
- Entrada multimodal: imágenes procesadas por el codificador visual (mmproj) junto con prompts de texto.
- Ejecución en NPU embebida mediante llama.cpp con backend NPX.
- Servidor local con API compatible con OpenAI (`llama-server`).
- Medición de rendimiento y precisión integrada (`llama-bench`, `llama-perplexity --kl-divergence`).
- Soporte de cuantización W8A8 en carga para reducir el coste de memoria y aumentar el throughput.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking ni otros idiomas distintos del inglés.

## Casos de uso

- Asistente visual en cabina o salpicadero: el modelo puede describir imágenes capturadas por cámaras del vehículo en el propio SoC R-Car X5H, sin depender de la nube, gracias a la ejecución en NPU con 11-13 tok/s de decodificación.
- Inspección visual en línea de producción: integrar `llama-mtmd-cli` en un pipeline que analice fotos de piezas y genere descripciones o alertas, aprovechando que el modelo cabe en la NPU del SoC y no requiere GPU dedicada.
- Documentación automática de imágenes en sistemas embebidos: generar pies de foto o descripciones para archivos de imagen en dispositivos con recursos limitados usando el GGUF FP16 y el mmproj F16.
- Prototipado de aplicaciones VLM en automoción: usar `llama-server` con API compatible con OpenAI para desarrollar y validar servicios de visión-lenguaje sobre el R-Car X5H antes de portarlos a producción.
- Evaluación de cuantización en hardware embebido: comparar FP16 frente a W8A8 con `llama-perplexity --kl-divergence` (0,00015 frente a 0,02 de divergencia KL) para decidir el compromiso precisión/rendimiento en un despliegue concreto.
- Benchmarking de NPU para selección de hardware: emplear las cifras publicadas (prefill 844 tok/s en FP16, 794 tok/s en W8A8; decodificación 11,0 y 12,9 tok/s) como referencia para comparar el R-Car X5H con otras plataformas en el Renesas AI Dashboard.
- Clasificación o descripción de imágenes en dispositivos de borde con presupuesto de memoria ajustado: el modelo de 2,2 B en FP16 o W8A8 se ajusta a los 18 GB de memoria NPU configurados en los ejemplos (`NPX_MEMORY_MB=18432`).

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench` (pp512 y tg64):

| SDK | Precisión | Decodificación (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 11,0 | 844 | 0,00015 | 99,3 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 12,9 | 794 | 0,02 | 94,2 % |

Con 2048 tokens ya en caché: FP16 prefill 415 tok/s y decodificación 4,06 tok/s; W8A8 prefill 401 tok/s y decodificación 4,29 tok/s. La precisión se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 × 256 tokens).

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria NPU: los ejemplos del SDK configuran `NPX_MEMORY_MB=18432` (18 GB) para el modelo FP16 con contexto de 4096 tokens.
- Hardware objetivo: Renesas R-Car X5H con NPU NPX6 (12 núcleos, 1066 MHz), xOS v4.32 y driver NPU cargado.
- GPU de consumo: no disponible; el despliegue documentado es exclusivamente sobre NPU NPX6.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), con `start-llama-cli.sh`, `start-llama-server.sh`, `start-llama-bench.sh` y `start-llama-mtmd-cli.sh`; también es posible usar los GGUF con llama.cpp estándar en otras plataformas, aunque no se documentan cifras.
- Latencia y throughput: 11,0 tok/s (FP16) y 12,9 tok/s (W8A8) en decodificación; 844 y 794 tok/s en prefill de 512 tokens; con caché de 2048 tokens la decodificación cae a 4,06-4,29 tok/s.
- El SDK se distribuye a través del portal seguro de Renesas (requiere login myRenesas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM2-2.2B-Instruct (Renesas GGUF) | 2,2 B | 4096 en ejemplos del SDK | Apache 2.0 | GGUF FP16 + mmproj en ggml-org; SDK NPX_Toolkit bajo portal Renesas |
| SmolVLM2-2.2B-Instruct (HuggingFaceTB) | 2,2 B | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Otros VLM de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de archivos alojados en ggml-org/SmolVLM2-2.2B-Instruct-GGUF en un commit concreto (`1bc3c9f`); si esos archivos cambian o desaparecen, la reproducibilidad se ve afectada.
- El SDK NPX_Toolkit se obtiene mediante portal seguro con login y está probado solo en R-Car X5H con xOS v4.32; no hay garantía de funcionamiento en otras versiones.
- La cuantización W8A8 reduce la fidelidad: divergencia KL de 0,02 frente a 0,00015 en FP16 y coincidencia del token top del 94,2 % frente al 99,3 %.
- El rendimiento cae notablemente con caché larga: de 11,0 a 4,06 tok/s en decodificación con 2048 tokens en caché.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación inherente a modelos de 2,2 B; no hay evaluación de calidad publicada en este repositorio.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el SDK NPX_Toolkit tiene sus propias condiciones de distribución a través de Renesas.
- Los ejemplos de ejecución requieren root en la placa y excluyen capas concretas de la cuantización (`ffn_down,ffn_gate`), lo que condiciona el rendimiento medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/SmolVLM2-2.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- GGUF FP16 (ggml-org, commit 1bc3c9f): https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF/blob/1bc3c9f74ceafd4c8d4411cc9cf188bba3798f91/SmolVLM2-2.2B-Instruct-f16.gguf
- mmproj F16 (ggml-org, commit 1bc3c9f): https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF/blob/1bc3c9f74ceafd4c8d4411cc9cf188bba3798f91/mmproj-SmolVLM2-2.2B-Instruct-f16.gguf
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
