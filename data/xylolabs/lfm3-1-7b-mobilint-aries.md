# Xylolabs/LFM3-1.7B-Mobilint-ARIES

## Resumen

LFM3-1.7B-Mobilint-ARIES es un paquete cuantizado y compilado del modelo de lenguaje LiquidAI/LFM3-1.7B (revision f72dfe953f) para aceleradores NPU Mobilint ARIES (MLA100). Lo publica Xylolabs, que cuantiza el checkpoint original BF16 a W8A16/O16 y lo empaqueta en el formato propietario `.mxqpack`, ejecutable con la pila de runtime abierta de Xylolabs (mblt-open-runtime, mblt-open-compiler y aries-open-driver). No es un modelo nuevo: las capacidades, el idioma y el entrenamiento son los del LFM3-1.7B original de Liquid AI; el valor anadido esta en la ejecucion eficiente sobre hardware NPU.

El modelo base LFM3 pertenece a la familia Liquid Foundation Models de Liquid AI, con arquitectura hibrida basada en bloques convolucionales de corto alcance (shortconv) e innovaciones de atencion lineal, pensada para reducir el coste de atencion con contextos largos. Con 1.7 mil millones de parametros y soporte para doce idiomas, es adecuado para inferencia en el borde y en entornos de bajo consumo.

Es relevante ahora porque demuestra un flujo completo de despliegue de un LLM de 1.7B sobre una NPU dedicada (MLA100) con metricas publicadas: 30,41 tok/s en generacion (`tg128`), TTFT de 140,8 ms a 128 tokens y 0,791 J/token, con una fidelidad al modelo FP32 original de 97,27 % top-1 en WikiText-2 (KL 0,0023). La licencia, no obstante, es propietaria de Xylolabs para los ficheros compilados y el modelo base mantiene la LFM Open License v1.0, con restriccion comercial para entidades de 10 millones de dolares o mas de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Liquid Foundation Model (shortconv + atencion lineal); modelo base LiquidAI/LFM3-1.7B |
| Parametros totales | 1,7B (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16/O16 (variante Global8); empaquetado `.mxqpack` |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th (12 idiomas) |
| Licencia | xylolabs-proprietary-1.0 (ficheros compilados); modelo base: LFM Open License v1.0 |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES / runtime mblt) |
| Tamano del repositorio | 2,3 GB (bundle `lfm3_1p7b_w8a16o16_global8.mxqpack`: 2,30 GB; DRAM NPU: 1,63 GiB) |
| Hardware objetivo | NPU Mobilint ARIES (MLA100), via `/dev/aries0` |
| Libreria / runtime | `mobilint`; aries-rt v0.2.1+, aries-open-driver 1.15.0, mblt-open-compiler (build previo a v0.1.1) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM3-1.7B, es un Liquid Foundation Model de la familia LFM3 con arquitectura hibrida que combina bloques shortconv (convolucion de corto alcance) y componentes de atencion lineal, disenada para mitigar el coste cuadratico de la atencion estandar en contextos largos. El repositorio de Xylolabs no anade entrenamiento: parte del checkpoint BF16 de Liquid AI (revision f72dfe953f) y aplica cuantizacion de pesos a W8 y activaciones a 16 bits con salidas a 16 bits (W8A16/O16), en una variante denominada Global8, con 8 nucleos para prefill batcheado (`M=64`).

El proceso de compilacion se realiza con mblt-open-compiler (build de desarrollo anterior a la version v0.1.1) y genera el contenedor `.mxqpack` que consume mblt-open-runtime v0.2.1 o superior junto con aries-open-driver 1.15.0. La cuantizacion de pesos menciona un fichero `tensix-bfp-gptq` en enlaces de assets, lo que sugiere una metodologia de cuantizacion tipo GPTQ, aunque la model card no detalla el algoritmo completo de calibracion. No se describen datos de entrenamiento propio, composicion del dataset ni fases de RLHF/DPO adicionales; esos datos corresponden exclusivamente al modelo base de Liquid AI y no aparecen en la informacion disponible. Tampoco se ha documentado una innovacion tecnica de inferencia como decodificacion especulativa en este bundle.

## Capacidades

- Generacion de texto autoregresiva multilingue en los 12 idiomas declarados (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th).
- Conversacion con plantilla de chat: el runtime `aries-rt` v0.2.1 o superior aplica la plantilla de chat del modelo con la opcion `--chat`.
- Razonamiento y respuesta a prompts generales de conocimiento (el ejemplo de la model card es responderse a preguntas como la capital de Francia en una frase).
- Inferencia sobre NPU dedicada con prefill batcheado (`Global8`, M=64) y decodificacion greedy.
- Capacidades especificas de tool calling, function calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo think: no disponibles en la informacion proporcionada.
- El modelo base incluye arquitectura shortconv/atencion lineal orientada a eficiencia en contexto largo, pero el limite de contexto no se publica en la ficha.

## Casos de uso

