# Xylolabs/Ling-3.2-air-Strata-tt-model

## Resumen

Ling-3.2-air-Strata-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje inclusionAI/Ling-3.2-air sobre hardware Tenstorrent Blackhole, en concreto sobre una configuracion P300x2 con cuatro chips Blackhole conectados en anillo 1x4. No es un modelo entrenado desde cero: es una adaptacion cuantizada y empaquetada del modelo base de inclusionAI, con pesos almacenados en un formato propio de Strata (EP4) y servida mediante un servidor HTTP compatible con la API de OpenAI.

El modelo base Ling-3.2-air es un transformer de tipo mixture-of-experts (MoE) con atencion multi-head latente (MLA) y atencion lineal KDA (Kimi Delta Attention), disenado para generacion de texto. Este bundle anade la capa de ejecucion en Tenstorrent: kernels Tensix, runner y un gestor de modelos (`tt-model`) que descarga, sirve y comprueba el modelo en un TT-QuietBox 2.

Su relevancia es practica: demuestra que un MoE de gran tamano puede servirse en aceleradores Tenstorrent con paralelismo tensor (TP4) y experto (EP4), ofreciendo una alternativa no-GPU con metricas publicadas de latencia y consumo (TTFT de 885 ms, 86,45 tokens/s, 189,6 W y 2,193 J/token con ISL 512 y OSL 128). El contexto por defecto es de 4.224 tokens y el despliegue es de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (multi-head latent attention) y KDA (atencion lineal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (por defecto en este bundle) |
| Tipos de cuantizacion | no disponible (pesos Strata EP4 empaquetados; cuantizacion del base marcada como `quantized`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y servidor del bundle Apache-2.0 |
| Formato de pesos | Strata weight store local (~260 GB en NVMe); pesos cargados desde inclusionAI/Ling-3.2-air (commit d2c0f18ceafe) |

## Arquitectura y entrenamiento

El modelo subyacente, inclusionAI/Ling-3.2-air, emplea una arquitectura MoE con atencion multi-head latente (MLA) y KDA, dos mecanismos orientados a reducir el coste de atencion en contextos largos. Los tags del bundle confirman `moe`, `mla` y `kda`, ademas de `thin` y `tp4-ep4`, que describen la estrategia de paralelismo usada en el despliegue: tensor parallelism de grado 4 y expert parallelism de grado 4 sobre cuatro chips Blackhole.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El bundle en si no entrena: cuantiza y empaqueta los pesos del modelo base en un almacen Strata EP4 (unos 260 GB en NVMe en el primer arranque) y los ejecuta con `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`. La carga en frio de los pesos en la GDDR6 de los cuatro chips tarda aproximadamente 64 segundos una vez empaquetado el almacen. El bundle expone un servidor HTTP compatible con OpenAI y usa decodificacion trazada simple (MTP desactivado).

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI.
- Razonamiento y generacion de codigo y matematicas, heredados del modelo base (sin datos especificos publicados en el bundle).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo thinking, vision o audio no disponibles; el bundle es solo texto.
- Restriccion operativa: `max_num_seqs: 1`, es decir, un unico usuario concurrente.

## Casos de uso

- Evaluacion de hardware Tenstorrent en produccion: servir Ling-3.2-air sobre un TT-QuietBox 2 para medir TTFT, throughput y consumo energetico reales (189,6 W, 2,193 J/token) antes de comprometer un despliegue mayor.
- Prototipado de inferencia MoE en aceleradores no-GPU: validar que un MoE con MLA y KDA funciona con TP4+EP4 sobre cuatro chips Blackhole usando `tt-model serve`.
- Servicio de chat de un solo usuario en entornos de laboratorio: el limite `max_num_seqs: 1` encaja en estaciones de trabajo individuales o demos internas donde la concurrencia no es requisito.
- Banco de pruebas de cuantizacion: comparar la calidad de las salidas del bundle Strata EP4 frente al modelo base inclusionAI/Ling-3.2-air en tareas de generacion de texto.
- Investigacion sobre eficiencia energetica: usar las metricas de J/token publicadas para estudiar alternativas de bajo consumo frente a GPUs en cargas de decodificacion de un solo flujo.
- Integracion en pipelines con cliente OpenAI: al exponer un servidor compatible con OpenAI en el puerto 20000, cualquier cliente existente puede apuntar a el sin cambios de codigo.
- Despliegue reproducible con `tt-model`: usar `tt-model pull/serve/check/stop` para versionar y arrancar el modelo con commits fijados de kernels y runner.

## Benchmarks y rendimiento

Datos de rendimiento del bundle publicados en la model card (perfil p300x2, TT-QuietBox 2 con 4 chips Blackhole p300c, anillo 1x4, 125 W TDP por chip, batch 1, decodificacion trazada simple con MTP desactivado, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 885,0 | 578,46 | 86,45 | 189,6 | 2,193 |

Nota adicional de la model card: con d4096 el throughput de generacion baja a 84,52 tok/s y el uso de memoria es de 17,50 GiB por chip. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole en anillo 1x4 (TT-QuietBox 2 o 2 x p300c). No funciona en GPU ni en CPU.
- Memoria: 17,50 GiB por chip en el perfil medido; almacen Strata EP4 de aproximadamente 260 GB en NVMe en el primer arranque.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`; `install.sh` instala SFPI 7.96.0 en el venv del bundle si hace falta.
- Despliegue: `tt-model` (tenstorrent/tt-model-manager) con `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de ejecucion de este bundle, aunque la etiqueta `vllm` aparece en los tags.
- Latencia y throughput: TTFT de 885 ms, 86,45 tok/s de generacion y 578,46 tok/s de prefill con ISL 512 y OSL 128 en batch 1.
- Carga en frio: aproximadamente 64 segundos para cargar los pesos en la GDDR6 de los cuatro chips una vez empaquetado el almacen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Strata-tt-model (este bundle) | no disponible | 4.224 tokens | 86,45 tok/s, 2,193 J/token en TT-QuietBox 2 | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, requiere 4 Blackhole |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otros MoE de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la informacion proporcionada solo cubre este bundle y su modelo base.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no hay soporte para GPU, CPU ni configuraciones menores.
- Primer arranque: construye un almacen Strata EP4 local de unos 260 GB en NVMe a partir de los pesos upstream, salvo que se pase un directorio `--store` existente.
- Solo texto y un unico usuario concurrente (`max_num_seqs: 1`), con contexto por defecto de 4.224 tokens.
- Carga en frio de aproximadamente 64 segundos en la GDDR6 de los cuatro chips.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo base de generacion de texto, aplican los riesgos habituales de un LLM.
- Licencia: los pesos conservan la licencia MIT de inclusionAI/Ling-3.2-air; los scripts y el servidor del bundle son Apache-2.0. Verificar el cumplimiento de ambas al redistribuir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El bundle fija commits concretos de `tensix-runner`, `tensix-kernels` y `tt-strata` (fuente de 2026-12-13), por lo que la reproducibilidad depende de esas versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-Strata-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-strata-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- XylolabsInc/tt-strata: https://github.com/XylolabsInc/tt-strata
- XylolabsInc/tensix-runner: https://github.com/XylolabsInc/tensix-runner
- XylolabsInc/tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- XylolabsInc/tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
