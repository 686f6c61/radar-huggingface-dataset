# Xylolabs/Tess-4.5-26B-A3B-tt-model

## Resumen

Tess-4.5-26B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Tess-4.5-26B-A3B (desarrollado por migtissera) sobre aceleradores Tenstorrent Blackhole, concretamente en una tarjeta P150. Se trata de una arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, segun la nomenclatura A3B del propio modelo base. El repositorio no contiene pesos nuevos: es un bundle de scripts, manifiesto y configuracion de servidor HTTP compatible con OpenAI que carga los pesos cuantizados en formato bfp4 desde el repositorio Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix.

La relevancia de esta ficha radica en que demuestra un flujo completo de inferencia de un MoE de 26B en hardware de inferencia especializado (Tenstorrent Blackhole) con cuantizacion de 4 bits en bloque (bfp4), mediante las librerias tensix-runner y tensix-kernels sobre ttnn 0.83.0. El bundle expone un servidor HTTP compatible con la API de OpenAI y se gestiona con la herramienta tt-model de Tenstorrent, lo que simplifica el despliegue en entornos Linux x86_64 con el driver TT-KMD.

Hay que subrayar que este repositorio es un artefacto de despliegue, no una model card de capacidades: la informacion disponible se centra en el rendimiento en hardware Blackhole y en las restricciones del servidor, y no incluye datos sobre el entrenamiento del modelo base ni sobre sus benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; el bundle usa un grafo de decodificacion MoE de 40 capas x 4 bucles |
| Parametros totales | 26B (segun el nombre del modelo base Tess-4.5-26B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | 1280 tokens en el servidor incluido (max_model_len = 1280); la del modelo base no esta disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4 (carpeta bfp4/, 52,16 GB) en el repositorio de pesos Tenstorrent-Tensix; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base, migtissera/Tess-4.5-26B-A3B, es un transformer con arquitectura Mixture-of-Experts de 26.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El bundle de Xylolabs implementa el grafo de decodificacion sobre TT-NN como un MoE de 40 capas con 4 bucles, y utiliza un buffer de traza en dispositivo de 256 MiB para dicho grafo. Los pesos se sirven cuantizados en bfp4 (block floating point de 4 bits), con un total de 52,16 GB en el repositorio de pesos referenciado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de atencion o decodificacion especulativa en la informacion proporcionada. El componente tecnico diferencial de este repositorio es la integracion con el stack de Tenstorrent (tensix-runner, tensix-kernels, ttnn 0.83.0) y el uso de tt-model-manager para descargar, servir y comprobar el modelo mediante una interfaz HTTP compatible con OpenAI.

## Capacidades

- Generacion de texto mediante un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling: el quickstart incluye el comando `tt-model check --tools`, lo que indica verificacion de llamadas a herramientas.
- Ejecucion de un MoE de 26B con 3B activos sobre una unica tarjeta Blackhole P150.
- Inferencia con cuantizacion bfp4 y grafo de decodificacion compilado por longitud de prompt.
- Capacidades multilingues: no disponible.
- Razonamiento, matematicas, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en local sobre hardware Tenstorrent: el bundle levanta un servidor HTTP compatible con OpenAI en el puerto 20000, por lo que puede conectarse a clientes y SDK existentes sin cambios en el codigo de aplicacion.
- Integracion con agentes que usan tool calling: la verificacion `tt-model check --tools` sugiere que el modelo puede emitir llamadas a funciones, lo que permite construir flujos de agente sencillos sobre la API expuesta.
- Pruebas de concepto de inferencia MoE en Blackhole: util para equipos que evaluan el rendimiento de un MoE de 26B con 3B activos en una P150 antes de escalar a configuraciones mayores.
- Entornos de desarrollo con requisitos de soberania o sin acceso a la nube: al ejecutarse en hardware local con pesos descargados mediante tt-model, el modelo puede operar en redes aisladas una vez obtenidos los pesos.
- Benchmarking de cuantizacion bfp4: el bundle permite medir TTFT, throughput por prompt y por generacion, y consumo energetico en condiciones controladas (por ejemplo, 43,1 W y 8,694 J/token en el perfil p150 medido).
- Validacion de pipelines de despliegue con tt-model-manager: los comandos pull, serve, check y stop sirven como plantilla para automatizar el ciclo de vida de modelos en infraestructura Tenstorrent.
- Prototipado de asistentes conversacionales de un solo usuario: dado que el servidor limita a una secuencia concurrente y 1280 tokens de contexto, encaja en demos y pruebas internas mas que en produccion multiusuario.

## Benchmarks y rendimiento

La informacion proporcionada incluye una medicion de rendimiento del bundle en hardware Blackhole, no benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 121904,8 | 4,2 | 4,83 | 43,1 | 8,694 | 1 chip bfp4 |

La medicion se realizo en un QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). El repositorio de pesos Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix contiene datos de divergencia KL y precision de answer-check, pero no se detallan en la informacion disponible. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 52,16 GB en formato bfp4 para el repositorio de pesos completo; el bundle ocupa un buffer de traza de 256 MiB en dispositivo.
- Hardware objetivo: una tarjeta Tenstorrent Blackhole P150 (1 chip). La medicion de referencia se hizo en un QuietBox 2 con 4x Blackhole p300c a 180 W TDP.
- No cabe en GPU consumer: el formato bfp4 y el stack TT-NN estan orientados a aceleradores Tenstorrent, no a GPU NVIDIA o AMD.
- Sistema operativo y driver: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por install.sh en el venv del bundle si es necesario).
- Software de despliegue: tt-model-manager (comandos pull, serve, check, stop), tensix-runner, tensix-kernels y ttnn 0.83.0. El servidor expone una API HTTP compatible con OpenAI.
- Latencia y throughput medidos (perfil p150, ISL 512, OSL 128, 1 usuario): TTFT de 121904,8 (unidades segun la tabla del autor), 4,2 pp, 4,83 tg, 43,1 W y 8,694 J/token.
- Primer arranque: empaqueta caches MoE locales y compila kernels TT-NN por cada longitud de prompt, por lo que la primera ejecucion es mas lenta.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este bundle con alternativas equivalentes en hardware Tenstorrent. Como referencia del modelo base, se puede comparar con otros MoE de tamano similar, pero no hay cifras de rendimiento de calidad en la informacion disponible:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-tt-model (bundle) | 26B | 3B | 1280 en el servidor incluido | Apache-2.0 | Repositorio HF + pesos bfp4 en Tenstorrent-Tensix |
| Tess-4.5-26B-A3B (modelo base) | 26B | 3B | no disponible | Apache-2.0 | Hugging Face (migtissera) |
| Alternativas MoE de ~26B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El servidor HTTP incluido es de una sola peticion concurrente (max_num_seqs = 1) y limita el contexto a 1280 tokens (max_model_len = 1280); no es adecuado para produccion multiusuario ni para tareas que requieran ventanas largas.
- El grafo de decodificacion MoE (40 capas x 4 bucles) consume un buffer de traza de 256 MiB en dispositivo; esto condiciona la memoria disponible y el limite de longitud de contexto.
- El primer arranque compila kernels TT-NN por longitud de prompt y empaqueta caches MoE locales, lo que anade latencia inicial y requiere planificacion en despliegues automatizados.
- Dependencia de hardware y software muy especificos: Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y Linux x86_64. No es portable a GPU convencionales.
- La cuantizacion bfp4 puede introducir degradacion de calidad frente a los pesos originales; el autor remite a datos de divergencia KL y answer-check en el repositorio de pesos, no incluidos aqui.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento fuera del ingles; debe asumirse que no estan documentados.
- La licencia Apache-2.0 cubre los scripts y el manifiesto del bundle (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos siguen la licencia del modelo base migtissera/Tess-4.5-26B-A3B (Apache-2.0), por lo que el uso comercial esta permitido sujeto a dicha licencia.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-tt-model
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Pesos bfp4 en Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
