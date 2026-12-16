# Xylolabs/LFM2.5-1.2B-Thinking-DEEPX

## Resumen

LFM2.5-1.2B-Thinking-DEEPX es un paquete cuantizado en INT8 del modelo LiquidAI/LFM2.5-1.2B-Thinking, preparado por Xylolabs para ejecutarse en el acelerador NPU DEEPX DX-M1 mediante el formato propietario DXNN v9 y el runtime open source dx-open-runtime. No es un modelo entrenado desde cero: es una redistribucion optimizada para inferencia en hardware de borde, con pesos convertidos a int8 y graficas de ejecucion precompiladas.

El modelo base es un transformer de 1.2B parametros de LiquidAI con capacidad de razonamiento en modo "thinking" (etiquetas think), pensado para despliegue en dispositivos con recursos limitados. El paquete ocupa 3.0 GB en el repositorio de Hugging Face e incluye el pack de pesos, las graficas DXNN y un directorio de prefill para secuencias de hasta 16 tokens.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 1.2B en una NPU de bajo consumo (formato M.2) con un footprint de 1.10 GiB en decodificacion, lo que habilita inferencia local en dispositivos de borde sin GPU dedicada. La licencia del modelo base es LFM 1.0, con cambios de empaquetado documentados en el fichero NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5-1.2B-Thinking de LiquidAI); empaquetado DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 1.2B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other); cambios de empaquetado en NOTICE |
| Formato de pesos | DXNN v9 (pack + graphs + prefill_s16), libreria dxrt |

## Arquitectura y entrenamiento

El modelo subyacente, LiquidAI/LFM2.5-1.2B-Thinking (revision fa4681e33c27), es un transformer de 1.2B parametros con modo de razonamiento explicito mediante etiquetas think. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de este paquete es la conversion a INT8 y la compilacion a graficas DXNN v9 para la NPU DEEPX DX-M1, ejecutables con dx-open-runtime (binario dx_open_llm, compilado con Cargo/Rust). El pack incluye un directorio de prefill optimizado para S = 16 y soporta flags de ejecucion como --fast, --fast-math y --threads. No se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), heredado del modelo base LFM2.5-1.2B-Thinking.
- Inferencia en NPU DEEPX DX-M1 mediante el runtime dx-open-runtime y el formato DXNN v9.
- Ejecucion con cuantizacion INT8 y footprint reducido (1.10 GiB en decodificacion).
- Soporte de prefill por lotes de hasta 16 tokens (prefill_s16).
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de razonamiento en dispositivos de borde: el paquete permite ejecutar un modelo de 1.2B con modo thinking en una NPU DX-M1 en formato M.2, con 1.10 GiB de footprint en decodificacion, adecuado para equipos embebidos sin GPU.
- Asistentes locales en hardware industrial: con 26.18 tok/s de decodificacion y 451.7 ms de TTFT, el modelo puede atender consultas interactivas en equipos de planta o vehiculos donde no hay conectividad a la nube.
- Clasificacion y extraccion de informacion en el borde: el modelo base de 1.2B permite tareas de resumen y extraccion estructurada en local, con la ventaja de privacidad al no enviar datos a servidores externos.
- Prototipado de pipelines de razonamiento en NPU: el runtime dx_open_llm y las graficas DXNN permiten validar flujos de inferencia con contexto de 512 tokens y hasta 128 tokens nuevos, util para pruebas de concepto en hardware DEEPX.
- Evaluacion de cuantizacion INT8: los benchmarks publicados (WikiText-2 KL 0.02003, Chat KL 0.02484, answer check 22/33) permiten comparar la fidelidad del pack frente al modelo base en tareas de lenguaje y chat.
- Despliegue en entornos con restricciones de memoria: el footprint de 1.10 GiB en decodificacion y 2.06 GiB con prefill S = 16 lo hace viable en dispositivos con menos de 4 GB de memoria disponible para el modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en DEEPX DX-M1 M.2 (dx_open_llm, dxm1-open 3.2.2, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 1.10 GiB decode / 2.06 GiB con prefill S = 16 |
| TTFT / Decode | 451.7 ms / 26.18 tok/s (38.20 ms/tok) |
| WikiText-2 KL | 0.02003 (92.7%) |
| Chat KL | 0.02484 (96.4%) |
| Answer check | 22/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2, con runtime dx-open-runtime (dx_open_llm) compilado para el objetivo.
- VRAM/memoria estimada: 1.10 GiB en decodificacion y 2.06 GiB con prefill S = 16, segun los benchmarks del autor.
- GPU recomendadas: no aplica; el pack esta compilado para NPU DX-M1, no para GPU convencionales.
- Cabe en consumer GPU: no disponible; el formato DXNN v9 es especifico de la NPU DEEPX.
- Opciones de despliegue: dx-open-runtime (binario dx_open_llm, compilado con Cargo/Rust), con flags --prefill, --prefill-dir, --ctx, --max-new, --fast, --fast-math y --threads.
- Latencia y throughput: TTFT de 451.7 ms y 26.18 tok/s de decodificacion (38.20 ms/tok) en DX-M1 M.2 con 128-in / 128-out greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Thinking-DEEPX | 1.2B | no disponible | DXNN v9 (INT8) | lfm1.0 | Hugging Face, runtime dx-open-runtime |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1.2B | no disponible | safetensors (formato original) | lfm1.0 | Hugging Face |
| Otros modelos de 1.2B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables en la misma NPU o en tareas equivalentes.

## Limitaciones y advertencias

- El pack esta compilado especificamente para la NPU DEEPX DX-M1 con DXNN v9; no es portable a GPU ni a otras NPU sin recompilacion.
- La cuantizacion INT8 introduce perdida de fidelidad: los KL publicados (0.02003 en WikiText-2 y 0.02484 en chat) y el answer check de 22/33 indican degradacion respecto al modelo base.
- La licencia lfm1.0 (license: other) impone restricciones de uso comercial que deben revisarse en el fichero LICENSE; los cambios de empaquetado se documentan en NOTICE.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del pack.
- El ejemplo de uso emplea un contexto de 512 tokens y hasta 128 tokens nuevos; no se documenta la longitud de contexto maxima soportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks del pack: BENCHMARKS.md (referenciado en la model card)
- Manifiesto del pack: MANIFEST.json (referenciado en la model card)
