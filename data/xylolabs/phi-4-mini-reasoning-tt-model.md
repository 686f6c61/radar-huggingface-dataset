# Xylolabs/Phi-4-mini-reasoning-tt-model

## Resumen

Phi-4-mini-reasoning-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo de razonamiento microsoft/Phi-4-mini-reasoning sobre aceleradores Tenstorrent Blackhole P150, utilizando el stack `tensix-runner` + `tensix-kernels` sobre `ttnn==0.83.0` con un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es un empaquetado de pesos cuantizados en formato bfp4-packed (4,69 GB) junto con scripts de instalación, manifiesto y servicio de inferencia gestionado mediante `tt-model-manager`.

El interés de esta ficha radica en que muestra una vía alternativa de inferencia para un modelo de razonamiento pequeño (la familia Phi-4-mini-reasoning de Microsoft) fuera del ecosistema GPU NVIDIA/AMD, orientada a hardware de Tenstorrent. El bundle está pensado para entornos Linux x86_64 con una o varias tarjetas Blackhole P150 en configuraciones QuietBox 2 (hasta 4 chips p300c). La licencia de los scripts es Apache-2.0 y los pesos heredan la licencia MIT del modelo base.

Para el desarrollador o investigador, la relevancia es acotada pero concreta: es una opción de despliegue de bajo consumo (77,2 W en perfil de un chip) y con cifras de throughput publicadas (hasta 135,20 tok/s en configuración de 4 chips), aunque con restricciones claras de concurrencia y longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada de microsoft/Phi-4-mini-reasoning; bundle de despliegue sobre Tenstorrent Blackhole) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 4224 tokens (limite configurado en el servidor: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (formato bfp4 empaquetado sobre Tensix) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, heredada de microsoft/Phi-4-mini-reasoning); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp4-packed (4,69 GB), cargados desde Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix |
| Modelo base | microsoft/Phi-4-mini-reasoning |
| Runtime | tensix-runner + tensix-kernels sobre `ttnn==0.83.0` |
| Interfaz de servicio | Servidor HTTP compatible con OpenAI (`tt-model serve --port 20000`) |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip) y configuraciones p300 / p300x2 (2 y 4 chips) |
| Sistema requerido | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisto por `install.sh`) |
| Concurrencia | `max_num_seqs = 1` (una sola peticion simultanea) |

## Arquitectura y entrenamiento

El bundle no define una arquitectura propia: ejecuta los pesos de microsoft/Phi-4-mini-reasoning cuantizados a bfp4 y empaquetados para los nucleos Tensix de Blackhole. La informacion proporcionada no detalla la arquitectura interna del modelo base (capas, dimensiones, mecanismo de atencion ni composicion del dataset de entrenamiento), por lo que este apartado solo puede describir el stack de ejecucion del bundle.

En el plano tecnico, lo destacable es la pila de compilacion e inferencia: `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`, sobre `ttnn==0.83.0`, y una primera ejecucion que compila los kernels TT-NN por longitud de prompt en el directorio `.tt-cache`. El servidor expone una API compatible con OpenAI, lo que permite integrarlo con clientes existentes sin adaptadores propios. Los pesos residen en un repositorio separado (Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix, revision `98416ae14b50`) y se descargan mediante `tt-model pull --with-weights`.

## Capacidades

