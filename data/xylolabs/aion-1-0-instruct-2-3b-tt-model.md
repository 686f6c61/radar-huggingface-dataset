# Xylolabs/Aion-1.0-Instruct-2.3B-tt-model

## Resumen

Aion-1.0-Instruct-2.3B-tt-model es un paquete de despliegue comunitario publicado por Xylolabs que permite ejecutar el modelo de instrucciones microsoft/Aion-1.0-Instruct-2.3B (2.300 millones de parametros) sobre aceleradores Tenstorrent Blackhole P150 mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo: es una reempaquetado con cuantizacion bfp8 (4,59 GB en el repositorio de pesos) y un servidor HTTP compatible con la API de OpenAI.

Su relevancia es doble. Por un lado, sirve como referencia de portabilidad de un LLM de 2,3B a hardware no-GPU de Tenstorrent, un nicho en el que escasean artefactos listos para usar. Por otro, expone las restricciones reales del despliegue: una sola peticion simultanea (`max_num_seqs = 1`), una ventana efectiva de 4.224 tokens y una primera compilacion de kernels TT-NN de unos 5 minutos sobre 4 nucleos de Ryzen 9 9950X (24 segundos en arranques posteriores).

La licencia de los scripts del bundle es Apache-2.0 y los pesos heredan la licencia MIT del modelo base microsoft. El proyecto es independiente y no esta afiliado a Tenstorrent Inc. A fecha de la ficha el repositorio tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (heredada de microsoft/Aion-1.0-Instruct-2.3B; detalles de capas no disponibles en el bundle) |
| Parametros totales | 2,3B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion publicada) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, formato nativo de Tensix) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, heredada del modelo base); Apache-2.0 para scripts y manifiesto del bundle |
| Formato de pesos | bfp8 en el repositorio Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix (4,59 GB, revision `35a01c5c3772`) |

## Arquitectura y entrenamiento

Este repositorio no documenta el entrenamiento del modelo base. El artefacto publicado es un bundle de inferencia: pesos convertidos a bfp8, manifiesto y scripts que invocan tensix-runner y tensix-kernels con versiones de commit fijadas en `install.sh`, sobre ttnn 0.83.0. El servidor expuesto es compatible con OpenAI y se gestiona a traves de tt-model-manager.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base microsoft/Aion-1.0-Instruct-2.3B empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco hay detalle sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. Si se conoce que el proceso de portabilidad usa cuantizacion GPTQ a bfp8 para ejecutar el modelo en un unico chip Blackhole P150.

## Capacidades

- Generacion de texto en modo instruccion, con razonamiento conversacional y seguimiento de consignas (heredado del modelo base Instruct).
- Soporte de tool calling, verificado por el propio bundle mediante el comando `tt-model check --tools`.
- Servidor HTTP con API compatible con OpenAI, lo que permite integrarlo en clientes y frameworks existentes.
- Ejecucion en un unico chip Tenstorrent Blackhole P150 con los kernels Tensix.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Modo thinking, vision o audio: no disponibles en la informacion del bundle.

## Casos de uso

- Asistente conversacional de baja concurrencia sobre hardware Tenstorrent: con `max_num_seqs = 1` y 4.224 tokens de contexto, el modelo encaja en escenarios de un unico usuario o una unica sesion activa a la vez, como un asistente personal local servido por API OpenAI.
- Agente de codigo con tool calling en entornos aislados: el comando `tt-model check --tools` demuestra soporte de herramientas; se puede usar en pipelines donde el modelo llame a herramientas externas para consultas o edicion.
- Prototipado de aplicaciones sobre Blackhole P150: los pesos bfp8 (4,59 GB) y el arranque en 24 segundos tras la primera compilacion permiten iterar rapidamente sobre integraciones.
- Pruebas de portabilidad y benchmarking de hardware Tenstorrent: como artefacto de referencia para medir latencia, throughput y precision del stack ttnn 0.83.0 frente a GPU.
- Documentacion tecnica y resumenes cortos: el contexto de 4.224 tokens acota el uso a entradas de hasta unos 3.000-3.500 tokens con margen para la salida.
- Generacion offline de respuestas en un entorno sin GPU: util cuando se dispone de un chip Blackhole y se quiere evitar la dependencia de CUDA y de modelos mucho mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite las mediciones de rendimiento y los informes de precision al repositorio Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix, pero esos datos no figuran en el contenido proporcionado.

