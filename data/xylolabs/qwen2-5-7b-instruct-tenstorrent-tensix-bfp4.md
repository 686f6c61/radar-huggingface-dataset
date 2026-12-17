# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen/Qwen2.5-7B-Instruct, publicada por Xylolabs y empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo aplica cuantizacion en bloque de punto flotante (block floating point) con formato `bfloat4_b` en las capas MLP y `bfloat8_b` en la atencion, manteniendo el resto de tensores en `bf16`, y los pesos se distribuyen como tiles Tensix empaquetados en lugar de safetensors convencionales.

Su relevancia radica en que permite ejecutar un modelo de 7.000 millones de parametros en hardware NPU de Tenstorrent con un consumo medido de 75,6 W y una tasa de decodificacion de 57,32 tokens/s en un Blackhole p300c, con una divergencia media de KL de 0,0470 frente al modelo en BF16. El repositorio ocupa 13,2 GB e incluye dos precisiones (BFP4 y BFP8) en carpetas separadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct), pesos empaquetados como tiles Tensix |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`) y BFP8 (atencion y MLP `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Ingles (segun la model card); los calculos de KL incluyen texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); convertibles a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-7B-Instruct original. La innovacion principal no reside en un reentrenamiento, sino en el esquema de cuantizacion en bloque de punto flotante (block floating point) aplicado a los pesos y en el empaquetado en tiles nativos de Tensix. En la variante BFP4, las capas MLP usan `bfloat4_b`, las capas de atencion usan `bfloat8_b` y el resto de parametros permanecen en `bf16`; en BFP8, atencion y MLP usan `bfloat8_b`. La model card reporta una divergencia media de KL frente a BF16 de 0,0470 para BFP4 y 0,00158 para BFP8, medida sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo fases de RLHF o DPO. La cuantizacion se realiza mediante herramientas de Xylolabs (tensix-bfp-gptq), y el modelo se ejecuta con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y generacion de codigo (capacidades del modelo base; no se detallan evaluaciones especificas en la informacion disponible).
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante tiles empaquetados.
- Dos niveles de precision seleccionables por carpeta: BFP4 (menor huella, 6,269 GB empaquetados) y BFP8 (mayor fidelidad, 9,121 GB empaquetados).
- Conversion a BF16 para inspeccion o ejecucion en otras plataformas mediante `tensix-bfp-gptq`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: desplegar el modelo en un Blackhole p300c con limite de placa de 180 W, obteniendo 57,32 tokens/s en decodificacion (tg128) con un consumo sostenido de 75,6 W y 1,305 J/token en BFP4.
- Servicio de generacion de texto en ingles en entornos con restricciones energeticas: el modelo permite atender peticiones de texto con una divergencia de KL de 0,0470 frente a BF16, adecuada para tareas de generacion general.
- Evaluacion de cuantizacion en hardware Tensix: comparar BFP4 frente a BFP8 usando la metrica de KL y las tasas de prefill (4.277,98 frente a 3.901,02 tok/s en pp512) para decidir el equilibrio precision/rendimiento.
- Prototipado de pipelines de inferencia con `tensix-runner`: validar la coincidencia greedy-32 frente a transformers (31+1/32 en BFP4, 32/32 en BFP8) antes de pasar a produccion.
- Investigacion sobre block floating point: usar los pesos empaquetados y las herramientas de despaquetado a BF16 para estudiar el impacto de la cuantizacion en capas de atencion y MLP.
- Despliegue en entornos con memoria limitada: la variante BFP4 ocupa 6,269 GB empaquetados frente a 9,121 GB de BFP8, lo que facilita su carga en dispositivos con presupuesto de memoria reducido.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple (MTP desactivado), con `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470` y TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) | KL medio a BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 | 0,0470 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 | 0,00158 |

La coincidencia greedy-32 frente a transformers es de 31+1/32 en BFP4 y 32/32 en BFP8, con PCC por capa >= 0,999817. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); el rendimiento reportado corresponde a un Blackhole p300c con limite de placa de 180 W.
- Huella de pesos empaquetados: 6,269 GB para BFP4 y 9,121 GB para BFP8; el repositorio completo ocupa 13,2 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (los pesos estan disenados para memoria de Tensix, no para GPU convencional).
- GPU recomendadas: no aplica; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; despaquetado a BF16 con `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 4.277,98 tok/s (BFP4) y 3.901,02 tok/s (BFP8); decodificacion tg128 de 57,32 tok/s (BFP4) y 44,58 tok/s (BFP8); decodificacion d4096 de 54,28 tok/s (BFP4) y 41,66 tok/s (BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 (este) | 7B | No disponible | 57,32 tok/s tg128 en Blackhole p300c; KL 0,0470 a BF16 | Apache 2.0 | Hugging Face, 101 descargas |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP8 | 7B | No disponible | 44,58 tok/s tg128 en Blackhole p300c; KL 0,00158 a BF16 | Apache 2.0 | Incluido en el mismo repositorio |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible | Referencia BF16; no se reportan tasas en esta informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma soportado, aunque la evaluacion de KL incluye texto en coreano; el rendimiento multilingue no esta garantizado.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0470 frente a BF16, muy superior a la de BFP8 (0,00158); en tareas sensibles a la precision puede ser insuficiente.
- El modelo esta empaquetado como tiles Tensix y no es directamente ejecutable con transformers, vLLM, llama.cpp ni Ollama; requiere `tensix-runner` y `tensix-kernels`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Los datos de rendimiento corresponden a una configuracion concreta (Blackhole p300c, batch 1, MTP desactivado, versiones especificas de software); otras configuraciones pueden variar.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que la calidad en tareas especificas no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
