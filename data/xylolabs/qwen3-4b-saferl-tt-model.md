# Xylolabs/Qwen3-4B-SafeRL-tt-model

## Resumen

Qwen3-4B-SafeRL-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-SafeRL sobre hardware Tenstorrent Blackhole (un chip P150 con 32 GB de GDDR6). No se trata de un modelo entrenado desde cero, sino de un bundle de scripts, servidor compatible con la API de OpenAI y pesos precompilados en formato bfp8-packed que se cargan desde el repositorio Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix.

El objetivo es ofrecer una alternativa de inferencia sobre aceleradores Tenstorrent en lugar de GPUs NVIDIA, con un flujo de despliegue gestionado mediante tt-model-manager y el stack ttNN 0.83.0. El modelo base Qwen3-4B-SafeRL es un fine-tuning de Qwen3-4B orientado a alineamiento de seguridad, con licencia Apache-2.0.

Es relevante ahora porque amplía el ecosistema de modelos abiertos ejecutables en hardware no-NVIDIA, aunque con restricciones importantes: servicio monousuario, contexto por defecto de 4.224 tokens y dependencia de Linux x86_64 con TT-KMD >= 2.11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, modelo base Qwen/Qwen3-4B-SafeRL); no se detalla en la informacion disponible |
| Parametros totales | 4B (segun el nombre del modelo base; no se especifica en la model card) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto en el bundle de servicio |
| Tipos de cuantizacion | bfp8-packed (formato propio de Tenstorrent); no se listan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos mantienen licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (5,43 GB); pesos en Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix, commit c59a2d8b4132 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B-SafeRL, un fine-tuning de Qwen3-4B con alineamiento de seguridad (SafeRL). La model card del bundle no aporta detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; esa informacion corresponderia al modelo base y no esta incluida en la informacion proporcionada.

El componente tecnico diferencial de este repositorio es la capa de despliegue: un servidor HTTP compatible con OpenAI implementado con tensix-runner y tensix-kernels sobre ttNN 0.83.0, que ejecuta los pesos bfp8-packed en un chip Blackhole P150. El primer arranque compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que introduce una fase de calentamiento. No se mencionan innovaciones como decodificacion especulativa o atencion lineal; la model card indica explicitamente que las mediciones son con decodificacion simple sin MTP.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base (idiomas exactos no disponibles).
- Razonamiento y matematicas heredados de Qwen3-4B (no se detallan capacidades especificas en la model card).
- Soporte de tool calling: el quickstart incluye el comando `tt-model check --tools`, lo que indica compatibilidad con function calling.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita integrarlo en clientes y frameworks existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision, audio ni modo thinking en la model card.

## Casos de uso

- Despliegue local en hardware Tenstorrent: el bundle permite servir Qwen3-4B-SafeRL en un chip Blackhole P150 con un solo comando (`tt-model serve`), util para equipos que quieren evaluar inferencia sobre aceleradores Tenstorrent sin depender de GPUs NVIDIA.
- Asistentes conversacionales de un solo usuario: con `max_num_seqs: 1` y 4.224 tokens de contexto, encaja en prototipos de chat personal o estaciones de trabajo individuales donde la concurrencia no es critica.
- Integracion en pipelines con clientes OpenAI: al exponer un endpoint compatible con la API de OpenAI en el puerto 20000, puede conectarse a frameworks como LangChain o clientes existentes sin adaptadores personalizados.
- Function calling en automatizacion interna: el soporte de herramientas (`--tools`) permite construir agentes sencillos que invocan APIs internas en entornos controlados.
- Evaluacion comparativa de rendimiento en Blackhole: las metricas publicadas (TTFT, throughput, vatios por token) sirven para dimensionar despliegues en P150, p300 y p300x2 antes de invertir en hardware.
- Investigacion sobre alineamiento de seguridad: al estar basado en Qwen3-4B-SafeRL con licencia Apache-2.0, es adecuado para experimentos academicos sobre modelos alineados con restricciones de seguridad en hardware de bajo consumo (71,5 W en P150).

## Benchmarks y rendimiento

La model card publica metricas de rendimiento de inferencia (no benchmarks academicos como MMLU o HumanEval). Se reproducen a continuacion:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 108,5 | 4.721,0 | 83,15 | 71,5 | 0,816 | 1 chip bfp8-packed (d4096: 71,15) |
| p300 | 512 | 128 | 1 | 78,7 | 6.507,8 | 120,92 | 137,1 | 1,018 | 2 chips bfp8-packed (d4096: 98,28) |
| p300x2 | 512 | 128 | 1 | 70,5 | 7.259,4 | 131,29 | 222,2 | 1,555 | 4 chips bfp8-packed (d4096: 113,51) |

Medido en Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificacion simple sin MTP, ttNN 0.83.0, telemetria hwmon a 4 Hz). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB de GDDR6 en un chip Tenstorrent Blackhole (P150). Los pesos bfp8-packed ocupan 5,43 GB.
- GPU/acelerador recomendado: un chip Blackhole P150 como minimo; los perfiles p300 (2 chips) y p300x2 (4 chips) escalan el rendimiento hasta 131,29 tok/s de generacion.
- No cabe en GPU consumer NVIDIA: el bundle esta disenado exclusivamente para hardware Tenstorrent Blackhole.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, ttNN 0.83.0 y tt-model-manager. El `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto 20000. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput estimados: TTFT de 108,5 ms en P150 y 70,5 ms en p300x2; generacion de 83,15 a 131,29 tok/s segun configuracion; consumo de 0,816 a 1,555 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-tt-model | 4B (base) | 4.224 tokens (por defecto) | Blackhole P150, p300, p300x2 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-4B-SafeRL | 4B | No disponible en la informacion proporcionada | GPU NVIDIA/AMD convencional | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix | 4B (base) | No disponible | Blackhole | Apache-2.0 | Hugging Face (repositorio de pesos) |

La comparativa se limita al modelo base y al repositorio de pesos asociado, ya que no se dispone de datos de otros bundles Tenstorrent ni de benchmarks de calidad para comparar frente a alternativas como Llama 3.2 3B o Phi-3.5-mini.

## Limitaciones y advertencias

- Servicio monousuario: `max_num_seqs: 1`, lo que impide atender peticiones concurrentes en produccion.
- Contexto limitado: 4.224 tokens por defecto, insuficiente para tareas de contexto largo.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Dependencias estrictas de plataforma: Linux x86_64, un chip Blackhole con 32 GB de GDDR6 y TT-KMD >= 2.11; no funciona en otros sistemas.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; deben evaluarse contra el modelo base Qwen/Qwen3-4B-SafeRL.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero los scripts y el servidor son Copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos mantienen la licencia upstream.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
