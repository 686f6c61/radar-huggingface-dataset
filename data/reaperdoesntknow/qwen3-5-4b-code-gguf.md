# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

`reaperdoesntknow/qwen3.5-4B-Code-GGUF` es un repositorio de cuantizaciones GGUF publicadas por el usuario reaperdoesntknow a partir de un modelo de la familia Qwen3.5, en su variante de 4B orientada a codigo. El repositorio agrupa tres ficheros de cuantizacion del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) y un proyector multimodal en BF16, lo que indica que el checkpoint de origen es un modelo vision-language con componentes de texto y vision. La conversion se realizo con Unsloth, segun la propia model card.

El modelo de origen corresponde a la arquitectura `Qwen3_5ForConditionalGeneration`, con configuracion de texto en bfloat16 y un total de 4.326.350.848 parametros en los pesos completos segun los metadatos del Hub. El interes practico del repositorio es ofrecer pesos listos para ejecutar en llama.cpp y runtimes compatibles con GGUF, con opciones de cuantizacion que van de 4 a 8 bits para ajustar el consumo de memoria en equipos locales.

Conviene senalar que la model card es deliberadamente conservadora: no declara licencia, no identifica el checkpoint fuente exacto, no documenta datos de entrenamiento ni benchmarks, y no incluye pruebas de humo de inferencia. El repositorio debe tratarse como material de experimentacion local, no como un artefacto validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con componentes de texto y vision) |
| Parametros totales | 4.326.350.848 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (ficheros GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los metadatos GGUF no declaran licencia ni modelo base) |
| Formato de pesos | GGUF (llama.cpp); config de origen en bfloat16 |
| Tamano del repositorio | 10,7 GB |
| Precisión del config de texto | bfloat16 (no describe la precision de almacenamiento de los GGUF) |

## Arquitectura y entrenamiento

