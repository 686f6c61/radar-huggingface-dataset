# sebast242/Qwen4-35b-ud-iq4_xs_Looped

## Resumen

Qwen4-35b-ud-iq4_xs_Looped es un paquete de despliegue publicado por el usuario sebast242 que empaqueta el modelo Qwen4-35B-A3B (desarrollado por Alibaba Qwen) en cuantización Unsloth Dynamic IQ4_XS, junto con el adaptador Strata Qwen4 Loop y un kit de instalación para Windows con motor CUDA. No se trata de un modelo entrenado desde cero, sino de una distribución que facilita la ejecución local del modelo base en hardware de consumo mediante el motor Strata Terminal 0.2.28 y su engine CUDA 0.1.74.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts (MoE), con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (según la nomenclatura A3B). La cuantización IQ4_XS reduce el peso en disco a unos 32 GB de pesos descargables, y el kit permite ejecutarlo con contexto de hasta 121.856 tokens (133K) en una GeForce RTX 5070 Ti de 16 GB de VRAM.

La relevancia de esta ficha radica en que documenta una vía concreta de inferencia local en Windows con CUDA, con un modo "Loop" de múltiples pasadas (1, 2 o 3 pasadas) que el autor describe como procesamiento iterativo. Es una distribución orientada a usuarios de Windows que quieren probar el modelo sin montar manualmente llama.cpp, vLLM u otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), según nomenclatura A3B del modelo base |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (inferido de la nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | 121.856 tokens (133K) en la configuración probada; configurable en el kit |
| Tipos de cuantizacion | IQ4_XS (Unsloth Dynamic UD-IQ4_XS); el autor menciona también un kit Q5_K_XL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards IQ4_XS de Unsloth) |
| Motor de inferencia | Strata Terminal 0.2.28 con engine CUDA 0.1.74 (Windows) |
| Adaptador | Strata Qwen4 Loop adapter |
| API local | Compatible OpenAI en http://127.0.0.1:8185/v1 |
| Model ID en API | qwen4-35b-a3b-ud-iq4_xs |
| Espacio en disco requerido | ~60 GB libres en SSD (32 GB de pesos + motor, runtime y adaptador) |
| Plataforma | Windows con CUDA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un coste de cómputo por token mucho menor que un modelo denso del mismo tamaño. Esta distribución no incluye información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base de Qwen, que no se ha proporcionado.

