# Xylolabs/MiniCPM5-15B-A2.5B-NPU40

## Resumen

Xylolabs/MiniCPM5-15B-A2.5B-NPU40 es una version compilada y cuantizada del decodificador de texto del modelo openbmb/MiniCPM5-15B-A2.5B (revision `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6`), empaquetada para tarjetas NPU conectadas por PCIe mediante el compilador xylo-npu-compiler de Xylolabs. No es un modelo nuevo: es un artefacto de despliegue optimizado para aceleradores NPU, no para GPU convencionales.

El modelo base es un transformer MoE (mixture of experts) de MiniCPM 5 con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, orientado a generacion de texto en ingles y chino. El paquete NPU40 usa 6 bits para los expertos, 8 bits para el resto de pesos y 16 bits para activaciones, con un tamano total de 11,89 GB en un unico fichero `minicpm5-15b-a2.5b-npu40.n40pack`.

Su relevancia radica en que demuestra la ruta de despliegue en hardware NPU de un MoE de 15B con precision mixta agresiva, reduciendo el peso a unos 12 GB y permitiendo inferencia fuera de ecosistemas NVIDIA. La licencia del paquete compilado es propietaria de Xylolabs, mientras que el modelo original sigue bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base MiniCPM 5) |
| Parametros totales | 15B (segun nombre del modelo base) |
| Parametros activos | 2,5B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit expertos, 8-bit resto de pesos, 16-bit activaciones; formato propietario `n40pack` |
| Idiomas soportados | en, zh |
| Licencia | xylolabs-proprietary-1.0 (paquete); Apache 2.0 (modelo base) |
| Formato de pesos | `n40pack` (fichero `minicpm5-15b-a2.5b-npu40.n40pack`, 11,89 GB) |

## Arquitectura y entrenamiento

El artefacto contiene unicamente el decodificador de texto del modelo base MiniCPM5-15B-A2.5B, compilado con xylo-npu-compiler para tarjetas NPU PCIe. El modelo base es un sistema MoE de 15B parametros totales con 2,5B activos, lo que reduce el coste computacional por token frente a un denso de 15B manteniendo la capacidad representacional de un MoE de mayor tamano.

No se dispone de datos sobre composicion del dataset, numero de tokens de entrenamiento, tecnicas de alineacion (RLHF/DPO) ni innovaciones especificas de atencion o decodificacion, ya que la model card del paquete solo describe el proceso de compilacion y cuantizacion, no el entrenamiento del modelo base. La cuantizacion aplicada es mixta y diferenciada por modulo: 6 bits en expertos, 8 bits en pesos no expertos y 16 bits en activaciones, probablemente basada en GPTQ o una variante propietaria (el repo referenciado por la organizacion se llama `tensix-bfp-gptq`).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo presumiblemente heredados del modelo base (no documentados en la model card del paquete).
- Soporte de modo pensamiento (thinking) del modelo base, no documentado en el paquete.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en el artefacto NPU40.
- Capacidad de inferencia exclusivamente sobre hardware NPU compatible con xylo-npu-runtime v0.16.0 o superior.

## Casos de uso

- Despliegue en servidores con tarjetas NPU PCIe: el paquete `n40pack` se carga directamente con xylo-npu-runtime, permitiendo servir MiniCPM5-15B-A2.5B en infraestructura no NVIDIA con un unico fichero de 11,89 GB, lo que simplifica la gestion de artefactos y reduce el espacio en disco.
- Inferencia en entornos con restricciones de memoria: gracias a los 2,5B parametros activos por token y a la cuantizacion mixta (6/8 bits), el modelo cabe en aceleradores con capacidad de memoria moderada y mantiene un throughput superior al de un dense de 15B.
- Asistentes conversacionales en ingles y chino: el modelo base esta orientado a generacion de texto en ambos idiomas, por lo que puede usarse para atencion al cliente o chats tecnicos bilingues siempre que la longitud de contexto del base cubra el historial.
- Generacion de codigo en pipelines internos: si el modelo base hereda las capacidades de MiniCPM, puede integrarse en herramientas de completado o revision de codigo en infraestructura NPU, aunque no hay documentacion de tool calling en este paquete.
- Evaluacion comparativa de aceleradores NPU: el artefacto sirve como referencia para medir latencia y throughput de un MoE de 15B en NPU PCIe frente a GPU, proporcionando una base reproducible con runtime y compilador abiertos en GitHub.
- Prototipado de inferencia cuantizada a 6/8 bits: investigadores pueden usar el paquete para analizar la degradacion de calidad de los expertos a 6 bits frente al modelo original en Apache 2.0, dado que ambos conjuntos de pesos estan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; el modelo se carga en memoria de una tarjeta NPU PCIe compatible, con un fichero de 11,89 GB en disco. La memoria de trabajo en NPU no esta documentada en la model card.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU, no para CUDA ni ROCm.
- Compatibilidad con consumer GPU: no disponible para este paquete; para ello habria que usar el modelo base openbmb/MiniCPM5-15B-A2.5B en otro formato (safetensors, GGUF).
- Opciones de despliegue: xylo-npu-runtime v0.16.0 o superior; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `n40pack`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NPU40 | 15B totales / 2,5B activos | no disponible | propietaria Xylolabs 1.0 (paquete) | solo NPU, runtime xylo-npu-runtime |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | Apache 2.0 | pesos originales en safetensors |
| Otros MoE 15B de codigo abierto | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo contiene el decodificador de texto: no incluye componentes adicionales (vision, audio u otros) que pudiera tener el modelo base.
- No es un modelo entrenado especificamente para NPU; la cuantizacion 6/8/16 bits puede introducir degradacion de calidad frente al modelo original que no se ha medido.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- No hay informacion sobre la longitud de contexto efectiva; puede ser insuficiente para aplicaciones de contexto largo.
- La licencia del paquete compilado es propietaria de Xylolabs (`xylolabs-proprietary-1.0`), con restricciones distintas a las del modelo original Apache 2.0; revisar `LICENSE` antes de uso comercial.
- Riesgo de dependencia de xylo-npu-runtime v0.16.0 o superior y de hardware NPU especifico; el paquete no funciona en GPU ni CPU.
- Riesgo de alucinacion y sesgos heredados del modelo base, no documentados en esta ficha.
- El repo tiene 0 descargas en el momento de redactar y un unico like; no hay evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NPU40
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de referencia GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