- Generacion de texto con foco en razonamiento (el modelo base es de la familia mini-reasoning de Phi-4; el bundle no anade capacidades nuevas).
- Servicio de inferencia via API HTTP compatible con OpenAI, integrable con clientes estandar.
- Ejecucion en aceleradores Tenstorrent Blackhole P150 (1 chip) y configuraciones multi-chip p300 y p300x2.
- Soporte ofrecido por `tt-model-manager`: comandos `pull`, `serve`, `check` y `stop`.
- Gestion de pesos en cache local mediante `tt-model-cache` y catalogo `tt-model-catalog`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de razonamiento en local con hardware Tenstorrent: desplegar el modelo con `tt-model serve --port 20000` y consumirlo desde aplicaciones mediante la API compatible con OpenAI, aprovechando el consumo de 77,2 W del perfil p150.
- Prototipado de aplicaciones compatibles con OpenAI sobre hardware no NVIDIA: el cliente no necesita cambios porque el servidor replica la interfaz estandar; util para equipos que quieren validar flujos con `max_num_seqs = 1`.
- Evaluacion de aceleradores Blackhole frente a GPU: usar el perfil p150 como referencia de TTFT (87,1 ms con ISL 512) y throughput (117,64 tok/s de generacion) en pruebas internas de dimensionamiento.
- Escenarios interactivos de un usuario con prompts medianos: con ISL 512 y OSL 128, la latencia medida (TTFT 87,1 ms en p150) es adecuada para una interaccion turno a turno sin concurrencia.
- Despliegue en borde o entornos con presupuesto termico ajustado: la configuracion de un chip a 77,2 W es viable en chasis compactos QuietBox 2, con la advertencia de que la primera ejecucion compila kernels.
- Flujos de razonamiento paso a paso con prompts acotados: limitado a 4224 tokens de contexto, sirve para ejercicios de matematicas o puzzles con enunciados moderados y una sola peticion activa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican cifras de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (pp) | Throughput (tg) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,1 | 5.876,4 | 117,64 | 77,2 | 0,653 | 1 chip bfp4-packed (sostenido: 118,11) |
| p300 | 512 | 128 | 1 | 187,4 | 2.732,2 | 123,62 | 130,7 | 0,736 | 2 chips bfp4-packed (sostenido: 177,48) |
| p300x2 | 512 | 128 | 1 | 99,4 | 5.148,9 | 135,20 | 209,9 | 1,242 | 4 chips bfp4-packed (sostenido: 169,07) |

La model card remite a Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix para divergencia KL y precision de verificacion de respuestas, pero los valores numericos no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM equivalente: los pesos bfp4-packed ocupan 4,69 GB en el repositorio de origen; en Blackhole se ejecutan en la memoria del chip, no en GPU.
- Hardware objetivo declarado: 1 chip Blackhole P150 (perfil p150), 2 chips (p300) y 4 chips en chasis QuietBox 2 con 4 tarjetas Blackhole p300c.
- Consumo medido: 77,2 W (p150), 130,7 W (p300) y 209,9 W (p300x2), con TDP de referencia de 180 W por p300c.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisto por `install.sh` en el venv del bundle), `ttnn==0.83.0`.
- Despliegue: `tt-model pull Xylolabs/Phi-4-mini-reasoning-tt-model --with-weights`, despues `tt-model serve ... --port 20000`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en el hardware objetivo; la mencion a vllm aparece como tag del bundle, no como ruta de ejecucion documentada.
- Compilacion en arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Throughput: 117,64 tok/s (p150), 123,62 tok/s (p300) y 135,20 tok/s (p300x2) en el escenario medido (1 usuario, ISL 512, OSL 128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-tt-model (bundle Tenstorrent) | no disponible | 4224 tokens (delimitado por el servidor) | 117,64-135,20 tok/s de generacion segun configuracion de chips | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, despliegue sobre Blackhole P150 |
| microsoft/Phi-4-mini-reasoning (modelo base) | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | MIT | Hugging Face |
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix (pesos bfp4) | no disponible | no disponible | no disponible | MIT (pesos) | Hugging Face, 4,69 GB |

No se dispone de datos para una comparativa frente a otros modelos de razonamiento de tamano pequeno (por ejemplo, alternativas de la familia Qwen o Llama) ni frente al mismo modelo ejecutado en GPU, porque la informacion proporcionada no incluye esas cifras.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no es adecuado para cargas concurrentes sin escalar instancias.
- Longitud de contexto limitada a 4224 tokens (`max_model_len = 4224`), inferior al contexto habitual del modelo base.
- Primera ejecucion lenta por la compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`; el coste se repite si cambian las longitudes de prompt.
- Requiere hardware especifico Tenstorrent Blackhole y una pila concreta (TT-KMD >= 2.11, SFPI 7.96.0, `ttnn==0.83.0`): no es portable a GPU sin usar otros bundles.
- Dependencia de commits fijados de `tensix-runner` y `tensix-kernels` en `install.sh`; cambios de version pueden romper la reproducibilidad.
- Proyecto independiente de la comunidad: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada, pero aplicables al ser un modelo de razonamiento de tamano reducido cuantizado a 4 bits (bfp4), lo que puede degradar la precision respecto a los pesos originales.
- Idiomas soportados y comportamiento multilingue: no disponibles; conviene validar antes de uso en produccion en castellano.
- Licencia: los pesos son MIT y los scripts Apache-2.0, pero deben respetarse el `LICENSE` y el `NOTICE` del bundle y las condiciones del modelo base.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-tt-model
- Repositorio de pesos bfp4: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
