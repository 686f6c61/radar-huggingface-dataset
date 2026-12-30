# Xylolabs/MiniCPM5-1B-Mobilint-ARIES

## Resumen
MiniCPM5-1B-Mobilint-ARIES es un paquete cuantizado (`.mxqpack`) del modelo openbmb/MiniCPM5-1B, distribuido por Xylolabs para su ejecucion en aceleradores NPU Mobilint ARIES (MLA100). Se trata de un empaquetado de inferencia, no de un modelo entrenado desde cero: los pesos originales se cuantizan a W8A16 y se compilan con `mblt-open-compiler` para funcionar sobre `mblt-open-runtime` y `aries-open-driver`.

El modelo base, MiniCPM5-1B, es un Transformer denso de 1.000 millones de parametros disenado para despliegue local y en dispositivo, con capacidades destacadas en uso de herramientas (tool calling), generacion de codigo y razonamiento dificil dentro de la clase de 1B. Integra un modo de razonamiento hibrido activable en la plantilla de chat mediante `enable_thinking`, ademas de soporte multilingue (ingles, chino y otros).

Su relevancia actual radica en que valida un flujo de cuantizacion y compilacion para hardware de inferencia no-GPU (NPU MLA100), con metricas publicadas de fidelidad frente a FP32 (KL 0,0029 en WikiText-2 y 0,0044 en prompts de chat EN+KO) y un rendimiento de 51,94 tok/s con un TTFT de 79 ms en el MLA100. Es un ejemplo concreto de portabilidad de un LLM de 1B a hardware especializado mediante un formato propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base); cuantizado a W8A16 (Global8) en paquete `.mxqpack` |
| Parametros totales | 1B (modelo base MiniCPM5-1B); peso del paquete 1,31 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (formato propietario `.mxqpack`, variante Global8) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | xylolabs-proprietary-1.0 (paquete compilado); Apache 2.0 (modelo base) |
| Formato de pesos | `.mxqpack` (binario compilado para NPU MLA100); no safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo empaquetado corresponde a un Transformer denso de alrededor de 1.000 millones de parametros (MiniCPM5-1B), cuantizado a 8 bits en pesos y 16 bits en activaciones y salidas (W8A16). El paquete `.mxqpack` es un artefacto compilado especificamente para la NPU Mobilint MLA100, no un checkpoint estandar de PyTorch/Hugging Face.

El modelo base fue post-entrenado con RL y OPD, segun la documentacion de MiniCPM, y dispone de un checkpoint SFT previo al refinamiento. La plantilla de chat incluye etiquetas think activables mediante `enable_thinking` para alternar entre modo asistente rapido y modo razonador. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO.

## Capacidades
- Generacion de texto en ingles, chino y multilingue.
- Razonamiento hibrido: modo rapido y modo deliberado mediante etiquetas think activables.
- Tool calling y function calling, con el modelo base destacado en uso de herramientas tipo agente.
- Generacion de codigo y resolucion de problemas matematicos (segun la documentacion del modelo base).
- Capacidad de despliegue en hardware NPU MLA100 mediante `aries-rt`.
- Tokenizacion multilingue, con correccion desde `aries-rt` v0.1.5 para tailandes, hindi y similares.
- No se documentan capacidades de vision, audio o multimodalidad.

## Casos de uso
- Asistente conversacional local en dispositivo: el paquete permite ejecutar el chat con `aries-rt` y una ventana suficiente para dialogos multi-turno, sin depender de GPU.
- Automatizacion de agentes con tool calling: el modelo base destaca en uso de herramientas, lo que permite orquestar llamadas a funciones desde una aplikacion de escritorio o embebida.
- Generacion y revision de codigo en entornos con restricciones de hardware: al ejecutarse en NPU, es viable integrarlo en estaciones de trabajo sin tarjeta grafica dedicada.
- Razonamiento asistido en modo hibrido: activar `enable_thinking` para consultas complejas y desactivarlo para respuestas rapidas, manteniendo un unico checkpoint.
- Evaluacion de fidelidad de cuantizacion: sirve como referencia reproducible de la degradacion de un modelo de 1B al pasar de FP32 a W8A16, con metricas KL publicadas.
- Prototipado en flujos de CI para validacion de despliegue en NPU: la guia de arranque permite automatizar la ejecucion con `aries-rt pack-llm` y verificar latencia y throughput.

## Benchmarks y rendimiento
Metricas publicadas para el paquete W8A16 (Global8), medidas en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1, decodificacion greedy, prefill batcheado M=64 sobre 8 nucleos), evaluadas frente a FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Tamano del paquete | 1,31 GB |
| DRAM en NPU | 857 MiB |
| WikiText-2 (256 tokens) | KL 0,0029 (94,53 % top-1) |
| Chat EN+KO | KL 0,0044 (96,09 % top-1) |
| Throughput en MLA100 | 51,94 tok/s |
| TTFT a 128 tokens | 79 ms |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Mobilint ARIES (MLA100), con `aries-open-driver` y `aries-rt` v0.1.5 o superior sobre `/dev/aries0`.
- Memoria del dispositivo: 857 MiB de DRAM de la NPU para el paquete W8A16 (Global8); el archivo pesa 1,31 GB en disco.
- GPU consumer: no aplica de forma nativa, ya que el `.mxqpack` esta compilado para NPU MLA100 y no es compatible con GPU via vLLM, llama.cpp o TGI.
- Opciones de despliegue: `aries-rt pack-llm` y `aries-open-suite`; para entornos GPU se remitira al modelo base `openbmb/MiniCPM5-1B` en safetensors.
- Latencia y throughput: 51,94 tok/s y TTFT de 79 ms a 128 tokens en MLA100, segun la medicion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-Mobilint-ARIES | 1B (W8A16) | no disponible | `.mxqpack` (NPU MLA100) | xylolabs-proprietary-1.0 | Hugging Face, 0 descargas |
| openbmb/MiniCPM5-1B | 1B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, ModelScope |
| openbmb/MiniCPM5-1B-SFT | 1B | no disponible | safetensors BF16 | no disponible | Hugging Face, ModelScope |

La comparativa de rendimiento frente a modelos de otros proveedores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El paquete esta ligado al hardware: solo funciona en NPU Mobilint MLA100 con el driver y el runtime especificos; no es portable a otros aceleradores.
- Licencia propietaria xylolabs-proprietary-1.0 para los archivos compilados y textos; el modelo base mantiene Apache 2.0. El uso comercial del paquete requiere revisar los terminos de Xylolabs.
- Proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc.; ARIES y Mobilint son marcas de Mobilint.
- Requiere `aries-rt` v0.1.5 o superior; versiones anteriores tokenizan incorrectamente tailandes, hindi y similares.
- La cuantizacion W8A16 introduce una degradacion acotada pero no nula (KL 0,0029-0,0044), mayor en dominios fuera de los evaluados.
- Los datos de rendimiento se obtuvieron con decodificacion greedy y configuracion concreta; pueden variar segun carga y sistema.
- Se desconocen la longitud de contexto, detalles de entrenamiento y sesgos del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 1B, agravado en tareas de razonamiento complejo sin modo think activado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Mobilint-ARIES
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-1b-mobilint-aries/
- Repositorio aries-open-suite: https://github.com/XylolabsInc/aries-open-suite
- Compilador mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Repositorio MiniCPM: https://github.com/OpenBMB/MiniCPM
- Demo MiniCPM5-1B: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Documentacion UltraData: https://ultradata.openbmb.cn/
- MiniCPM Wiki: https://openbmb.cn/docs/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
