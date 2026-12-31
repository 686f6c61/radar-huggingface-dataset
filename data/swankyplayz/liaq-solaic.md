# SwankyPlayz/liaq-solaic

## Resumen

Liaq Solaic es un adaptador LoRA publicado por el usuario SwankyPlayz bajo la marca KaiKie, diseñado para convertir el modelo base Qwen/Qwen4-35B-A3B en un asistente orientado a programacion, razonamiento y flujos agenticos con soporte de tool calling. No es un modelo completo: el repositorio contiene unicamente los pesos del adaptador (0,2 GB), por lo que su uso exige descargar el checkpoint base de Qwen4-35B-A3B y cargarlo con PEFT.

El autor presenta el adaptador como parte del ecosistema "Liaq", pensado para funcionar junto a un runtime de agentes propio que gestiona la ejecucion de herramientas, el sistema de archivos y la terminal. Segun la model card, el entrenamiento se realizo con QLoRA y SFT sobre el modelo base, con una longitud de contexto de 2.048 tokens durante el entrenamiento, y cubre ingles, hindi y comunicacion en Hinglish (code-switching ingles-hindi).

Su relevancia es limitada y experimental: el repositorio registra cero descargas y cero "likes" en el momento de la consulta, no incluye benchmarks y el identificador del adaptador citado en el ejemplo de carga ("SwankyPlayz/liaq-solaic-stage2-lora", subcarpeta "lora_stage2") no coincide con el ID real del repositorio, lo que sugiere que la publicacion esta incompleta o en revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4-35B-A3B (modelo base de tipo MoE, segun la nomenclatura A3B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de clase 35B (cifra exacta no disponible) |
| Parametros activos | No disponible (la nomenclatura del base "A3B" sugiere aproximadamente 3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 2.048 tokens usados durante el entrenamiento (contexto nativo del base: no disponible) |
| Tipos de cuantizacion | El adaptador se entreno con QLoRA; el modelo base admite cuantizacion en el backend elegido (tipos concretos no disponibles) |
| Idiomas soportados | Ingles e hindi, incluida comunicacion en Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria peft; adaptador LoRA) |

## Arquitectura y entrenamiento

Liaq Solaic es un adaptador PEFT/LoRA (segun los tags, entrenado con Unsloth, QLoRA y SFT) que se monta sobre el checkpoint Qwen/Qwen4-35B-A3B. No se proporcionan hiperparametros del adaptador (rango, alpha, modulos objetivo), composicion del dataset de SFT ni numero de tokens de entrenamiento. La model card indica que el entrenamiento se realizo con una ventana de 2.048 tokens y que el adaptador se organiza en fases ("lora_stage2", segun la subcarpeta del ejemplo de carga), aunque no se detalla en que consiste cada fase.

No consta el uso de RLHF o DPO. El objetivo declarado del ajuste es reforzar tres areas: generacion y depuracion de codigo, razonamiento estructurado siguiendo instrucciones complejas, y generacion de llamadas a herramientas en formato estructurado. Tambien se entrena una identidad conversacional que responde al nombre "Liaq" y reconoce a KaiKie como desarrollador.

## Capacidades

- Programacion: escritura y explicacion de codigo, depuracion, comprension de bases de codigo existentes, refactorizacion, algoritmos, logica de programacion y SQL.
- Razonamiento: resolucion logica de problemas, analisis tecnico, apoyo matematico y descomposicion de instrucciones complejas.
- Tool calling: generacion de llamadas a herramientas estructuradas, interpretacion de definiciones de herramientas, generacion de argumentos y procesamiento de respuestas de herramientas; la ejecucion real la realiza el runtime externo.
- Flujos agenticos multi-paso: continuacion de interacciones con herramientas en el contexto de un runtime compatible (Liaq Runtime).
- Multilingue: ingles, hindi y Hinglish, incluido code-switching natural entre ingles e hindi.
- Conversacion: asistencia multi-turno con contexto de 2.048 tokens en entrenamiento.
- Identidad definida: responde como Liaq y atribuye su desarrollo a KaiKie.

## Casos de uso

- Asistente de programacion en un IDE: el adaptador puede explicar codigo, proponer refactorizaciones y depurar errores en conversaciones multi-turno dentro de un limite de 2.048 tokens, adecuado para fragmentos de archivo y no para repositorios completos.
- Generacion de consultas SQL y analisis tecnico: el ajuste en SFT orientado a tareas de desarrollo permite convertir descripciones en lenguaje natural en consultas SQL y explicar la logica resultante.
- Agente con acceso a terminal y sistema de archivos: integrado en el Liaq Runtime, el modelo genera llamadas estructuradas a herramientas y consume sus respuestas, mientras el runtime gestiona permisos y ejecucion.
- Atencion tecnica en hindi e ingles: su soporte de Hinglish lo hace util para soporte a desarrolladores o usuarios en la India que alternan ambos idiomas en una misma conversacion.
- Automatizacion de pipelines de CI/CD con herramientas externas: puede generar argumentos de tool calling estructurados (por ejemplo, invocar comandos de compilacion o consultar APIs) si el runtime los expone como herramientas definidas.
- Apoyo educativo en matematicas y logica: el ajuste en razonamiento estructurado permite descomponer problemas paso a paso y producir explicaciones organizadas.
- Prototipado de agentes de investigacion: util como pieza de generacion de lenguaje en un sistema agentico donde otras componentes gestionan la memoria y el contexto, dado que el modelo solo cubre la capa de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo no puede ejecutarse: requiere cargar el modelo base Qwen4-35B-A3B. El tamano del adaptador (0,2 GB) no es indicativo de los requisitos reales de memoria.
- VRAM estimada: no disponible de forma exacta para el base; un modelo de clase 35B en float16 requiere del orden de 70 GB de pesos, cifra que se reduce con cuantizacion (por ejemplo, a 4 bits, aproximadamente 18-20 GB), aunque estos calculos son estimaciones generales no confirmadas en la documentacion del modelo.
- GPU recomendadas: no disponibles en la informacion; para el modelo base de clase 35B serian necesarias GPU de datacenter (A100, H100) o configuraciones multi-GPU, y con cuantizacion agresiva podria ajustarse en GPU de consumo de gama alta con suficiente memoria, dato no confirmado.
- Cabe en GPU de consumo: no disponible; la model card advierte explicitamente de no asumir compatibilidad con una GPU concreta basandose en el tamano del adaptador.
- Opciones de despliegue: PEFT con Transformers y Accelerate (documentado); otros backends como vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador y dependen del soporte de la arquitectura base y de LoRA.
- Latencia y throughput: no disponibles.
- Notas de compatibilidad: la model card menciona offloading a CPU y a GPU para sistemas con memoria limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liaq Solaic (adaptador sobre Qwen4-35B-A3B) | Adaptador LoRA sobre base de clase 35B | 2.048 tokens en entrenamiento | Sin benchmarks publicados | Apache-2.0 | Hugging Face, 0 descargas |
| Modelo base Qwen/Qwen4-35B-A3B | Clase 35B, MoE (segun nomenclatura A3B) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Checkpoint base en Hugging Face |
| Otros ajustes LoRA de codigo sobre bases Qwen | Variable | Variable | No disponible | Variable | Disponibles en el ecosistema (LaMA/Qwen fine-tunes), datos concretos no disponibles |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; la unica referencia solida es el propio modelo base, del que no se han incluido cifras de rendimiento.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; sin el checkpoint base compatible el modelo no funciona. El ejemplo de carga de la model card referencia "SwankyPlayz/liaq-solaic-stage2-lora" y la subcarpeta "lora_stage2", mientras que el ID del repositorio es "SwankyPlayz/liaq-solaic": esta inconsistencia puede indicar que la publicacion esta incompleta y conviene verificar que los pesos finales del adaptador esten presentes.
- Ventana de contexto efectiva de entrenamiento de 2.048 tokens: insuficiente para tasas de repositorio completos, documentos largos o conversaciones extensas sin estrategias externas de gestion de contexto.
- La model card no incluye evaluaciones de calidad; no hay evidencia publicada de que el ajuste mejore al modelo base en codigo o razonamiento.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo, herramientas o argumentos incorrectos; la model card advierte de que el modelo no ejecuta acciones externas por si mismo, sino que genera representaciones estructuradas.
- Cobertura idiomatica limitada a ingles e hindi/Hinglish; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Restricciones de uso: licencia Apache-2.0 para el adaptador, pero el uso comercial depende tambien de la licencia y las condiciones del checkpoint base Qwen4-35B-A3B, no disponibles en la informacion.
- El desarrollo del sistema agentico depende de un runtime externo (Liaq Runtime) cuyas caracteristicas, licencia y disponibilidad no se detallan.
- Señales de madurez baja: 0 descargas, 0 "likes" y fecha de creacion reciente (31 de diciembre de 2026); no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SwankyPlayz/liaq-solaic
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
