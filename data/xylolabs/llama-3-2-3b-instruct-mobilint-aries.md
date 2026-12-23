# Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-3B-Instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo meta-llama/Llama-3.2-3B-Instruct (commit `0cb88a4f76`), preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo transformer decoder-only de 3.210 millones de parametros de Meta, compilado con `aries-open-compiler` y distribuido como bundle listo para el runtime `aries-rt` sobre el driver `aries-open-driver`.

Su relevancia es de despliegue: permite ejecutar un modelo de 3B en una NPU de bajo consumo (24,79 W medidos, 1,411 J/token) con cuantizacion W8A16 y perdida de calidad muy baja frente a BF16 (KL de 0,0009 sobre 2.048 tokens de WikiText-2, top-1 del 98,24 %). Se ofrecen dos variantes: una Global8 de 4,05 GB que usa los 8 nucleos con prefill batcheado de 64 filas, y una de 4 nucleos de 4,03 GB que hace prefill token a token.

El modelo esta orientado a generacion de texto multilingue (ingles, coreano y otros idiomas), con licencia Llama 3.2 Community License. Es un proyecto comunitario independiente, sin afiliacion con Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado y compilado para NPU Mobilint ARIES (MLA100) |
| Parametros totales | 3.210 millones (heredados de Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), variantes Global8 y 4-core |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | `.mxqpack` (bundle propietario de Mobilint ARIES) |

Datos adicionales de los bundles:

| Fichero | Precision | Tamano | DRAM NPU |
|---|---|---:|---:|
| `llama32_3b_w8a16o16_global8.mxqpack` | W8A16, Global8 | 4,05 GB | 3.099 MiB |
| `llama32_3b_w8a16_4core.mxqpack` | W8A16, 4-core | 4,03 GB | 3.094 MiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Meta con datos multilingues y posteriormente alineado mediante instrucciones. Xylolabs no reentrena ni modifica los pesos en terminos de conocimiento: aplica cuantizacion W8A16 y compila el grafo para el acelerador MLA100 mediante `aries-open-compiler` (version `v0.1.1` para el fichero Global8 y `v0.1.0` para el de 4 nucleos), empaquetando el resultado en `.mxqpack` para `aries-open-runtime` sobre `aries-open-driver`.

La innovacion tecnica relevante no esta en el modelo sino en el empaquetado: el fichero Global8 aprovecha los 8 nucleos de la NPU con prefill batcheado de 64 filas, mientras que el fichero de 4 nucleos procesa el prefill token a token. Ambos comparten la misma divergencia KL (0,0009) frente a BF16, pero el Global8 decodifica mas rapido. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas (multilingue).
- Razonamiento y respuesta a instrucciones, heredados de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de modo conversacional mediante la opcion `--chat` de `aries-rt`.
- Ejecucion en NPU Mobilint ARIES (MLA100) con bajo consumo energetico.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling especifico ni modo de razonamiento extendido (etiquetas think) para este bundle.

## Casos de uso

- Inferencia en el borde con NPU dedicada: el bundle W8A16 ocupa 3.099 MiB de DRAM de la NPU y consume 24,79 W en decodificacion, lo que lo hace adecuado para dispositivos con presupuesto termico y electrico restringido donde no cabe una GPU.
- Asistentes conversacionales locales en ingles y coreano: el runtime `aries-rt` expone un modo `--chat` que permite mantener conversaciones multi-turno sin salir del dispositivo.
- Prototipado de pipelines de generacion de texto sobre hardware ARIES: el fichero Global8 con prefill batcheado de 64 filas reduce la latencia de prefill (pp128 en 349 ms) frente al de 4 nucleos (pp74 en 4.292 ms), util para cargas con prompts largos.
- Evaluacion comparativa de cuantizacion: los ficheros incluyen metricas de calidad (KL 0,0009, top-1 98,24 %) que permiten validar la perdida de precision frente a BF16 en tareas propias.
- Despliegue en entornos con requisitos de reproducibilidad: el bundle fija la version del compilador, el commit del modelo base y el manifiesto (`MANIFEST`), lo que facilita auditorias de version.
- Integracion en aplicaciones de bajo consumo con requisitos de eficiencia energetica: 1,411 J/token medidos permiten estimar el coste energetico de cargas de generacion de texto en produccion.

