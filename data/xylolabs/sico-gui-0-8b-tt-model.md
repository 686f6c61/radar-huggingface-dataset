# Xylolabs/Sico-GUI-0.8B-tt-model

## Resumen

Sico-GUI-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-0.8B sobre aceleradores Tenstorrent Blackhole (una unica chip, perfil P150). No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en bfp8 que habilita inferencia de texto (texto de entrada, texto de salida) mediante un servidor HTTP compatible con la API de OpenAI montado sobre ttnn 0.83.0, tensix-runner y tensix-kernels.

El modelo base pertenece a la familia Qwen3 (la model card incluye la etiqueta qwen3) y ronda los 0,8 mil millones de parametros. El interes practico reside en la portabilidad a hardware no NVIDIA: el bundle integra el gestor tt-model-manager de Tenstorrent, el catalogo tt-model-catalog y la cache de kernels TT-NN, de modo que un desarrollador puede descargar, servir y verificar el modelo con tres comandos en Linux x86_64 con driver TT-KMD >= 2.11.

Es relevante ahora por su enfoque de baja latencia en silicio abierto y porque publica metricas de rendimiento y consumo (187 tokens por segundo con 1 usuario y 52,9 W), un dato poco habitual en fichas de modelos. La licencia MIT del modelo base facilita su evaluacion y uso comercial, si bien el proyecto es comunitario e independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; modelo base de la familia Qwen3 (transformer denso segun la etiqueta qwen3 del bundle) |
| Parametros totales | aproximadamente 0,8 mil millones (derivados del identificador 0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponibles |
| Licencia | MIT para los pesos (hereda la de microsoft/Sico-GUI-0.8B); scripts y manifiesto del bundle en Apache-2.0 |
| Formato de pesos | carpeta `bfp8/` del repositorio Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix (1,73 GB); no se indica formato safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base ni sus datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO): todos esos datos figuran como no disponibles. Lo que si se describe es la cadena de ejecucion del bundle: los pesos en bfp8 procedentes del repositorio Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix se cargan en una chip Blackhole P150 mediante tensix-runner y tensix-kernels, con las versiones de commit fijadas en `install.sh`, sobre ttnn 0.83.0.

Como innovacion operativa, destaca la compilacion de kernels TT-NN por longitud de prompt en la primera ejecucion, que se almacena en la cache `.tt-cache`, y el servidor HTTP compatible con OpenAI con `max_num_seqs = 1`. El bundle incorpora ademas un script `install.sh` que aprovisiona SFPI 7.96.0 en un entorno virtual propio si es necesario. La model card remite al repositorio de pesos para obtener datos de divergencia KL y exactitud de comprobacion de respuestas, pero esos valores no se reproducen en la informacion disponible.

## Capacidades

- Generacion de texto puro: el bundle sirve unicamente el modelo de texto, con entrada y salida textuales.
- Tool calling: existe un comando de verificacion `tt-model check --tools` y el registro de cambios indica que las llamadas a herramientas conservan los tipos de argumento.
- Streaming: el changelog menciona que los streams mantienen listas y ocultan cadenas de parada.
- Modelo orientado a GUI y agentes de interfaz, segun el nombre Sico-GUI del modelo base.
- Multilingue: no se documentan idiomas concretos.
- Capacidades multimodales y de vision: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Automatizacion de interfaces graficas: el modelo base esta entrenado o ajustado para tareas GUI, por lo que puede predecir acciones sobre pantallas dentro de flujos de agentes de escritorio; el bundle aporta una API compatible con OpenAI para integrarlo en un orquestador existente.
- Backend de agentes pequenos en edge: al ejecutarse sobre una chip Blackhole de 52,9 W en el perfil p150, es adecuado para entornos con restricciones de consumo donde no hay GPU NVIDIA.
- Evaluacion de hardware Tenstorrent: sirve como referencia reproducible para medir TTFT y throughput en Blackhole antes de portar modelos mayores, gracias a los comandos `tt-model check`.
- Prototipado de agentes con tool calling: la verificacion `--tools` y la conservacion de tipos de argumento permiten probar pipelines de llamadas a funciones en local antes de migrar a un modelo grande.
- Enrutado o clasificacion de peticiones con latencia baja: con 57,6 ms de TTFT para una entrada de 512 tokens, encaja como primera etapa para decidir si una consulta requiere un modelo mayor.
- Demostraciones en hardware abierto: el bundle se despliega con un par de comandos y sirve una API estandar, lo que facilita montar demos reproducibles para talleres o publicaciones tecnicas.
- Inferencia aislada con contexto moderado: con 4224 tokens de ventana y una sola secuencia concurrente, es util en tareas de resumen corto o clasificacion en entornos de un solo usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card publica, en cambio, metricas de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 57,6 | 8.889,2 | 187,41 | 52,9 | 0,260 | 1 chip en bfp8 (d4096: 179,42 tok/s) |

