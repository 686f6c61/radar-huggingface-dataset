# Xylolabs/Hy-MT3-1.8B-tt-model

## Resumen

Hy-MT3-1.8B-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo de generacion de texto tencent/Hy-MT3-1.8B sobre aceleradores Tenstorrent Blackhole, en concreto sobre una unica chip P150 y tambien sobre configuraciones P300 de 2 y 4 chips. El proyecto no entrena un modelo nuevo: adapta los pesos del modelo base de Tencent a un formato bfp8 y los ejecuta mediante un stack propio de kernels y runner (tensix-runner, tensix-kernels) sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El valor practico esta en el entorno de hardware: es una de las pocas integraciones publicadas que llevan un modelo transformer de 1,8 B parametros a silicio Tenstorrent con un flujo reproducible (tt-model pull, tt-model serve, tt-model check) y con metricas de rendimiento detalladas por configuracion de chip. Con 1 chip P150 alcanza 3.888 tokens/s de prefilling y 79,18 tokens/s de generacion decodificada con ISL 512 y OSL 128, con un consumo de 52,4 W y 0,630 J/token.

Es relevante ahora porque el ecosistema de inferencia alternativo a GPU (Tenstorrent, con su QuietBox 2) necesita catalogos de modelos listos para usar en lugar de ports ad hoc. Este bundle resuelve la parte de cuantizacion (bfp8), empaquetado de pesos (3,59 GB), compilacion de kernels y servido HTTP, aunque con limitaciones explicitas: un solo usuario concurrente, contexto maximo de 4.224 tokens y requisitos de Linux x86_64 con TT-KMD 2.11 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base tencent/Hy-MT3-1.8B; transformer de 1,8 B parametros sin detalle de capas en la ficha) |
| Parametros totales | 1,8 B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos bajo la licencia del modelo base, Apache-2.0) |
| Formato de pesos | bfp8, cargados desde Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix (commit 25f3f2b0a1cb, directorio bfp8/, 3,59 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base tencent/Hy-MT3-1.8B (numero de capas, cabezas, tipo de atencion ni datos de entrenamiento). Lo que si documenta la ficha es la arquitectura de ejecucion: los pesos se cuantizan a bfp8 (formato de punto flotante de bloque propio de Tenstorrent, derivado del stack tensix-bfp-gptq), y se ejecutan sobre las unidades Tensix de Blackhole mediante tensix-runner y tensix-kernels, con commits fijados en install.sh, sobre ttnn 0.83.0.

El paquete incluye un manifiesto tt-model con scripts de instalacion que provisionan SFPI 7.96.0 en el venv del bundle si es necesario, y un servidor HTTP compatible con OpenAI que sirve con max_num_seqs = 1 y max_model_len = 4224. La primera ejecucion compila los kernels de TT-NN; una segunda ejecucion tardo 9 segundos en 4 nucleos de un Ryzen 9 9950X. El repositorio de pesos separado (Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix) documenta ademas divergencia KL y precision de comprobacion de respuestas, que no se reproducen aqui. No se ha publicado informacion sobre RLHF, DPO ni composicion del dataset del modelo base en esta ficha.

## Capacidades

- Generacion de texto autoregresiva en espanol o cualquier idioma, condicionada a la del modelo base (idiomas concretos no disponibles).
- Servidor HTTP con interfaz compatible con OpenAI, por lo que puede consumirse con clientes estandar de la API de chat/completions.
- Soporte de tool calling / function calling: la entrada del changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de argumentos.
- Soporte de streaming con conservacion de listas y ocultacion de cadenas de parada (changelog del 30 de diciembre de 2026).
- Ejecucion sobre Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) y P300x2 (4 chips).
- Comprobacion rapida del despliegue mediante el comando tt-model check con una frase de prueba.
- Deteccion de puerto ocupado antes de cargar el modelo (mejora del changelog del 30 de diciembre de 2026).

## Casos de uso

