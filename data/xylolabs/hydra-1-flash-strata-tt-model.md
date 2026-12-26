# Xylolabs/hydra-1-flash-Strata-tt-model

## Resumen

hydra-1-flash-Strata-tt-model es un paquete de despliegue comunitario creado por Xylolabs que permite ejecutar el modelo perplexity-ai/hydra-1-flash sobre hardware Tenstorrent Blackhole (P300x2, cuatro chips en anillo 1x4). No es un modelo entrenado desde cero, sino una adaptación cuantizada y empaquetada del modelo base de Perplexity AI para el stack tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El modelo subyacente es un transformer MoE de 321.000 millones de parámetros, 45 capas, ejecutado aquí con paralelismo TP4+EP4 mediante el formato MCKP_2.87 (s3_frac=0.62) con precisión HiFi3 para capas MoE y HiFi4 para atención y LM head. El repositorio no almacena copias de los pesos: estos se cargan desde el upstream de Perplexity AI (revisión 0932da0b0130).

Su relevancia radica en que demuestra la ejecución de un MoE de gran escala sobre aceleradores alternativos a GPU en un nodo de 4 chips con 128 GB de GDDR6 y consumo de 199,6 W, lo que interesa a quienes evalúan despliegues en hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base hydra-1-flash), 45 capas |
| Parametros totales | 321B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | MCKP_2.87 (s3_frac=0.62), HiFi3 en MoE y HiFi4 en atencion y LM head |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | Taquete propio EP4 Strata store (~225 GB NVMe); pesos cargados desde el upstream, no se almacenan copias |

## Arquitectura y entrenamiento

El modelo base perplexity-ai/hydra-1-flash es un transformer de tipo mixture-of-experts con 321.000 millones de parametros totales y 45 capas. Este paquete lo distribuye con paralelismo tensor y experto combinado TP4+EP4 sobre cuatro chips Blackhole, usando precision reducida en bloques: HiFi3 para las capas MoE y HiFi4 para atencion y LM head, con el esquema de cuantizacion MCKP_2.87 y s3_frac=0.62.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa activa: la ficha indica que la decodificacion trazada es simple (MTP desactivado) con batch 1. La paridad con CPU FP32 documentada es de coseno 0,994804 en la capa 44 y PCC de 0,996162 sobre logits de vocabulario de 154.880 tokens, con 5/5 coincidencias en top-5.

## Capacidades

- Generacion de texto en modo conversacional, con servidor compatible con la API OpenAI (10/10 comprobaciones superadas).
- Razonamiento y generacion de codigo presumiblemente presentes por el modelo base, aunque no documentados en la ficha.
- Texto unicamente: no hay soporte de vision ni audio.
- Multiplexacion limitada: un solo usuario simultaneo (max_num_seqs: 1).
- Sin tool calling ni modo de razonamiento documentados en este paquete.
- Despliegue integrado con tt-model-manager (pull, serve, check, stop).

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: ejecutar un MoE de 321B en cuatro chips P300x2 mide throughput real (25,65 tokens/s, TTFT de 2.367 ms con ISL 512 y OSL 128) para comparaciones frente a GPU.
- Prototipado de servidores OpenAI-compatibles sobre tt-model-manager: las comprobaciones `tt-model check` validan extremo a extremo la cadena de inferencia antes de integrar aplicaciones cliente.
- Investigacion sobre cuantizacion en bloque: el esquema MCKP_2.87 con HiFi3/HiFi4 y la paridad reportada con FP32 sirven de referencia para validar precision numerica en despliegues de baja precision.
- Demostraciones en entornos academicos o de laboratorio con infraestructura Tenstorrent: el repositorio incluye scripts de instalacion que provisionan SFPI 7.96.0 y versiones fijadas de dependencias.
- Analisis de coste energetico por token: el paquete reporta 7,781 J/token y 199,6 W con cuatro chips, util para estudiar eficiencia en inferencia.
- Banco de pruebas para pipelines de despliegue reproducible: el store EP4 construido una vez (~225 GB en NVMe) permite arranques posteriores en aproximadamente 141 segundos.

## Benchmarks y rendimiento

Datos de rendimiento de la ficha (perfil p300x2, ISL 512, OSL 128, 1 usuario, decodificacion trazada con MTP desactivado, ttnn 0.83.0, 4 Hz hwmon):

| Metrica | Valor |
|---|---|
| TTFT | 2.367,0 ms |
| Prompt processing (pp) | 216,26 tok/s |
| Generacion (tg) | 25,65 tok/s |
| Potencia | 199,6 W |
| Energia por token | 7,781 J/tok |
| Memoria | 30,25 GiB/chip |
| Tiempo de carga del servidor | ~141 s una vez empaquetado |
| Paridad CPU FP32 (capa 44) | coseno 0,994804 |
| PCC de logits (vocab 154.880) | 0,996162 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Cuatro chips Blackhole en anillo 1x4 (dos p300c, con 128 GB de GDDR6 en total; 30,25 GiB por chip en el perfil documentado).
- Sistema Linux x86_64 con TT-KMD >= 2.11 y el gestor tt-model de Tenstorrent.
- Almacenamiento NVMe de aproximadamente 225 GB para el store EP4 Strata construido en el primer arranque, salvo que se indique `--store`.
- No cabe en GPU de consumo: requiere exclusivamente hardware Tenstorrent Blackhole.
- Despliegue mediante tt-model-manager (tt-strata, tensix-runner, tensix-kernels, ttnn 0.83.0); no se documentan otras opciones como vLLM sobre GPU, llama.cpp u Ollama, aunque la etiqueta `vllm` aparece en el repositorio.
- Throughput de 25,65 tok/s y TTFT de 2.367 ms con batch 1 y contexto 512/128; consumo de 199,6 W en la suma de los cuatro chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| perplexity-ai/hydra-1-flash (base) | 321B MoE | no disponible | MIT | GPU | Modelo original del que deriva |
| Xylolabs/hydra-1-flash-Strata-tt-model | 321B MoE | 4.224 tokens | MIT (pesos) / Apache-2.0 (scripts) | 4x Blackhole P300x2 | Cuantizado MCKP_2.87, batch 1 |
| Alternativas de mismo tamano en GPU | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en un anillo 1x4 (2x p300c, 128 GB GDDR6); no funciona en otros entornos.
- El primer arranque genera un store local EP4 de ~225 GB en NVMe si no se pasa `--store`.
- Solo texto, un unico usuario simultaneous (max_num_seqs: 1) y contexto limitado a 4.224 tokens.
- El arranque del servidor tarda unos 141 segundos una vez empaquetado.
- Los pesos no se almacenan en este repositorio: dependen del upstream perplexity-ai/hydra-1-flash (revision 0932da0b0130).
- Riesgo de alucinacion y sesgos propios del modelo base; no se documentan en esta ficha.
- Licencia de pesos MIT (Perplexity AI) y scripts/servidor Apache-2.0 (Xylolabs); el uso comercial debe cumplir ambas.
- Proyecto comunitario independiente sin afiliacion ni patrocinio de Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- No se documentan datos de entrenamiento, composicion de datos ni herramientas de seguridad como moderacion de contenido.

## Enlaces

- [Hugging Face: Xylolabs/hydra-1-flash-Strata-tt-model](https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model)
- [Modelo base: perplexity-ai/hydra-1-flash](https://huggingface.co/perplexity-ai/hydra-1-flash)
- [Guia del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/hydra-1-flash-strata-tt-model/)
- [tenstorrent/tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [XylolabsInc/tt-strata](https://github.com/XylolabsInc/tt-strata)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