- Inferencia en el borde sobre NPU: despliegue del bundle en un dispositivo con Mobilint MLA100 usando `aries-rt`, con un consumo medido de 24,06 W y 0,791 J/token, adecuado para estaciones o dispositivos con presupuesto termico y energetico ajustado.
- Asistentes conversacionales multilingues integrados en hardware local: el modelo soporta 12 idiomas y la plantilla de chat se aplica via `--chat`, permitiendo atender usuarios en espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita y tailandes sin depender de la nube.
- Prototipado de aplicaciones de generacion de texto con baja latencia: el TTFT medido de 140,8 ms a 128 tokens y 30,41 tok/s permiten respuestas practicamente en tiempo real para aplicaciones interactivas de escritorio.
- Evaluacion de fidelidad de cuantizacion: los resultados publicados (Wiki KL 0,0023, 97,27 % top-1; Chat KL 0,0031, 96,48 % top-1) sirven como referencia para equipos que quieran medir la degradacion de W8A16/O16 frente al FP32 original en sus propias tareas.
- Fine-tuning y comparativas de impacto energetico: el fichero `npu-benchmarks` y el entorno de medicion (Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS) permiten reproducir pruebas de eficiencia energetica por token para comparar con alternativas en GPU.
- Integracion en pipelines de automatizacion con agentes: la model card ofrece un prompt de «quickstart with agents» para que un agente de programacion ejecute el modelo en `aries-rt`, util para prototipar flujos automatizados de despliegue y pruebas.
- Aplicaciones embebidas de resumen y generacion de texto en ingles y coreano: las mediciones de chat se realizaron sobre prompts EN+KO, de modo que ese par de idiomas es el mejor validado por el autor.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a mediciones de calidad y rendimiento del bundle sobre Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, prefill batcheado Global8 `M=64`), evaluadas sobre WikiText-2 con 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32.

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del bundle | 2,30 GB |
| DRAM de NPU | 1,63 GiB |
| WikiText-2 KL / top-1 | 0,0023 / 97,27 % |
| Chat EN+KO KL / top-1 | 0,0031 / 96,48 % |
| Throughput (`tg128`) | 30,41 tok/s |
| TTFT @128 tokens | 140,8 ms |
| Consumo | 24,06 W |
| Energia por token | 0,791 J/tok |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador requerido: NPU Mobilint ARIES (MLA100), accesible como `/dev/aries0`. No se describe ejecucion en GPU convencional en la informacion disponible.
- Memoria de la NPU: 1,63 GiB de DRAM para el bundle W8A16/O16 Global8; el fichero `.mxqpack` ocupa 2,30 GB en disco y el repositorio 2,3 GB.
- Plataforma de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, conexion PCIe 4.0 x8 y firmware 1.2.8.
- Software necesario: `aries-open-driver` 1.15.0, `aries-rt` v0.2.1 o superior, bundle compilado con mblt-open-compiler (build anterior a v0.1.1).
- Opciones de despliegue: `aries-rt pack-llm <fichero.mxqpack> --chat --prompt ... --max-tokens ...`; el flujo completo se documenta en el Model Zoo run guide de Xylolabs y en `mblt-open-suite`.
- vLLM, llama.cpp, Ollama, TGI: no disponibles para este formato `.mxqpack` en la informacion proporcionada.
- Latencia y throughput medidos: 30,41 tok/s en `tg128`, TTFT de 140,8 ms a 128 tokens, 24,06 W de consumo y 0,791 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-Mobilint-ARIES | 1,7B | no disponible | `.mxqpack`, NPU Mobilint ARIES (MLA100) | xylolabs-proprietary-1.0 (compilados); LFM Open License v1.0 (base) | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | safetensors/BF16, GPU/CPU con Hugging Face | LFM Open License v1.0 | Hugging Face (revision f72dfe953f) |
| Alternativas de 1-2B en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

Las unicas dos entradas directamente comparables son el bundle de Xylolabs y su modelo base LiquidAI/LFM3-1.7B: el primero esta optimizado para una NPU concreta y tiene licencia propietaria adicional, mientras que el segundo es un checkpoint general con licencia abierta. No se dispone de datos de otros modelos cuantizados para NPU MLA100 en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de hardware restringido: el bundle solo se ejecuta en NPU Mobilint ARIES (MLA100) con `aries-open-driver` 1.15.0 y `aries-rt` v0.2.1 o superior; no sirve en GPU ni CPU sin rehacer la compilacion.
- La version de `aries-rt` importa: con versiones anteriores a v0.2.1, `--chat` no aplica la plantilla de chat del modelo.
- Licencia dual: los ficheros compilados y los textos estan bajo la Xylolabs Proprietary License 1.0; el modelo base mantiene la LFM Open License v1.0. El uso comercial por entidades con 10 millones de dolares o mas de ingresos anuales requiere licencia separada de Liquid AI, Inc.
- No afiliacion oficial: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Fidelidad cuantizada: aunque el top-1 es alto (97,27 % en WikiText-2 y 96,48 % en chat EN+KO), existe una degradacion pequena frente al FP32 original; en tareas sensibles conviene validar.
- Sesgos y alucinaciones: la model card no documenta analisis de sesgos ni tasas de alucinacion; como LLM de 1,7B, el riesgo de alucinacion existe y debe mitigarse con validacion.
- Idioma y contexto: la evaluacion de chat solo cubre EN+KO, asi que el rendimiento en el resto de idiomas (incluido el espanol) no esta validado en la informacion disponible; la longitud de contexto no se publica.
- Reputacion: el repositorio tiene 0 descargas y 0 likes en la fecha de la ficha; no es un bundle ampliamente probado por la comunidad.
- Reconstruccion reciente: el 2026-12-28 se reconstruyo el fichero `.mxqpack` sin cambios en pesos, tamano ni resultados; descargas previas siguen funcionando.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f72dfe953f534820b0cbbbff63b003fd2d43ced5
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-1.7b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Compilador mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Paper citado en tags (arXiv 2612.00514): https://arxiv.org/abs/2612.00514
- Referencia GPTQ (asset del autor): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
