# Xylolabs/AREX-2-tt-model

## Resumen

AREX-2-tt-model es un paquete de despliegue de inferencia que ejecuta el modelo base BAAI/AREX-2 sobre hardware Tenstorrent Blackhole (chip P150 y configuraciones multi-chip p300/p300x2), desarrollado por Xylolabs. No es un modelo entrenado desde cero: se trata de un bundle de scripts, manifiesto y pesos cuantizados en formato bfp4-packed (18,57 GB) que permiten servir el modelo mediante un servidor HTTP compatible con la API de OpenAI, usando el stack tensix-runner, tensix-kernels y ttnn 0.83.0.

El problema que resuelve es la brecha entre modelos de lenguaje de gran tamano y aceleradores no-GPU: permite ejecutar AREX-2 en un Blackhole P150 con cuantizacion de 4 bits en bloque y un pipeline de inferencia especifico para la arquitectura Tensix. Es relevante para quienes evaluan alternativas de hardware a las GPU en despliegues de inferencia de texto, y para desarrolladores que necesitan un flujo reproducible de descarga, servicio y verificacion (`tt-model pull/serve/check`) sobre QuietBox 2.

La informacion disponible es limitada en cuanto a arquitectura y entrenamiento del modelo base (no se detallan en la model card), pero si incluye datos concretos de rendimiento (TTFT, tokens por segundo, consumo en vatios y J/token) en tres perfiles de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base BAAI/AREX-2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp4-packed (cuantizacion en bloque de 4 bits, formato BFP) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos sujetos a la licencia de BAAI/AREX-2, Apache-2.0) |
| Formato de pesos | bfp4-packed (`bfp4-packed/`, 18,57 GB), cargados desde Xylolabs/AREX-2-Tenstorrent-Tensix (revision `409e9c7909b0`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base BAAI/AREX-2 ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta es la capa de despliegue: un bundle que ejecuta el modelo sobre un chip Blackhole P150 (o configuraciones de 2 y 4 chips p300/p300x2) mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, expuesto a traves de un servidor HTTP compatible con OpenAI.

La innovacion tecnica destacable es el formato de pesos bfp4-packed, una cuantizacion de 4 bits en bloque orientada a la unidad Tensix de Blackhole, junto con un flujo de compilacion de kernels TT-NN por longitud de prompt en `.tt-cache` (la primera ejecucion compila kernels para cada longitud de prompt). El bundle incluye `install.sh`, que provisiona SFPI 7.96.0 en el venv del bundle si es necesario.

## Capacidades

- Generacion de texto en modo texto unicamente: la model card indica explicitamente que las entradas de imagen y audio no se enrutan a traves del endpoint HTTP en este bundle.
- Servidor HTTP compatible con OpenAI, con verificacion de funcionamiento mediante `tt-model check` y comprobacion de herramientas mediante `tt-model check --tools`.
- Soporte de tool calling verificado por el propio flujo de comprobacion (`--tools`), aunque la model card no detalla el formato ni el alcance.
- Despliegue gestionado con tt-model-manager (`pull`, `serve`, `check`, `stop`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en el endpoint HTTP de este bundle.

## Casos de uso

- Servicio de generacion de texto en hardware Tenstorrent: el bundle permite levantar un servidor OpenAI-compatible en un Blackhole P150 con `tt-model serve`, adecuado para entornos donde se quiere evitar GPU y evaluar aceleradores Tensix con una API estandar.
- Prototipado de aplicaciones con API OpenAI: al exponer un endpoint compatible, se puede conectar un cliente existente (SDK de OpenAI, frameworks de orquestacion) cambiando solo la URL base y el puerto (20000 por defecto).
- Evaluacion comparativa de hardware: los perfiles p150, p300 y p300x2 con metricas de TTFT, throughput y J/token permiten comparar coste energetico y latencia frente a despliegues en GPU para cargas de un solo usuario.
- Entornos de baja concurrencia con requisitos de eficiencia energetica: con `max_num_seqs = 1` y consumos de 77,9 W (p150) a 264,6 W (p300x2), el bundle encaja en escenarios de inferencia interactiva individual donde prima el vatios por token.
- Pruebas de integracion de tool calling: `tt-model check --tools` permite validar de forma automatica que el servidor responde correctamente a llamadas a herramientas antes de integrarlo en un agente.
- Despliegue en QuietBox 2: el bundle esta medido sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP), por lo que sirve como receta reproducible para equipos con esa plataforma.
- Evaluacion de cuantizacion bfp4: util para estudiar el impacto de la cuantizacion de 4 bits en bloque sobre la calidad (la model card remite a Xylolabs/AREX-2-Tenstorrent-Tensix para divergencia KL y precision de answer-check).

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0; ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 507,9 | 1.008,1 | 21,45 | 77,9 | 3,529 | 1 chip bfp4-packed (d4096: 20,99) |
| p300 | 512 | 128 | 1 | 320,0 | 1.599,8 | 31,85 | 143,4 | 4,270 | 2 chips bfp4-packed (d4096: 31,36) |
| p300x2 | 512 | 128 | 1 | 286,8 | 1.785,2 | 45,73 | 264,6 | 5,020 | 4 chips bfp4-packed (d4096: 45,41) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a Xylolabs/AREX-2-Tenstorrent-Tensix para divergencia KL y precision de answer-check, sin cifras en esta ficha.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en aceleradores Tenstorrent Blackhole, no en GPU. Los pesos bfp4-packed ocupan 18,57 GB.
- Hardware soportado: Blackhole P150 (1 chip), configuracion p300 (2 chips) y p300x2 (4 chips); medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0; SFPI 7.96.0 se provisiona automaticamente en el venv del bundle si falta.
- Despliegue: `tt-model pull Xylolabs/AREX-2-tt-model --with-weights`, `tt-model serve Xylolabs/AREX-2-tt-model --port 20000`; servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 286,8 a 507,9 ms y generacion de 21,45 a 45,73 tok/s segun perfil (ISL 512, OSL 128, 1 usuario).
- Eficiencia energetica: 3,529 J/token en p150, 4,270 J/token en p300 y 5,020 J/token en p300x2.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria (despliegues de LLM sobre aceleradores Tenstorrent) ni datos de calidad del modelo base BAAI/AREX-2 frente a alternativas.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea: `max_num_seqs = 1`, por lo que no es adecuado para cargas con concurrencia real.
- Ventana de contexto limitada a 4224 tokens en el servidor (`max_model_len = 4224`).
- Solo texto en este bundle: las entradas de imagen y audio no se enrutan a traves del endpoint HTTP.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste de latencia inicial.
- Requiere hardware especifico (Blackhole P150 o configuraciones p300/p300x2) y TT-KMD >= 2.11; no es desplegable en GPU convencionales con este bundle.
- Licencia: scripts y manifiesto Apache-2.0; los pesos siguen la licencia de BAAI/AREX-2 (Apache-2.0), que permite uso comercial, pero deben revisarse las condiciones del modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe validarse en el dominio de aplicacion antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-tt-model
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Pesos cuantizados: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
