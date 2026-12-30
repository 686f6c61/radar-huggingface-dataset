# Xylolabs/Muse-Glimmer-1.5-30B-tt-model

## Resumen

Muse-Glimmer-1.5-30B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Muse-Glimmer-1.5-30B (de meta-models) sobre hardware Tenstorrent Blackhole, concretamente en un chip P150 y en configuraciones multi-chip p300 y p300x2. No se trata de un modelo entrenado desde cero, sino de un bundle de scripts, servidor compatible con la API de OpenAI y kernels TT-NN que cargan pesos cuantizados a 4 bits en formato bfp4-packed (23,41 GB).

El paquete resuelve un problema muy concreto: llevar un modelo de 30.000 millones de parametros a aceleradores Tensix de Tenstorrent sin depender de GPUs NVIDIA, con un flujo de instalacion reproducible mediante la herramienta tt-model-manager y soporte de tool calling. Su relevancia actual radica en que amplia el ecosistema de inferencia open source mas alla de CUDA, con resultados medidos de throughput y latencia sobre TT-QuietBox 2.

La ficha describe el bundle tal como lo publica Xylolabs; los datos de arquitectura, contexto de entrenamiento e idiomas del modelo base no aparecen en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Transformer; el bundle no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de inferencia (max_num_seqs: 1) |
| Tipos de cuantizacion | bfp4-packed (4 bits, pesos de 23,41 GB); bfp8-packed disponible en el repositorio de pesos (requiere 2 chips o mas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (carpeta bfp4-packed/, commit bd0d058e21da, 23,41 GB) en Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base Muse-Glimmer-1.5-30B: no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones de atencion. Lo que si se detalla es la pila de ejecucion: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con un servidor HTTP compatible con la API de OpenAI, y pesos cuantizados a 4 bits (bfp4-packed) obtenidos mediante tensix-bfp-gptq.

La innovacion tecnica principal del paquete es la cuantizacion bfp4 para el formato de bloque de Tenstorrent: la divergencia KL media frente al original en BF16 es de 0,0907 con pesos de 4 bits y de 0,0046 con bfp8-packed (que exige dos chips o mas). El servidor opera en modo single-user (max_num_seqs: 1) y el primer arranque compila los kernels TT-NN; el siguiente arranque tardo 168 segundos en 4 nucleos de un Ryzen 9 9950X.

## Capacidades

- Generacion de texto entrada-texto, con servidor HTTP compatible con la API de OpenAI.
- Tool calling y function calling: el bundle incluye la comprobacion `tt-model check --tools` y, desde el cambio del 2026-12-30, conserva los tipos de los argumentos en las llamadas a herramientas.
- Streaming de respuestas con soporte de listas y ocultacion de cadenas de parada.
- Gestion del modelo mediante tt-model-manager (pull, serve, check, stop), con deteccion de puertos ocupados antes de cargar los pesos.
- Inferencia en una, dos o cuatro chips Blackhole (perfiles p150, p300 y p300x2).
- Capacidades multilingues: no disponibles.
- Vision, audio y modo de razonamiento explicito: no disponibles en la informacion.

## Casos de uso

- Servicio de generacion de texto autoalojado sobre Blackhole: desplegar el modelo con `tt-model serve` en un servidor HTTP compatible con OpenAI para integrarlo en aplicaciones existentes que ya hablan ese protocolo, sin GPU NVIDIA.
- Agentes de codigo con tool calling: el bundle valida las llamadas a herramientas con `tt-model check --tools` y conserva los tipos de argumentos, lo que permite construir agentes que invocan funciones de forma estructurada sobre P150 o configuraciones p300.
- Evaluacion de hardware Tenstorrent en laboratorio: usar los perfiles p150, p300 y p300x2 para medir TTFT, prefill y throughput de generacion con ISL 512 y OSL 128, y comparar 1, 2 y 4 chips.
- Prototipado en TT-QuietBox 2: con 180 W TDP y hasta 50,99 tokens/s en p300x2, es adecuado para entornos de desarrollo de bajo consumo energetico donde interesa el rendimiento por vatio (3,27 a 5,04 J/token).
- Chat de un solo usuario con contexto moderado: el limite por defecto de 4.224 tokens y max_num_seqs: 1 encaja en asistentes personales o herramientas internas con una sesion activa.
- Pruebas de cuantizacion: comparar la calidad de bfp4-packed (KL 0,0907) frente a bfp8-packed (KL 0,0046) en tareas reales antes de decidir el despliegue definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si hay mediciones de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Generacion (tg) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 417,0 | 1.227,9 | 24,84 | 82,3 | 3,273 | 1 chip, bfp4-packed (d4096: 23,98) |
| p300 | 512 | 128 | 1 | 285,9 | 1.790,8 | 40,79 | 164,5 | 3,855 | 2 chips, bfp4-packed (d4096: 40,03) |
| p300x2 | 512 | 128 | 1 | 236,6 | 2.164,0 | 50,99 | 277,3 | 5,038 | 4 chips, bfp4-packed (d4096: 49,87) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz). Divergencia KL media frente al original BF16: 0,0907 con bfp4-packed y 0,0046 con bfp8-packed.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole P150 minimo; perfiles p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- Memoria de pesos: 23,41 GB en bfp4-packed; bfp8-packed requiere dos chips o mas.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; install.sh instala SFPI 7.96.0 en el venv del bundle si hace falta.
- No cabe en GPU de consumo: el modelo esta empaquetado exclusivamente para aceleradores Blackhole con ttnn 0.83.0.
- Despliegue: tt-model pull/serve, servidor HTTP compatible con OpenAI en el puerto 20000; el primer arranque compila kernels TT-NN.
- Latencia y throughput: TTFT de 236,6 a 417,0 ms y 24,84 a 50,99 tokens/s segun el perfil, con ISL 512 y OSL 128.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria empaquetados para Tenstorrent. Los propios perfiles p150, p300 y p300x2 actuarian como referencia interna, con los datos de la tabla de rendimiento.

## Limitaciones y advertencias

- Contexto efectivo de 4.224 tokens y atencion a un solo usuario (max_num_seqs: 1), lo que descarta cargas concurrentes.
- Calidad reducida por cuantizacion a 4 bits: KL de 0,0907 frente a 0,0046 en bfp8; para maximizar fidelidad se necesitan dos chips o mas.
- Dependencia fuerte de versiones: Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0; el primer arranque tarda unos 168 segundos compilando kernels.
- Solo texto: el bundle sirve el modelo de texto, sin vision ni audio.
- Licencias: scripts y servidor bajo Apache-2.0 (Jiyong Youn y Xylolabs Inc.); los pesos heredan la licencia apache-2.0 del repositorio Tenstorrent-Tensix.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix, Wormhole y Tenstorrent son marcas de Tenstorrent Inc.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de pesos: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-tt-model/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/98ae17d6c2b9bad94034a73c509fbe0fcc66db46
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/582b58443399f43a3aa73cb087e433bcfeaf4656
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (logotipos referenciados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
