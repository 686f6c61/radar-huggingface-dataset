# Xylolabs/Ling-3.2-air-Strata-tt-model

## Resumen

Ling-3.2-air-Strata-tt-model es un bundle de despliegue, no un modelo nuevo: empaqueta los pesos de inclusionAI/Ling-3.2-air para ejecutarlos sobre hardware Tenstorrent Blackhole. Lo publica Xylolabs y su proposito es servir el modelo base en un TT-QuietBox 2 (cuatro chips Blackhole p300c conectados en anillo 1x4) mediante un servidor HTTP compatible con la API de OpenAI, usando el stack tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El modelo subyacente, Ling-3.2-air, es un transformer de tipo mezcla de expertos (MoE) con atencion multi-cabeza latente (MLA) y atencion lineal KDA, segun los tags de la model card. Este bundle aplica paralelismo tensorial de grado 4 y paralelismo de expertos de grado 4 (TP4+EP4) para repartir los pesos entre los cuatro chips, y carga los pesos directamente desde el repositorio upstream sin almacenar copias en este repositorio.

Es relevante ahora porque demuestra la viabilidad de servir un MoE de gran tamano en aceleradores Tenstorrent fuera del ecosistema NVIDIA, con metricas de rendimiento publicadas (TTFT de 885 ms, 86,45 tok/s por usuario en decodificacion, 2,193 J/token) y una integracion completa con tt-model-manager. Es un port comunitario experimental, no una version oficial del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (atencion multi-cabeza latente) y KDA (atencion lineal), segun tags de la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (valor por defecto del servidor) |
| Tipos de cuantizacion | no disponible (pesos cargados en GDDR6 de los chips; sin detalle de precision) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | pesos upstream de inclusionAI/Ling-3.2-air; almacen local EP4 Strata (~260 GB en NVMe) |

## Arquitectura y entrenamiento

El bundle no entrena ni modifica el modelo: carga los pesos de inclusionAI/Ling-3.2-air (revision d2c0f18ceafe) y los distribuye en cuatro chips Blackhole p300c mediante TP4+EP4 sobre el stack tt-strata. La arquitectura del modelo base combina mezcla de expertos con atencion multi-cabeza latente y atencion lineal KDA, segun los tags declarados; la model card de este repositorio no aporta detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este repositorio es el pipeline de despliegue: un almacen de pesos EP4 empaquetado en NVMe (~260 GB) que se construye en el primer arranque a partir de los pesos upstream, una carga en frio de aproximadamente 64 s hacia la GDDR6 de los cuatro chips, y decodificacion trazada simple con MTP desactivado. La paridad capa por capa frente a CPU en FP32 esta verificada, pero no se han ejecutado suites de tareas downstream completas.

## Capacidades

- Generacion de texto en ingles y otros idiomas (no se detalla la lista).
- Razonamiento y conversacion multi-turno dentro de la ventana de contexto configurada.
- Servicio mediante API HTTP compatible con OpenAI (endpoints de chat completions).
- Despliegue gestionado con tt-model-manager (pull, serve, check, stop).
- Ejecucion sobre hardware Tenstorrent Blackhole con paralelismo TP4+EP4.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion de hardware Tenstorrent: servir Ling-3.2-air en un TT-QuietBox 2 para medir latencia, throughput y consumo energetico reales frente a alternativas NVIDIA; el bundle incluye metricas de referencia (2,193 J/token) que permiten comparar.
- Laboratorios de investigacion en aceleradores alternativos: validar la paridad numerica capa por capa frente a CPU FP32 antes de escalar cargas, usando el servidor compatible con OpenAI para integrar herramientas existentes.
- Prototipado de asistentes conversacionales: con 4.224 tokens de contexto por defecto y un solo usuario concurrente, sirve para demos y pruebas de concepto de chat multi-turno en entornos controlados.
- Benchmarking energetico de inferencia: el bundle publica potencia sumada de los cuatro chips (189,6 W en el perfil medido), util para estudios de eficiencia por token en centros de datos con restricciones de consumo.
- Desarrollo de tooling sobre tt-model-manager: el repositorio sirve como referencia para empaquetar otros modelos MoE en el catalogo tt-model y probar flujos de pull/serve/stop.
- Investigacion en paralelismo de expertos: el almacen EP4 empaquetado y la configuracion TP4 permiten estudiar el comportamiento de un MoE distribuido en cuatro chips con enlace en anillo 1x4.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en la model card (TT-QuietBox 2, 4 x Blackhole p300c, anillo 1x4, TDP 125 W por chip, batch 1, decodificacion trazada sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 885,0 | 578,46 | 86,45 | 189,6 | 2,193 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole p300c en anillo 1x4 (TT-QuietBox 2 o 2 x p300c); no funciona en GPU convencional.
- Sistema: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0.
- Almacenamiento: ~260 GB en NVMe para el almacen EP4 Strata de pesos, construido en el primer arranque.
- Memoria por chip: 17,50 GiB ocupados en el perfil medido (d4096).
- Tiempo de carga en frio: ~64 s hacia la GDDR6 de los cuatro chips una vez empaquetado el almacen.
- Despliegue: tt-model-manager (comandos pull, serve, check, stop) con servidor HTTP compatible con OpenAI en el puerto configurado.
- Consumo: 189,6 W sumados en los cuatro chips durante el perfil medido, con TDP de 125 W por chip.
- No cabe en GPU de consumo (RTX 4090 u otras); requiere el hardware Tenstorrent indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Strata-tt-model (este bundle) | no disponible | 4.224 tokens | MIT | 4 x Blackhole p300c | Repositorio Hugging Face, 0 descargas |
| inclusionAI/Ling-3.2-air (modelo base) | no disponible | no disponible | MIT | GPU convencional | Repositorio upstream en Hugging Face |
| Alternativas MoE en GPU (p. ej. familias tipo Qwen o DeepSeek) | no disponible | no disponible | no disponible | GPU NVIDIA | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no es portable a otros aceleradores ni a GPU.
- Servicio de un solo usuario (max_num_seqs: 1) y solo texto; sin soporte de vision, audio ni tool calling documentado.
- Contexto por defecto de solo 4.224 tokens, muy limitado para cargas de produccion con documentos largos.
- Port comunitario experimental: la paridad capa por capa en CPU FP32 pasa, pero no se han ejecutado suites de tareas downstream completas.
- El primer arranque requiere construir un almacen de ~260 GB en NVMe, con el coste de tiempo y espacio asociado.
- Riesgo de alucinacion y sesgos del modelo base no evaluado en esta ficha por falta de datos publicados.
- La licencia MIT de los pesos permite uso comercial, pero los scripts del bundle son Apache-2.0; conviene revisar ambas antes de desplegar.
- Sin descargas ni likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-Strata-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/a5dd6a4ce54401fde6a4760b99ef5c58c6f9a60a
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