- Inferencia de bajo consumo en borde: en una P150 el modelo genera a 79,18 tokens/s consumiendo 52,4 W y 0,630 J/token, lo que permite usar un LLM de 1,8 B en entornos con limite estricto de energia y sin GPU dedicada.
- Servicio de traduccion o redaccion de un solo flujo: la combinacion de prefilling de 3.888 tokens/s y un contexto de 4.224 tokens cubre articulos y documentos cortos con deteccion precisa de parada.
- Pruebas de razonamiento o generacion de codigo asistida en un servidor OpenAI-compatible: al exponer la API estandar, permite reutilizar SDKs y clientes existentes sin cambios de codigo.
- Flujo de agente de un solo hilo: el soporte de tool calling con tipos de argumento preservados permite enlazar el modelo con herramientas como busqueda, calculo o ejecucion de scripts, aunque con una sola peticion concurrente.
- Investigacion sobre inferencia en silicio no GPU: las metricas publicadas (TTFT, pp, tg, W, J/tok por perfil) sirven para reproducir y comparar el coste energetico por token de Blackhole frente a GPU.
- Evaluacion de cuantizacion bfp8: el bundle de pesos en bfp8 de 3,59 GB y el repositorio de referencia con divergencia KL permiten medir la perdida de calidad frente al modelo de Tencent en prioridad de 16 bits.
- Integracion en catalogos internos de modelos con tt-model-manager: el paquete sigue las convenciones tt-model-catalog y tt-model-cache, lo que facilita su inclusion en una poza de modelos gestionada por infraestructura propia.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Generacion (tg) | W | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 131,7 | 3.888,0 | 79,18 | 52,4 | 0,630 | 1 chip, bfp8; d4096: 70,46 |
| p300 | 512 | 128 | 1 | 40,7 | 12.592,6 | 74,51 | 89,2 | 1,186 | 2 chips, bfp8; d4096: 67,61 |
| p300x2 | 512 | 128 | 1 | 42,2 | 12.132,8 | 75,08 | 170,4 | 2,205 | 4 chips, bfp8; d4096: 67,06 |

No se han publicado resultados de benchmarks en la informacion disponible para metricas de calidad estandar (MMLU, HumanEval, GSM8K). La ficha remite a Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix para divergencia KL y precision de comprobacion de respuestas, cuyos valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- GPU/acelerador: chip Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips). Medidas tomadas en QuietBox 2 con 4x Blackhole p300c y 180 W TDP. Las configuraciones de GPU convencionales (A100, H100, RTX 4090) no estan soportadas por este bundle, que depende de ttnn 0.83.0 y kernels Tensix.
- Memoria de pesos: 3,59 GB en bfp8 (directorio bfp8/ del repositorio Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix).
- Host: Linux x86_64, TT-KMD >= 2.11 y tt-model (tenstorrent/tt-model-manager). SFPI 7.96.0 se provisiona en el venv del bundle si falta.
- Sistema operativo adicional: no disponible.
- Opciones de despliegue: tt-model pull / tt-model serve (puerto 20000 en el ejemplo), compatible con clientes OpenAI HTTP; el stack subyacente es tensix-runner + tensix-kernels sobre ttnn 0.83.0.
- Concurrencia: max_num_seqs = 1, contexto max_model_len = 4224. No hay batching multiusuario documentado.
- Latencia y throughput: TTFT de 131,7 ms (1 chip) y 40,7-42,2 ms (2-4 chips); generacion 79,18 / 74,51 / 75,08 tokens/s; prefill 3.888,0 / 12.592,6 / 12.132,8 tokens/s.
- Arranque: la primera ejecucion compila los kernels TT-NN; la segunda tardo 9 s en 4 nucleos de Ryzen 9 9950X.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de la misma categoria ni con otras integraciones de Hy-MT3-1.8B en hardware alternativo.

## Limitaciones y advertencias

- Un solo usuario concurrente (max_num_seqs = 1): no es apto para servicios con trafico paralelo sin replicacion de instancias.
- Ventana de contexto limitada a 4.224 tokens en el servidor; peticiones mas largas se veran rechazadas o truncadas segun configuracion.
- Requiere hardware Tenstorrent Blackhole especifico, TT-KMD >= 2.11 y Linux x86_64: no ejecuta en GPU convencional ni, segun la informacion disponible, en macOS.
- La primera ejecucion paga el coste de compilacion de kernels TT-NN, lo que alarga el arranque.
- Los pesos estan cuantizados a bfp8, por lo que hay una perdida de precision frente al modelo base; las metricas de divergencia KL y precision de respuestas no se detallan en la ficha y deben consultarse en el repositorio de pesos.
- Los sesgos conocidos, la tasa de alucinacion y el comportamiento multilingue no estan documentados en la informacion disponible.
- La lista de idiomas soportados no esta disponible; no debe asumirse cobertura multilingue sin evaluarla en el modelo base tencent/Hy-MT3-1.8B.
- Uso comercial: scripts y manifiesto bajo Apache-2.0; los pesos siguen la licencia de tencent/Hy-MT3-1.8B, tambien Apache-2.0, que conviene verificar directamente antes de distribuir productos.
- Proyecto comunitario independiente, sin afiliacion, aval ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Cero descargas y cero likes en el momento de la consulta: el paquete tiene poca validacion externa y cambios recientes (changelog del 30 de diciembre de 2026), por lo que conviene fijar versiones y commit de pesos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-tt-model
- Pesos en formato Tenstorrent Tensix: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets e informacion de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
