# Xylolabs/Speed-2-Decider-tt-model

## Resumen

Speed-2-Decider-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo sKT-Ai-Labs/Speed-2-Decider sobre aceleradores Tenstorrent Blackhole P150. No se trata de un modelo entrenado desde cero, sino de una adaptacion de inferencia que empaqueta los pesos originales en formato bfp8 (bloque de punto flotante de 8 bits) y los acompaña de scripts de instalacion y un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es llevar un modelo de generacion de texto a hardware no convencional (aceleradores tensoriales de Tenstorrent) sin que el usuario tenga que compilar kernels ni orquestar manualmente la pila TT-NN. La solucion integra tensix-runner, tensix-kernels y ttnn 0.83.0 dentro de un bundle gestionado por tt-model-manager, con pesos cargados desde un repositorio separado de 0,94 GB.

Su relevancia ahora es acotada pero especifica: demuestra que un modelo pequeno de sKT-Ai-Labs puede servir en un unico chip Blackhole con un privilegio de 645 tokens por segundo en generacion y 8.426 tokens por segundo en prefill, lo que lo hace util para prototipos de bajo consumo en entorno de investigacion o para validar la cadena de software de Tenstorrent. La informacion publicada no detalla la arquitectura ni el numero de parametros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (limite configurado en el servidor, max_model_len) |
| Tipos de cuantizacion | bfp8 (bfp8-packed), bloque de punto flotante de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos empaquetados en bfp8-packed/ (0,94 GB), servidos via ttnn; formato fuente no especificado |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base sKT-Ai-Labs/Speed-2-Decider: no se indica si es un transformer denso, un MoE o un modelo hibrido, ni el numero de parametros o el numero de tokens de entrenamiento. Lo unico documentado es el proceso de adaptacion: los pesos originales se han convertido a bfp8 (formato de bloque de punto flotante de 8 bits propietario de Tenstorrent) y se ejecutan sobre tensix-kernels con ttnn 0.83.0.

En cuanto a entrenamiento, no se aporta informacion sobre el dataset de preentrenamiento, si hubo ajuste por RLHF o DPO, ni si el modelo base es un fine-tune de otro modelo. Xylolabs no detalla tampoco si el modelo base ha recibido alguna modificacion adicional durante la exportacion a bfp8; la model card remite al repositorio de pesos para consultar la divergencia KL y la precision de verificacion de respuestas, pero esos datos no se reproducen en la ficha disponible.

## Capacidades

- Generacion de texto autoregresiva, con pipeline_tag text-generation.
- Decodificacion a traves de un servidor HTTP compatible con la API de OpenAI, lo que facilita su integracion con clientes que hablan el formato /v1/chat/completions.
- Ventana de contexto maxima de 4.224 tokens segun la configuracion del servidor.
- Funcionamiento en un unico chip Tenstorrent Blackhole P150.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multimodales, vision, audio ni modo pensamiento.
- El soporte multilingue no esta declarado: la lista de idiomas figura como no disponible.

## Casos de uso

- Prototipos de bajo consumo sobre Blackhole P150: el modelo permite probar la pila ttnn y tensix-kernels con un flujo real de generacion de texto en una unica tarjeta, sin depender de GPU.
- Automatizacion de respuestas cortas en entornos de investigacion: con 645 tokens por segundo en generacion, es adecuado para asistentes internos que devuelven respuestas de hasta 128 tokens sobre un prompt de 512 tokens.
- Validacion de cadenas de compilacion TT-NN: el servidor compila kernels por longitud de prompt en .tt-cache, lo que resulta util para verificar que la tuberia de build reproduce resultados en un entorno de desarrollo.
- Evaluacion comparativa de cuantizacion bfp8: el bundle permite medir divergencia KL y precision de respuesta frente al modelo original sKT-Ai-Labs/Speed-2-Decider, aunque los numeros deben obtenerse del repositorio de pesos.
- Integracion mediante clientes OpenAI: al exponer una API compatible, se puede conectar a frameworks existentes para tareas de clasificacion, resumen o generacion acotada.
- Demos en eventos o entornos de demostracion con hardware Tenstorrent: la simplicidad del comando tt-model serve en un puerto local (20000) facilita montar una demostracion interactiva de un solo usuario.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento del perfil p150 medido sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 60,8 | 8.426,5 | 645,21 | 41,3 | 0,063 | 1-chip bfp8-packed; d4096: 577,58 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card remite al repositorio de pesos para los datos de divergencia KL y precision de verificacion de respuestas.

## Requisitos de hardware

- GPU equivalentes: no aplica. El modelo se ejecuta sobre un chip Tenstorrent Blackhole P150 con ttnn 0.83.0, no sobre CUDA.
- Requisitos de sistema: Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y tt-model-manager instalado; install.sh aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Tamano de pesos: 0,94 GB en formato bfp8-packed, lo que permite cargarlos en una unica tarjeta.
- Memoria maxima de la sesion: max_model_len = 4.224 y max_num_seqs = 1; una peticion concurrente cada vez.
- Latencia observada: TTFT de 60,8 ms para ISL 512 y OSL 128; throughput de prefill 8.426,5 tokens por segundo y de generacion 645,21 tokens por segundo; consumo 41,3 W y 0,063 J por token.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que anade latencia inicial.
- Opciones de despliegue: tt-model pull con --with-weights, tt-model serve --port 20000 y tt-model check; no consta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el tag vllm aparece en las etiquetas del repositorio.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables de la misma categoria ni del mismo tamano, y no se dispone de datos de parametros del modelo base para establecer una comparativa.

## Limitaciones y advertencias

- Servidor de peticion unica: max_num_seqs = 1, por lo que no sirve para cargas concurrentes.
- Contexto limitado a 4.224 tokens; cualquier tarea que exceda esa longitud debe truncarse o trocearse.
- Idiomas soportados no declarados, lo que impide garantizar comportamiento multilingue.
- Falta de informacion sobre arquitectura, parametros y datos de entrenamiento del modelo base.
- La primera ejecucion es lenta por la compilacion de kernels en .tt-cache.
- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion ni evaluaciones de factibilidad.
- Restricciones de licencia: el bundle (scripts y manifiesto) es Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos siguen la licencia Apache-2.0 de sKT-Ai-Labs/Speed-2-Decider. Apache-2.0 permite uso comercial con atribucion, pero conviene conservar el NOTICE y el LICENSE.
- Alcance: el proyecto se declara comunidad independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de esa compania.
- Dependencia de versiones: el rendimiento mostrado corresponde a ttnn 0.83.0 y a commits concretos de tensix-runner y tensix-kernels; cambios de version pueden alterar los numeros.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Speed-2-Decider-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repositorio de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
