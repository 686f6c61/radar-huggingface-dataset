# richardyoung/Qwen2.5-7B-Instruct-JSpace-heretic-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-JSpace-heretic-MLX-4bit es una cuantizacion en 4 bits para MLX de un derivado "abliterated" (tambien llamado decensored o heretic) del modelo Qwen2.5-7B-Instruct de Alibaba. Lo publica el usuario richardyoung en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante el framework MLX, no en GPUs CUDA. El modelo base intermedio, Qwen2.5-7B-Instruct-JSpace-heretic, aplica una modificacion de direccion de rechazo sobre los pesos del instruct original para reducir las negativas del modelo ante peticiones que el alineamiento estandar bloquea.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), contexto nativo de 32.768 tokens en la familia Qwen2.5 y soporte multilingue amplio (chino, ingles, espanol, frances, aleman, arabe, etc., segun la model card original de Qwen2.5). La cuantizacion a 4 bits reduce el peso del repositorio a 4,3 GB, lo que permite su ejecucion en equipos con memoria unificada de 8-16 GB.

Es relevante por dos motivos: primero, demuestra el flujo de publicacion de variantes "sin censura" sobre modelos abiertos con licencia Apache 2.0; segundo, ejemplifica el ecosistema MLX de cuantizaciones de 4 bits orientadas a portatiles Mac. Hay que tener en cuenta que el acceso esta restringido (gated) y que el modelo no ha sido evaluado formalmente en benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados para MLX |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Qwen2.5-Instruct soporta 32.768 tokens nativos) |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponibles en la ficha (heredados de Qwen2.5: multilingue, con chino e ingles como principales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (4-bit), compatible con la libreria mlx |
| Tamano del repositorio | 4,3 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Fecha de creacion | 2026-11-05 |
| Descargas | 17 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por query agrupada (GQA), RoPE para codificacion posicional y normalizacion RMSNorm. Sobre esa base, el autor aplica la tecnica "abliteration", que consiste en identificar la direccion en el espacio de activaciones asociada al rechazo de peticiones y restarla (o proyectarla ortogonalmente) de los pesos, de modo que el modelo deja de activar la respuesta de negativa ante contenidos sensibles. El resultado se publica como Qwen2.5-7B-Instruct-JSpace-heretic, y de ahi se deriva la cuantizacion MLX 4-bit que nos ocupa.

No se dispone de informacion sobre el volumen de datos de entrenamiento adicional (si lo hubo), la composicion del dataset de ajuste fino, ni si se aplico RLHF o DPO especificos para esta variante. La cuantizacion a 4 bits se realiza con las utilidades de MLX (mlx_lm.convert), que agrupan pesos en bloques y aplican escalas por grupo; el resultado mantiene la estructura safetensors pero con tensores de menor precision. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo (el modelo original destaca en tareas tipo GSM8K y HumanEval, aunque no se aportan cifras para esta variante).
- Soporte de tool calling y function calling, presente en Qwen2.5-Instruct.
- Capacidad de seguir instrucciones complejas y mantener contexto largo (hasta 32.768 tokens en la familia original).
- Multilingue: chino, ingles, espanol, frances, portugues, aleman, italiano, ruso, arabe, japones, coreano, vietnamita, tailandes e indonesio (heredado).
- Modo "sin censura": la variante heretic reduce la tasa de rechazos ante peticiones que el modelo alineado bloquearia.
- No dispone de vision, audio ni modo thinking explicito (Qwen2.5-Instruct no es un modelo de razonamiento con etiquetas think en el sentido de QwQ).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como se comporta un modelo cuando se elimina la direccion de rechazo, comparando respuestas con el Qwen2.5-7B-Instruct original en tareas controladas de red teaming.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o dialogos con tematicas adultas donde el modelo alineado rechazaria la peticion; util en entornos de prototipado literario.
- Desarrollo local en Mac: al ser una cuantizacion MLX 4-bit de 4,3 GB, se puede ejecutar en un MacBook con 16 GB de memoria unificada usando mlx_lm.generate o mlx_lm.server, sin GPU dedicada.
- Asistente personal offline: conversacion multi-turno con contexto largo en un portatil Apple Silicon, sin enviar datos a la nube.
- Pruebas de robustez de pipelines: evaluar como se degrada la calidad al cuantizar a 4 bits frente al modelo en bf16, para decidir el nivel de cuantizacion en produccion.
- Generacion de codigo en entornos controlados: el modelo hereda la capacidad de Qwen2.5 en programacion, util para autocompletado o generacion de scripts en un IDE local con MLX.
- Fine-tuning ligero o LoRA sobre la variante heretic: base para experimentos de adaptacion a dominios especificos donde se quiere evitar el sesgo de rechazo del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones de tasa de rechazo para esta cuantizacion. Cualquier cifra que se cite para el modelo base Qwen2.5-7B-Instruct no es extrapolable directamente a esta variante 4-bit sin medicion propia.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,3 GB para los pesos en 4 bits, mas overhead de KV cache y activaciones; en la practica, entre 6 y 8 GB para contexto moderado.
- GPU recomendadas: no aplica CUDA; MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en consumer hardware: si, en cualquier Mac con 8 GB o mas de memoria unificada; con 16 GB se puede usar contexto largo con comodidad.
- Opciones de despliegue: mlx_lm (generate, server, convert), mlx-community/mlx-lm, LM Studio (soporte MLX), o cualquier frontend compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, salvo conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon concreto (un M2 Pro suele generar decenas de tokens por segundo con modelos 7B en 4 bits, pero no hay dato oficial para esta variante).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-JSpace-heretic-MLX-4bit (este) | 7,6 B | no disponible (32k en la familia) | 4-bit MLX | Apache 2.0 | Gated, Hugging Face |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 32.768 tokens | bf16, GPTQ, AWQ, GGUF | Apache 2.0 | Publico |
| Qwen2.5-7B-Instruct-abliterated (variantes de la comunidad) | 7,6 B | 32.768 tokens | bf16, GGUF | Apache 2.0 | Publico, segun autor |
| Llama-3.1-8B-Instruct (Meta) | 8 B | 128.000 tokens | bf16, GGUF, MLX | Llama 3.1 Community License | Publico, con restricciones |

La comparativa se limita a modelos de la misma categoria (7-8 B, instrucciones). No se dispone de datos de rendimiento especificos de esta variante para comparar numericamente.

## Limitaciones y advertencias

- Sesgos conocidos: al eliminar la direccion de rechazo, el modelo puede producir contenido ofensivo, ilegal o danino sin filtro; no debe desplegarse en aplicaciones orientadas al publico sin moderacion externa.
- Riesgo de alucinacion: igual o superior al de Qwen2.5-7B-Instruct, agravado por la cuantizacion a 4 bits, que puede degradar ligeramente la coherencia en tareas de razonamiento largo.
- Limitaciones de contexto e idioma: la ventana efectiva puede ser menor que los 32.768 tokens teoricos tras la cuantizacion; el rendimiento en idiomas distintos del chino e ingles no esta verificado para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor del modelo derivado no ofrece garantias; conviene revisar los terminos de Qwen2.5 originales y la legislacion aplicable sobre contenido generado.
- Acceso restringido: el repositorio es gated, por lo que hay que aceptar condiciones en Hugging Face antes de descargarlo; esto limita la reproducibilidad automatica en CI/CD.
- Compatibilidad: solo funciona con MLX; para otros runtimes hay que reconvertir a GGUF o bf16, lo que anula la ventaja de tamano.
- Caveat de produccion: la cuantizacion 4-bit no ha sido evaluada por el autor; conviene hacer una evaluacion propia antes de usarla en sistemas criticos.
- El tag arxiv:2611.17846 aparece en la ficha, pero no se ha verificado el contenido del paper en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-JSpace-heretic-MLX-4bit
- Modelo base intermedio: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-JSpace-heretic
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Paper referenciado en tags (no verificado): https://arxiv.org/abs/2611.17846