El checkpoint de origen se identifica en el `config.json` incluido como `Qwen3_5ForConditionalGeneration`, una clase que combina un componente de texto con un componente de vision. La configuracion de texto declara bfloat16 como precision de referencia. El repositorio publica tres cuantizaciones del modelo de lenguaje y un proyector multimodal (`Qwen3.5-4B.BF16-mmproj.gguf`) que no es un modelo autonomo y debe emparejarse con uno de los ficheros principales para tareas de imagen.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card indica que la conversion se hizo con Unsloth, pero no especifica la revision exacta del checkpoint fuente, el comando de conversion ni la version de la herramienta de cuantizacion. Tampoco se documenta ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Procesamiento de imagenes: el repositorio incluye un proyector multimodal BF16 que, combinado con un runtime compatible (por ejemplo, `llama-mtmd-cli`), habilita entradas de vision.
- Orientacion a codigo: el nombre del repositorio y el repositorio relacionado `Qwen3.5-4B-Coder` sugieren un enfasis en tareas de programacion, aunque no hay evaluacion que lo respalde.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que los ficheros pueden servirse mediante runtimes que exponen una API compatible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local con modelos de codigo: cargar el fichero Q4_K_M en llama.cpp para probar generacion de codigo en un portatil con GPU consumer, evaluando la calidad real antes de comprometerse con un despliegue.
- Asistente de programacion en el editor: servir el GGUF Q8_0 mediante un runtime compatible con endpoints y conectarlo a un plugin de autocompletado o chat, aceptando que la calidad debe validarse con pruebas propias.
- Analisis de capturas y diagramas tecnicos: emparejar el modelo con el proyector BF16 en `llama-mtmd-cli` para extraer texto o describir diagramas de arquitectura en documentacion interna.
- Prototipado de pipelines multimodales: usar el par modelo + proyector como banco de pruebas para evaluar latencia y consumo de memoria antes de migrar a un modelo mayor o a un servicio gestionado.
- Educacion y formacion en IA: desplegar el modelo en un aula o laboratorio con hardware limitado para que los alumnos experimenten con cuantizacion, prompts y comparativas entre Q4_0, Q4_K_M y Q8_0.
- Revision preliminar de codigo en local: integrar el modelo en un script que resuma diffs o explique funciones, siempre con revision humana obligatoria por el riesgo de codigo erroneo o vulnerable.
- Evaluacion comparativa de cuantizaciones: ejecutar el mismo conjunto de prompts contra los tres ficheros para medir diferencias de calidad y velocidad, dado que la model card no publica comparativa entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye benchmark de codigo, comparativa entre cuantizaciones ni evaluacion de seguridad, y advierte que el nombre orientado a codigo no establece una mejora de capacidad demostrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Como referencia orientativa basada en el tamano de pesos (4,33B parametros), Q4_0 y Q4_K_M rondarian los 2,5-3 GB de pesos mas overhead de contexto y KV cache; Q8_0 rondaria los 4,5-5 GB. Son estimaciones, no medidas publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: por tamano de pesos, las cuantizaciones Q4 deberian caber en GPUs consumer de 8 GB o mas, y Q8_0 en GPUs de 8-12 GB, siempre que el runtime y la longitud de contexto lo permitan. No hay pruebas de humo publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-mtmd-cli` para multimodal, con `--jinja` segun los ejemplos de la card original), y runtimes GGUF que soporten explicitamente Qwen3.5. El tag `endpoints_compatible` sugiere compatibilidad con servidores de API, pero no se detalla cuales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | 4,33B | no disponible | no disponible | GGUF (Q4_0, Q4_K_M, Q8_0) + proyector BF16 | Vision-language; sin benchmarks ni licencia declarada |
| Qwen3.5-4B-Coder (repo relacionado del mismo autor) | no disponible | no disponible | no disponible | Transformers | Repositorio relacionado citado en la card; relacion exacta no afirmada |
| Alternativas GGUF de 4B de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

No se han identificado en la informacion disponible alternativas concretas con datos comparables (parametros, contexto, benchmarks y licencia) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: los metadatos GGUF no incluyen licencia ni modelo base. Antes de redistribuir o usar comercialmente hay que confirmar los terminos del modelo de origen.
- Sin evaluacion de calidad: no hay benchmark de codigo, comparativa entre cuantizaciones ni evaluacion de seguridad. El nombre "Code" no garantiza mejora en programacion.
- Riesgo de codigo erroneo o vulnerable: la propia card advierte de que el codigo generado puede contener errores o vulnerabilidades y debe revisarse y probarse antes de ejecutarse.
- Riesgo de alucinacion: no se documenta mitigacion especifica; aplican los riesgos habituales de los modelos de lenguaje de este tamano.
- Contexto e idiomas desconocidos: no se declara longitud de contexto ni idiomas soportados, lo que impide planificar despliegues multilingues o con ventanas largas.
- Cuantizacion no auditada: la card indica que las etiquetas de cuantizacion siguen los nombres de fichero publicados y que no se ha realizado una auditoria a nivel de tensor; la cuantizacion puede alterar las salidas.
- Sin prueba de humo: no se documenta ninguna prueba de inferencia ni requisito de memoria especifico para estos exports.
- Proyector multimodal no autonomo: `Qwen3.5-4B.BF16-mmproj.gguf` no sustituye al fichero principal y requiere un runtime multimodal compatible.
- Fechas de creacion y actualizacion del repositorio (2026-10-31 y 2026-12-14) no permiten inferir madurez ni soporte continuado.
- Uso previsto por el autor: experimentacion y evaluacion local; no exponer secretos ni sistemas de produccion a codigo generado sin revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Repositorio relacionado (Transformers): https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth (herramienta de conversion citada): https://github.com/unslothai/unsloth
- llama.cpp (documentacion oficial): https://github.com/ggml-org/llama.cpp
- llama.cpp multimodal (mtmd): https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
