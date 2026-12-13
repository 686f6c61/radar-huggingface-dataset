# Shahin43/qwen3-4b-pi-warehouse-rl-lora-merged-v2

## Resumen

`Shahin43/qwen3-4b-pi-warehouse-rl-lora-merged-v2` es un ajuste fino del modelo base `Qwen/Qwen3-4B` (4.022.468.096 parametros, pesos en bf16) desarrollado por el usuario Shahin43 como agente de datos especializado en triaje de almacenes SQL, analisis de causa raiz (RCA) y redaccion de consultas analiticas. El modelo se entrenó en el marco del concurso WhiteCircle Halo (pista `ft-hf`) y esta pensado para operar dentro de un arnes propio denominado Pi, con habilidades de dominio especificas.

El entrenamiento combina dos capas: un ajuste fino LoRA supervisado (SFT) sobre 1.142 trazas verificadas generadas por modelos profesor (Baseten y OpenRouter) dentro del arnes Pi, y una fase posterior de GRPO en linea de 100 pasos (1.600 episodios) contra un verificador dual-DB congelado y cinco politicas de integridad WhiteCircle. El resultado se fusiono de vuelta en pesos bf16 estandar, preservando la plantilla de chat original de Qwen3.

Su relevancia radica en que demuestra que un modelo de 4B parametros, desplegable en una unica GPU de 24 GB, puede alcanzar un 59,4% de exito agregado en tareas de agente de datos sobre cuatro particiones de evaluacion, frente al 4,1% del Qwen3-4B base y el 54,7% de la fase SFT. La licencia Apache 2.0 y la compatibilidad con vLLM y TGI facilitan su autohospedaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA + GRPO fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (`max_model_len=32768`) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only denso de 4.022 millones de parametros. Sobre esa base se aplico un LoRA de SFT (etapa 1) entrenado con 1.142 trazas verificadas y equilibradas, generadas por modelos profesor que operaban dentro del arnes Pi sobre espacios de trabajo SQLite deterministas. Un verificador dual-DB estricto filtro las ejecuciones fallidas, conservando trazas reales de autocorreccion de errores. Los datos combinan esquemas de almacen redactados, ejemplos SQL, patrones de flujo de agente, quejas de usuarios y notas publicas de incidentes analiticos recopiladas con Firecrawl.

La etapa 2 aplico GRPO en linea durante 100 pasos (1.600 episodios en vivo) con Halo 1.3.0, contra el verificador dual-DB congelado y cinco politicas de integridad WhiteCircle (`view: full`), con 1.600 de 1.600 episodios puntuados y cero errores. Posteriormente el adaptador se fusiono en pesos bf16 estandar manteniendo la plantilla de chat de Qwen3, lo que permite servirlo con vLLM, TGI o Inference Endpoints sin cargar adaptadores adicionales. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (etiquetas think), con parametros recomendados de `temperature=0.6` y `top_p=0.95`.
- Escritura y reparacion de SQL analitico sobre esquemas de almacen de datos.
- Inspeccion de bases de datos en modo solo lectura y triaje de incidencias.
- Analisis de causa raiz (RCA) sobre sintomas descritos por el usuario.
- Tool calling y function calling, con soporte de `--enable-auto-tool-choice` y parser `hermes` en vLLM.
- Operacion como agente multi-paso dentro del arnes Pi (`@earendil-works/pi-coding-agent` v1.6.0), con herramientas `read`, `write` y `bash`.
- Recuperacion de errores y autocorreccion de consultas fallidas, adquirida mediante trazas de recuperacion reales durante el SFT.
- Capacidades multilingues: no disponible (la model card no las detalla; hereda las del Qwen3-4B base).

## Casos de uso

- Triaje de incidencias en almacen de datos: el modelo inspecciona el esquema, ejecuta consultas de diagnostico en solo lectura y propone una causa raiz a partir de los sintomas reportados, apoyandose en las trazas de recuperacion aprendidas.
- Reparacion de consultas SQL: dado un query fallido y el error devuelto, genera una version corregida y verifica el resultado contra el esquema, gracias al entrenamiento con verificador dual-DB.
- Redaccion de consultas analiticas: a partir de una pregunta de negocio, produce SQL listo para ejecutar sobre tablas conocidas, con un 74,0% de exito en la particion de validacion con esquemas familiares.
- Agente integrado en CLI de desarrollo: conectado al Pi CLI mediante la configuracion `models.json` documentada, permite lanzar tareas de inspeccion y edicion de SQL con `--thinking high` y herramientas de fichero y shell.
- Automatizacion de informes sobre almacenes privados: desplegado en Inference Endpoints con scale-to-zero, atiende peticiones puntuales de analisis sin mantener GPU encendida, con un coste controlado.
- Asistente de soporte interno para equipos de datos: responde consultas sobre el esquema y los patrones de fallo conocidos del almacen, reduciendo el tiempo de primera respuesta en incidencias repetidas.
- Evaluacion y prototipado de agentes de datos: al ser un modelo pequeno y con licencia permisiva, sirve como banco de pruebas para arneses y politicas de integridad antes de escalar a modelos frontera.

