# sebast242/Strata-Looped-Gyro-S-125B-windows

## Resumen

Strata Looped Gyro-S 125B for Windows es un paquete de distribucion (kit) publicado en Hugging Face por el usuario sebast242 que permite ejecutar en Windows el modelo Qwen3.8-Flash-Next 125B en su variante Gyro-S, combinado con el adaptador Looped del desarrollador alesha-pro. El repositorio no contiene pesos propios: es una capa de empaquetado e instalacion que reutiliza una instalacion existente de Gyro-S y anade un motor Strata compilado para GPUs NVIDIA con CUDA compute capability 12.0.

El problema que aborda es la puesta en marcha de un modelo de 125B en hardware de consumo. El kit incluye un instalador (INSTALL.cmd) que detecta la carpeta de Gyro-S del usuario, crea una carpeta Looped y expone un endpoint compatible con la API de OpenAI en http://127.0.0.1:8180/v1, de modo que otras aplicaciones del mismo equipo pueden conectarse al modelo. La configuracion probada por el autor es una RTX 5070 Ti con 16 GB de VRAM, 32 GB de RAM y SSD, con una ventana de contexto configurada de 82K tokens y un prompt procesado de 31.452 tokens.

La relevancia del proyecto es acotada pero concreta: demuestra un flujo de inferencia local para un modelo grande mediante cuantizacion agresiva (la etiqueta IQ4_XS-LOOP aparece en la model card) y un mecanismo de "loop passes" que permite ejecutar el adaptador desactivado (1 pasada), en el valor por defecto del kit (2 pasadas) o con tres pasadas. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni evaluaciones de rendimiento del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base referenciado es Qwen3.8-Flash-Next 125B; arquitectura interna no documentada) |
| Parametros totales | 125B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 82K configurados en la sesion de prueba reportada por el autor |
| Tipos de cuantizacion | IQ4_XS-LOOP (etiqueta de la model card); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el kit apunta a los pesos GGUF de agentionai/Qwen3.8-Flash-Next-Gyro-GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.8-Flash-Next 125B ni sobre el adaptador Looped de alesha-pro: la model card no describe capas, atencion, tipo de mezcla de expertos ni estrategia de entrenamiento. Lo unico documentado es el mecanismo de inferencia: el kit Strata permite aplicar el adaptador Looped con un numero configurable de pasadas (1, 2 o 3), lo que sugiere un esquema de reutilizacion de capas o de aplicacion iterativa del adaptador, pero el autor no detalla el funcionamiento interno.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion empleada, IQ4_XS-LOOP, es una variante de cuantizacion de 4 bits del ecosistema GGUF adaptada al esquema de loop, segun la etiqueta de la model card, pero no se especifica el error de cuantizacion ni la perdida de calidad asociada.

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje de 125B, por lo que se asume capacidad de generacion, aunque no hay evaluacion publicada en la informacion disponible.
- Razonamiento multi-paso mediante loop passes: el kit permite ejecutar el adaptador Looped con 1, 2 o 3 pasadas, lo que habilita un modo de razonamiento iterativo configurable.
- Contexto largo: la sesion de prueba procesa un prompt de 31.452 tokens con una ventana configurada de 82K.
- Servidor compatible con la API de OpenAI: expone un endpoint en http://127.0.0.1:8180/v1, lo que permite integrar el modelo con clientes que hablen el protocolo de OpenAI.
- Integracion con la aplicacion ShaetherLm 1.4 mediante el panel Settings → Connection → Strata.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un modelo de 125B en una estacion de trabajo Windows: el kit permite levantar el modelo en una RTX 5070 Ti de 16 GB mediante cuantizacion IQ4_XS-LOOP y el motor Strata, sin necesidad de infraestructura en la nube.
- Sustitucion de la API de OpenAI en herramientas existentes: al exponer un endpoint compatible en http://127.0.0.1:8180/v1, aplicaciones que ya usan el cliente de OpenAI pueden apuntar a la instancia local sin cambios de codigo.
- Procesamiento de documentos largos: con 82K tokens de contexto configurados y capacidad de procesar prompts de mas de 31.000 tokens, el modelo puede resumir o analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Razonamiento iterativo controlado: el selector de loop passes permite comparar la calidad de las respuestas con 1, 2 o 3 pasadas, util para experimentar con tecnicas de test-time compute en un entorno local.
- Integracion con ShaetherLm 1.4: la aplicacion del mismo autor puede conectarse directamente al motor Strata y usar el modelo como backend conversacional.
- Entorno de pruebas para desarrolladores de adaptadores: al reutilizar una instalacion de Gyro-S existente, el kit sirve para validar el adaptador Looped de alesha-pro sobre pesos GGUF sin reconfigurar el entorno base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es operativa: en una RTX 5070 Ti con 16 GB de VRAM, 32 GB de RAM y SSD, con tres loop passes, el motor proceso un prompt de 31.452 tokens con una ventana de contexto configurada de 82K. No se indican tokens por segundo, latencia por token ni puntuaciones en MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM: la configuracion probada usa una RTX 5070 Ti con 16 GB de VRAM. Para un modelo de 125B en cuantizacion de 4 bits, la VRAM necesaria seria muy superior a 16 GB si se cargara completo en GPU; el kit probablemente descarga parte de las capas en RAM, pero el autor no detalla la estrategia de offload.
- RAM: 32 GB en la configuracion probada.
- Almacenamiento: SSD requerido en la configuracion del autor.
- GPU compatibles: el build de Windows esta compilado para GPUs NVIDIA con CUDA compute capability 12.0, lo que limita la compatibilidad a generaciones recientes (serie RTX 50 y posteriores).
- Despliegue: motor Strata con instalador INSTALL.cmd, servidor compatible con OpenAI en el puerto 8180, y aplicacion cliente ShaetherLm 1.4. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, y el repositorio es un kit de instalacion mas que un modelo con pesos y evaluaciones propias. Como referencia, el kit apunta a los pesos GGUF de agentionai/Qwen3.8-Flash-Next-Gyro-GGUF y al adaptador de alesha-pro/Looped-Qwen3.8-Flash-Next, pero no se aportan metricas para comparar con otros modelos de 125B.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del kit ni la de los pesos subyacentes, por lo que no se puede confirmar el uso comercial.
- Compatibilidad de hardware restringida: el build de Windows requiere CUDA compute capability 12.0, lo que excluye GPUs anteriores a la serie RTX 50.
- Dependencia de terceros: el kit reutiliza una instalacion de Gyro-S y apunta a pesos y adaptadores alojados en otros repositorios, de modo que su funcionamiento depende de que esos recursos sigan disponibles.
- Falta de evaluacion: no hay benchmarks ni evaluaciones de calidad, sesgos o alucinacion del modelo base ni del adaptador Looped.
- Idiomas no documentados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Configuracion de contexto: los 82K tokens son la ventana configurada en la sesion de prueba, no una especificacion oficial del modelo base.
- Fecha del repositorio: la model card indica fechas de creacion y actualizacion en diciembre de 2026, lo que conviene verificar antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/Strata-Looped-Gyro-S-125B-windows
- Descarga del kit para Windows: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Strata_Looped_Kit_v1.0.zip
- SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Strata_Looped_Kit_v1.0.zip.sha256
- Kit base Strata + Gyro-S: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Strata_Kit_v1.3_0.2.23.zip
- Space ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
- Documentacion de la API de Strata: https://github.com/Niko1221/Strata/blob/main/docs/AI_REFERENCE.md
- Pesos Gyro-S de agentionai: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Adaptador Looped de alesha-pro: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Codigo fuente del fork Strata Looped: https://github.com/alesha-pro/Strata/tree/aebf1cfa9b408e11e967a2c99fe2da5440665908
