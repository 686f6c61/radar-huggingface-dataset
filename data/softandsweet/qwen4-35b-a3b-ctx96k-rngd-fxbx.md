# softandsweet/qwen4-35b-a3b-ctx96k-rngd-fxbx

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba). La ficha que nos ocupa, sin embargo, no es el modelo original, sino un paquete de despliegue publicado por el usuario softandsweet bajo el identificador `softandsweet/qwen4-35b-a3b-ctx96k-rngd-fxbx`. Este paquete empaqueta el modelo Qwen4-35B-A3B en formato propietario `fxbx` para ejecutarse sobre una única aceleradora Furiosa RNGD (NPU), con un perfil de contexto recortado a 98.304 tokens (entrada más salida).

El paquete incluye los pesos cuantizados a int8 para las capas MoE (40 capas, activando 8 expertos por token), proyecciones de atención y `lm_head` también en int8, activaciones en bf16 y KV cache de atención completa en FP8. El repositorio ocupa 36,3 GB, aunque en la primera ejecución se descarga además un fichero de aproximadamente 42 GB correspondiente a la tabla de embeddings n-gram del checkpoint original.

Es relevante porque demuestra la portabilidad de un modelo MoE de gran tamano a hardware NPU no convencional (Furiosa RNGD) mediante un runtime específico (`fxbx`), con validación numérica frente al original en CPU (97,2 % de coincidencia en el siguiente token, KL media de 0,0197). No obstante, el paquete no incluye visión ni MTP, no soporta tool calling, solo admite decodificación greedy sin streaming y procesa una única petición simultánea, lo que lo aleja de un uso en producción de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención completa y atención lineal, 40 capas de expertos |
| Parametros totales | 35B (según denominación del modelo original) |
| Parametros activos | A3B (aproximadamente 3B activos, 8 expertos por token) |
| Longitud de contexto | 98.304 tokens (entrada + salida combinadas); perfil recortado respecto al original |
| Tipos de cuantizacion | int8 en pesos MoE, proyecciones de atención, atención lineal y `lm_head`; activaciones bf16; KV cache de atención completa en FP8 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; se menciona que no se evaluó calidad en coreano) |
| Licencia | Apache 2.0 (tanto del modelo original como del paquete) |
| Formato de pesos | Paquete propietario `.fxbx` (no safetensors ni GGUF); tokenizador en `tokenizer-compat/` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 40 capas de expertos, del que se activan 8 expertos por token. La model card del paquete no describe el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esa información no está disponible en la documentación proporcionada. Lo que sí se detalla es la estrategia de cuantización y despliegue: pesos en int8 para expertos y proyecciones, activaciones en bf16 y KV cache de atención completa en FP8, lo que permite ajustar un modelo de 35B en una única NPU RNGD con un paquete de 36 GB.

La innovación técnica destacable no está en el modelo sino en el runtime: el paquete `fxbx` (versión 0.10.11) compila kernels para la NPU Furiosa RNGD y ejecuta inferencia sin recompilación en tiempo de ejecución ni fallback a CPU. Incluye reutilización de estado para prefijos comunes (una petición de 2.143 tokens pasa de 39 s a 0,24 s) y validación numérica frente al original en bf16 sobre CPU: coincidencia del 97,2 % en el siguiente token y KL media de 0,0197 en 393 posiciones. El modelo original incorpora un modo de razonamiento previo a la respuesta (etiquetas think), aunque el paquete no realiza parseo de tool calling.

## Capacidades

- Generación de texto en modo chat mediante plantilla de conversación.
- Razonamiento previo a la respuesta: el modelo emite primero un bloque de razonamiento y después la respuesta final.
- Procesamiento de contexto largo: hasta 98.304 tokens combinados de entrada y salida.
- Reutilización de prefijo para peticiones con historial común.
- No incluye capacidades de visión (explícitamente excluidas del paquete).
- No incluye MTP (multi-token prediction).
- No soporta tool calling ni function calling (la model card indica que no se realiza parseo de llamadas a herramientas).
- No soporta streaming.
- Solo decodificación greedy.
- Procesa una única petición simultánea.
- Capacidades multilingües: no evaluadas en la documentación; no disponible.

## Casos de uso

- Procesamiento por lotes de documentos largos: el contexto de 98.304 tokens permite enviar contratos, informes o expedientes completos en una sola petición para tareas de resumen o extracción, siempre que se acepte la latencia de una NPU única.
- Análisis de código en un repositorio acotado: con contexto largo se puede volcar un conjunto de ficheros y pedir explicaciones o detección de errores, aunque no hay evaluación pública de calidad en código.
- Asistente conversacional interno de baja concurrencia: para un equipo pequeno con peticiones secuenciales, la reutilización de prefijo acelera las conversaciones multi-turno con historial compartido.
- Generación de borradores técnicos con razonamiento explícito: útil cuando se quiere inspeccionar el bloque de razonamiento antes de la respuesta final, por ejemplo en documentación o análisis de requisitos.
- Despliegue en infraestructura NPU Furiosa RNGD: escenario de evaluación de hardware alternativo a GPU, donde el objetivo es medir viabilidad y coste energético de un modelo MoE de 35B en una sola tarjeta.
- Pruebas de conformidad y validación de cuantización: el paquete sirve para comparar salidas int8/FP8 frente al original bf16 en un entorno controlado, como demuestra la validación incluida en la model card.
- Tareas de investigación sobre eficiencia de inferencia: útil para estudiar latencias (aproximadamente 40 ms por token de prompt y por token generado) y comportamiento de caché de prefijo en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han evaluado puntuaciones de benchmark, ni comparación numérica con el original en contexto largo, ni calidad en coreano o código. Los únicos datos de rendimiento publicados son de validación numérica y latencia:

