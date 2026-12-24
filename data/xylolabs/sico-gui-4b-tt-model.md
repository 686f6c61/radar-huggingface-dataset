# Xylolabs/Sico-GUI-4B-tt-model

## Resumen

Sico-GUI-4B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-4B sobre aceleradores Tenstorrent Blackhole (chip P150) mediante los proyectos tensix-runner y tensix-kernels, sobre la pila ttnn 0.83.0 y con un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo nuevo entrenado por Xylolabs, sino de una distribucion empaquetada y cuantizada del modelo base de Microsoft, con manifiesto, scripts de instalacion y pesos en formato bfp8 alojados en un repositorio hermano (9,10 GB).

El paquete resuelve el problema de llevar un modelo de 4B parametros a hardware Tenstorrent sin tener que compilar y configurar manualmente los kernels: el usuario ejecuta `tt-model pull` y `tt-model serve` y obtiene un endpoint de generacion de texto. Su relevancia ahora es que demuestra inferencia funcional en Blackhole P150 con un solo chip, con metricas publicadas de time-to-first-token (172,4 ms con ISL 512) y generacion de 49,71 tokens por segundo, y escalado documentado a configuraciones de 2 y 4 chips (hasta 111,17 tokens por segundo).

El modelo subyacente es Sico-GUI-4B, de la familia Qwen3 segun las etiquetas del repositorio, orientado a generacion de texto; el bundle limita el servicio a texto y no enruta imagenes ni audio por el endpoint HTTP. La licencia es MIT, tanto para los pesos como, en el caso de los scripts y el manifiesto, Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (heredada de microsoft/Sico-GUI-4B); detalles finos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor HTTP) |
| Tipos de cuantizacion | bfp8 (9,10 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | Pesos bfp8 para TT-NN, cargados desde Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix (revision `1a10d9281f81`) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Sico-GUI-4B, de 4B parametros y familia Qwen3 segun las etiquetas del repo; no se ha publicado en la informacion disponible informacion sobre arquitectura interna, dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo RLHF o DPO. El repositorio distribuido por Xylolabs no modifica el entrenamiento: lo que aporta es un bundle de ejecucion para Tenstorrent Blackhole con los repos tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0.

Tecnicamente, el aporte es unificacion de pesos a bfp8 para el acelerador Tensix, un servidor HTTP compatible con OpenAI con restricciones conocidas (una sola peticion concurrente, `max_num_seqs = 1`, y 4224 tokens de longitud maxima) y un sistema de cache de kernels TT-NN en `.tt-cache` que se compila por longitud de prompt en el primer arranque. El bundle requiere Linux x86_64, un Blackhole P150, TT-KMD >= 2.11 y tt-model-manager; el instalador provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generacion de texto conversacional mediante un endpoint HTTP compatible con OpenAI.
- Soporte de herramientas o tool calling: el quickstart incluye una comprobacion especifica con `tt-model check --tools`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en este bundle; el autor indica explicitamente que el endpoint HTTP solo sirve texto y que las entradas de imagen y audio no se enrutan.
- Despliegue gestionado con tt-model-manager: comandos `pull`, `serve`, `check` y `stop`.
- Escalado de chips: perfiles documentados para 1, 2 y 4 chips Blackhole.

## Casos de uso

- Servicio de generacion de texto on-premise sobre Blackhole P150: el bundle publica un servidor OpenAI-compatible en el puerto 20000, de modo que integraciones ya existentes basadas en la API de OpenAI pueden apuntar a `localhost:20000` sin cambios en el cliente.
- Automatizacion con function calling: el soporte de herramientas verificado con `tt-model check --tools` permite construir agentes sencillos con flujos de llamada a herramienta en estaciones con acelerador Tenstorrent.
- Evaluacion comparativa de inferencia en silicona Tenstorrent: las metricas publicadas (TTFT 172,4 ms, 49,71 tokens/s en p150; 111,17 tokens/s en p300x2) y el repositorio de divergencia KL permiten medir el coste de cuantizar a bfp8 frente a FP.
- Prototipado de aplicaciones de asistencia sobre entradas cortas: con 4224 tokens de contexto y una peticion concurrente, encaja en tareas de resumen, clasificacion o generacion de respuesta breve en un nodo dedicado.
- Reproduccion de un entorno de desarrollo de kernels: al fijar los commits de tensix-runner y tensix-kernels en `install.sh`, permite reproducir despliegues exactos y diagnosticar regresiones de kernels.
- Investigacion de eficiencia energetica: el autor publica consumos de 60,2 W (p150), 119,1 W (p300) y 220,0 W (p300x2), con 1,169, 1,477 y 1,782 J/tok respectivamente, lo que sirve para analisis de coste por token.
- Banco de pruebas de cuantizacion bfp8: la comparacion con el modelo base microsoft/Sico-GUI-4B en FP permite validar la perdida de precision del formato bfp8 antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite al repositorio Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix para las cifras de divergencia KL y precision de comprobacion de respuestas.

Si se publican metricas de rendimiento de inferencia (QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip, bfp8) | 512 | 128 | 1 | 172,4 | 2.969,2 | 49,71 | 60,2 | 1,169 |
| p300 (2 chips, bfp8) | 512 | 128 | 1 | 105,1 | 4.869,6 | 76,34 | 119,1 | 1,477 |
| p300x2 (4 chips, bfp8) | 512 | 128 | 1 | 102,5 | 4.996,9 | 111,17 | 220,0 | 1,782 |

En los tres perfiles se cita un rendimiento adicional para d4096: 48,81 tokens/s (p150), 72,25 tokens/s (p300) y 109,62 tokens/s (p300x2).

## Requisitos de hardware

- Acelerador: 1, 2 o 4 chips Tenstorrent Blackhole (P150 o p300/p300c). No se soporta ejecucion en GPU convencional en esta informacion.
- Memoria de pesos: repositorio de pesos bfp8 de 9,10 GB, cargado desde Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix.
- Plataforma: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); el servidor HTTP es compatible con OpenAI en el puerto 20000.
- Latencia y throughput: segun la tabla de rendimiento anterior (TTFT de 172,4 ms en p150 y 102,5 ms en p300x2 con ISL 512/OSL 128; generacion de 49,71 a 111,17 tokens/s).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que la primera peticion de cada longitud tiene coste adicional.
- No cabe en GPU de consumo con esta pila: el bundle esta atado a hardware Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-tt-model | 4B | 4224 | TTFT 172,4 ms; 49,71 tok/s en 1 chip | MIT (pesos) | Hugging Face, bundle TT |
| microsoft/Sico-GUI-4B | 4B | No disponible | No disponible | MIT | Hugging Face |
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix | 4B | No disponible | Divergencia KL y accuracy referenciadas | MIT | Hugging Face (pesos bfp8) |

No se dispone de datos publicados de modelos comparables en la misma categoria distinta de estas variantes.

## Limitaciones y advertencias

- Servidor de una sola peticion: `max_num_seqs = 1`, por lo que no es adecuado para carga concurrente sin encolar peticiones.
- Longitud maxima de 4224 tokens: insuficiente para documentos largos o conversaciones extensas.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base pueda ser multimodal.
- Latencia de arranque: los kernels TT-NN se compilan por longitud de prompt en `.tt-cache`, de modo que la primera peticion de cada longitud penaliza.
- Riesgo de alucinacion: heredado del modelo base; no se publican evaluaciones de fiabilidad en la informacion disponible.
- Idioma y sesgos: no hay datos publicados de cobertura linguistica ni de sesgos conocidos.
- Hardware fuertemente especifico: requiere Blackhole P150, TT-KMD >= 2.11 y Linux x86_64; sin estas condiciones no hay ejecucion.
- Licencia: pesos MIT y scripts Apache-2.0, ambos permisivos para uso comercial; hay que revisar `LICENSE` y `NOTICE` del bundle.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: trazabilidad y soporte de la comunidad limitados.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Sico-GUI-4B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