Mediciones realizadas en un QuietBox 2 con 4 chips Blackhole p300c, TDP de 180 W y ttnn 0.83.0. La exactitud frente al modelo original (divergencia KL y tasa de respuestas correctas) se remite al repositorio Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix y no se detalla aqui.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole en perfil P150; el bundle indica "1 Blackhole chip".
- Sistema: Linux x86_64, driver TT-KMD >= 2.11 y gestor tt-model-manager.
- Software: ttnn 0.83.0, SFPI 7.96.0 (aprovisionado por `install.sh` en el entorno virtual del bundle), tensix-runner y tensix-kernels con commits fijados.
- Pesos: carpeta bfp8 de 1,73 GB en disco.
- Consumo medido: 52,9 W en el perfil evaluado; la plataforma de medida es un QuietBox 2 con chips p300c de 180 W TDP.
- VRAM en GPU NVIDIA: no aplica; no se documenta ejecucion en CUDA, llama.cpp, Ollama, vLLM sobre GPU ni TGI. La etiqueta vllm aparece en el bundle, pero el servidor descrito es el propio de tt-model.
- Despliegue: `tt-model pull Xylolabs/Sico-GUI-0.8B-tt-model --with-weights`, `tt-model serve ... --port 20000`, verificacion con `tt-model check` y parada con `tt-model stop`.
- Concurrencia: una sola peticion simultanea (`max_num_seqs = 1`), con compilacion de kernels por longitud de prompt en el primer arranque.
- Throughput: 187,41 tokens por segundo de generacion con ISL 512 y OSL 128 a un usuario; 8.889,2 tokens por segundo en prefilling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-tt-model | ~0,8B | 4224 tokens | 1 chip Tenstorrent Blackhole P150 | MIT (pesos) / Apache-2.0 (bundle) | Cuantizado en bfp8; servidor OpenAI single-request |
| microsoft/Sico-GUI-0.8B | ~0,8B | no disponible | no disponible (modelo original sin empaquetar) | MIT | Modelo base del que derivan los pesos; no hay metricas comparativas en la informacion disponible |
| Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix | ~0,8B | no disponible | Tenstorrent | no disponible | Repositorio de pesos bfp8 (1,73 GB) que consume el bundle; incluye datos de KL y exactitud no reproducidos aqui |

No se dispone de otras alternativas comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle solo sirve el modelo de texto: no hay soporte multimodal ni de vision aunque el modelo base se denomine GUI.
- El servidor esta limitado a una secuencia concurrente (`max_num_seqs = 1`) y a 4224 tokens de contexto; no es adecuado para cargas multiusuario.
- La primera ejecucion compila kernels TT-NN por longitud de prompt, lo que anade latencia de arranque.
- Los pesos estan en bfp8, un formato de baja precision; la model card remite a metricas de divergencia KL frente al modelo original que no se detallan en esta ficha.
- No se documentan idiomas soportados ni sesgos conocidos; conviene evaluar el comportamiento linguistico antes de produccion.
- Los requisitos de plataforma son estrictos (Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 y versiones fijadas de ttnn y kernels), lo que dificulta la reproducibilidad fuera de ese entorno.
- La licencia MIT del modelo base permite uso comercial, pero el bundle incluye componentes Apache-2.0 con avisos propios (`LICENSE`, `NOTICE`) que deben conservarse.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de dicha empresa.
- Riesgo de alucinacion inherente a un modelo de 0,8 mil millones de parametros, no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-tt-model/
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
