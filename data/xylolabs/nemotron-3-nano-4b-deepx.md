# Xylolabs/Nemotron-3-Nano-4B-DEEPX

## Resumen

Nemotron-3-Nano-4B-DEEPX es una implementacion cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante DXNN y el runtime dx-open-runtime. El modelo base sigue una arquitectura hibrida Nemotron de tipo Mamba-2 con atencion, con aproximadamente 4.000 millones de parametros, pensada para generacion de texto en el borde (edge) con un consumo de memoria reducido.

La relevancia de esta variante radica en que reparte la carga de computo: las proyecciones y la LM head se ejecutan en la NPU con pesos GPTQ de 8 bits, mientras que el host ejecuta el escaneo Mamba-2, la atencion, las normalizaciones y las ocho entradas mayores de down y out por token. Con ello se consigue inferencia local sobre hardware de bajo consumo (DX-M1 M.2, PCIe 3.0 x4) con decodificacion de 9,2 a 10,5 tokens por segundo y una huella de 2,53 a 3,36 GiB en la tarjeta.

Es un proyecto comunitario independiente, no afiliado a DEEPX ni a NVIDIA, publicado el 17 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. No registra descargas ni likes en el momento de la consulta, por lo que debe tratarse como un artefacto reciente y poco rodado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 con atencion (modelo base Nemotron-3-Nano-4B) |
| Parametros totales | Aproximadamente 4B (segun denominacion del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como limite oficial; los ejemplos y benchmarks usan ctx 2048 y prompts de 128 y 512 tokens |
| Tipos de cuantizacion | GPTQ de 8 bits en la build principal; build t6 con mayoria de proyecciones a 6 bits y 14 a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | nvidia-nemotron-open-model-license (heredada del modelo base) |
| Formato de pesos | Grafos DXNN para NPU DEEPX DX-M1, empaquetado en `pack` y `graphs`; runtime dxrt / dx-open-runtime |

## Arquitectura y entrenamiento

El modelo base, nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, emplea una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion, un diseno orientado a secuencias largas con coste de memoria subcuadratico en las capas de estado. La model card de esta variante no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo original y no aparecen en la informacion disponible.

La innovacion tecnica principal de esta implementacion es la particion NPU/host: las proyecciones (QKV, up, down, gate) y la LM head se ejecutan en el DX-M1 con pesos GPTQ de 8 bits, mientras que el host asume el escaneo recurrente Mamba-2, la atencion, las normalizaciones y la seleccion de las ocho entradas mayores de down y out por token (mecanismo de outliers). La build `t6/` reduce la mayoria de proyecciones a 6 bits y 14 de ellas a 4 bits, lo que aumenta la decodificacion un 13 por ciento a cambio de multiplicar por tres o cuatro la divergencia KL respecto al modelo BF16. Los grafos de prompt (prompt graphs) reducen el prefill de un prompt de 128 tokens de 12,7 s a 2,3 s.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (los benchmarks usan 128 tokens greedy).
- Razonamiento basico y respuestas conversacionales; la model card evalua 33 respuestas planas y 7 con modo de pensamiento mediante etiquetas think.
- Formato de chat con etiquetas `<|im_start|>` y `<|im_end|>` (estilo ChatML).
- Ejecucion en NPU de borde DEEPX DX-M1 con pesos cuantizados a 8 bits (o 6/4 bits en la build t6).
- Prefill acelerado mediante grafos de prompt.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni multilingueismo en la informacion disponible.
- No se documenta un modo thinking formal como funcionalidad empaquetada, aunque la evaluacion incluye 7 respuestas con etiquetas think.

## Casos de uso

- Inferencia local en dispositivos de borde: el modelo cabe en 2,53 a 3,36 GiB sobre la NPU DX-M1 M.2, lo que permite generacion de texto en equipos sin GPU dedicada.
- Asistentes personales sin conexion: los grafos de prompt permiten prefill de 512 tokens en 9,38 a 9,46 s y decodificacion de 9,2 a 10,5 tokens/s, adecuado para respuestas breves interactivas.
- Clasificacion y resumen de documentos cortos: con 2048 tokens de contexto se pueden procesar articulos o correos completos en un solo prompt.
- Prototipado de aplicaciones con runtime propio: el repositorio dx-open-runtime proporciona un flujo reproducible (instalacion, descarga y ejecucion con `dx_open_vlm`) para integracion en pipelines de investigacion.
- Evaluacion de cuantizacion: las dos builds (8 bits y t6 6/4 bits) permiten medir el compromiso entre velocidad y calidad (KL de 0,0030 frente a 0,0089 en WikiText-2).
- Demo de razonamiento con etiquetas think: el modelo dota de un formato comun para activar o inhibir el modo thinking en ajustes de desarrollo.
- Investigacion de arquitecturas hibridas SSM-atencion: el modelo permite estudiar Mamba-2 en un entorno de borde real con restos de atencion ejecutados en CPU.

## Benchmarks y rendimiento

Medidos en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, prompt de WikiText-2, 128 tokens greedy, media de 5 ejecuciones desde <= 70 °C, con KL y top-1 frente al modelo BF16.

| Metrica | Build principal | Build t6 |
|---|---|---|
| Decodificacion | 9,2 tokens/s (109,2 ms) | 10,5 tokens/s (95,0 ms) |
| Tiempo a primer token (prompt 128 / 512) | 2,27 / 9,46 s | 2,23 / 9,38 s |
| WikiText-2 KL / top-1 | 0,0030 / 96,8% | 0,0089 / 95,4% |
| Chat KL / top-1 | 0,0021 / 98,7% | 0,0082 / 96,6% |
| Respuestas (33 planas + 7 con think; BF16: 29, 7) | 29, 7 | 29, 7 |
| Memoria en la tarjeta | 3,36 GiB (8 bits) | 2,53 GiB (mayoria 6 bits) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1, en formato M.2 y con enlace PCIe 3.0 x4.
- Host x86-64 con Ubuntu 26.04, AVX2/FMA y curl; el ejemplo usa un Ryzen 5 9600X con 6 hilos.
- Memoria del host: los outliers map ocupan 2,35 GB (mapa de outliers con `--outliers`).
- Memoria en la tarjeta: 3,36 GiB en la build principal (8 bits) y 2,53 GiB en la build t6 (mayoria 6 bits).
- No se documenta compatibilidad con GPUs NVIDIA, AMD ni Apple Silicon en la informacion disponible.
- Despliegue: exclusivamente via dx-open-runtime v0.7.4 (dxrt), con binario `dx_open_vlm`, paquetes `pack` y `graphs`, y flags `--outliers`, `--prefill`, `--ctx`, `--max-new`, `--threads`.
- Descarga: paquete de aproximadamente 20,4 GB en Hugging Face.
- Latencia y throughput: 109,2 ms por token (build principal) y 95,0 ms (t6); primer token en 2,27 s para 128 tokens de prompt y 9,46 s para 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-DEEPX | ~4B (Mamba-2 hibrido) | No disponible (uso 2048) | 9,2-10,5 tok/s en DX-M1; KL 0,0021-0,0089 frente a BF16 | nvidia-nemotron-open-model-license | Hugging Face, runtime propio |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B (mismo base) | No disponible | Referencia de calidad, sin datos de throughput | nvidia-nemotron-open-model-license | Hugging Face |
| Otros modelos de 4B para borde (p. ej. Llama 3.2 3B, Phi-3.5-mini, Qwen2.5-3B) | 3-3,8B | 8K-128K segun modelo | No comparables directamente: ejecucion en GPU/CPU con llama.cpp, vLLM u Ollama | Licencias variadas (Llama, MIT, Apache 2.0) | Amplia |

La comparativa detallada con modelos alternativos no esta disponible en la informacion proporcionada; solo se puede contrastar con el modelo base BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser una cuantizacion del modelo base, hereda los sesgos del modelo original, sin evaluacion especifica.
- Riesgo de alucinacion: la evaluacion solo reporta 33 respuestas planas y 7 con think (29 y 7 correctas en este caso), por lo que la cobertura de calidad es limitada.
- La build t6 multiplica por tres o cuatro la divergencia KL frente a BF16 (0,0089 frente a 0,0030 en WikiText-2), lo que puede degradar tareas sensibles a la precision.
- La ejecucion depende de hardware DEEPX DX-M1 y del runtime dx-open-runtime v0.7.4; no es portable a GPU ni a los runtimes habituales (vLLM, llama.cpp, Ollama, TGI).
- La licencia nvidia-nemotron-open-model-license impone condiciones propias de NVIDIA; deben revisarse el LICENSE y el NOTICE antes de cualquier uso comercial.
- El proyecto es una iniciativa comunitaria independiente, no avalada por DEEPX ni NVIDIA, con 0 descargas y 0 likes en el momento de la consulta; el soporte y la madurez son incipientes.
- La longitud de contexto no se especifica; los ejemplos y benchmarks usan 2048 y prompts de hasta 512 tokens.
- No se documentan idiomas soportados, tool calling ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX (archivo BENCHMARKS.md)
- Licencia: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX (archivo LICENSE)
- Aviso legal: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX (archivo NOTICE)
