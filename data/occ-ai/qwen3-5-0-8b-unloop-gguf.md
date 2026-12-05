# occ-ai/Qwen3.5-0.8B-Unloop-GGUF

## Resumen

Qwen3.5-0.8B-Unloop-GGUF es la distribucion en formato GGUF del ajuste fino occ-ai/Qwen3.5-0.8B-Unloop, desarrollado por OCC AI (Optimal Cognitive Core) a partir del modelo base Qwen3.5-0.8B de Alibaba Qwen. El objetivo del ajuste es corregir uno de los problemas mas habituales en los modelos pequenos con modo de razonamiento: la tendencia a entrar en bucles de pensamiento repetitivo y a malgastar tokens en cadenas de razonamiento ineficientes. Esta version GGUF traslada esas mejoras a llama.cpp, Ollama y LM Studio, con lo que el modelo puede ejecutarse en hardware de consumo.

El modelo conserva la naturaleza multimodal del base: la etiqueta de pipeline es image-text-to-text y el repositorio incluye un proyector de vision (mmproj) separado que es necesario para procesar imagenes. Con 772.845.888 parametros reales (es decir, aproximadamente 0,8 mil millones) y un peso de 1,56 GB en BF16, es un modelo pensado para entornos con recursos muy limitados, inferencia en CPU, dispositivos de borde o agentes ligeros que necesitan razonamiento con etiquetas think pero sin penalizaciones de repeticion.

La relevancia actual del modelo radica en dos factores. Primero, la familia Unloop cubre 0,8B, 2B, 4B y 9B, lo que permite escalar el mismo comportamiento anti-bucle segun el presupuesto de computo. Segundo, la licencia Apache 2.0 tanto del ajuste como del modelo base facilita el uso comercial sin restricciones adicionales, algo poco frecuente en modelos con capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B; detalles de atencion no disponibles) |
| Parametros totales | 772.845.888 (0,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 40.960 tokens en el ejemplo de llama-server; contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, BF16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj F16 separado para vision) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parametros. La model card del repositorio GGUF no detalla la arquitectura interna del base (tipo de atencion, uso de RoPE, capas, dimensiones), por lo que esos datos deben consultarse en la model card del modelo original. Lo que si se explicita es el objetivo del ajuste: eliminar bucles e ineficiencias en el razonamiento. El autor remite a la model card de occ-ai/Qwen3.5-0.8B-Unloop para conocer el enfoque de entrenamiento, las mediciones de bucles y los benchmarks.

Una consecuencia practica del entrenamiento anti-bucle es que el modelo ya no necesita penalizacion de presencia ni de repeticion para evitar degeneraciones. La model card recomienda explicitamente presence_penalty 0, frente al comportamiento del base, que si requiere estas penalizaciones. Tambien se recomienda permitir salidas largas: 32.768 tokens en general y 81.920 para matematicas y codigo de nivel competicion, lo que sugiere que el ajuste mantiene o amplia la capacidad de razonamiento extendido del base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el ajuste Unloop.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat embebida en cada archivo GGUF.
- Razonamiento con etiquetas think, activable mediante enable_thinking en los chat-template-kwargs.
- Razonamiento anti-bucle: el ajuste elimina la necesidad de penalizaciones de repeticion y reduce las cadenas de pensamiento repetitivas.
- Procesamiento de imagenes (image-text-to-text) siempre que se cargue el proyector de vision mmproj junto al modelo.
- Razonamiento matematico y generacion de codigo, con soporte para salidas de hasta 81.920 tokens en tareas de competicion.
- Compatibilidad con API OpenAI a traves de llama-server, lo que facilita integraciones existentes.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Tool calling y function calling: no se mencionan explicitamente en la model card.

## Casos de uso

- Asistentes en dispositivos de borde: con 0,54 GB en Q4_K_M, el modelo cabe en moviles, Raspberry Pi o mini-PC sin GPU y puede gestionar conversaciones multi-turno con contexto de hasta 40.960 tokens, lo que lo hace adecuado para asistentes locales sin conexion.
- Razonamiento con presupuesto de tokens ajustado: el ajuste anti-bucle evita que el modelo malgaste tokens en cadenas repetitivas, algo critico en entornos donde cada token de salida tiene coste o latencia medible.
- Procesamiento de documentos con imagenes: cargando el mmproj F16, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas, util para digitalizacion de facturas o tickets en local.
- Generacion de codigo en pipelines ligeros: con salidas de hasta 81.920 tokens para codigo de nivel competicion, puede integrarse en tareas de autocompletado o generacion de tests en entornos con recursos limitados.
- Prototipado rapido de agentes: la compatibilidad con la API OpenAI de llama-server permite sustituir un modelo remoto por este en fase de desarrollo, reduciendo costes y latencia de red.
- Educacion y tutoria automatizada: el modo de razonamiento con etiquetas think permite mostrar el proceso de resolucion de problemas matematicos paso a paso, con la ventaja de que el ajuste reduce las repeticiones en la explicacion.
- Clasificacion y extraccion de informacion en lote: al ser un modelo pequeno y rapido, es viable ejecutar miles de inferencias en CPU para tareas de etiquetado, resumen o extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo original (occ-ai/Qwen3.5-0.8B-Unloop) para consultar las mediciones de bucles y benchmarks, pero esos datos no se incluyen en el repositorio GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para Q4_K_M, 0,9 GB para Q8_0 y 1,8 GB para F16/BF16, incluyendo overhead de contexto moderado.
- Proyector de vision: 0,20 GB adicionales en F16 si se procesan imagenes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en A100 o H100, aunque el modelo es demasiado pequeno para aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Unloop-GGUF | 0,8B | hasta 40.960 (segun ejemplo) | Si (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Si | Apache 2.0 | HF |
| Qwen3.5-2B-Unloop-GGUF | 2B | no disponible | Si | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B-Unloop-GGUF | 9B | no disponible | Si | Apache 2.0 | GGUF en HF |

La comparativa mas directa es con el modelo base Qwen3.5-0.8B: mismo tamano y licencia, pero el ajuste Unloop elimina la necesidad de penalizaciones de repeticion y reduce los bucles de razonamiento. Dentro de la propia familia Unloop, las versiones 2B, 4B y 9B ofrecen mas capacidad a cambio de mas VRAM. No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas de otros autores.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de 0,8B, la tasa de alucinacion es inherentemente alta; no es adecuado para tareas que requieran precision factual sin verificacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero al derivar de Qwen3.5-0.8B hereda los del modelo base.
- Contexto: el contexto maximo real del base no se especifica; el ejemplo de llama-server usa 40.960 tokens, pero no se garantiza que el modelo mantenga calidad en toda esa ventana.
- Idiomas: no se detalla la cobertura linguistica; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Razonamiento: aunque el ajuste reduce bucles, no los elimina por completo en todos los escenarios; la temperatura recomendada (0,6) y top_p 0,95 deben respetarse para evitar degeneraciones.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base Qwen3.5-0.8B por si hubiera terminos adicionales.
- Capacidad: 0,8B es un tamano muy limitado para tareas complejas de razonamiento o codigo; para produccion con requisitos altos, considerar las versiones 4B o 9B de la familia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop-GGUF
- Modelo original: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- Repositorio GitHub de OCC: https://github.com/optimal-cognitive-core
- Checksums: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop-GGUF/blob/main/LICENSE
