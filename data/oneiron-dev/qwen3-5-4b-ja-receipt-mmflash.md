# oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash

## Resumen

Qwen3.5-4B-ja-receipt-MMFlash es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por oneiron-dev, que acelera la inferencia de Qwen3.5-4B-ja-receipt, un modelo lector de recibos japoneses. Su funcion es proponer los siguientes tokens de forma rapida para que el modelo principal los verifique en un solo paso, manteniendo solo las predicciones con las que esta de acuerdo. Se distribuye como checkpoint de 537.427.200 parametros en formato safetensors, con un tamano de repositorio de 1,1 GB.

La relevancia practica del modelo esta en el rendimiento medido: en una RTX 4090 con vLLM en BF16, leyendo un recibo cada vez sobre 30 recibos del conjunto de test de JaWildText, pasa de 0,652 rec/s sin borrador a 2,200 rec/s con MMFlash, un factor de 3,37x. La ganancia se reduce a 1,31x en lotes de 16, por lo que el modelo esta pensado para escenarios de baja concurrencia donde la latencia por peticion importa mas que el throughput agregado.

El modelo se apoya en el metodo de decodificacion especulativa dflash de vLLM, con 15 tokens borrador y planificacion asincrona. La precision no se degrada de forma apreciable: en 500 recibos de prueba, los cuatro campos clave coinciden exactamente con la salida del modelo sin borrador en el 97,4% de los casos, y la precision global pasa de 48,6% a 49,4%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa dflash sobre Qwen3.5) |
| Parametros totales | 537.427.200 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de servicio del modelo principal usa max-model-len 4608) |
| Tipos de cuantizacion | no disponible (la configuracion de referencia usa BF16 en el modelo principal) |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa que se ejecuta junto a Qwen3.5-4B-ja-receipt. Los datos disponibles no detallan la arquitectura interna del borrador (tipo de transformer, numero de capas o dimensiones), solo su funcion y su integracion con vLLM mediante el metodo dflash. El modelo principal sobre el que opera es Qwen3.5-4B-ja-receipt, y los modelos base declarados son FSCCS/Qwen3.5-4B-MMFlash y oneiron-dev/Qwen3.5-4B-ja-receipt.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los datasets referenciados en los metadatos son llm-jp/jawildtext y raihan-js/invoice-check-jp, orientados a texto japones y comprobacion de facturas. La innovacion tecnica principal es la decodificacion especulativa con 15 tokens borrador y planificacion asincrona en vLLM, que verifica varias propuestas en un paso del modelo principal.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa: propone los siguientes tokens que el modelo principal verifica en un solo paso.
- Aceleracion de inferencia en vLLM mediante el metodo dflash, con configuracion de 15 tokens especulativos.
- Soporte de planificacion asincrona (--async-scheduling) en vLLM.
- Orientado a tareas de OCR japonés sobre recibos: deteccion de campos como emisor, fecha, total e impuesto.
- Compatibilidad con salida en JSON estricto, requerida por el modelo principal para funcionar bien.
- Multiples idiomas declarados (ja, en), aunque el uso previsto es el japones.
- No es un modelo autonomo de generacion: no se le debe usar como modelo de chat o de razonamiento por si solo.

## Casos de uso

- Digitalizacion de recibos japoneses en tiempo real: el borrador reduce la latencia por recibo de 1,53 s a 0,45 s aproximadamente en una RTX 4090, lo que permite procesar recibos a medida que llegan en lugar de acumular lotes.
- Extraccion de campos estructurados (emisor, fecha, total, impuesto) en pipelines de contabilidad: el modelo principal produce el JSON estricto y el borrador acelera la generacion sin alterar el esquema.
- Procesamiento interactivo de facturas en aplicaciones de escritorio o moviles: con concurrencia baja (una peticion cada vez), la ganancia de 3,37x es maxima y se traduce directamente en tiempo de respuesta percibido por el usuario.
- Servicios de validacion de gastos con picos de peticiones individuales: cuando el patron de trafico es de peticiones sueltas y no de lotes grandes, el borrador aporta la mayor parte del beneficio.
- Integracion en backends vLLM existentes: se despliega con una configuracion de --speculative-config y no requiere cambiar el cliente ni el prompt del modelo principal.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible para medir el impacto de dflash con 15 tokens y planificacion asincrona frente a la decodificacion estandar.

## Benchmarks y rendimiento

| Metrica | Sin borrador | Con MMFlash | Mejora |
|---|---|---|---|
| Velocidad, 1 recibo cada vez (30 recibos JaWildText TEST, RTX 4090, vLLM BF16) | 0,652 rec/s | 2,200 rec/s | 3,37x |
| Velocidad en lotes de 16 | no disponible | no disponible | 1,31x |
| Coincidencia exacta de los cuatro campos clave (500 recibos) | referencia | 97,4% | - |
| Precision global (500 recibos) | 48,6% | 49,4% | +0,8 puntos |

La model card menciona una fila mas rapida de 3,99x obtenida con otro borrador no incluido en este repositorio y con el modelo principal a menor precision; el autor advierte explicitamente de que esa cifra no debe esperarse con estos ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el borrador se ejecuta junto al modelo principal en una unica GPU de 24 GB (RTX 4090) con --gpu-memory-utilization 0.90 y BF16.
- GPU recomendadas: RTX 4090 de 24 GB es la GPU usada en las pruebas publicadas; no se han publicado resultados en A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GB junto con el modelo principal.
- Opciones de despliegue: vLLM con el metodo dflash (--speculative-config), backend FLASH_ATTN, --async-scheduling, --no-enable-prefix-caching, --limit-mm-per-prompt '{"image":1}' y --trust-remote-code. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,200 rec/s en modo de un recibo cada vez con 15 tokens borrador y planificacion asincrona; 1,31x de mejora en lotes de 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-ja-receipt-MMFlash | 537.427.200 | no disponible | 3,37x de aceleracion sobre Qwen3.5-4B-ja-receipt en 1 recibo cada vez | apache-2.0 | Hugging Face, 117 descargas |
| Qwen3.5-4B-ja-receipt (modelo principal) | no disponible | 4608 en la configuracion de servicio | 0,652 rec/s sin borrador; 48,6% de precision | no disponible en la informacion | Hugging Face (oneiron-dev) |
| FSCCS/Qwen3.5-4B-MMFlash (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (FSCCS) |

No se dispone de datos de otros borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El borrador esta disenado especificamente para Qwen3.5-4B-ja-receipt; con cualquier otro modelo Qwen3.5 4B se aceptan menos propuestas y la aceleracion cae.
- Es obligatorio mantener --no-enable-prefix-caching y enviar cada peticion con el esquema JSON estricto; sin ambas condiciones el borrador funciona mal.
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre dos tokens: en el 2,6% de los 500 recibos de prueba los cuatro campos clave difirieron respecto a la salida sin borrador. Si se necesita exactamente la salida del modelo principal, hay que desactivar el borrador.
- La mejora en lotes de 16 es de solo 1,31x, por lo que el modelo no aporta apenas beneficio en despliegues de alta concurrencia.
- La configuracion requiere --trust-remote-code, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo.
- La cifra de 3,99x publicada corresponde a otro borrador no incluido en este repositorio y a menor precision del modelo principal; no es alcanzable con estos ficheros.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento fuera del dominio de recibos japoneses.
- El modelo no es autonomo: no debe usarse como generador de texto independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Modelo principal: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Modelo base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash/resolve/main/oneiron-release.json
- Dataset llm-jp/jawildtext: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset raihan-js/invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