Datos operativos si disponibles: primera compilacion de kernels TT-NN en aproximadamente 5 minutos sobre 4 nucleos de Ryzen 9 9950X; arranques posteriores en unos 24 segundos; tamano del repositorio de pesos 4,59 GB en bfp8.

## Requisitos de hardware

- Acelerador requerido: 1 chip Tenstorrent Blackhole P150. No es ejecutable en GPU (CUDA/ROCm) ni en CPU en este formato.
- VRAM/VRAM equivalente: los pesos bfp8 ocupan 4,59 GB en disco y se cargan completos en la memoria del chip; no se detalla la ocupacion exacta en memoria del dispositivo.
- GPU recomendadas: ninguna; el bundle depende de Tensix/Blackhole. El modelo base microsoft/Aion-1.0-Instruct-2.3B podria ejecutarse en GPU con otros artefactos, pero esta ficha cubre el despliegue en P150.
- Consumer GPU: no aplica. Los requisitos de host son Linux x86_64 y TT-KMD >= 2.11.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con provisión automatica de SFPI 7.96.0 en el entorno virtual del bundle; servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo 20000).
- Latencia y throughput: no disponibles numericamente; el bundle indica `max_num_seqs = 1` y `max_model_len = 4224`, lo que limita la concurrencia a una peticion.
- Arranque: primer lanzamiento de aproximadamente 5 minutos por compilacion de kernels; lanzamientos posteriores de unos 24 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Aion-1.0-Instruct-2.3B-tt-model | 2,3B | 4.224 tokens | Blackhole P150 (TT) | MIT (pesos) / Apache-2.0 (bundle) | Hugging Face, 0 descargas |
| microsoft/Aion-1.0-Instruct-2.3B | 2,3B | no disponible | GPU/CPU segun formato | MIT | Hugging Face, modelo base |
| Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix | 2,3B | no disponible | Blackhole P150 (TT) | no indicada en la ficha | Hugging Face, repositorio de pesos bfp8 |
| Alternativas de proposito general de ~2-3B | no disponible | no disponible | GPU/CPU | no disponible | no disponible |

Comparativa de rendimiento: no disponible. La ficha no incluye resultados numericos frente al modelo base ni a otras alternativas.

## Limitaciones y advertencias

- Concurrencia limitada: el servidor OpenAI implementado permite una sola peticion simultanea (`max_num_seqs = 1`). No es adecuado para cargas multi-tenant sin capa de encolado.
- Contexto efectivo corto: `max_model_len = 4224`, muy por debajo de los modelos modernos de 32k-128k; entradas largas se truncaran o fallaran.
- Hardware muy especifico: requiere Linux x86_64, Blackhole P150 y TT-KMD >= 2.11. No es portable a GPU ni CPU sin cambiar de artefacto.
- Primera ejecucion lenta: la compilacion de kernels TT-NN tarda unos 5 minutos; en entornos efimeros este coste se repite en cada contenedor nuevo.
- Riesgo de alucinacion: no se dispone de informes de evaluacion de fidelidad ni de tasas de alucinacion; debe validarse en dominio antes de produccion.
- Idiomas: no se documenta la cobertura linguistica; no se recomienda asumir soporte de castellano de calidad sin evaluacion propia.
- Sesgos: no se documentan sesgos conocidos del modelo base en la informacion proporcionada.
- Licencia: MIT en los pesos permite uso comercial; Apache-2.0 en los scripts del bundle exige conservar avisos de licencia y NOTICE. Cualquier redistribucion de pesos o del bundle debe mantener esas condiciones.
- Marcas y afiliacion: proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. No implica soporte ni patrocinio.
- Madurez: repositorio con 0 descargas y 0 likes, creado el 21 de diciembre de 2026 y actualizado el 24 de diciembre de 2026; no hay historial de largo plazo ni retroalimentacion de usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-tt-model
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Pesos bfp8: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
