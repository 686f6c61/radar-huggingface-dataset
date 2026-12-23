# Xylolabs/GLM-5.3-Flash-Strata-tt-model

## Resumen

GLM-5.3-Flash-Strata-tt-model es un paquete de despliegue comunitario publicado por Xylolabs que permite ejecutar el modelo zai-org/GLM-5.3-Flash sobre hardware Tenstorrent Blackhole, concretamente en una configuracion TT-QuietBox 2 con cuatro chips Blackhole p300c conectados en anillo 1x4. No es un modelo entrenado desde cero, sino una distribucion cuantizada y empaquetada del modelo base de Z.ai (zai-org), con pesos preparados para el stack de software de Tenstorrent (ttnn 0.83.0, tt-strata, tensix-runner y tensix-kernels).

El modelo base es un transformer de tipo MoE (mixture of experts), segun indican las etiquetas del repositorio, y el paquete lo ejecuta con paralelismo tensor y de expertos de grado 4 (TP4 + EP4) sobre los cuatro chips. La relevancia principal es la portabilidad: permite servir un modelo de gran tamano en aceleradores Tenstorrent en lugar de GPUs convencionales, con un servidor HTTP compatible con la API de OpenAI y un flujo de gestion via tt-model-manager.

El repositorio tiene un uso muy limitado (28 descargas, 0 likes) y esta orientado a entornos de laboratorio o pruebas de hardware, no a produccion general. La licencia es MIT para los pesos y Apache-2.0 para los scripts del bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto |
| Tipos de cuantizacion | no disponible (el paquete se describe como "quantized" respecto al modelo base; no se especifica el esquema) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | Store EP4 de Strata sobre NVMe (~295 GB), construido a partir de los pesos upstream de zai-org/GLM-5.3-Flash; no se indica formato estandar (safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3-Flash es un transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio, aunque la model card no proporciona el numero de parametros, la composicion del dataset ni el proceso de entrenamiento. No hay informacion disponible sobre RLHF, DPO ni innovaciones de atencion o decodificacion especulativa.

El paquete de Xylolabs anade una capa de despliegue especifica para Tenstorrent: usa tt-strata (tensix-runner, commits fijados en install.sh), tensix-runner y tensix-kernels sobre ttnn 0.83.0, con paralelismo TP4 + EP4 sobre cuatro chips Blackhole p300c en un anillo 1x4 FABRIC_1D_RING. El arranque en frio construye un store de pesos EP4 de aproximadamente 295 GB en NVMe a partir de los pesos upstream (revision 46a050bec130) y la carga en GDDR6 de los cuatro chips tarda unos 109 segundos una vez empaquetado el store. La decodificacion es trazada simple (traced decode) con MTP desactivado.

## Capacidades

- Generacion de texto en modo texto unicamente (text-only serving).
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integracion con clientes existentes.
- Ejecucion en un solo usuario simultaneo (max_num_seqs: 1).
- Contexto por defecto de 4.224 tokens.
- Soporte de tool calling, agentes, razonamiento o capacidades multilingues: no disponible en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: el paquete permite medir el rendimiento real de un modelo MoE de gran tamano sobre cuatro chips p300c, con metricas de TTFT, throughput y consumo energetico ya publicadas en la model card.
- Pruebas de integracion con la API de OpenAI: al exponer un servidor compatible, se puede conectar cualquier cliente que ya use esa interfaz para validar flujos de generacion de texto sobre aceleradores Tenstorrent.
- Laboratorio de investigacion en despliegue de MoE: el store EP4 de ~295 GB y el particionado TP4+EP4 sirven para estudiar estrategias de reparto de expertos y pesos entre chips.
- Benchmarking energetico: la model card reporta 196,4 W sumados en los cuatro chips y 7,224 J/token, util para comparar eficiencia frente a GPUs en cargas de un solo usuario.
- Prototipado interno de asistentes de texto: con contexto de 4.224 tokens y un usuario concurrente, es adecuado para demos controladas de generacion de texto, no para atencion al cliente multi-turno a gran escala.
- Validacion de pipelines tt-model-manager: el flujo pull/serve/check/stop permite probar la gestion de modelos en entornos de infraestructura Tenstorrent antes de desplegar cargas mayores.

## Benchmarks y rendimiento

La model card publica una tabla de rendimiento medida en TT-QuietBox 2 (4 x Blackhole p300c, anillo 1x4, TDP de 125 W por chip, batch 1, decodificacion trazada simple, MTP desactivado, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 2.325,0 | 220,23 | 27,18 | 196,4 | 7,224 |

Notas de la medicion: configuracion de 4 chips TP4+EP4 d0 (d4096: 26,64 tok/s; 28,19 GiB por chip). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole p300c en anillo 1x4 (TT-QuietBox 2 o 2 x p300c), con 128 GB de GDDR6 en total.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager; install.sh provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Almacenamiento: ~295 GB en NVMe para el store EP4 de Strata, ademas de los pesos upstream.
- Memoria por chip: aproximadamente 28,19 GiB por chip en la configuracion medida.
- Tiempo de carga: ~109 s en frio hacia la GDDR6 de los cuatro chips una vez empaquetado el store.
- No cabe en GPU de consumo: el despliegue esta disenado exclusivamente para Blackhole p300c; no se documenta soporte para CUDA, ROCm ni llama.cpp/Ollama.
- Despliegue: tt-model-manager (tt-model pull/serve/check/stop) con servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000).
- Latencia y throughput: TTFT de 2.325 ms con ISL 512 y OSL 128, 27,18 tok/s de generacion y 220,23 tok/s de prefill en el perfil p300x2.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas sobre el mismo hardware.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no funciona en configuraciones menores ni en GPUs convencionales.
- El primer arranque construye un store EP4 de ~295 GB en NVMe, lo que exige espacio y tiempo considerables.
- Servicio de texto unicamente, un solo usuario concurrente (max_num_seqs: 1) y contexto por defecto de 4.224 tokens: no apto para cargas multi-usuario ni contextos largos.
- Carga en frio de ~109 s hacia GDDR6; no hay datos de latencia en caliente ni de escalado con mas usuarios.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Uso muy limitado en Hugging Face (28 descargas, 0 likes) y actualizacion reciente; no hay evidencia de validacion en produccion.
- No se documentan sesgos, riesgo de alucinacion ni idiomas soportados del modelo base en la informacion disponible.
- La licencia MIT de los pesos y Apache-2.0 de los scripts permite uso comercial, pero las dependencias de software (ttnn, tensix-runner, tensix-kernels) tienen sus propias condiciones que deben revisarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-5.3-Flash-Strata-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/glm-5.3-flash-strata-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-strata: https://github.com/XylolabsInc/tt-strata
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
