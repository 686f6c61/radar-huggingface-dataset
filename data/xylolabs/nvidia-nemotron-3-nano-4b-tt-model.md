# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-tt-model

## Resumen

NVIDIA-Nemotron-3-Nano-4B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo NVIDIA Nemotron-3 Nano de 4.000 millones de parámetros sobre un único chip Tenstorrent Blackhole P150. No se trata de un modelo entrenado desde cero, sino de una distribución que combina pesos cuantizados en bfp8 (5 GB empaquetados) con los scripts y el servidor de inferencia necesarios para servir el modelo en hardware de Tenstorrent.

El paquete resuelve un problema muy concreto: llevar un modelo de texto de la familia Nemotron a aceleradores Blackhole mediante `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, ofreciendo un servidor HTTP compatible con la API de OpenAI y una ventana de contexto por defecto de 4.224 tokens. Está pensado para entornos de un solo usuario y una sola secuencia (`max_num_seqs: 1`).

Su relevancia radica en que permite evaluar y servir modelos abiertos de NVIDIA fuera de la pila CUDA, sobre aceleradores alternativos. El modelo base mantiene la licencia upstream `nvidia-nemotron-open-model-license`, mientras que los scripts y el servidor del bundle se distribuyen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron-3 Nano; detalles de arquitectura no incluidos en la informacion) |
| Parametros totales | 4B (segun el nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el servidor |
| Tipos de cuantizacion | bfp8-packed (pesos de 4,99 GB); BF16 en el modelo base |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-nemotron-open-model-license (pesos); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | bfp8-packed para Tenstorrent; BF16 en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura ni el proceso de entrenamiento del modelo base. El paquete de Xylolabs proporciona el modelo `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` (commit `dfaf35de3e30`) convertido a pesos `bfp8-packed/` de 4,99 GB, cargados en un único chip Blackhole P150 mediante `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh` y `ttnn==0.83.0`.

El artefacto es una integracion de ejecucion, no un entrenamiento nuevo. El servidor compila kernels TT-NN por longitud de prompt en `.tt-cache` durante el primer arranque y expone una interfaz HTTP compatible con OpenAI. No se han publicado datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante un endpoint HTTP compatible con OpenAI.
- Modo de razonamiento (thinking) controlable por peticion: desactivado por defecto y activable con `chat_template_kwargs` y `enable_thinking: true`. La model card no detalla el formato interno; se menciona como etiquetas think.
- Soporte de uso de herramientas (tool calling), verificable con `tt-model check --tools`.
- Integracion con `tt-model-manager` para descarga, arranque, comprobacion y parada del servidor.
- Servicio de un solo usuario y una sola secuencia (`max_num_seqs: 1`).
- No se documentan capacidades de vision, audio, matematicas o codigo especificas en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos abiertos sobre aceleradores Tenstorrent: el bundle permite servir Nemotron-3 Nano 4B en una Blackhole P150 con un servidor compatible con OpenAI, sin recurrir a CUDA, util para pruebas de portabilidad y comparativas de hardware.
- Asistentes conversacionales ligeros en local: con 4.224 tokens de contexto y un modelo de 4B, es adecuado para chatbots de un solo usuario en entornos de escritorio o laboratorio donde no se requiere concurrencia.
- Demostraciones de razonamiento activable: el cambio por peticion de `enable_thinking` permite comparar respuestas directas frente a respuestas con cadena de razonamiento usando la misma instancia.
- Integracion en pipelines de agentes de codigo: el soporte de tool calling y la interfaz compatible con OpenAI permiten conectar el servidor a clientes de agentes existentes que consuman dicha API.
- Prototipos de aplicaciones con funciones externas: el modo de herramientas posibilita exponer funciones locales (lectura de ficheros, consultas) a un modelo pequeno ejecutado en hardware dedicado.
- Banco de pruebas de cuantizacion bfp8: al disponer del modelo BF16 de referencia y de la version bfp8-packed, se pueden medir diferencias de calidad y rendimiento entre precisiones en el mismo hardware.
- Servicio embebido en un equipo TT-QuietBox 2: el perfil medido con 180 W TDP y 52,8 W en carga lo hace viable para despliegues de bajo consumo en laboratorio.

## Benchmarks y rendimiento

La model card publica una medicion de rendimiento de inferencia, no benchmarks de calidad:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 201,8 | 2.536,8 | 45,30 | 52,8 | 1,130 | 1 chip, bfp8-packed (d4096: 44,69) |

Medido en un chip Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion trazada simple, `ttnn==0.83.0`, `tensix-runner` v0.4.0).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole P150 (tambien medido en p300c de una TT-QuietBox 2); no hay soporte indicado para GPU NVIDIA o AMD en este bundle.
- Memoria: los pesos bfp8-packed ocupan 4,99 GB, mas el espacio de trabajo de compilacion TT-NN en `.tt-cache`; no se especifica el presupuesto total de memoria del chip.
- Sistema: Linux x86_64 y TT-KMD >= 2.11.
- Software: `ttnn==0.83.0`, `tensix-runner` v0.4.0, `tensix-kernels` y `tt-model-manager`; `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Concurrencia: un solo usuario y una sola secuencia (`max_num_seqs: 1`).
- Rendimiento medido (ISL 512, OSL 128, 1 usuario): TTFT de 201,8 ms, 2.536,8 tok/s de prefill y 45,30 tok/s de generacion, con 52,8 W de consumo y 1,130 J/tok.
- No cabe en GPU de consumo: el destino es hardware Tenstorrent, no CUDA. No se indica compatibilidad con vLLM convencional, llama.cpp, Ollama ni TGI; el servidor propio es compatible con la API de OpenAI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-4B-tt-model | 4B | 4.224 tokens por defecto | Blackhole P150 (Tenstorrent) | nvidia-nemotron-open-model-license (pesos) + Apache-2.0 (bundle) | Hugging Face (Xylolabs) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | GPU convencional (formato BF16) | nvidia-nemotron-open-model-license | Hugging Face (NVIDIA) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix | 4B | no disponible | Tenstorrent (bfp8-packed, 4,99 GB) | nvidia-nemotron-open-model-license | Hugging Face (Xylolabs) |

No se dispone de datos de benchmarks de calidad para comparar por rendimiento con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, hardware y licencia.

## Limitaciones y advertencias

- El bundle solo funciona en hardware Tenstorrent Blackhole P150 con Linux x86_64 y TT-KMD >= 2.11; no es desplegable en GPU NVIDIA, AMD ni en CPU.
- La concurrencia esta limitada a un usuario y una secuencia (`max_num_seqs: 1`), por lo que no es apto para cargas de produccion con trafico paralelo.
- La ventana de contexto por defecto es de 4.224 tokens; no se indican extensiones disponibles en esta configuracion.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Los pesos conservan la licencia `nvidia-nemotron-open-model-license`: es necesario revisar sus condiciones antes de cualquier uso comercial; los scripts y el servidor son Apache-2.0.
- No hay informacion sobre sesgos, tasas de alucinacion ni idiomas soportados en la documentacion proporcionada.
- Modo thinking desactivado por defecto; activarlo requiere indicar `enable_thinking: true` en `chat_template_kwargs`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-tt-model
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
- Licencia del bundle: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix/blob/fa009df7d21e650a2df7414ff93b625edc5ab08a/LICENSE
