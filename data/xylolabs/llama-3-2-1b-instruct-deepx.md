# Xylolabs/Llama-3.2-1B-Instruct-DEEPX

## Resumen

Llama-3.2-1B-Instruct-DEEPX es un empaquetado cuantizado en INT8 del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por Xylolabs en formato DXNN v9 para su ejecucion en el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una conversion del checkpoint oficial de Meta (revision 9213176726f5) a un formato propietario de grafos y pesos optimizado para inferencia en hardware de borde.

El objetivo del paquete es habilitar la ejecucion local de un LLM de 1.000 millones de parametros sobre un modulo M.2 de bajo consumo (DX-M1) con un footprint de 1,16 GiB en decodificacion (2,07 GiB con prefill S=16). El repositorio ocupa 2,8 GB e incluye los grafos DXNN, el pack de pesos y los directorios de prefill.

Su relevancia radica en que demuestra la viabilidad de inferencia LLM en NPUs de borde con un rendimiento medido de 24,83 tokens/s en decodificacion y un TTFT de 266,3 ms, con una degradacion controlada frente al modelo original (KL de 0,04779 en WikiText-2 y 0,12428 en chat). Es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado INT8 en formato DXNN v9 |
| Parametros totales | 1.000 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la invocacion de ejemplo del runtime (contexto nativo del modelo base no especificado en la informacion disponible) |
| Tipos de cuantizacion | INT8 (DXNN v9); el repositorio menciona la libreria tensix-bfp-gptq en los enlaces de assets |
| Idiomas soportados | no disponible en la ficha (heredados del modelo base Llama 3.2) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | DXNN v9 (pack + graphs + prefill_s16), libreria dxrt |
| Tamano del repositorio | 2,8 GB |
| Hardware objetivo | DEEPX DX-M1 (modulo M.2), runtime dx-open-runtime |
| Footprint en inferencia | 1,16 GiB decodificacion / 2,07 GiB con prefill S=16 |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f5) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atencion por grupos (GQA) y RoPE, entrenado por Meta con datos multilingues y ajustado con instrucciones y preferencias. Xylolabs no ha reentrenado el modelo; su aportacion es la cuantizacion a INT8 y la compilacion a grafos DXNN v9 ejecutables sobre la NPU DX-M1.

No se detalla en la informacion disponible el metodo exacto de cuantizacion (aunque el enlace a tensix-bfp-gptq sugiere una variante de GPTQ en precision bfp), ni el numero de tokens de calibracion, ni si se aplicaron tecnicas de destilacion o correccion de sesgos de cuantizacion. El paquete incluye grafos separados para prefill (S=16) y decodificacion, lo que indica una especializacion por fase de inferencia tipica de compiladores para NPU.

## Capacidades

