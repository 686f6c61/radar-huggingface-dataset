# refinefuture-ai/Qwen3.5-0.8B-REFFT

## Resumen

Qwen3.5-0.8B-REFFT es una distribucion cuantizada en formato propietario REFFT (formato `refft.hexagon.pipeline.v1`) del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario refinefuture-ai. Su proposito es ejecutar el modelo de 0,8 mil millones de parametros sobre el acelerador Hexagon v73 integrado en el SoC Qualcomm IQ-9075 / QCS9075, mediante el runtime `refft-hexagon` con ABI C pura v2.

La cuantizacion aplicada es W4A16: pesos en 4 bits con activaciones en 16 bits, orientada a reducir la huella de memoria y aprovechar la unidad DSP (CDSP1) del chip. El repositorio ocupa 1,1 GB y contiene un unico artefacto `Qwen3.5-0.8B-w4a16-cabiv2-20261220.refft`, con hash de cableado `bf1e44b40eaaa1e0`. La licencia declarada es Apache 2.0, heredada del modelo base.

Es relevante ahora porque muestra un patron de despliegue en el borde (edge) para modelos de lenguaje pequenos sobre hardware Qualcomm, con metricas verificadas en dispositivo: carga en 2798 ms, TTFT de 21,5 ms y 84,55 tokens por segundo. No es un modelo nuevo ni un fine-tune adicional: es un empaquetado cuantizado especifico de plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la CLI de ejemplo usa `--context=128`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | REFFT (`refft.hexagon.pipeline.v1`), ABI C v2, hash de cableado `bf1e44b40eaaa1e0` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B en la informacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas de atencion o dimension de embeddings. Tampoco hay datos sobre el dataset de entrenamiento, numero de tokens, composicion, ni si se aplico RLHF, DPO u otro metodo de alineamiento.

Lo que si documenta la model card es la capa de empaquetado: el artefacto se distribuye como bundle REFFT con formato `refft.hexagon.pipeline.v1`, ABI C pura v2 y un hash de cableado (`bf1e44b40eaaa1e0`) que permite verificar la integridad del binario. El pipeline esta verificado sobre Qualcomm IQ-9075 / QCS9075 (CDSP1, Hexagon v73). No hay informacion sobre tecnicas de decodificacion especulativa, atencion lineal u otras optimizaciones aplicadas en la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva mediante el runtime `refft-hexagon` en modos `bench`, `cli` y `serve`.
- Inferencia en dispositivo sobre el DSP Hexagon v73 del SoC Qualcomm IQ-9075 / QCS9075 (CDSP1).
- Servicio HTTP local mediante el subcomando `serve` (puerto configurable, por ejemplo 8080).
- Ejecucion por lotes de benchmarks con `--prompt_ids`, `--max_new_tokens` y `--context` configurables.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, modo thinking ni multilingues especificas en la informacion disponible; dependen del modelo base Qwen/Qwen3.5-0.8B, cuyas capacidades no se detallan aqui.

## Casos de uso

- Inferencia en el borde sobre hardware Qualcomm: el bundle esta verificado en IQ-9075 / QCS9075 con 84,55 tokens por segundo y TTFT de 21,5 ms, lo que permite ejecutar un modelo de 0,8B en dispositivos embebidos sin GPU dedicada.
- Asistentes locales de baja latencia: el TTFT de 21,5 ms y la carga en 2798 ms hacen viable un asistente conversacional en dispositivo para tareas cortas (autocompletado, respuestas breves, clasificacion de intenciones).
- Servicio HTTP local en dispositivo: el subcomando `serve` expone el modelo en un puerto local, util para integrarlo en aplicaciones de borde que necesiten una API compatible con HTTP sin salir del dispositivo.
- Validacion y benchmarking de pipelines: el subcomando `bench` con `--prompt_ids`, `--max_new_tokens` y `--context` permite medir throughput y latencia de forma reproducible sobre el DSP.
- Prototipado de cuantizacion W4A16 en Hexagon: el bundle sirve como referencia para evaluar el impacto de pesos en 4 bits y activaciones en 16 bits sobre el acelerador CDSP1.
- Integracion en pipelines de CI para verificar el hash de cableado `bf1e44b40eaaa1e0` y la compatibilidad de ABI C v2 antes de desplegar en produccion.

## Benchmarks y rendimiento

Metricas de ejecucion verificadas en dispositivo (Qualcomm IQ-9075 / QCS9075, CDSP1, Hexagon v73):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2798 ms |
| TTFT (time to first token) | 21,5 ms |
| Throughput | 84,55 tokens/s |
| Contexto usado en la prueba | 128 |
| Tokens nuevos maximos en la prueba | 12 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm IQ-9075 / QCS9075 con Hexagon v73 (CDSP1). El bundle esta verificado en esa plataforma.
- VRAM estimada: no disponible. El artefacto ocupa 1,1 GB en disco y se ejecuta sobre el DSP del SoC, no sobre GPU convencional.
- GPU recomendadas: no aplica; el runtime `refft-hexagon` es especifico de Hexagon. No se documenta soporte para A100, H100, RTX 4090 ni otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato REFFT no es GGUF ni safetensors y no se indica conversor a otros formatos.
- Opciones de despliegue: runtime `refft-hexagon` con subcomandos `bench`, `cli` y `serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 21,5 ms y 84,55 tokens/s medidos en IQ-9075 / QCS9075 con contexto 128 y 12 tokens nuevos; carga del bundle en 2798 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-REFFT | 0,8B | no disponible | REFFT (W4A16) | Apache 2.0 | Hexagon v73 (IQ-9075 / QCS9075) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Apache 2.0 | Generica (segun runtime) |
| Otras alternativas de 0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base Qwen/Qwen3.5-0.8B, del que este bundle deriva. No se dispone de datos de otros modelos comparables de 0,8B en la informacion proporcionada.

## Limitaciones y advertencias

- El formato REFFT (`refft.hexagon.pipeline.v1`) es propietario y esta atado al runtime `refft-hexagon` y al ABI C v2; no es portable a vLLM, llama.cpp, Ollama, TGI ni a GPU convencionales.
- La ejecucion esta verificada unicamente en Qualcomm IQ-9075 / QCS9075 (CDSP1, Hexagon v73); el comportamiento en otras revisiones de Hexagon no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas sensibles; no se publican evaluaciones de calidad que permitan cuantificar esa perdida.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B y del runtime `refft-hexagon`, cuyo licenciamiento no se detalla.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado; el soporte de la comunidad es minimo.
- El contexto usado en las pruebas de referencia es de 128 tokens; no se documenta la longitud de contexto maxima soportada.

## Enlaces

- Hugging Face: https://huggingface.co/refinefuture-ai/Qwen3.5-0.8B-REFFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