## Benchmarks y rendimiento

Evaluacion con bf16, thinking activado, `temperature=0.6`, `top_p=0.95`, `max_tokens=4096`, `max_model_len=32768` y presupuesto de 24 pasos bajo el mismo grader bloqueado:

| Particion de evaluacion | Episodios | Qwen3-4B base | SFT etapa 1 | RL (este modelo) | RL vs SFT | GLM-5.4 (ref.) |
|---|---:|---:|---:|---:|---:|---:|
| Validacion: esquemas familiares (`val`) | 300 | 4,0% | 68,0% | 74,0% | +6,0 pts | 76,7% |
| Transferencia: dominio no visto (`dev_transfer`, 3 semillas) | 180 | 2,2% | 63,9% | 70,6% | +6,7 pts | - |
| Ciego A: territorio conocido (`final_a`, 3 semillas) | 450 | 3,3% | 60,2% | 65,8% | +5,6 pts | 71,3% |
| Ciego B: 8 tablas complejas no vistas (`final_b`, 3 semillas) | 450 | 5,6% | 36,7% | 38,7% | +2,0 pts | 76,7% |
| Combinado de las 4 particiones | 1.380 | 4,1% | 54,7% | 59,4% | +4,6 pts | - |

Verificacion en vivo dentro de `@earendil-works/pi-coding-agent` v1.6.0 sobre 1× NVIDIA L4: 28,5 tok/s de decodificacion medida, 1,00/1,00 y cero errores.

## Requisitos de hardware

- VRAM estimada: una unica GPU de 24 GB en bf16 con `max_model_len=32768` y `gpu-memory-utilization=0.90`; el repo pesa 8,1 GB, por lo que en cuantizaciones de 8 bits o 4 bits cabria en GPUs de 16 GB o menos (no documentado por el autor).
- GPUs recomendadas por el autor: NVIDIA L4, A10G, RTX 4090, o instancias AWS g6.xlarge / SageMaker ml.g6.xlarge.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con bf16; en GPUs de 16 GB requeriria cuantizacion no documentada.
- Despliegue: vLLM (`vllm serve` con `--enable-auto-tool-choice`, `--tool-call-parser hermes`, `--reasoning-parser qwen3`, `--enable-prefix-caching`), Hugging Face Inference Endpoints con imagen `vllm/vllm-openai:latest` y scale-to-zero, y TGI (tag `text-generation-inference`). No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: 28,5 tok/s de decodificacion medidos en 1× NVIDIA L4 con el arnes Pi.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B Pi-Warehouse RCA v2) | 4,02B | 32.768 | 59,4% combinado (4 particiones) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | 32.768 | 4,1% combinado | Apache 2.0 | Hugging Face |
| GLM-5.4 (referencia frontera) | no disponible | no disponible | 71,3%-76,7% en particiones ciegas | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (agentes de datos SQL de ~4B) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en esquemas complejos no vistos: solo un 38,7% en la particion `final_b` de 8 tablas complejas, frente al 76,7% del modelo frontera de referencia. El autor reconoce que un modelo de 4B tiene un techo de capacidad natural frente a modelos grandes.
- Disenado para inspeccion de bases de datos en solo lectura; el autor advierte de mantener las bases de produccion en solo lectura o en sandbox y de revisar el SQL generado antes de desplegarlo.
- Riesgo de alucinacion en SQL y en el diagnostico de causa raiz no cuantificado en la model card.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; el entrenamiento se centra en tareas de almacen en ingles.
- La evaluacion se realizo con un grader y arnes especificos (Pi, verificador dual-DB, politicas WhiteCircle); el rendimiento fuera de ese entorno puede diferir.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del Qwen3-4B base.
- El modelo esta especializado en un dominio concreto (triaje de almacen SQL); su uso como modelo generalista de proposito multiple no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shahin43/qwen3-4b-pi-warehouse-rl-lora-merged-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Shahin43/pi-warehouse-rca-data-v2
- Caso de estudio y benchmarks interactivos (HF Space): https://huggingface.co/spaces/Shahin43/pi-warehouse-rca-v2
- Portal de verificacion interactivo: https://shahin43-data-agent.lovable.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Arnes Pi: https://pi.dev (esquema de configuracion en https://pi.dev/schemas/models.schema.json)
