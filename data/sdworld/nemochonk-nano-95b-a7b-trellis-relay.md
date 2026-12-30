# sdworld/NemoChonk-Nano-95B-A7B-Trellis-Relay

## Resumen

NemoChonk-Nano-95B-A7B-Trellis-Relay es una cuantizacion del modelo multimodal de Mistral NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sdworld y optimizada para ejecutarse en una unica NVIDIA DGX Spark. Se trata de un modelo MoE con arquitectura de mezcla de expertos, orientado a tareas de imagen-texto-a-texto, que reduce el tamano original del checkpoint de 63 GB a 49,7 GB mediante una cuantizacion propia basada en libros de codigos trellis del proyecto FITQ.

La relevancia de esta ficha radica en que la cuantizacion no esta disenada para los motores estandar (vLLM, SGLang, llama.cpp o Transformers), sino exclusivamente para Relay Engine, un motor de inferencia propio del mismo autor. El modelo mantiene una ventana de contexto de 262.144 tokens (256K), reservada por solicitud en pruebas con cuatro peticiones concurrentes, y ofrece incrementos de velocidad de entre el 8% y el 25% frente a una build NVFP4 del mismo modelo en el mismo motor.

El modelo hereda la licencia Mistral 5 Ecosystem Open-Weight License del modelo base, con restricciones para empresas con mas de 1.000 millones de dolares de ingresos anuales y para negocios de Model-as-a-Service. No es una release oficial de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 95.000 millones (segun denominacion del modelo base) |
| Parametros activos | 7.000 millones (segun denominacion del modelo base) |
| Longitud de contexto | 262.144 tokens (256K), reservados por solicitud |
| Tipos de cuantizacion | Trellis (libros de codigos FITQ), pesos cuantizados propietarios de sdworld |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | Formato propio de Relay Engine (no compatible con safetensors estandar, GGUF, vLLM, SGLang, llama.cpp ni Transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal con capacidad de procesar imagenes y texto como entrada y generar texto como salida. El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, tiene 95.000 millones de parametros totales y 7.000 millones activos por token, lo que permite un coste computacional por paso equivalente al de un modelo denso de 7B pese al tamano del checkpoint.

Sobre esa base, sdworld aplica una cuantizacion trellis basada en los libros de codigos de FITQ (proyecto de Morrowmake, licencias Apache-2.0 y CC-BY-4.0). El resultado reduce el repo a 49,7 GB y el peso en memoria a aproximadamente 43 GiB, frente a los 56 GiB de una build NVFP4 en el mismo motor, sin contar el codificador de imagen (3,1 GiB adicionales). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion principal no esta en el entrenamiento sino en la inferencia: Relay Engine implementa un decodificador optimizado y un formato de pesos especifico que aprovecha la estructura trellis. El autor indica que parte de la ganancia de velocidad proviene del codigo de decodificacion actualizado del motor, no solo de la reduccion de pesos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (`reasoning_effort: low` en las pruebas).
- Comprension de imagen y texto (pipeline image-text-to-text): acepta imagenes como entrada junto con texto.
- Generacion de codigo y edicion de codigo, con velocidades medidas superiores a 116 tok/s en codigo y 136 tok/s en edicion.
- Razonamiento matematico, con 97,0% en GSM8K (1.280 de 1.319 preguntas).
- Conocimiento general y razonamiento profesional, con 83,7% en MMLU-Pro sobre 350 preguntas.
- Soporte de peticiones concurrentes: probado con cuatro solicitudes simultaneas, reservando 256K tokens de contexto para cada una.
- API compatible con OpenAI en `http://127.0.0.1:30001/v1`, con nombre de modelo `nemochonk-nano`.
- Soporte de tool calling y function calling: no disponible como capacidad verificada (el autor indica que las tareas de codigo y las llamadas a herramientas no se han comparado aun).
- Capacidades multilingues: no disponible.
- Capacidades de audio, vision avanzada fuera de image-text-to-text o modo thinking: no disponible.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo admite 262.144 tokens de contexto por solicitud, lo que permite mantener historiales extensos de conversacion, documentacion de producto y bases de conocimiento en una misma ventana sin recortes agresivos.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas o paginas escaneadas junto con texto, util para extraer informacion de informes, facturas o manuales tecnicos.
- Generacion y edicion de codigo en produccion: con velocidades de 116 tok/s (temperatura 1) y 136 tok/s en tareas de edicion, el modelo es adecuado para asistentes de codigo en IDE o pipelines de revision automatica, siempre que se integre a traves de Relay Engine.
- Razonamiento matematico en entornos educativos o de auditoria: el 97,0% en GSM8K lo hace viable para tutoria automatica de problemas aritmeticos o verificacion de calculos en cadenas de facturacion.
- Despliegue en hardware de borde empresarial (DGX Spark): al caber en una unica DGX Spark con unos 43 GiB de pesos en memoria, permite inferencia local de un MoE de 95B sin depender de la nube, relevante para entornos con requisitos de soberania de datos.
- Procesamiento por lotes con concurrencia moderada: las pruebas con cuatro peticiones mixtas simultaneas alcanzan 185,5 tok/s (temperatura 1) y 209,8 tok/s (greedy), lo que lo hace adecuado para servidores de inferencia con cargas concurrentes ligeras.
- Clasificacion y resumen de contenido multimodal: combinando imagen y texto de entrada, puede resumir catalogo con imagenes o generar descripciones para bases de datos de contenido.

## Benchmarks y rendimiento

Resultados de calidad (greedy, `reasoning_effort: low`), segun las pruebas del autor:

| Test | Build NVFP4 | Este modelo |
|---|---:|---:|
| GSM8K (1.319 preguntas) | 1.281 (97,1%) | 1.280 (97,0%) |
| MMLU-Pro (350 preguntas) | 294 (84,0%) | 293 (83,7%) |

El autor indica que las diferencias estan dentro del margen de azar y que las tareas de codigo y las llamadas a herramientas no se han comparado aun.

Rendimiento de generacion (tok/s, una DGX Spark, mismos scripts):

| Tarea | NVFP4 (temp. 1 / greedy) | Este modelo (temp. 1 / greedy) |
|---|---:|---:|
| Prosa | 84,4 / 86,2 | 91,3 / 102,9 |
| Codigo | 97,4 / 105,0 | 116,2 / 124,8 |
| Matematicas | 116,6 / 120,8 | 140,0 / 151,3 |
| Edicion | 118,2 / 122,2 | 136,1 / 153,3 |
| 4 peticiones mixtas | 158,3 / 161,8 | 185,5 / 209,8 |

Rendimiento de lectura del prompt (prompt processing, tok/s):

| Longitud del prompt | NVFP4 | Este modelo |
|---|---:|---:|
| 767 tokens | 3.242 | 3.615 |
| 6.399 tokens | 4.447 | 4.539 |
| 27.617 tokens | 4.151 | 4.258 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estandar, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: aproximadamente 43 GiB de pesos en memoria, mas 3,1 GiB del codificador de imagen. El autor recomienda mantener al menos 75 GiB de memoria libre antes de arrancar, lo que corresponde a memoria unificada de DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (unica plataforma validada por el autor). El modelo no esta probado ni soportado en A100, H100, RTX 4090 ni otras GPU convencionales.
- Cabe en consumer GPU: no disponible; las consumer GPU habituales (24 GB o menos) no tienen capacidad para 43 GiB de pesos mas el codificador de imagen.
- Opciones de despliegue: exclusivamente Relay Engine (https://github.com/deathbyorderfill/Relay-Engine), compilado con `cargo build --release`. Los pesos no funcionan con vLLM, SGLang, llama.cpp ni Transformers.
- Latencia y throughput: generacion de 91 a 151 tok/s segun tarea y modo de muestreo (ver tabla de benchmarks); lectura de prompt entre 3.615 y 4.539 tok/s segun longitud; concurrencia de cuatro peticiones mixtas a 185,5-209,8 tok/s.
- Comando de arranque indicado por el autor: `NEMO_MAXPOS=262144 models/nemochonk-nano-95b-trellis/scripts/serve.sh 127.0.0.1:30001`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad GSM8K / MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Trellis-Relay (este) | 95B totales, 7B activos | 262.144 tokens | 97,0% / 83,7% | Mistral 5 Ecosystem Open-Weight License | Relay Engine unicamente; 49,7 GB en HF |
| NemoChonk-Nano-95B-A7B build NVFP4 | 95B totales, 7B activos | 262.144 tokens (pruebas del autor) | 97,1% / 84,0% | Mistral 5 Ecosystem Open-Weight License | Relay Engine; aproximadamente 56 GiB en memoria |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base, 63 GB) | 95B totales, 7B activos | no disponible en la informacion | no disponible (no se ejecuto fuera del motor del autor) | Mistral 5 Ecosystem Open-Weight License | Hugging Face; motor de inferencia del autor original |

No hay datos publicados que permitan comparar con otros modelos MoE multimodales de tamano similar fuera del ecosistema del autor.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo funcionan con Relay Engine. No son utilizables con vLLM, SGLang, llama.cpp ni Transformers, lo que limita su integracion en infraestructuras estandar.
- Licencia comercial: la Mistral 5 Ecosystem Open-Weight License exige licencia separada de Mistral para negocios de Model-as-a-Service y para empresas con mas de 1.000 millones de dolares de ingresos anuales. Los pesos estan modificados respecto al original y no son una release oficial de Mistral.
- Dependencia de hardware unico: validado unicamente en una NVIDIA DGX Spark; no hay datos de despliegue en otras GPU ni en arquitecturas de servidor estandar.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones especificas de alucinacion o factibilidad en la informacion proporcionada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se indica cobertura multilingue.
- Tool calling y tareas de codigo: el autor reconoce que no se han comparado frente a la build NVFP4, por lo que su rendimiento en function calling no esta verificado.
- Estabilidad numerica de la cuantizacion trellis: las metricas reportadas son del propio autor con 350 preguntas de MMLU-Pro y 1.319 de GSM8K; al ser evaluaciones auto-informadas y con diferencias dentro del azar, se recomienda validacion independiente antes de produccion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-29; proyecto muy reciente y sin adopcion comunitaria verificable.
- Requisito de memoria: el arranque exige mantener al menos 75 GiB de memoria libre, lo que descarta equipos con memoria unificada o VRAM inferior.

## Enlaces

- Hugging Face: https://huggingface.co/sdworld/NemoChonk-Nano-95B-A7B-Trellis-Relay
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/sdworld
- Relay Engine: https://github.com/deathbyorderfill/Relay-Engine
- Proyecto FITQ (libros de codigos trellis): https://github.com/Morrowmake/fitq
- Licencia: LICENSE.md (referenciado en la model card del repositorio)
- Aviso de atribucion: NOTICE (referenciado en la model card del repositorio)
