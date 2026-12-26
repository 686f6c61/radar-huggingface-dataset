# Xylolabs/MiniCPM5-2B-QCS6490

## Resumen

MiniCPM5-2B-QCS6490 es una cuantizacion y empaquetado en formato ONNX Runtime QNN del modelo base openbmb/MiniCPM5-2B, publicada por Xylolabs para ejecutarse en la NPU Hexagon de los SoC Qualcomm QCS6490 (HTP v68). No es un modelo entrenado desde cero: es una distribucion de binarios de contexto QNN con pesos en W4A16, cabeza LM en 8 bits y cache KV en 8 bits, pensada para inferencia local de texto en dispositivos embebidos y de borde.

El problema que resuelve es la brecha entre el modelo original (publicado en pesos estandar para GPU/servidor) y el despliegue real sobre hardware Qualcomm. El repositorio proporciona los binarios QNN precompilados y un script de arranque (`run_qnn_llm.py`) para ONNX Runtime con el proveedor QNN, de modo que un desarrollador puede ejecutar generacion de texto sin pasar por la cadena de conversion y compilacion.

Es relevante porque permite desplegar un LLM de 2B parametros en hardware de bajo consumo (el autor reporta 181 MB de RSS y 58,3 °C en modo burst), un escenario cada vez mas demandado en edge computing, robtica ligera y dispositivos industriales con SoC ARM + NPU Hexagon. Su licencia Apache-2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base openbmb/MiniCPM5-2B); empaquetado ONNX Runtime QNN para NPU Qualcomm Hexagon HTP v68 |
| Parametros totales | 2B (segun nombre del modelo base; el numero exacto no se detalla en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en la cuantizacion; el contexto nativo del modelo base no se detalla) |
| Tipos de cuantizacion | W4A16 en pesos, cabeza LM en 8 bits (W8), cache KV en UINT8 |
| Idiomas soportados | ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN); repo de 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer de openbmb/MiniCPM5-2B, con 2B parametros. Xylolabs no describe el entrenamiento del modelo base en esta model card: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF/DPO. La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion y compilacion para NPU: pesos en W4A16 (pesos de 4 bits con activaciones de 16 bits), cabeza de salida en 8 bits y cache KV en UINT8, lo que reduce drasticamente la huella de memoria.

El empaquetado produce dos variantes de binario segun el factor de atencion: `AR=1` (1,288.2 MB) y `AR=64` (1,025.2 MB). El autor enlaza el repositorio XylolabsInc/tensix-bfp-gptq, lo que sugiere el uso de tecnicas de cuantizacion BFP/GPTQ en el proceso, aunque la model card no entra en el detalle metodologico.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Ejecucion en NPU Qualcomm Hexagon (HTP v68) mediante ONNX Runtime con el proveedor QNN.
- Inferencia local con contexto fijo de 1024 tokens.
- Compatible con el pipeline `text-generation` de Hugging Face (tags declarados).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades de vision o audio: no disponibles (modelo de texto).
- Modo thinking: no disponible.

## Casos de uso

- **Asistentes locales en dispositivos de borde**: generacion de respuestas y resumenes en dispositivos con SoC QCS6490 (kioscos, terminales industriales) aprovechando la NPU sin depender de la nube.
- **Procesamiento de texto en camaras y equipos IoT**: transcripcion de comandos, extraccion de campos o clasificacion de mensajes cortos con contexto de hasta 1024 tokens y bajo consumo (181 MB de RSS reportados).
- **Robots y vehiculos autonoms ligeros**: interpretacion de instrucciones de lenguaje natural en sistemas con presupuesto termico y electrico restringido, donde la ejecucion en CPU/GPU no es viable.
- **Prototipado rapido de aplicaciones QNN**: el script `run_qnn_llm.py` permite validar el modelo en un solo comando antes de integrarlo en un producto, evitando la cadena completa de compilacion QNN.
- **Aplicaciones multilingues en ingles, chino y coreano**: atencion al cliente o documentacion tecnica en mercados asiaticos y anglofonos, siempre que el contexto de 1024 tokens sea suficiente.
- **Despliegue en entornos sin conectividad**: escenarios offline (campo, mineria, aviacion ligera) donde se requiere inferencia local fiable con licencia permisiva.
- **Benchmarking de NPUs Qualcomm**: el repositorio XylolabsInc/npu-benchmarks y el BENCHMARKS.md permiten comparar rendimiento entre precisiones y modos (`AR=1` vs `AR=64`).

