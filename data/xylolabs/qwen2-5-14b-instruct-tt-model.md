# Xylolabs/Qwen2.5-14B-Instruct-tt-model

## Resumen

Qwen2.5-14B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen2.5-14B-Instruct (14.000 millones de parametros) sobre hardware Tenstorrent Blackhole, en concreto una chip P150, mediante los repositorios tensix-runner y tensix-kernels sobre la pila ttnn 0.83.0. No es un modelo nuevo: es un empaquetado listo para usar que incluye scripts de instalacion, manifiesto y servidor HTTP compatible con la API de OpenAI, con pesos cargados desde el repositorio Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix en formato bfp8 empaquetado (17,16 GB).

Su relevancia radica en que traslada un LLM de 14B de NVIDIA/AMD a aceleradores Tensix de Tenstorrent con cuantizacion bfp8, un formato de 8 bits con bloque de exponente compartido disenado para el bloque de computo Tensix. Con una sola chip P150 se obtienen 1.881,5 tok/s de prefill y 22,55 tok/s de generacion; con cuatro chips en un QuietBox 2 la tasa sube a 42,06 tok/s. Es, por tanto, una alternativa de inferencia local y de baja potencia (70,3 W medidos en la configuracion de una chip).

El paquete esta pensado para desarrolladores que quieran probar inferencia de Qwen2.5 en Blackhole sin recompilar kernels, con soporte verificado de tool calling y un servidor monousuario pensado para agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2) |
| Parametros totales | 14.000 millones (heredados de Qwen2.5-14B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4224 tokens en el servidor incluido (max_model_len); el modelo base soporta 131.072 |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed, 17,16 GB) |
| Idiomas soportados | no disponible en la ficha; el modelo base declara 29+ idiomas |
| Licencia | apache-2.0 (scripts y manifiesto; pesos bajo la licencia de Qwen2.5-14B-Instruct) |
| Formato de pesos | bfp8-packed sobre tt-model / Tenstorrent Tensix (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer denso decoder-only con atencion grouped-query, RoPE y 14.000 millones de parametros, preentrenado por Alibaba Qwen y afinado por instrucciones con datos de chat, segun la documentacion publica del modelo base. Esta ficha no aporta informacion nueva sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO), ya que el trabajo de Xylolabs es exclusivamente de portabilidad.

La aportacion tecnica del paquete es la ruta de ejecucion: los pesos se cuantizan a bfp8 (formato de bloque compartido propio de Tensix) y se ejecutan en la chip Blackhole P150 mediante tensix-runner y tensix-kernels, con ttnn 0.83.0. El servidor HTTP es monousuario (max_num_seqs = 1) y compila kernels TT-NN por longitud de prompt en la primera ejecucion, lo que introduce un coste inicial de compilacion en `.tt-cache`.

## Capacidades

- Generacion de texto conversacional multi-turno sobre Qwen2.5-14B-Instruct.
- Razonamiento matematico y de sentido comun heredados del modelo base.
- Generacion y edicion de codigo en multiples lenguajes.
- Tool calling y function calling: el paquete incluye verificacion explicita (`tt-model check --tools`) y, desde el 30/12/2026, conserva los tipos de argumentos en las llamadas a herramientas.
- Generacion en streaming, con soporte de listas y ocultacion de cadenas de parada.
- Servidor HTTP compatible con la API de OpenAI para integrarse con clientes existentes.
- Capacidad de agente en un solo paso por peticion (servidor monousuario, sin batching concurrente).
- Multilingue: no se detalla en la ficha; el modelo base cubre 29+ idiomas.

## Casos de uso

