# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Esta disenado especificamente para tareas de codificacion agentica: entornos de ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. Se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilacion on-policy multidominio (MOPD).

La ficha que nos ocupa documenta la version cuantizada en GGUF publicada por Xylolabs, construida sobre la revision `69f8b672dd15` del modelo original. Incluye diez variantes de cuantizacion (desde Q3_M de 17,04 GB hasta Q8_0 de 33,45 GB) con matriz de importancia disjunta (c=4096), proyecciones Mamba-2 y de atencion en BF16, y cuantizacion MoE calibrada mediante Hessiano. El repositorio acumula 33.686 descargas desde su creacion el 20 de diciembre de 2026.

Su relevancia actual radica en que ofrece capacidades agenticas de nivel frontier en un formato ejecutable localmente con llama.cpp, con licencia OpenMDW 1.1 y un perfil de activacion de solo 3B parametros que reduce el coste computacional por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con capas Mamba-2 y de atencion (tag `nemotron_h`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server; no se especifica el maximo del modelo) |
| Tipos de cuantizacion | Q3_M, IQ4_XS, IQ4_NL, IQ4_NL_M, Q4_1, Q5_0, Q4_K_M, Q5_K_M, Q6_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 30B parametros totales y 3B activos, combinando capas Mamba-2 (state space models) con capas de atencion, segun el tag de arquitectura `nemotron_h`. Esta hibridacion permite manejar secuencias largas con un coste de atencion reducido. El post-entrenamiento se realizo sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo modelo base que Nemotron-Cascade 2, mediante Cascade RL y destilacion on-policy multidominio (MOPD).

El entrenamiento agentico se escalo construyendo cerca de 1 millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, codificacion front-end, ciberseguridad y creacion 3D. La version GGUF de Xylolabs aplica cuantizacion MoE calibrada con Hessiano, mantiene las proyecciones Mamba-2 y de atencion en BF16 y usa una matriz de importancia disjunta con c=4096. Los resultados de fidelidad frente al GGUF BF16 de referencia se evaluan en los splits Wiki, Chat y Held-out, con comparaciones frente a 22 builds de la comunidad.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Codificacion agentica: resolucion de tareas de ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D.
- Ejecucion de tareas multi-paso en entornos interactivos gracias al entrenamiento con cerca de 1M entornos.
- Integracion con llama.cpp mediante `llama-server`, con soporte de `-fa on` (flash attention) y `-ngl 99` (descarga completa en GPU).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codificacion en IDE: el modelo puede resolver tareas de edicion y refactorizacion sobre repositorios gracias a su entrenamiento en SWE y su ventana de 32.768 tokens, ejecutable localmente con llama.cpp.
- Agente de terminal autonomo: su entrenamiento especifico en uso de terminal permite encadenar comandos multi-paso para tareas de administracion de sistemas y scripting.
- Generacion front-end asistida: puede producir componentes y paginas web dentro de flujos de desarrollo, aprovechando el entrenamiento en codificacion front-end.
- Analisis y respuesta en ciberseguridad: entrenado en dominios de ciberseguridad, puede asistir en triaje de alertas y generacion de scripts de analisis.
- Creacion 3D asistida por lenguaje: el entrenamiento en creacion 3D permite generar descripciones y scripts para pipelines de modelado.
- Despliegue en entornos con recursos limitados: con solo 3B parametros activos y cuantizaciones desde 17 GB, puede ejecutarse en una unica GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB con IQ4_NL_M de 18,90 GB).
- Evaluacion y benchmarking local de agentes: la disponibilidad de diez cuantizaciones con metricas de fidelidad (Mean KL, Top-1) facilita comparar el impacto de la compresion en tareas agenticas.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B (loop) y Qwen4 35B-A3B en ocho benchmarks de codificacion agentica y GPQA-Diamond, pero los valores numericos no estan disponibles en la informacion proporcionada (la tabla aparece truncada).

Si estan disponibles las metricas de fidelidad de las cuantizaciones GGUF frente al BF16 de referencia:

| Cuantizacion | Tamano (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| Q3_M | 17,04 | 0,1099 | 86,18% | 6/7 |
| IQ4_XS | 17,94 | 0,0854 | 87,62% | 7/7 |
| IQ4_NL | 18,49 | 0,0786 | 88,09% | 7/7 |
| IQ4_NL_M | 18,90 | 0,0458 | 90,82% | 7/7 |
| Q4_1 | 19,90 | 0,0333 | 92,18% | 7/7 |
| Q5_0 | 21,79 | 0,0267 | 93,06% | 7/7 |
| Q4_K_M | 22,79 | 0,0238 | 93,43% | 7/7 |
| Q5_K_M | 25,98 | 0,0182 | 94,36% | 7/7 |
| Q6_M | 29,46 | 0,0099 | 95,75% | 7/7 |
| Q8_0 | 33,45 | 0,0087 | 96,11% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17 GB (Q3_M) y 33,45 GB (Q8_0) solo para pesos; hay que anadir la cache KV y el overhead de llama.cpp para contexto de 32.768 tokens.
- GPU recomendadas: A100, H100 o H200 para Q6_M y Q8_0 con contexto largo; RTX 4090 (24 GB) o equivalente para IQ4_NL_M, Q4_1, Q5_0 y Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas con cuantizaciones IQ4_NL_M (18,90 GB) o inferiores, siempre que se deje margen para la cache KV.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 99`, `-fa on` y `--ctx-size 32768` segun el quickstart; tag `endpoints_compatible` para endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF Xylolabs) | 30B | 3B | 32.768 (ejemplo) | OpenMDW 1.1 | Hugging Face, llama.cpp |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B | 5B | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | no disponible |

Los resultados de rendimiento comparativos se anuncian en la model card pero no estan disponibles numericamente en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; debe evaluarse en produccion, especialmente en tareas agenticas donde errores encadenados amplifican el fallo.
- Limitaciones de contexto o idioma: no se especifica el maximo de contexto del modelo ni la lista de idiomas soportados.
- Licencia: OpenMDW 1.1, que debe revisarse antes de uso comercial; la model card no detalla restricciones concretas.
- Fidelidad de las cuantizaciones: Q3_M muestra un Top-1 del 86,18% y 6/7 en ans7, lo que implica una degradacion notable frente al BF16; para tareas agenticas sensibles se recomienda IQ4_NL_M o superior.
- Tamano del repositorio: 225,8 GB, lo que puede dificultar la descarga completa; conviene descargar solo el fichero de cuantizacion deseado.
- La tabla de benchmarks de la model card no esta completa en la informacion disponible, por lo que las afirmaciones de liderazgo en codificacion agentica no pueden verificarse con numeros.

## Enlaces

- [Hugging Face: Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF](https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF)
- [Modelo base: nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [Modelo base de post-entrenamiento: NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16)
- [Blog de NVIDIA Research: Nemotron-Cascade 3](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/)
- [Coleccion Nemotron-Cascade](https://huggingface.co/collections/nvidia/nemotron-cascade)
- [Coleccion Cascade-2](https://huggingface.co/collections/nvidia/nemotron-cascade-2)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