La innovación de este paquete es el modo Loop del adaptador Strata: el kit permite configurar 1, 2 o 3 pasadas de procesamiento sobre la misma petición. El autor documenta una prueba de tres pasadas en una RTX 5070 Ti (16 GB VRAM, 32 GB RAM, SSD) con contexto de 121.856 tokens, alcanzando alrededor de 60 token/s. Esa cifra mide la velocidad de generación de esa petición concreta y no debe extrapolarse a otros contextos o configuraciones. El instalador reutiliza los shards GGUF originales si ya están disponibles mediante el parámetro `-GGUFDirectory`.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation.
- Razonamiento multi-paso mediante el modo Loop de 2 o 3 pasadas configurable en el kit.
- Contexto largo: hasta 121.856 tokens en la configuración probada, adecuado para documentos extensos y conversaciones multi-turno.
- Servidor compatible con la API de OpenAI en local (http://127.0.0.1:8185/v1), lo que permite integrarlo con clientes y frameworks existentes.
- Ejecución local en Windows con CUDA mediante Strata Terminal.
- No se dispone de información sobre tool calling, function calling, visión, audio ni capacidades multilingües específicas en la documentación proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 121.856 tokens de contexto, el modelo puede resumir o analizar contratos, informes o expedientes completos sin fragmentarlos, en una estación de trabajo Windows con GPU de 16 GB.
- Asistente de código en el escritorio: al exponer una API compatible con OpenAI en localhost, se puede conectar a extensiones de editor que hablen ese protocolo y usarlo como autocompletado o chat de código sin enviar datos a la nube.
- Prototipado de agentes con razonamiento iterativo: el modo Loop de 2 o 3 pasadas permite encadenar refinamientos sobre la misma petición, útil para tareas de planificación o corrección de borradores.
- Investigación sobre inferencia cuantizada: el paquete sirve para medir el impacto de IQ4_XS y del modo Loop en calidad y velocidad sobre un MoE de 35B en hardware de consumo.
- Despliegue de un chatbot interno sin conexión: al ejecutarse íntegramente en local, es apto para entornos con requisitos de confidencialidad donde no se permite enviar datos a servicios externos.
- Evaluación comparativa de motores: permite contrastar el rendimiento de Strata CUDA frente a llama.cpp u Ollama con el mismo GGUF IQ4_XS en Windows.
- Educación y demos: instalación mediante `INSTALL.cmd` y arranque con `START-OPTIONS.cmd`, lo que reduce la barrera para quienes quieren probar un MoE grande en un PC con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la velocidad de generación reportada por el autor en su configuración de prueba:

| Metrica | Valor | Configuracion |
|---|---|---|
| Velocidad de generacion | ~60 token/s | RTX 5070 Ti 16 GB, 32 GB RAM, SSD, 121.856 tokens de contexto, 3 pasadas |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 16 GB es la configuración probada por el autor con IQ4_XS y 121.856 tokens de contexto; no se documenta el mínimo absoluto.
- GPU recomendada según la prueba: GeForce RTX 5070 Ti (16 GB). No se confirman otras GPU en la documentación.
- RAM del sistema: 32 GB en la configuración probada.
- Almacenamiento: unos 60 GB libres en SSD (32 GB de pesos más motor, runtime y adaptador).
- Cabe en GPU de consumo: sí, al menos en la RTX 5070 Ti de 16 GB según el autor; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue documentadas: Strata Terminal 0.2.28 con engine CUDA 0.1.74 en Windows, arranque desde ShaetherLm (Settings → Connection → Strata) o desde `START-OPTIONS.cmd`. El GGUF IQ4_XS de Unsloth es compatible con otros motores GGUF como llama.cpp u Ollama, aunque el kit no los documenta.
- Latencia y throughput: ~60 token/s en la configuración de tres pasadas descrita; no se aportan cifras de latencia ni de una sola pasada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo de categoría:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (IQ4_XS Loop, este paquete) | 35B totales, ~3B activos | 121.856 tokens en la prueba | no disponible | GGUF IQ4_XS + adaptador Strata |
| Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | no disponible en esta ficha | no disponible | safetensors (formato habitual del base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de un uso comercial hay que verificar la licencia del modelo base Qwen4-35B-A3B y la del adaptador Strata por separado.
- Es una distribución de terceros (sebast242), no oficial de Qwen ni de Unsloth; la calidad y el soporte dependen del autor.
- El kit está orientado exclusivamente a Windows con CUDA; no se documenta soporte para Linux, macOS ni ROCm.
- El modo Loop de 2 o 3 pasadas multiplica el coste de cómputo por petición; la cifra de ~60 token/s corresponde a esa configuración y no representa una pasada única.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base en safetensors; no se han publicado evaluaciones de esa degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación en esta ficha.
- No se dispone de información sobre sesgos, idiomas soportados ni limitaciones de contexto más allá del máximo probado.
- El instalador descarga unos 32 GB de pesos y requiere ~60 GB libres; conviene verificar el SHA-256 publicado antes de ejecutar el kit.
- La fecha de creación del repositorio (2026-12-05) y el modelo base Qwen4-35B-A3B no han podido contrastarse con fuentes independientes en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/Qwen4-35b-ud-iq4_xs_Looped
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF UD-IQ4_XS de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS
- Adaptador Strata Qwen4 Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Strata 0.2.28 (release): https://github.com/Niko1221/Strata/releases/tag/v0.2.28
- Kits Windows IQ4_XS Loop y Q5_K_XL: https://github.com/sebast242-creator/Qwen4-35B-IQ4-LOOP-Q5-Strata-Kits-for-Windows
- ShaetherLm para Windows: https://github.com/sebast242-creator/ShaetherLm
- Kit de instalación Windows v1.0: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Strata_Qwen4_35B_IQ4_XS_Loop_Windows_Kit_v1.0.zip
- SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Strata_Qwen4_35B_IQ4_XS_Loop_Windows_Kit_v1.0.zip.sha256
