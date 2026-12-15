# Xylolabs/Qwen3-ASR-1.7B-QC

## Resumen

Qwen3-ASR-1.7B-QC es una version cuantizada en binarios de contexto QNN del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El paquete combina un codificador de audio de 24 capas (ventana de 8 segundos, W8A16) con un decodificador Qwen3 de 28 capas (W8A16, KV en UINT8, longitud de contexto 512).

Su relevancia radica en que permite inferencia de ASR multilingue (ingles, coreano, chino, japones) en hardware movil y de borde con NPU Qualcomm, sin depender de GPU dedicada ni de servicios en la nube. El repositorio, de 4,2 GB, incluye los binarios QNN y un script de ejecucion (`run_qwen3_asr_qc.py`) sobre `onnxruntime-qnn`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas + decodificador Qwen3 de 28 capas (cuantizado para QNN) |
| Parametros totales | 1,7B (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (decodificador); ventana de audio de 8 s |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), KV cache en UINT8 |
| Idiomas soportados | Ingles, coreano, chino, japones, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon (via onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-ASR-1.7B original: un codificador de audio de 24 capas que procesa ventanas de 8 segundos y un decodificador autorregresivo basado en Qwen3 de 28 capas. Los pesos se han convertido a formato QNN con precision W8A16 y el cache KV se almacena en UINT8, reduciendo el tamano de los binarios a 371,8 MB para el codificador y 1,73 GB / 1,42 GB para el decodificador segun el modo de ejecucion (AR=1 / AR=64).

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion busca preservar la fidelidad numerica: el codificador alcanza una similitud coseno de 0,9962 frente a FP32, y el decodificador produce transcripciones exactas en clips de coreano e ingles.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en ingles, coreano, chino y japones.
- Transcripcion de audio en ventanas de 8 segundos con el codificador de 24 capas.
- Generacion de texto autorregresiva con el decodificador Qwen3 de 28 capas.
- Ejecucion en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Soporte de modo `burst` en la NPU para mayor rendimiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio adicional en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivos moviles con NPU Qualcomm: el modelo puede ejecutarse en hardware como QCS6490 DragonWing sin GPU dedicada, procesando audio en ventanas de 8 segundos con latencia de 204,2 ms por ventana en el codificador.
- Aplicaciones de dictado offline en coreano, chino, japones e ingles: al no requerir conexion a la nube, es adecuado para apps de notas de voz o accesibilidad en entornos sin conectividad.
- Subtitulado en tiempo real en dispositivos de borde: el decodificador genera 7,92 tokens por segundo en coreano y 7,83 en ingles, suficiente para transcripcion de voz conversacional en local.
- Asistentes de voz embebidos en IoT industrial: la ejecucion sobre Hexagon NPU permite integrar ASR en dispositivos con restricciones termicas y de consumo energetico.
- Procesamiento de reuniones en dispositivos locales: la ventana de 8 segundos y el contexto de 512 tokens del decodificador permiten transcribir fragmentos de audio secuenciales sin enviar datos a terceros.
- Pipelines de transcripcion en hardware Qualcomm para automocion o robotica: el formato QNN y el soporte de `onnxruntime-qnn` facilitan el despliegue en plataformas con SoC Qualcomm.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de audio (8 s) | QCS6490 DragonWing | W8A16 | 371,8 MB | 204,2 ms | 0,9962 cos vs FP32 |
| Decodificador (AR=1 / AR=64) | QCS6490 DragonWing | W8A16 + UINT8 KV | 1,73 GB / 1,42 GB | 7,92 tokens/s (KO) / 7,83 (EN) | Exacto en clips KO y EN |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- VRAM/RAM estimada: los binarios ocupan 371,8 MB (codificador) y 1,73 GB / 1,42 GB (decodificador), por lo que se requiere al menos ~2,5 GB de memoria disponible en el dispositivo.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100: el formato QNN es especifico de Qualcomm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qwen3_asr_qc.py` incluido en el repositorio.
- Latencia y throughput: 204,2 ms por ventana de 8 s en el codificador; 7,92 tokens/s (KO) y 7,83 tokens/s (EN) en el decodificador sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-QC | 1,7B | 512 tokens (decodificador), 8 s audio | NPU Qualcomm Hexagon | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B | No disponible en la informacion | GPU/CPU generica | Apache-2.0 | Hugging Face (Qwen) |
| Whisper (variantes) | No disponible en la informacion | No disponible | GPU/CPU generica | No disponible en la informacion | No disponible en la informacion |

La comparativa con otras alternativas de ASR en NPU Qualcomm no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto del decodificador limitado a 512 tokens, lo que restringe la longitud de transcripciones continuas sin segmentacion.
- Ventana de audio fija de 8 segundos en el codificador; audios mas largos requieren troceado.
- Solo cubre ingles, coreano, chino y japones; no se documentan otros idiomas.
- Riesgo de alucinacion y errores de transcripcion inherente a modelos ASR, especialmente en audio con ruido o acentos no representados.
- Dependencia estricta de hardware Qualcomm Hexagon; no es ejecutable en GPU consumer ni en servidores x86 sin NPU Qualcomm.
- Proyecto comunitario independiente: no afiliado ni respaldado por Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card del repositorio)
