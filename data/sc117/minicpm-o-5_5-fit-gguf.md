# SC117/MiniCPM-o-5_5-FIT-GGUF

## Resumen

MiniCPM-o 5.5 FIT-GGUF es una coleccion de cuantizaciones GGUF del backbone LLM de openbmb/MiniCPM-o-5_5, publicada por SC117 bajo el metodo propietario FIT-GGUF (v3.5) y pensada para su uso con llama.cpp y llama.cpp-omni. El modelo base es un modelo omni multimodal ("any-to-any") de tipo Mixture-of-Experts (MoE), con capacidades de vision, audio, TTS y modo full-duplex, y con un total de 34.659.988.096 parametros segun los metadatos del Hub.

La relevancia de esta publicacion radica en que ofrece el backbone LLM cuantizado con tres niveles verificados (FIT-Q4_Match, FIT-Q4_Min y FIT-Q3_Match) emparejados byte a byte con los componentes oficiales de audio, vision, TTS y Token2Wav, lo que permite ejecutar el modelo completo en hardware mas modesto. Segun la model card, la variante FIT-Q4_K_S ocupa 17,13 GiB (-13,1% frente al Q4 de referencia) y ahorra hasta 2,77 GiB de VRAM en pico, con una divergencia KL de 0,00753 (-65,3%).

El modelo esta licenciado como Apache-2.0, soporta ingles y chino, y esta orientado a despliegue on-device con capacidades de tool calling y agentes. El repositorio ocupa 58,5 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); backbone LLM de MiniCPM-o 5.5 con componentes multimodales (vision, audio, TTS, Token2Wav) |
| Parametros totales | 34.659.988.096 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: FIT-Q4_Match (FIT-Q4_K_S), FIT-Q4_Min, FIT-Q3_Match; calibracion con imatrix |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con componentes companions oficiales |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM-o-5_5, es un modelo "any-to-any" de arquitectura Mixture-of-Experts que integra un backbone LLM con modulos dedicados de vision, audio, sintesis de voz (TTS) y Token2Wav. Esta publicacion no incluye los pesos completos sin cuantizar, sino solo las refinaciones GGUF del backbone LLM, que deben emparejarse byte a byte con los companions oficiales del modelo original.

El proceso de cuantizacion emplea el metodo FIT-GGUF v3.5 con imatrix, orientado a minimizar la divergencia respecto al modelo de referencia manteniendo el empaquetado bit-exact de los componentes auxiliares. La model card reporta tres niveles: FIT-Q4_Match (tambien etiquetado FIT-Q4_K_S), FIT-Q4_Min y FIT-Q3_Match. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Modalidad omni: comprension de vision y audio, ademas de sintesis de voz (TTS) mediante el componente Token2Wav.
- Modo full-duplex, pensado para interacciones de voz en tiempo real.
- Soporte de tool calling.
- Uso orientado a agentes y razonamiento multi-paso.
- Capacidades multilingues: ingles y chino.
- Ejecucion on-device mediante llama.cpp y llama.cpp-omni.

## Casos de uso

- **Asistentes de voz en tiempo real**: el modo full-duplex y el componente TTS permiten construir interfaces conversacionales donde el usuario y el modelo hablan simultaneamente, con baja latencia en hardware local.
- **Atencion al cliente automatizada**: la combinacion de reconocimiento de audio, generacion de texto y sintesis de voz permite gestionar llamadas o chats de voz sin depender de la nube, gracias a la cuantizacion GGUF y al ahorro de VRAM reportado.
- **Despliegue en dispositivos de borde**: las versiones FIT-Q4 y FIT-Q3 reducen el peso a unos 17 GiB o menos, lo que hace viable ejecutar el modelo en equipos de escritorio con GPU consumer o en servidores modestos.
- **Analisis multimodal de documentos y capturas**: la rama de vision del modelo base permite extraer descripciones de imagenes o interfaces que se combinan con texto en un mismo flujo.
- **Transcripcion y resumen de audio**: el componente de audio del modelo emparejado con el backbone cuantizado permite transcribir y resumir reuniones o notas de voz en local.
- **Agentes con llamada a herramientas**: el soporte de tool calling y de razonamiento multi-paso facilita integraciones en automatizaciones que consultan APIs o ejecutan acciones sobre sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL (FIT-Q4_K_M) | 0,00753 (-65,3%) |
| Tamano (FIT-Q4_K_S) | 17,13 GiB (-13,1%) |
| VRAM pico ahorrada | 2,77 GiB |
| Herramientas soportadas | 10/10 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 17-20 GiB en cuantizacion Q4 (la variante FIT-Q4_K_S ocupa 17,13 GiB) mas el espacio de los companions multimodales; en Q3, el requisito es menor, aunque la cifra exacta no esta disponible.
- GPU recomendadas: GPUs con 24 GB o mas de VRAM, como RTX 4090, RTX A6000, A100 o H100, para Q4 sin descarga a CPU; las versiones Q3 pueden encajar en GPUs de 16-24 GB.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 3090, 4090) para las cuantizaciones Q4 y Q3, con margen variable segun el contexto.
- Opciones de despliegue: llama.cpp y llama.cpp-omni, que es el ecosistema al que estan destinados estos ficheros; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| SC117/MiniCPM-o-5_5-FIT-GGUF | 34,66 B (total) | no disponible | Apache-2.0 | Si (vision, audio, TTS) | GGUF, HF |
| openbmb/MiniCPM-o-5_5 | no disponible | no disponible | Apache-2.0 | Si (vision, audio, TTS) | Pesos originales, HF |

No se ha proporcionado informacion sobre otros modelos comparables; por tanto, la comparativa se limita al modelo base y su version cuantizada. No disponible para modelos de terceros.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de los modelos generativos; no se documentan tasas especificas.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El paquete solo contiene el backbone LLM cuantizado; para las funciones multimodales es necesario emparejar los companions oficiales byte a byte, lo que exige seguir el procedimiento del repositorio.
- No se especifican sesgos conocidos ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.
- La informacion sobre contexto maximo, parametros activos y benchmarks es ausente en la informacion disponible.
- Repositorio con 0 descargas y 2 likes en la fecha de consulta: soporte de comunidad escaso y sin validacion externa publicada.

## Enlaces

- [SC117/MiniCPM-o-5_5-FIT-GGUF en Hugging Face](https://huggingface.co/SC117/MiniCPM-o-5_5-FIT-GGUF)
- [Modelo base openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [README en chino del repositorio](https://huggingface.co/SC117/MiniCPM-o-5_5-FIT-GGUF/blob/main/README.zh-CN.md)
- [TECHNICAL.md con detalles de cuantizacion](https://huggingface.co/SC117/MiniCPM-o-5_5-FIT-GGUF/blob/main/TECHNICAL.md)
- [SHA256SUMS.txt](https://huggingface.co/SC117/MiniCPM-o-5_5-FIT-GGUF/blob/main/SHA256SUMS.txt)