## Benchmarks y rendimiento

| Metrica | Global8 | 4-core |
|---|---|---|
| KL frente a BF16 (2.048 tokens WikiText-2) | 0,0009 (0,0009 en vivo) | 0,0009 (0,0010 en vivo) |
| Top-1 agreement | 98,24 % | 98,44 % |
| MMLU | 62,2 % | no disponible |
| QA | no disponible | 7/8 |
| Prefill (pp128 / pp74) | 349 ms | 4.292 ms |
| Decodificacion (tg128) | 17,55 tok/s | 14,55 tok/s |
| Uso de NPU | 93,6 % | 90,8 % |
| Consumo | 24,79 W | no disponible |
| Energia por token | 1,411 J/tok | no disponible |

Entorno de medida: MLA100 por PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X (6C/12T), placa B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, decodificacion greedy (`tg128`).

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) obligatoria; no se documenta ejecucion en GPU ni CPU.
- DRAM de la NPU: 3.099 MiB (Global8) o 3.094 MiB (4-core).
- Tamano en disco: 4,05 GB (Global8) y 4,03 GB (4-core); el repositorio completo ocupa 8,1 GB.
- Requiere `aries-open-driver` y `aries-rt` v0.1.5 o posterior sobre `/dev/aries0`. El fichero de 4 nucleos exige runtime v0.1.4 o posterior.
- No cabe en GPU de consumo: el formato `.mxqpack` es especifico de la NPU ARIES.
- Opciones de despliegue: `aries-rt` (comando `pack-llm`) con `aries-open-runtime`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 17,55 tok/s en decodificacion con Global8 y 14,55 tok/s con 4-core; prefill de 349 ms (pp128) y 4.292 ms (pp74) respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Mobilint-ARIES | 3.210 M | no disponible | `.mxqpack` (NPU ARIES) | Llama 3.2 Community | Hugging Face (116 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | no disponible | safetensors (BF16) | Llama 3.2 Community | Hugging Face (oficial) |
| Otros bundles cuantizados de Llama-3.2-3B | 3.210 M | no disponible | GGUF / AWQ / GPTQ | Llama 3.2 Community | Hugging Face |

La diferencia clave frente al modelo base es el formato y el hardware objetivo: el bundle de Xylolabs solo se ejecuta en NPU ARIES, mientras que el original en safetensors requiere GPU o CPU. Frente a cuantizaciones GGUF/AWQ/GPTQ, el `.mxqpack` no es portable a otros aceleradores.

## Limitaciones y advertencias

- Dependencia total del hardware Mobilint ARIES (MLA100) y del runtime `aries-rt`; no hay portabilidad a GPU, CPU ni otros formatos.
- El runtime anterior a v0.1.5 tokeniza incorrectamente tailandes, hindi y otros alfabetos; es obligatorio usar v0.1.5 o posterior.
- El fichero de 4 nucleos falla al cargar con runtimes anteriores a v0.1.4 (error de 56 MiB de DDR por banco).
- Riesgo de alucinacion inherente a un modelo de 3B, no mitigado por la cuantizacion.
- La cuantizacion W8A16 introduce una divergencia KL de 0,0009 frente a BF16; aceptable para la mayoria de tareas, pero a validar en dominios sensibles.
- Licencia Llama 3.2 Community License con politica de uso aceptable; revisar restricciones para uso comercial y redistribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.
- No se documentan en la informacion disponible la longitud de contexto efectiva, el soporte de tool calling ni capacidades multimodales.
- El numero de descargas (116) y de likes (0) indica una adopcion muy limitada; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mobilint-aries/
- Repositorio aries-open-suite: https://github.com/XylolabsInc/aries-open-suite
- Runtime aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