- Asistente de codigo local para agentes: el paquete se integra con un agente tipo coding-agent mediante `tt-model serve --port 20000`, que expone un endpoint compatible con OpenAI y tool calling verificado, ejecutando el modelo en un QuietBox 2 sin dependencia de la nube.
- Laboratorio de evaluacion de hardware Tenstorrent: sirve para medir throughput y latencia reales (22,55 tok/s en 1 chip, 32,91 tok/s en 2 chips, 42,06 tok/s en 4 chips) antes de decidir compras de Blackhole P150/P300.
- Prototipos de inferencia de bajo consumo: con 70,3 W medidos en una chip P150, es adecuado para despliegues donde la energia importa (edge, gabinete domestico).
- Automatizacion de tareas de texto en entornos air-gapped: al ser un bundle con pesos y scripts, permite ejecutar un 14B en instalaciones sin salida a internet.
- Generacion asistida de codigo con streaming: la combinacion de codigo de Qwen2.5 y soporte de stream con ocultacion de cadenas de parada encaja en asistentes que muestran respuestas progresivas.
- Pruebas de regresion de cuantizacion: el repo de pesos incluye medidas de divergencia KL y exactitud de respuesta, utiles para validar que bfp8 no degrada el modelo.
- Evaluacion de Qwen2.5-14B en tareas de razonamiento matematico sobre un contexto acotado de 4224 tokens para tareas de una sola respuesta.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 272,1 | 1.881,5 | 22,55 | 70,3 | 2,996 | 1 chip bfp8-packed (d4096: 21,73) |
| p300 | 512 | 128 | 1 | 841,4 | 608,5 | 32,91 | 126,6 | 3,770 | 2 chips bfp8-packed (d4096: 30,23) |
| p300x2 | 512 | 128 | 1 | 138,0 | 3.709,4 | 42,06 | 219,7 | 5,061 | 4 chips bfp8-packed (d4096: 37,90) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio de pesos referenciado incluye metricas de divergencia KL y exactitud de respuesta que no se detallan aqui.

## Requisitos de hardware

- Aceleradores: Blackhole P150 (1 chip) para el perfil p150; 2 chips para p300; 4 chips Blackhole p300c en QuietBox 2 para el perfil p300x2.
- Memoria: los pesos bfp8 empaquetados ocupan 17,16 GB, cargados desde el repo Tenstorrent-Tensix; no se especifica la VRAM adicional de contexto KV.
- No cabe en GPU consumer: no es un paquete CUDA; requiere hardware Tenstorrent y Linux x86_64 con TT-KMD >= 2.11.
- Software: tt-model-manager (`tt-model pull`, `serve`, `check`), ttnn 0.83.0, SFPI 7.96.0 aprovisionado en el venv del bundle.
- Despliegue: servidor HTTP compatible con OpenAI integrado; no se mencionan vLLM (el tag figura en la ficha pero no en la guia de ejecucion), llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 138-841 ms segun perfil; generacion de 22,55 a 42,06 tok/s; energia por token entre 2,996 y 5,061 J/tok.
- Compilacion inicial: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-tt-model | 14B | 4224 (servidor) | Blackhole P150 / QuietBox 2 | bfp8-packed | Apache-2.0 | HF + tt-model-manager |
| Qwen/Qwen2.5-14B-Instruct | 14B | 131.072 | CUDA / ROCm / CPU | FP16, AWQ, GPTQ, GGUF | Apache-2.0 | Muy amplia |
| Qwen2.5-Coder-14B-Instruct | 14B | 131.072 | CUDA / ROCm / CPU | multiples | Apache-2.0 | HF |
| Llama 3.1 8B Instruct | 8B | 131.072 | CUDA / ROCm / CPU | multiples | Llama 3.1 Community | HF |

La ficha no declara benchmarks que permitan comparar calidad frente a estos modelos; la diferencia principal es el soporte de hardware Tenstorrent y la cuantizacion bfp8.

## Limitaciones y advertencias

- El servidor incluido esta limitado a una secuencia simultanea (`max_num_seqs = 1`) y un contexto maximo de 4224 tokens, muy inferior a los 131.072 del modelo base.
- No es un modelo nuevo: hereda los sesgos y posibles alucinaciones de Qwen2.5-14B-Instruct, no evaluados en la ficha.
- Requiere hardware Tenstorrent Blackhole concreto, Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; no es portable a GPU NVIDIA o AMD en este empaquetado.
- La compilacion de kernels por longitud de prompt en la primera ejecucion anade latencia y ocupa disco en `.tt-cache`.
- Licencia Apache-2.0 para scripts y manifiesto; los pesos heredan la licencia de Qwen2.5-14B-Instruct (Apache-2.0), asi que el uso comercial esta permitido, pero las marcas y notas de terceros (Tenstorrent, Tensix, Blackhole) deben respetarse.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- El tag vllm aparece en la ficha pero la guia de ejecucion no lo menciona; conviene verificar el soporte real antes de asumirlo.

## Enlaces

- Ficha del paquete: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-tt-model
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tt-model/
- Gestor de despliegue: https://github.com/tenstorrent/tt-model-manager
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
