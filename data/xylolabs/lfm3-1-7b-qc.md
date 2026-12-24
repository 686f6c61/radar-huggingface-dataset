# Xylolabs/LFM3-1.7B-QC

## Resumen

LFM3-1.7B-QC es una conversión cuantizada del modelo LiquidAI/LFM3-1.7B, preparada por el proyecto comunitario Xylolabs, con el objetivo de ejecutarlo sobre la NPU Hexagon de Qualcomm (Dragonwing) mediante binarios de contexto QNN y ONNX Runtime con el ejecutor `onnxruntime-qnn`. El modelo base es un transformer de 1.700 millones de parámetros con soporte multilingüe (inglés, coreano, chino y japonés).

La versión QC no cambia la arquitectura, sino el formato de despliegue: los pesos se cuantizan en W4A16, con puertas de atención, LM head y caché KV en 8 bits, y se exportan a binarios de contexto para el acelerador Hexagon HTP v68. En la configuración publicada, la longitud de contexto está fijada en 1024 tokens.

Es relevante para desarrolladores que quieran ejecutar generación de texto de un modelo de ~1,7B en hardware de borde (edge PC, kits Dragonwing, dispositivos con Snapdragon) sin depender de GPUs dedicadas. La licencia heredada es LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B), exportado a ONNX Runtime y compilado a binarios QNN para Hexagon NPU |
| Parámetros totales | ~1.700 millones (según el nombre y el modelo base; no se detalla variante MoE) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1024 tokens (configuración del binario QC incluida en el repo) |
| Tipos de cuantización | W4A16 para pesos; UINT8 para caché KV; W8 para LM head y puertas de atención |
| Idiomas soportados | Inglés, coreano, chino y japonés |
| Licencia | lfm1.0 (LFM Open License v1.0), heredada del modelo base |
| Formato de pesos | Binarios de contexto QNN + ONNX (repositorio con `library_name: onnxruntime`, tamaño 2,3 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el entrenamiento del modelo base; los datos corresponden al modelo original LiquidAI/LFM3-1.7B. Lo que sí se detalla es el proceso de cuantización y empaquetado realizado por Xylolabs: los pesos se convierten a W4A16 con cuantización en 8 bits de las puertas de atención, la LM head y la caché KV, fijando `ctx_len=1024`, y se compilan como binarios de contexto QNN listos para ejecutarse con `onnxruntime-qnn` en el HTP v68 de Qualcomm.

La inferencia se realiza en modo `burst` sobre Hexagon, lo que permite aprovechar la NPU integrada en el SoC. El repositorio incluye un script de ejecución (`run_lfm3_qc.py`) y requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.

## Capacidades

- Generación de texto en inglés, coreano, chino y japonés.
- Ejecución local en NPU Qualcomm Hexagon (HTP v68) sin GPU dedicada.
- Inferencia mediante binarios QNN de contexto fijo (1024 tokens), orientada a entornos de borde.
- Compatibilidad con el ecosistema ONNX Runtime y, por extensión, con aplicaciones .NET y Python mediante sus bindings.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el tamaño reducido (1,7B, cuantizado a W4A16) permite generar respuestas en un teléfono o kit Dragonwing sin enviar datos a la nube, manteniendo conversaciones de hasta 1024 tokens por turno o sesión.
- Procesamiento de texto en edge PCs con Snapdragon: la ejecución sobre Hexagon libera a la CPU y reduce el consumo, adecuado para corrección ortográfica, resúmenes cortos y extracción de información estructurada.
- Pipelines de traducción en dispositivos multilingües: el soporte de inglés, coreano, chino y japonés (aunque no se garantiza la calidad en todos los pares) permite integrar servicios de traducción local en aplicaciones orientadas a mercados asiáticos.
- Prototipado de aplicaciones de IA en móvil con ONNX Runtime: los binarios QNN permiten validar modelos con `ctx_len=1024` sobre el NPU, con un script de referencia y benchmark reproducible (`pp128` 227,44 tok/s, `tg32` 10,51 tok/s en QCS6490).
- Clasificación y enriquecimiento de contenido en tiempo real en entornos industriales o de automoción con SoC Qualcomm, donde no hay GPU y la latencia de red no es aceptable.
- Evaluación comparativa de cuantización y NPU: el repositorio `XylolabsInc/npu-benchmarks` permite medir throughput y memoria en hardware de referencia, útil para selección de modelos y configuraciones.

## Benchmarks y rendimiento

Datos publicados para QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`, W4A16 + UINT8 KV + W8 head):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tok/s) | tg32 (tok/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.005,6 MB / 747,6 MB | 227,44 | 10,51 | 244 MB / 59,0 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta versión cuantizada.

## Requisitos de hardware

- VRAM/uso de memoria: el binario QNN ocupa 1.005,6 MB (AR=1) o 747,6 MB (AR=64); el proceso consume 244 MB de RSS en el hardware de referencia. No se especifica VRAM porque el modelo se ejecuta en NPU y memoria compartida del SoC.
- Hardware recomendado: plataformas con Qualcomm Dragonwing/Hexagon HTP v68, evaluado en QCS6490 DragonWing.
- No apto para GPU NVIDIA/AMD en su forma actual; los binarios QNN son específicos de Hexagon. En el hardware evaluado la temperatura alcanza 59,0 °C.
- Despliegue: `onnxruntime` y `onnxruntime-qnn` en Python; el repositorio incluye `run_lfm3_qc.py`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 227,44 tokens/s en prefill (`pp128`) y 10,51 tokens/s en generación (`tg32`) para `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Distribución | Licencia | Notas |
|---|---:|---|---|---|---|
| LFM3-1.7B-QC | ~1,7B | 1024 tokens en el binario QC | Binarios QNN para Hexagon + ONNX | lfm1.0 | Cuantización W4A16 optimizada para NPU Qualcomm |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | no disponible en la información proporcionada | Pesos originales | lfm1.0 | Modelo de referencia, ejecutable en GPU o CPU |
| Qwen2.5-1.5B | ~1,5B | 32.768 tokens (modelo típico de la familia) | ONNX/GGUF/safetensors disponibles | Apache 2.0 (según la familia) | No disponible en versión específica para Hexagon en la información proporcionada |
| Gemma 2 2B | ~2,0B | 8192 tokens | GGUF/ONNX | Términos de la familia Gemma | No ofrecida como binario QNN en la información disponible |

La comparativa con otras alternativas de borde depende de que exista una conversión QNN equivalente; en la información proporcionada no se detallan otros modelos con empaquetado similar.

## Limitaciones y advertencias

- El contexto está limitado a 1024 tokens en esta configuración; no es adecuado para documentos largos ni conversaciones extensas en un único turno.
- La cuantización W4A16 puede degradar la calidad de generación respecto al modelo original en tareas de razonamiento o código.
- La model card no documenta datos de sesgo ni evaluación de alucinación; conviene medir calidad en el dominio de despliegue.
- Los binarios dependen de la NPU Hexagon HTP v68 y de `onnxruntime-qnn`; no son portables a otras plataformas sin reconversión.
- La licencia LFM Open License v1.0 puede imponer obligaciones y restricciones para uso comercial; revisar `LICENSE` y `NOTICE` antes de producción.
- El proyecto es comunitario y no está afiliado ni respaldado por Qualcomm; las marcas (Qualcomm, Hexagon, Dragonwing) son de su propietario.
- La conversión se congeló sobre un commit concreto del modelo base (`f382538cba9c99c6706a608e91c567c7b530b751`); cambios en el modelo base no estarán reflejados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