- Generacion de texto autoregresiva en modo instruct, heredada de Llama-3.2-1B-Instruct.
- Razonamiento basico y respuesta a instrucciones de un solo turno o multi-turno dentro de la ventana de contexto configurada.
- Generacion de codigo y tareas simples de matematicas, limitadas por el tamano de 1B parametros.
- Capacidades multilingues heredadas del modelo base (el detalle por idioma no esta disponible en la ficha).
- Ejecucion en hardware de borde sin GPU, sobre NPU DX-M1 con el runtime dx-open-runtime.
- Modo greedy determinista en los benchmarks publicados (128-in / 128-out); no se documenta soporte de tool calling, agentes ni modo thinking en este paquete.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 1,16 GiB de memoria de la NPU DX-M1 y ofrece 24,83 tokens/s, adecuado para interfaces conversacionales embebidas sin conexion a la nube.
- Clasificacion y enrutado de intenciones en dispositivos IoT industriales: con un TTFT de 266,3 ms y contexto corto, puede etiquetar comandos o consultas en tiempo real dentro de un modulo M.2.
- Generacion de respuestas en kioscos o terminales de punto de venta: la licencia Llama 3.2 permite uso comercial y el footprint reducido encaja en equipos con restricciones termicas.
- Prototipado de pipelines de IA en borde para investigacion: permite medir el impacto de la cuantizacion INT8 frente al modelo original usando las metricas KL publicadas (0,04779 en WikiText-2).
- Resumen y extraccion de informacion en documentos cortos: con ventanas de 512 tokens y modo prefill S=16, es util para tareas de extraccion estructurada en flujos automatizados.
- Evaluacion comparativa de NPUs: sirve como referencia reproducible (greedy, 128-in/128-out, mediana de 10) para comparar el rendimiento de DX-M1 frente a otras plataformas de borde.
- Filtrado y moderacion de texto en local: al ejecutarse sin red, puede aplicarse a la deteccion de contenido sensible en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en DEEPX DX-M1 M.2 (dx_open_llm, dxm1-open 3.2.2, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 1,16 GiB decodificacion / 2,07 GiB con prefill S=16 |
| TTFT | 266,3 ms |
| Velocidad de decodificacion | 24,83 tok/s (40,28 ms/tok) |
| WikiText-2 KL | 0,04779 (90,0%) |
| Chat KL | 0,12428 (89,0%) |
| Answer check | 23/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas KL y answer check son medidas de fidelidad frente al modelo original, no de capacidad absoluta.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2; el paquete DXNN v9 no es ejecutable en GPU ni CPU convencionales sin el runtime especifico.
- Memoria necesaria: 1,16 GiB para decodificacion y 2,07 GiB con prefill S=16.
- No cabe en GPU consumer porque el formato de pesos es propietario (DXNN); para ejecutar el modelo base en GPU se requeriria el checkpoint original de Llama-3.2-1B-Instruct en safetensors, que ocupa aproximadamente 2,5 GB en FP16/BF16.
- Despliegue: dx-open-runtime (Rust, compilado con cargo), binario dx_open_llm con flags --prefill, --prefill-dir, --ctx 512, --max-new 128, --fast, --fast-math y --threads 6.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput medidos: TTFT 266,3 ms y 24,83 tok/s en decodificacion sobre DX-M1; no hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-DEEPX | 1B | 512 en ejemplo (nativo no disponible) | DXNN v9 / NPU DX-M1 | Llama 3.2 Community | Hugging Face (Xylolabs) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128K (segun ficha oficial de Meta) | safetensors / GPU, CPU | Llama 3.2 Community | Hugging Face (Meta) |
| Llama-3.2-1B-Instruct en GGUF (comunidad) | 1B | 128K | GGUF / llama.cpp, CPU, GPU | Llama 3.2 Community | Hugging Face (multiples autores) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | safetensors / GPU, CPU | Apache 2.0 | Hugging Face (Alibaba) |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento de estas alternativas en la informacion proporcionada para contrastar con las metricas KL y tok/s del paquete DEEPX.

## Limitaciones y advertencias

- El paquete solo es ejecutable con el runtime dx-open-runtime y la NPU DX-M1; no hay compatibilidad documentada con GPUs, CPUs ni con formatos estandar como GGUF o safetensors.
- La cuantizacion INT8 introduce degradacion medible: KL de 0,04779 en WikiText-2 y 0,12428 en chat, y un answer check de 23/33, lo que implica errores en aproximadamente un 30% de las comprobaciones.
- El ejemplo de ejecucion usa --ctx 512, muy por debajo del contexto nativo de Llama 3.2 1B (128K segun Meta); no se documenta si el paquete soporta contextos mayores.
- Riesgo de alucinacion propio de un modelo de 1B parametros, agravado por la cuantizacion; no se recomienda para tareas de alta precision sin verificacion.
- La licencia Llama 3.2 Community impone restricciones de uso (politica de uso aceptable) y obligaciones de atribucion; el uso comercial esta permitido con condiciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa del paquete.
- No se dispone de informacion sobre sesgos especificos, idiomas soportados ni evaluaciones de seguridad en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DEEPX
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Documentacion del paquete: BENCHMARKS.md y MANIFEST.json dentro del repositorio de Hugging Face (no se proporcionan URL directas en la informacion disponible).
