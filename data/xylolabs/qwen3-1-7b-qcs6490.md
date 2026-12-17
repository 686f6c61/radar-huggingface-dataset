# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

Qwen3-1.7B-QCS6490 es una distribucion cuantizada del modelo Qwen/Qwen3-1.7B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon (HTP v68) de la plataforma Qualcomm QCS6490 DragonWing. El repositorio publica binarios de contexto QNN (Qualcomm Neural Network) que se cargan mediante el execution provider `onnxruntime-qnn`, lo que permite inferencia de un LLM de 1.700 millones de parametros directamente en el acelerador neuronal integrado, sin GPU dedicada.

La cuantizacion emplea pesos W4A16 (pesos de 4 bits, activaciones de 16 bits), cabecera LM en 8 bits y cache KV en UINT8 con una longitud de contexto de 1.024 tokens. El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3 con soporte de modo razonamiento (etiquetas think) y capacidades multilingues en ingles, chino, coreano y japones. La licencia es Apache-2.0, heredada del modelo original.

Su relevancia reside en el nicho: es una de las pocas distribuciones publicas que empaqueta Qwen3 en formato QNN listo para el HTP de Qualcomm, orientada a dispositivos IoT, robots, camaras inteligentes y equipos industriales con QCS6490. Con un unico binario de 769 MB (AR=64) o 1.076 MB (AR=1) y un RSS de 210 MB, permite desplegar un asistente conversacional local en hardware de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B), empaquetado como binarios de contexto QNN |
| Parametros totales | 1.700 millones (modelo base); cuantizados a W4A16 en los binarios publicados |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, cabecera LM en 8 bits, cache KV en UINT8 |
| Idiomas soportados | Ingles, chino, coreano, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (`.bin` / QNN context) para `onnxruntime-qnn`; tamano del repo 2,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-1.7B, un transformer denso de la familia Qwen3 desarrollado por Alibaba Qwen. Qwen3 introduce un modo de razonamiento explicito (etiquetas think) que el modelo puede activar o desactivar, y fue entrenado con un pipeline que incluye preentrenamiento a gran escala seguido de etapas de post-entrenamiento con refuerzo y preferencias; los detalles exactos de tokens y composicion del dataset no estan disponibles en la informacion proporcionada.

Sobre ese modelo base, Xylolabs aplica una cuantizacion especifica para el Hexagon Tensor Processor (HTP v68) de Qualcomm. Los pesos se almacenan en W4A16, la cabecera de proyeccion al vocabulario en 8 bits y la cache KV en UINT8, lo que reduce el footprint a 769 MB (binario AR=64) o 1.076 MB (binario AR=1). El paquete se distribuye como binarios de contexto QNN que se ejecutan a traves del execution provider QNN de ONNX Runtime, con un script de inferencia (`run_qnn_llm.py`) incluido en el repositorio. La innovacion principal no es algorítmica sino de despliegue: llevar un LLM de 1.7B a la NPU integrada de un SoC de gama baja-media con consumo y memoria muy contenidos.

## Capacidades

- Generacion de texto conversacional en ingles, chino, coreano y japones.
- Razonamiento en modo think (etiquetas think), activable o desactivable segun el prompt.
- Generacion de codigo y resolucion de problemas matematicos basicos, heredados de Qwen3-1.7B.
- Soporte de conversaciones multi-turno dentro de la ventana de 1.024 tokens.
- Ejecucion local en NPU Hexagon sin necesidad de GPU ni conexion a red.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni capacidades de audio.

## Casos de uso

- Asistente conversacional en dispositivos IoT: el modelo corre en la NPU del QCS6490 con 210 MB de RSS, lo que permite integrar un chatbot local en paneles de control, electrodomesticos o terminales industriales sin depender de la nube.
- Robots y drones con QCS6490: la inferencia a 6,99 tokens/s en generacion y 186,50 tokens/s en prefill (`pp128`) permite respuestas en tiempo casi real para comandos de voz transcritos y planificacion de tareas sencillas.
- Camaras inteligentes y edge vision: combinado con un pipeline de vision en el mismo SoC, el modelo puede generar descripciones textuales o resumenes de eventos detectados localmente.
- Automatizacion industrial y mantenimiento: con 1.024 tokens de contexto, puede procesar logs cortos, alertas y manuales resumidos para dar recomendaciones operativas en planta.
- Prototipado de asistentes multilingues en mercados asiaticos: el soporte de chino, coreano y japones lo hace adecuado para terminales de atencion al cliente en esos idiomas.
- Educacion y kioscos interactivos: el bajo consumo (57,7 °C medidos en carga) y la ausencia de GPU permiten desplegar terminales de bajo coste con generacion de texto en local.
- Evaluacion de cuantizacion QNN: util como referencia para ingenieros que quieran medir el impacto de W4A16 y cache KV UINT8 en calidad y latencia antes de portar modelos mayores.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.076,3 MB / 769,0 MB | 186,50 | 6,99 | 210 MB / 57,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (plataforma DragonWing). No esta pensado para GPU ni CPU generica.
- Memoria: RSS medido de 210 MB durante la inferencia; el binario ocupa 769 MB (AR=64) o 1.076,3 MB (AR=1) en almacenamiento.
- No cabe en GPU consumer porque el formato es QNN, no safetensors ni GGUF; para RTX 4090 u otras GPU habria que usar el modelo base Qwen3-1.7B en otro formato.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 186,50 tokens/s en prefill (`pp128`) y 6,99 tokens/s en generacion (`tg32`) en modo burst.
- Temperatura medida en carga: 57,7 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QCS6490 | 1,7B (W4A16) | 1.024 | QNN / Hexagon HTP v68 | Apache-2.0 | Hugging Face (170 descargas) |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 (segun model card original) | safetensors / GPU o CPU | Apache-2.0 | Hugging Face |
| Qwen3-1.7B en GGUF (comunidad) | 1,7B cuantizado | variable | GGUF / llama.cpp | Apache-2.0 | Hugging Face |

La comparativa con otras distribuciones QNN para QCS6490 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto esta limitada a 1.024 tokens, muy por debajo del contexto nativo de Qwen3-1.7B; no es adecuado para documentos largos ni conversaciones extensas.
- La cuantizacion W4A16 con cache KV en UINT8 puede degradar la calidad respecto al modelo base en tareas de razonamiento y matematicas; no se han publicado evaluaciones de calidad.
- El throughput de generacion (6,99 tokens/s) es bajo para aplicaciones interactivas exigentes.
- El modelo esta atado al hardware QCS6490 / HTP v68; no es portable a otras NPU o GPU sin reconversion.
- Riesgo de alucinacion inherente a un modelo de 1,7B, agravado por la cuantizacion.
- Sesgos heredados del dataset de Qwen3; no se documentan analisis de sesgo en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto Tensix BFP GPTQ (logo y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
