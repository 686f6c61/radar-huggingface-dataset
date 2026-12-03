# RTorney/Inkling-2-Mini-Tarkh-Mobile

## Resumen

Inkling-2-Mini-Tarkh-Mobile es una suite de cuantizaciones GGUF de muy baja precision (1-2 bits) y variantes destiladas de tipo móvil del modelo base Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) de 26.070.390.272 parametros con 128 expertos y un nucleo repetido tres veces. La desarrolla RTorney (RubenTorney) y esta orientada especificamente a su ejecucion en smartphones de 8-16 GB (Snapdragon 8 Gen 3, ARM64 NEON) y dispositivos edge como Raspberry Pi 5, mediante un motor propio (tarkh) con soporte para Android, Vulkan y servidor de computo por USB-C.

El problema que resuelve es el de llevar un modelo MoE de 26B a memoria de telefono sin colapsar la calidad: mediante destilacion con distintos valores de K (K=4, K=6, K=8), poda de expertos (REAP a 80 y 96 expertos) y cuantizacion mixta Q2_0/Q8_0 con kernels NEON optimizados, ofrece ficheros de entre 4,27 y 7,26 GiB con tasas de decodificacion de 7,95 a 25,48 tok/s en un Galaxy S24 Ultra de 12 GB y precision Top-1 declarada entre 82,39% y 89,62%.

Es relevante ahora porque demuestra que un MoE de 26B puede ejecutarse de forma interactiva en hardware movil de consumo, con un abanico de compromisos velocidad/calidad documentado y con licencia Apache 2.0, lo que facilita su adopcion comercial en aplicaciones on-device. El modelo soporta ingles, frances, aleman, espanol, chino y otros idiomas multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 128 expertos y nucleo repetido 3 veces (3x looped core) |
| Parametros totales | 26.070.390.272 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas a 2k y 4k tokens) |
| Tipos de cuantizacion | GGUF de 1-2 bits: Q2_0, Q8_0 en atencion, IQ1 en algunas variantes, destilados K=4/K=6/K=8, poda REAP a 80E y 96E |
| Idiomas soportados | en, fr, de, es, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 74,3 GB con multiples ficheros) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 128 expertos y un nucleo que se repite tres veces (3x looped core), lo que reduce el numero de capas unicas mientras incrementa la profundidad efectiva. Sobre esa base, RTorney aplica un proceso de destilacion parametrizado por K (K=4, K=6, K=8), que produce variantes con distinto equilibrio entre tamano y fidelidad respecto al modelo original, y una poda de expertos mediante REAP que reduce el numero de expertos de 128 a 96 o 80 en algunas variantes.

La cuantizacion combina capas Q2_0 (Zero-LUT, ejecutables con instrucciones NEON `sdot` en ARM64) con atencion en Q8_0, y en algunas variantes incluye capas IQ1. La model card menciona destilacion asistida por QAT en la variante ExactQ2. El objetivo declarado es minimizar fallos de pagina (`majflt=0`) en Android y mantener el modelo residente en RAM en telefonos de 12 GB, con kernels MoE NEON de 14,2 ms. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multilingue (en, fr, de, es, zh y otros).
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Ejecucion on-device en ARM64 con motor propio (tarkh) para Android y Raspberry Pi.
- Integracion con entornos de desarrollo mediante servidor de computo por USB-C (VS Code, OpenCode).
- Soporte de aceleradores opcionales `Hot-16k` que reducen la latencia de `lm_head` de 7,1 ms a 1,5 ms y ahorran 228 MiB de RAM.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente conversacional on-device en Android: con ficheros de 4,27-6,43 GiB y 22-25 tok/s en un S24 Ultra de 12 GB, el modelo puede mantener conversaciones interactivas sin conexion y sin enviar datos a la nube.
- Servidor de computo personal por USB-C: el motor tarkh expone el modelo a VS Code u OpenCode, permitiendo autocompletado y asistencia de codigo desde el telefono como backend local.
- Procesamiento de texto multilingue en edge: con soporte de espanol, frances, aleman, chino e ingles, sirve para traduccion y resumen local en Raspberry Pi 5 de 8 o 16 GB.
- Clasificacion y extraccion de informacion en campo: en dispositivos sin conectividad (inspeccion, logistica, sanidad rural), el modelo puede resumir y estructurar documentos localmente con las variantes Pocket o Prism.
- Prototipado de agentes conversacionales en movil: la variante Apex-Speed-K6 (87,41% Top-1, 22,65 tok/s) es el punto de partida recomendado como "daily driver" para validar productos antes de migrar a infraestructura mayor.
- Investigacion sobre cuantizacion extrema: la suite documenta 10 variantes con metricas de Top-1 y KLD, lo que la convierte en un banco de pruebas para estudiar el compromiso velocidad/calidad en MoE de baja precision.
- Despliegue en Raspberry Pi 5 (16 GB): las variantes AllQ2-K6 y Prism-Max-K6 (7,25-7,26 GiB, hasta 88,50-89,62% Top-1) permiten ejecutar el modelo en un SBC de bajo coste.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas internas de la suite (Top-1 y KLD sobre el modelo de referencia, y velocidad de decodificacion en un Galaxy S24 Ultra de 12 GB), no benchmarks estandar como MMLU o HumanEval.

