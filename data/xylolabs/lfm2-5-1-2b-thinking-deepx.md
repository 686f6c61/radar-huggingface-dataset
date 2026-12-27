# Xylolabs/LFM2.5-1.2B-Thinking-DEEPX

## Resumen

LFM2.5-1.2B-Thinking-DEEPX es un empaquetado INT8 en formato DXNN v9 del modelo LiquidAI/LFM2.5-1.2B-Thinking, preparado por Xylolabs para ejecutarse en aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una cuantizacion y compilacion especifica de un checkpoint concreto (commit `fa4681e33c27`) del modelo base de Liquid AI, orientada a inferencia en el borde (edge) con 1.200 millones de parametros y modo de razonamiento.

El pack ocupa 3,0 GB en el repositorio e incluye grafos de prefill de hasta 32 filas, tokenizer y manifiesto de ficheros. Su relevancia actual reside en que permite desplegar un modelo de razonamiento de 1,2B en hardware NPU de bajo consumo (DX-M1) con un consumo de memoria de 1,10 GiB, algo poco habitual en modelos con modo thinking. El modelo se distribuye bajo licencia LFM 1.0 y la libreria `dxrt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador del modelo base LiquidAI/LFM2.5-1.2B-Thinking (detalle interno no disponible en la informacion proporcionada) |
| Parametros totales | 1.200 millones (segun el identificador del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Grafos de prefill con hasta 32 filas; en los benchmarks se usa contexto 512. Longitud maxima nativa no disponible |
| Tipos de cuantizacion | INT8 (formato DXNN v9 del pack) |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | DXNN v9 (pack con grafos y tokenizer para dx-open-runtime); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-1.2B-Thinking, un modelo de 1,2B parametros con capacidad de razonamiento (modo thinking). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La variante DEEPX es una cuantizacion INT8 compilada a DXNN v9 para la NPU DEEPX DX-M1, ejecutada con dx-open-runtime v0.7.2.

La innovacion tecnica destacable de este pack es la especializacion para NPU: grafos de prefill de hasta 32 filas (actualizados el 27 de diciembre de 2026), modo `--fast` con `--spin-us 250` y `--fast-math` en la CLI `dx_open_llm`. El paquete incluye el tokenizer y un manifiesto (`MANIFEST.json`) y requiere Ubuntu 26.04 x86-64 con dxm1-open y AVX2/FMA. No se documenta decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto en modo razonamiento (thinking), heredada del modelo base LFM2.5-1.2B-Thinking.
- Aplicacion de plantilla de chat antes de la codificacion (se indica que para chat hay que aplicar la chat template del modelo).
- Inferencia sobre NPU DEEPX DX-M1 con grafos de prefill de hasta 32 filas.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia de borde en NPU DX-M1: ejecutar un modelo de 1,2B con modo thinking directamente en hardware DEEPX con 1,10 GiB de memoria NPU, util para dispositivos con restricciones de energia y memoria.
- Asistentes locales de razonamiento: el modelo puede responder consultas de varios pasos en entornos sin conexion a la nube, usando la CLI `dx_open_llm` con contexto de 512 tokens o superior segun los grafos disponibles.
- Prototipado de pipelines de razonamiento sobre edge: el script de instalacion y el quickstart permiten desplegar en minutos sobre Ubuntu 26.04 x86-64, adecuado para validar modelos thinking en produccion embebida.
- Automatizacion de agentes de codigo que necesitan ejecutar comandos de despliegue: la model card incluye un prompt especifico para que un agente instale y ejecute el pack en dx-open-runtime.
- Evaluacion de cuantizacion INT8: los benchmarks de fidelidad (KL 0,02003 en WikiText-2 y 0,02484 en chat, con top-1 de 92,66 % y 96,42 %) permiten comparar el impacto de la cuantizacion frente al modelo base.
- Integracion en aplicaciones de chat de baja latencia: con 319,4 ms hasta el primer token (128 tokens de prompt, contexto 512) el modelo es apto para interfaces conversacionales en dispositivos locales.

## Benchmarks y rendimiento

Datos medidos en DX-M1 con contexto 512, 128 tokens de prompt y 128 tokens de salida greedy, mediana de cuatro ejecuciones por ancho, el 27 de diciembre de 2026.

| Metrica | Valor |
|---|---:|
| Primer token | 319,4 ms (424,9 ms con 16 filas) |
| Decodificacion | 27,72 tok/s (36,07 ms/token) |
| Memoria NPU | 1,10 GiB |
| WikiText-2 KL / top-1 | 0,02003 / 92,66 % |
| Chat KL / top-1 | 0,02484 / 96,42 % |
| Respuestas correctas | 22/33 |

Adicionalmente, DEEPX v0.4.3 alpha reporta 187 ms hasta el primer token en su propio PC. No hay datos comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 con 1,10 GiB de memoria NPU en inferencia (contexto 512).
- CPU: x86-64 con AVX2/FMA; Ubuntu 26.04 como sistema soportado en el quickstart.
- GPU: no se requiere GPU; la ejecucion es sobre NPU DX-M1.
- Cabe en GPU de consumo: no aplica, el formato DXNN v9 no es utilizable en GPU convencionales.
- Despliegue: dx-open-runtime v0.7.2 y CLI `dx_open_llm` con flags `--prefill --ids --ctx --max-new --fast --spin-us --fast-math --threads`; el repositorio incluye `uv` y `hf download` en el flujo de instalacion.
- Latencia y throughput: primer token de 319,4 ms y 27,72 tok/s de decodificacion en DX-M1; 187 ms hasta el primer token segun DEEPX v0.4.3 alpha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Thinking-DEEPX | 1,2B | no disponible (512 en benchmarks) | DXNN v9 INT8 | NPU DEEPX DX-M1 | LFM 1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2B | no disponible | no disponible | GPU/CPU genericos | LFM 1.0 | Hugging Face (modelo base) |
| Otros modelos de 1-2B con razonamiento en INT8 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas con modelos equivalentes en la informacion proporcionada, salvo el propio modelo base del que deriva.

## Limitaciones y advertencias

- Es un empaquetado especifico para la NPU DEEPX DX-M1: no se puede cargar en GPU o CPU convencionales con formatos habituales (safetensors, GGUF).
- Requiere Ubuntu 26.04 x86-64 con AVX2/FMA y el runtime dx-open-runtime v0.7.2; no hay soporte documentado para otras plataformas.
- Los grafos de prefill se limitan a 32 filas en la version del 27 de diciembre de 2026; descargas anteriores no los incluyen y hay que volver a descargar.
- La licencia LFM 1.0 condiciona el uso comercial a los terminos del fichero `LICENSE`; el empaquetado anade cambios propios en `NOTICE`.
- Riesgo de alucinacion y sesgos: no evaluables con los datos disponibles, aunque son esperables en un modelo de 1,2B con modo thinking.
- Idiomas soportados: no disponible, lo que impide garantizar uso multilingue.
- El proyecto es independiente y no esta afiliado ni patrocinado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper: no disponible
- Demo: no disponible
