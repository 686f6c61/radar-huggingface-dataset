# openmodelkit/LFM3-1.7B-Q4_K_M-llamacpp-OMK

## Resumen

LFM3-1.7B-Q4_K_M-llamacpp-OMK es un paquete reproducible (un "kit" de Open Model Kit) que empaqueta los pesos del modelo LFM3-1.7B de Liquid AI, cuantizados en formato Q4_K_M, junto con la version exacta del motor llama.cpp (`b12977`) sobre la que fueron validados, la receta de ejecucion y las mediciones de rendimiento. No se trata de un modelo nuevo, sino de una distribucion lista para ejecutar del modelo base LiquidAI/LFM3-1.7B-GGUF, orientada a que el usuario pueda reproducir exactamente el mismo entorno de inferencia sin tener que resolver dependencias ni ajustar parametros.

El modelo subyacente, LFM3-1.7B, pertenece a la familia LFM (Liquid Foundation Models) de Liquid AI y cuenta con 1.728.801.600 parametros, lo que lo situa en la categoria de modelos pequenos para ejecucion local. El kit esta pensado para Apple Silicon con 8 GB de RAM o mas y macOS 14 en adelante, y declara soporte de herramientas (tool calling) como capacidad principal.

Su relevancia practica reside en la reproducibilidad: incluye la revision concreta de los pesos (`cd0c74c575b5`), la version oficial del motor y una receta fija (contexto 16384, repeat_penalty 1.1, temperatura 0.1, top_k 50), ademas de mediciones de throughput y memoria pico sobre hardware concreto. Es, por tanto, una opcion util para desarrolladores que quieran desplegar un modelo conversacional pequeno en local con garantias de comportamiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B de Liquid AI; el kit no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (segun la receta del kit) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este kit) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible en el kit no detalla la arquitectura interna del modelo base LFM3-1.7B ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El kit se limita a documentar el proceso de cuantizacion y el entorno de ejecucion, no las caracteristicas de entrenamiento del modelo original.

La innovacion tecnica que aporta este paquete es de ingenieria de despliegue: fija la revision exacta de los pesos cuantizados por Liquid AI, la version oficial e inalterada de llama.cpp (`b12977`) y una receta de inferencia concreta (contexto 16384, repeat_penalty 1.1, temperatura 0.1, top_k 50). Esto permite reproducir bit a bit el entorno sobre el que se tomaron las mediciones de rendimiento, algo poco habitual en distribuciones GGUF genericas.

## Capacidades

- Generacion de texto conversacional (el paquete esta etiquetado como "conversational").
- Soporte de herramientas (tool calling): el kit declara explicitamente la capacidad "tools".
- Ejecucion local en terminal mediante el comando `omk run`, que abre un chat interactivo.
- Despliegue en Apple Silicon (macOS 14 o superior) con 8 GB de memoria o mas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Apple Silicon: con 1,4 GB de memoria pico y mas de 80 tok/s de generacion en un M2 Pro, el modelo puede mantener conversaciones multi-turno en el propio equipo sin conexion a servicios externos.
- Prototipado de agentes con tool calling: el kit declara soporte de herramientas y una receta estable de temperatura baja (0.1), adecuada para flujos donde se requiere determinismo en la seleccion de funciones.
- Evaluacion reproducible de modelos: al fijar revision de pesos, version de motor y parametros, sirve como referencia controlada para comparar cuantizaciones o motores alternativos.
- Integracion en pipelines de CI/CD para pruebas de regresion: el comando `omk run` y las mediciones estandarizadas (`omk test`) permiten automatizar comprobaciones de calidad y latencia.
- Chat de soporte en entornos con recursos limitados: al caber en 8 GB de RAM, puede desplegarse en estaciones de trabajo modestas para tareas de atencion al usuario con contexto de hasta 16K tokens.
- Generacion de texto y resumenes en local para documentacion tecnica: la ventana de 16384 tokens permite procesar documentos de varias paginas en una sola pasada.
- Demostraciones y formacion: la instalacion en un solo comando facilita entornos de aprendizaje donde los alumnos ejecutan el modelo sin configurar toolchains de inferencia.

## Benchmarks y rendimiento

El kit publica mediciones de rendimiento sobre un Apple M2 Pro de 32 GB con llama.cpp `b12977`, con tres prompts de 130, 4K y 14K tokens, motor reiniciado en cada prueba y 512 tokens de salida:

| Metrica | Prompt 130 tok | Prompt 4K tok | Prompt 14K tok |
|---|---|---|---|
| Prefill (tok/s) | 843,8 | 1222,9 | 1100,5 |
| Generacion (tok/s) | 98,1 | 104,4 | 84,0 |
| Memoria pico | 1,4 GB | 1,4 GB | 1,4 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: 1,4 GB de memoria pico medida con el kit completo; el autor recomienda 8 GB o mas de RAM en el sistema.
- Plataforma validada: Apple Silicon (M2 Pro, 32 GB) con macOS 14 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no se han publicado mediciones en la informacion disponible.
- Cabe en GPU de consumo: si, al tratarse de una cuantizacion Q4_K_M de 1,1 GB, aunque no hay mediciones publicadas para tarjetas NVIDIA o AMD en este kit.
- Opciones de despliegue: llama.cpp `b12977` (motor incluido y validado) y el cliente Open Model Kit (`omk run`). Otros motores como vLLM, Ollama o TGI no estan documentados en este paquete.
- Throughput medido: 84-104 tok/s de generacion y 843-1223 tok/s de prefill en M2 Pro segun longitud de prompt.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Mediciones publicadas |
|---|---|---|---|---|---|
| LFM3-1.7B-Q4_K_M-llamacpp-OMK | 1,7 B | 16384 | GGUF Q4_K_M | lfm1.0 | Throughput en M2 Pro |
| LFM3-1.7B (base, LiquidAI) | 1,7 B | no disponible | GGUF | lfm1.0 | no disponible en esta ficha |
| Alternativas de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El kit no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia lfm1.0 (etiquetada como "other") puede imponer restricciones al uso comercial; es necesario revisar el texto completo en el archivo `model/LICENSE` del repositorio antes de desplegarlo en produccion.
- El kit esta validado unicamente en Apple Silicon con macOS 14 o superior; el rendimiento en otras plataformas no esta medido.
- Solo se incluye la cuantizacion Q4_K_M; no hay variantes Q5, Q8 o de mayor precision en este paquete.
- La ventana de contexto esta fijada en la receta a 16384 tokens; superarla requiere modificar la configuracion y no esta validado.
- No hay informacion sobre idiomas soportados, lo que impide garantizar un comportamiento adecuado en castellano sin pruebas propias.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-13) es posterior a la de esta ficha; conviene verificar la integridad y procedencia del paquete antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openmodelkit/LFM3-1.7B-Q4_K_M-llamacpp-OMK
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision concreta de los pesos: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Repositorio de Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release de llama.cpp `b12977`: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Script de instalacion: https://raw.githubusercontent.com/openmodelkit/openmodelkit/main/install.sh