| Variante | Tamano | Decodificacion (S24 Ultra 12 GB) | Top-1 | KLD |
|---|---:|---:|---:|---:|
| REAP-80E-K4 | 4,27 GiB | 25,48 tok/s | 82,75% | 0,3051 |
| 128E-K4-Apex | 6,43 GiB | 23,65 tok/s | 85,85% | 0,1964 |
| Apex-Speed-K6 | 6,39 GiB | 22,65 tok/s | 87,41% | 0,1537 |
| v2-Mobile-96E-ExactQ2-K4 | 5,85 GiB | 18,86 tok/s | 82,39% | 0,3049 |
| 128E-K4-Pocket | 5,61 GiB | 19,70 tok/s | 83,78% | 0,2520 |
| Pocket-K6 | 5,60 GiB | RAM-resident | 85,13% | 0,2089 |
| Prism-K6 | 6,47 GiB | 9,63 tok/s a 2k | 88,47% | 0,1287 |
| Apex-Quality-K6 | 6,75 GiB | 12-16 GB | 88,29% | 0,1270 |
| 128E-K4-AllQ2 | 7,25 GiB | 7,95 tok/s | 86,42% | 0,1745 |
| AllQ2-K6 | 7,25 GiB | 16 GB+ | 88,50% | 0,1232 |
| Prism-Max-K6 | 7,26 GiB | 16 GB+ | 89,62% (90,54% a K=8) | 0,0981 (0,0809 a K=8) |
| Referencia Unsloth UD-IQ1_S | 7,23 GiB | OOM en 12 GB | 91,44% | 0,0675 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 4,27 GiB (REAP-80E-K4) y 7,26 GiB (Prism-Max-K6) para los pesos; se recomienda margen adicional de RAM del sistema.
- Smartphones: 8-12 GB para las variantes Pocket y K4; 12 GB para Apex-Speed-K6 y Prism-K6; 12-16 GB para Apex-Quality-K6; 16 GB o mas para las variantes AllQ2 y Prism-Max.
- Dispositivos edge: Raspberry Pi 5 de 8 GB (Pocket-K6) y de 16 GB (AllQ2-K6, Prism-Max-K6).
- GPU de escritorio: la model card cita comparaciones con cuantizaciones Unsloth para desktop/GPU, pero no especifica modelos de GPU concretos (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: motor tarkh propio (Android, ARM64/Vulkan, servidor USB-C); no se menciona soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Throughput medido: de 7,95 a 25,48 tok/s en Galaxy S24 Ultra segun variante; latencia MoE NEON de 14,2 ms en la variante ExactQ2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 (referencia interna) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Tarkh (suite) | 26B MoE (128E) | no disponible | 82,39-89,62% | Apache 2.0 | GGUF en Hugging Face |
| Unsloth UD-IQ1_S de Inkling-2-Mini | 26B MoE (128E) | no disponible | 91,44% | Apache 2.0 | GGUF en Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion proporcionada es la cuantizacion Unsloth UD-IQ1_S del mismo modelo base, que ofrece mayor fidelidad (91,44% Top-1, KLD 0,0675) pero no cabe en telefonos de 12 GB (OOM/LMK) y decodifica a 4,50 tok/s en prompt processing en ese entorno.

## Limitaciones y advertencias

- La cuantizacion de 1-2 bits introduce perdida de calidad medible: el KLD de las variantes moviles (0,0981-0,3051) es muy superior al de la referencia Unsloth (0,0675).
- Las variantes de mayor calidad (AllQ2, Prism-Max) superan el limite de RAM de telefonos de 12 GB y provocan fallos de pagina o OOM.
- El rendimiento se ha medido en un Galaxy S24 Ultra; en otros dispositivos ARM64 los tok/s pueden diferir sustancialmente.
- No se documentan evaluaciones de sesgo, alucinacion ni seguridad en la informacion disponible.
- El contexto maximo no esta especificado; las pruebas citadas se limitan a 2k y 4k tokens, por lo que no se debe asumir una ventana larga.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia deben verificarse de forma independiente.
- El ecosistema de ejecucion depende del motor tarkh del autor; no se documenta compatibilidad con llama.cpp, Ollama u otros runners estandar.
- El modelo tiene un unico like y 6500 descargas, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
- Repositorio del motor tarkh (Android, ARM64/Vulkan, servidor USB-C): https://github.com/RubenTorney/tarkh