| Metrica | Valor |
|---|---|
| Coincidencia en siguiente token (vs. original bf16 en CPU) | 97,2 % |
| KL media (393 posiciones, 6 textos cortos) | 0,0197 |
| NLL original / paquete | 0,881 / 0,866 |
| Latencia por token de prompt | ~40 ms |
| Latencia por token generado | ~40 ms |
| Reutilización de prefijo (2.143 tokens) | 39 s → 0,24 s |
| Prueba de límite de contexto (97.998 tokens de prompt + 300 de generación) | 4.363 s |

## Requisitos de hardware

- Acelerador: una única Furiosa RNGD (NPU). No se soportan otras configuraciones según la model card.
- SDK requerido: 2026.4.0; runtime `fxbx` 0.10.11 (versiones inferiores presentan un fallo que descarga el modelo tras una petición que excede el límite).
- Almacenamiento: 36,3 GB de paquete más aproximadamente 42 GB adicionales descargados en la primera ejecución (tabla de embeddings n-gram), con revisión y SHA-256 fijados.
- Memoria: no se especifica VRAM ni memoria de NPU requerida; no disponible.
- GPU consumer: no aplica; el paquete está compilado para NPU Furiosa RNGD y no se ejecuta en GPU ni CPU.
- Opciones de despliegue: `fxbx run`, `fxbx serve` (servidor compatible con API de chat completions), `fxbx chat`, `fxbx inspect`, `fxbx validate`.
- Throughput: aproximadamente 25 tokens por segundo en generación (40 ms por token), procesamiento de prompt también a 40 ms por token, sin batching ni concurrencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del paquete ni del modelo original en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (paquete fxbx) | 35B | ~3B (8 expertos) | 98.304 | Apache 2.0 | `.fxbx`, NPU Furiosa RNGD |
| Qwen4-35B-A3B (original) | 35B | ~3B (8 expertos) | mayor que 98.304 (no especificado) | Apache 2.0 | safetensors (presumible), GPU/CPU |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la documentación modelos comparables concretos con datos verificables; la comparación de rendimiento con alternativas queda como no disponible.

## Limitaciones y advertencias

- El paquete no incluye visión ni MTP; no debe usarse para tareas multimodales.
- No soporta tool calling ni function calling, lo que impide integrarlo en pipelines de agentes que dependan de llamadas a herramientas.
- Solo decodificación greedy, sin muestreo, sin streaming y con una única petición concurrente: inadecuado para producción de alta concurrencia.
- El límite de contexto es de 98.304 tokens combinados; las peticiones que lo exceden se rechazan en lugar de truncarse. En versiones de `fxbx` anteriores a 0.10.11, una petición que excede el límite provoca la descarga del modelo del servidor.
- El valor por defecto de `max_tokens` en el servidor HTTP es 32; si el razonamiento consume ese presupuesto, el campo `content` queda vacío. Además, `finish_reason` devuelve `stop` aunque la respuesta se haya truncado, lo que puede enmascarar cortes.
- El tokenizador es el de compatibilidad del repositorio original (`tokenizer-compat/`); según la model card, secuencias como las etiquetas think dentro de mensajes de usuario pueden tokenizarse de forma distinta al tokenizador dedicado.
- No se han evaluado la calidad en contexto largo, la calidad en coreano ni la calidad en código; el rendimiento en esos escenarios es desconocido.
- Riesgo de alucinación: no cuantificado en la documentación; aplican los riesgos habituales de un modelo de lenguaje sin evaluación publicada.
- Sesgos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que se revisen todas las licencias incluidas y de que solo se carguen paquetes de confianza, dado que el paquete contiene kernels compilados y código de modelo embebido.
- La validación numérica se realizó sobre textos cortos (393 posiciones); no hay garantía de equivalencia con el original en contextos largos.
- La prueba de límite de contexto se realizó con la versión 0.10.10, no con la publicada (0.10.11); la reproducibilidad exacta de esa prueba no está confirmada.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/softandsweet/qwen4-35b-a3b-ctx96k-rngd-fxbx
- Modelo original: Qwen/Qwen4-35B-A3B (revisión 849378c8db0d4537b7c6731738147378729d8920), referenciado en la model card
- Código de portabilidad y registro de trabajo: https://github.com/smallstep-zzz/FuryLab/tree/main/qwen4-35b-a3b
- Runtime fxbX: https://github.com/smallstep-zzz/fxbX
