# vigerix/viger-ai

## Resumen

VIGER AI 4B (v2) es un ajuste fino del modelo Qwen/Qwen3.5-4B realizado por el usuario vigerix y publicado en Hugging Face el 27 de diciembre de 2026. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M, aproximadamente 2,82 GB) con el objetivo de ejecución local en Ollama, reduciendo los requisitos de VRAM y RAM respecto al modelo base y eliminando la dependencia de servicios en la nube. El entrenamiento se realizó mediante LoRA SFT directamente sobre los pesos originales, sin ablación de pesos, lo que preserva las capacidades del modelo base.

El modelo está orientado a tres áreas concretas: desarrollo web con HTML y JavaScript, scripting para Roblox Studio y conversación multilingüe casual en inglés, ruso y uzbeko. Hereda la arquitectura del Qwen3.5-4B, aunque el autor no documenta cambios estructurales en la model card. Su relevancia reside en ofrecer una alternativa ligera y desplegable en hardware de consumo, con integración directa desde Hugging Face mediante `ollama run hf.co/vigerix/viger-ai`. La información técnica publicada es limitada: no consta licencia explícita, no se especifican hiperparámetros de entrenamiento ni datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de Qwen/Qwen3.5-4B (ajuste LoRA SFT) |
| Parametros totales | Aproximadamente 4B segun el modelo base (no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en), ruso (ru), uzbeko (uz), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,8 GB |
| Pesos cuantizados | Aproximadamente 2,82 GB (Q4_K_M) |
| Modelo base | Qwen/Qwen3.5-4B |
| Descargas | 918 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen 3.5 con aproximadamente 4.000 millones de parametros, y se ajusta mediante LoRA SFT ejecutado directamente sobre los pesos originales del modelo base. El autor indica explicitamente que no se aplico ablacion de pesos ("no destructive weight abliteration"), de modo que las capacidades originales del modelo base se mantienen intactas. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, los hiperparametros de LoRA ni si hubo fases adicionales de RLHF o DPO.

La innovacion destacable de esta publicacion es la combinacion del ajuste LoRA con una cuantizacion Q4_K_M que reduce el peso a 2,82 GB, permitiendo inferencia local en Ollama sin necesidad de definir un Modelfile personalizado. El apoyo a los idiomas ingles, ruso y uzbeko se refuerza mediante la etiqueta `uzbek` y las etiquetas de idioma declaradas, si bien no se documenta la proporcion de datos por idioma durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, ruso, uzbeko y chino.
- Desarrollo web centrado en HTML y JavaScript, con mejoria declarada por el autor en esas areas.
- Scripting para Roblox Studio.
- Conversacion casual de multiples turnos.
- Compatibilidad con endpoints compatibles con la API de Ollama (`endpoints_compatible`).
- Ejecucion local sin dependencia de la nube.
- El autor declara una etiqueta `coding`, aunque no se detallan capacidades especificas de razonamiento, tool calling, agentes, vision ni audio.

## Casos de uso

- **Generacion de componentes web front-end**: el modelo puede generar bloques de HTML y JavaScript para prototipos o paginas sencillas, aprovechando el ajuste especifico declarado por el autor en ese dominio y su ejecucion local con baja huella de memoria.
- **Scripting de Roblox Studio**: util para crear scripts Lua destinados a mecanicas de juego en Roblox Studio, area para la que el autor indica un ajuste especifico y que no esta igualmente cubierta por modelos generalistas pequenos.
- **Asistente de conversacion local multilingue**: su soporte de ingles, ruso y uzbeko lo hace adecuado para interfaces de chat internas en entornos donde se mezclan esos idiomas, ejecutandose integramente en local sin subir datos a la nube.
- **Despliegue en estaciones de trabajo con VRAM limitada**: al ocupar 2,82 GB en Q4_K_M, permite levantar un asistente de codigo o chat en equipos con GPU de gama media o incluso en CPU con Ollama, cuando el presupuesto de memoria es bajo.
- **Chat de soporte interno multilingue**: puede gestionar conversaciones multi-turno en ingles, ruso u uzbeko para asistencia tecnica de nivel basico, con las cautelas de licencia y alucinacion descritas mas abajo.
- **Prototipado rapido con Ollama**: la ejecucion directa mediante `ollama run hf.co/vigerix/viger-ai` permite integrar el modelo en flujos de prueba de pipelines conversacionales sin escribir Modelfiles ni configurar servidores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** con cuantizacion Q4_K_M (~2,82 GB de pesos), se puede estimar un consumo de entre 3 y 4 GB de memoria de GPU o RAM dependiendo de la longitud del contexto, aunque el autor no publica cifras oficiales.
- **GPU recomendadas:** el autor no especifica GPU recomendadas; por tamanos, deberia funcionar en tarjetas con 4 GB o mas de VRAM como GTX 1650, RTX 3050, RTX 4060 o superiores, y en GPU de servidor como A100 o H100 sin necesidad de ese hardware.
- **Cabida en GPU de consumo:** si, cabe en GPU de consumo con 4 GB o mas de VRAM gracias a la cuantizacion Q4_K_M.
- **Opciones de despliegue:** Ollama (metodo recomendado por el autor mediante `ollama run hf.co/vigerix/viger-ai`); al ser un GGUF, tambien deberia ser compatible con llama.cpp y otros motores que admitan GGUF.
- **Latencia y throughput:** no disponibles.
- **Nota sobre parametros:** la informacion de Hugging Face indica que el alcance del recuento de parametros no esta verificado, por lo que el tamano de 4B se infiere unicamente del modelo base declarado (Qwen/Qwen3.5-4B) y no de pesos verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas clave |
|---|---|---|---|---|---|
| VIGER AI 4B (v2) | No verificado; base Qwen/Qwen3.5-4B (~4B) | No disponible | No disponible | GGUF | en, ru, uz, zh |
| Qwen/Qwen3.5-4B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| Otros ajustes sobre Qwen 3.5 de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa con modelos de la misma categoria con cifras verificadas: la informacion proporcionada no incluye contexto, licencia, formato ni rendimiento del modelo base, y no se han documentado alternativas comparables.

## Limitaciones y advertencias

- **Licencia no disponible:** la licencia del modelo no consta en la ficha de Hugging Face; antes de usarlo en produccion o de forma comercial es necesario verificarla con el autor o en el repositorio.
- **Rendimiento no verificado:** no se han publicado benchmarks, por lo que el rendimiento real frente al modelo base Qwen3.5-4B en tareas de codigo o chat no puede confirmarse de forma objetiva.
- **Datos de entrenamiento desconocidos:** no se detalla el dataset de LoRA SFT, lo que impide evaluar sesgos potenciales o el grado de sobreajuste a los dominios mencionados (HTML/JS, Roblox Studio).
- **Riesgo de alucinacion:** como cualquier modelo pequeno cuantizado en Q4_K_M, puede generar codigo o respuestas incorrectas; las cuantizaciones de 4 bits pueden degradar ligeramente la precision en tareas de codigo.
- **Cobertura idiomatica no cuantificada:** se declaran ingles, ruso, uzbeko y chino, pero no se especifica la calidad relativa en cada uno ni la proporcion de datos por idioma.
- **Contexto no documentado:** no se publica la longitud de contexto soportada, por lo que no puede garantizarse el rendimiento en ventanas largas.
- **Recuento de parametros sin verificar:** la propia informacion de Hugging Face advierte que el alcance del recuento de parametros no esta verificado; cualquier dimension de VRAM estimada a partir de la familia 4B debe considerarse una aproximacion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/vigerix/viger-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
