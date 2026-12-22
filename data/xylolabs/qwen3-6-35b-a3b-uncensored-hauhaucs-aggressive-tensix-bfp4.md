# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantizacion en block-floating-point (`bfloat4_b`) del checkpoint HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, derivado a su vez de Qwen/Qwen3.6-35B-A3B. El objetivo es ejecutar un modelo MoE de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la pila `tt-metal`/`ttnn`, con pesos de 4 bits en bloque y proyecciones criticas en `bf16`.

La ficha corresponde a una variante solo texto: se ha eliminado la torre de vision y la capa MTP del modelo original. La cuantizacion se genero a partir del checkpoint de referencia `Q8_K_P` (revision `f12a584f`), y el autor reporta una divergencia KL media de 0,04970 con un 89,90 % de coincidencia top-1 frente a esa referencia dequantizada sobre 8.188 tokens de texto en ingles y coreano. El checkpoint ocupa 20,991 GB y se distribuye con licencia Apache 2.0.

Su relevancia radica en dos factores: es una de las pocas cuantizaciones BFP4 publicas orientadas especificamente al stack de Tenstorrent, y parte de una variante "uncensored" con ajuste agresivo que reduce el rechazo en dominios sensibles a cambio de una perdida medida de entre 0,12 y 1,59 puntos porcentuales en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, Gated DeltaNet y expertos enrutados y compartidos (`qwen3_5_moe`) |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` (4 bits en bloque); proyecciones criticas en `bf16` |
| Idiomas soportados | no disponible (evaluacion de precision en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo `qwen3_5_moe` que combina capas de atencion con Gated DeltaNet, una arquitectura de estado recurrente lineal que reduce el coste de contexto largo respecto a la atencion completa. Los expertos enrutados y los expertos compartidos se cuantizan en `bfloat4_b`, mientras que las puertas de los expertos compartidos, `lm_head`, los embeddings y las normas permanecen en `bf16`. El mapa de cuantizacion por proyeccion se documenta en `quant4.json`.

Esta variante concreta es solo texto: no incluye la torre de vision ni la capa MTP (multi-token prediction) del modelo original. La cuantizacion se obtiene dequantizando el checkpoint `Q8_K_P` tomado como referencia. El ajuste "HauhauCS Aggressive" proviene del checkpoint intermedio, que a su vez deriva del Qwen3.6-35B-A3B oficial; no se detallan en la informacion disponible los datos de entrenamiento del modelo base, el numero de tokens vistos ni si se empleo RLHF o DPO. Tampoco se documenta el metodo exacto de calibracion de la cuantizacion BFP4.

## Capacidades

- Generacion de texto conversacional en formato chat mediante plantilla de mensajes.
- Razonamiento y matematicas: el modelo base obtiene 86,88 % en GSM8K (5-shot) y 80,90 % en MMLU en la variante uncensored.
- Codigo e instrucciones: IFEval con 83,18 % en estricto de prompt y 88,85 % en estricto de instruccion.
- Modo thinking: la evaluacion se realizo con "thinking off"; no se documentan resultados con el modo activado.
- Capacidad multilingue: no confirmada; la evaluacion de precision de la cuantizacion usa texto en ingles y coreano.
- Sin vision ni audio: la torre de vision fue eliminada en esta variante.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Comportamiento "uncensored": menor tasa de rechazo en dominios sensibles, con penalizacion medida en benchmarks estandar.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el checkpoint esta disenado para ejecutarse sobre NPUs Tensix (Blackhole y Wormhole) con `tt-metal` y `ttnn`, lo que permite servir inferencia de un MoE de 35B en hardware alternativo a GPU sin reentrenar ni recalibrar.
- Inferencia de bajo coste con expertos dispersos: al activar solo 3B de los 35B parametros, el coste por token es reducido, adecuado para servicios de chat multi-turno con volumen alto siempre que el contexto requerido encaje en la ventana no documentada.
- Generacion de codigo y asistencia tecnica: los resultados de IFEval (83,18 % / 88,85 %) y GSM8K (85,90 %) lo hacen util para asistentes de programacion y resolucion de problemas matematicos en entornos de desarrollo.
- Evaluacion de cuantizacion BFP4: el repositorio publica KL media (0,04970) y coincidencia top-1 (89,90 %) frente a la referencia `Q8_K_P`, por lo que sirve como caso de estudio para medir el impacto de la cuantizacion en bloque en modelos MoE.
- Investigacion sobre alineacion y rechazo: la variante "uncensored" con ajuste agresivo permite estudiar el compromiso entre utilidad en dominios sensibles y degradacion en benchmarks (entre 0,12 y 1,59 pp).
- Prototipado en entornos sin GPU: al ocupar 20,991 GB en BFP4, cabe en memoria unificada de placas Tensix de gama media y en configuraciones de GPU consumer de 24 GB o mas, facilitando pruebas locales.
- Pipelines de generacion de texto en produccion: la integracion con `transformers` (`AutoModelForCausalLM`, `device_map="auto"`) permite sustituir el checkpoint en servicios existentes sin cambiar el codigo de inferencia.

## Benchmarks y rendimiento

Precision de la cuantizacion BFP4 frente al checkpoint `Q8_K_P` dequantizado, sobre 8.188 tokens de texto en ingles y coreano:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

Comparativa de capacidad entre el modelo base `Qwen/Qwen3.6-35B-A3B` y el checkpoint uncensored dequantizado, evaluados en BF16 con vLLM, decodificacion greedy (`temperature=0`), thinking desactivado y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

No se han publicado resultados de benchmarks para el checkpoint BFP4 en las tareas de capacidad; los datos anteriores corresponden al checkpoint uncensored dequantizado en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,991 GB en BFP4 segun el tamano publicado del checkpoint; con overhead de activaciones y KV cache, se recomienda al menos 24 GB.
- GPU recomendadas: no disponible para este checkpoint concreto; el modelo esta orientado a NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante `tt-metal` y `ttnn`.
- GPU consumer: por tamano, cabe en tarjetas de 24 GB o mas (por ejemplo, RTX 4090 o RTX 3090), aunque la ejecucion en GPU no esta documentada para esta cuantizacion BFP4.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (ejemplo incluido en la model card); `vLLM` se cita para la evaluacion del checkpoint dequantizado en BF16, no para el BFP4; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 | 35B totales / 3B activos (no verificado) | no disponible | KL 0,04970 y top-1 89,90 % frente a `Q8_K_P` | Apache 2.0 | Hugging Face, 1.186 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos (no verificado) | no disponible | MMLU 80,90 %, GSM8K 85,90 % (BF16) | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | MMLU 82,36 %, GSM8K 86,88 % (BF16) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04970 y pierde un 10,10 % de coincidencia top-1 frente a la referencia `Q8_K_P`; no se han medido los benchmarks de capacidad directamente sobre el checkpoint BFP4.
- El ajuste "uncensored" y "aggressive" reduce el rechazo en dominios sensibles y degrada el rendimiento entre 0,12 y 1,59 pp en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval; puede producir contenido inapropiado o no alineado con politicas de uso.
- Es una variante solo texto: no dispone de torre de vision ni de capa MTP, por lo que no admite tareas de imagen-texto.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los idiomas soportados no estan documentados; la evaluacion de precision solo cubre ingles y coreano.
- El recuento de parametros (35B totales, 3B activos) procede del identificador del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El soporte de tool calling, function calling y agentes no esta documentado.
- La ejecucion esta pensada para el stack Tenstorrent (`tt-metal`/`ttnn`); el soporte en GPU o en otros runtimes no esta garantizado.
- El proyecto es una iniciativa comunitaria independiente y no cuenta con el respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La model card incluye un repositorio de referencia distinto (`hletrd/...-Tenstorrent-Tensix`) en el ejemplo de codigo, lo que puede generar confusion sobre el identificador correcto al cargar el modelo.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base intermedio: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio citado en el ejemplo de codigo: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Mapa de cuantizacion: quant4.json (referenciado en la model card, sin URL directa disponible)