## Benchmarks y rendimiento

Datos publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1,288.2 MB / 1,025.2 MB | 287.00 | 10.54 | 181 MB / 58.3 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son los de inferencia en el hardware indicado: 287 tokens/s de prefill (`pp128`) y 10,54 tokens/s de generacion (`tg32`).

## Requisitos de hardware

- **VRAM/hardware objetivo**: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No requiere GPU dedicada.
- **Huella de memoria**: 1,288.2 MB (AR=1) o 1,025.2 MB (AR=64) de binario; 181 MB de RSS en ejecucion.
- **Consumo termico**: 58,3 °C medidos en modo burst, lo que indica un perfil compatible con dispositivos embebidos.
- **GPU recomendadas**: no aplica; el despliegue es exclusivamente sobre la NPU de Qualcomm. No cabe en GPU consumer porque el formato es QNN, no safetensors/GGUF.
- **Opciones de despliegue**: ONNX Runtime con `onnxruntime-qnn`; instalacion de `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 287 tokens/s en prefill y 10,54 tokens/s en generacion segun los datos del autor.
- **Plataforma**: requiere SoC Qualcomm compatibles con HTP v68; no es portable a x86/ARM sin NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | NPU Qualcomm | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QCS6490 | 2B | 1024 (cuantizado) | QNN | Si (HTP v68) | Apache-2.0 | 284 descargas |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | No | Apache-2.0 | Modelo base en HF |
| Otros modelos 2B para NPU (p. ej. cuantizaciones QNN de Qwen/Llama) | no disponible | no disponible | QNN | no disponible | variable | no disponible |

La comparativa se limita al modelo base y a la propia distribucion QNN, ya que no se han encontrado en la informacion proporcionada datos de modelos alternativos cuantizados para HTP v68. El modelo base comparte licencia Apache-2.0 y parametros (2B); la diferencia principal es que esta version ofrece binarios QNN ejecutables en la NPU, algo que el modelo base no incluye.

## Limitaciones y advertencias

- **Contexto reducido**: la cuantizacion fija `ctx_len=1024`, muy inferior al contexto habitual de modelos de 2B (no disponible el nativo del base). Ideal para prompts cortos, no para documentos largos.
- **Dependencia de hardware**: solo funciona en NPU Qualcomm Hexagon HTP v68; no es ejecutable en CPU, GPU o Apple Silicon sin un pipeline de conversion.
- **Cuantizacion agresiva**: W4A16 con cache KV en 8 bits puede degradar la calidad respecto al modelo original; no se detalla la perdida de precision.
- **Idiomas limitados**: solo ingles, chino y coreano; no se documenta soporte de castellano.
- **Riesgo de alucinacion**: no se publican evaluaciones de robustez ni tasas de error; al ser un modelo de 2B cuantizado, la generacion de hechos puede ser inexacta.
- **Tool calling no documentado**: no se aclara si el modelo soporta function calling ni agentes, por lo que no se debe asumir.
- **Licencia**: Apache-2.0 heredada, pero existe un archivo NOTICE que conviene revisar antes de uso comercial.
- **Sin soporte del autor original**: es un proyecto comunitario de Xylolabs, no afiliado a Qualcomm; no hay garantias de mantenimiento ni de compatibilidad futura.
- **Fecha de actualizacion reciente**: el repositorio se creo el 14-12-2026 y se actualizo el 24-12-2026, con solo 284 descargas y 0 likes; el ecosistema y el soporte de la comunidad son incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- NOTICE y LICENSE (dentro del repositorio de Hugging Face)
