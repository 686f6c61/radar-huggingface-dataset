# NGARiAI/ngari-ft

## Resumen

NGARi ngari-ft es un ajuste fino completo (full fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por NGARiAI como parte de su programa "Open Source Saturday". El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parametros, y se distribuye unicamente en formato GGUF cuantizado a Q4_K_M (0,99 GB) para inferencia en el borde (edge) y despliegue local con Ollama. La model card lo presenta explicitamente como un artefacto historico: el primer modelo de produccion de la linea, conservado porque el catalogo aun lo ofrece, pero no recomendado frente a sus sucesores v2 y v3.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de ajuste fino completo sobre un modelo base pequeno, con datos de entrenamiento y receta publicados en el repositorio `NGARiAI/ngari-datasets`. Por otro, la propia model card es inusualmente transparente sobre el rendimiento: declara un promedio de 0,3102 en su evaluacion de chat, situandolo entre v1 y v2 y por debajo de v3, y advierte de que el checkpoint incluye sus fallos. Esa honestidad editorial es poco frecuente y conviene tenerla en cuenta al interpretar el resto de la informacion.

No hay datos publicados sobre la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni innovaciones tecnicas mas alla del propio ajuste completo. La informacion disponible permite caracterizar el modelo, su licencia y su despliegue, pero no estimar capacidades mas alla de lo que hereda del base Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen2.5-1.5B-NGARi-FT-q4_K_M.gguf`, 0,99 GB, sha256 prefijo `82e8ce2487ad83ad…`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo sobre Qwen2.5-1.5B-Instruct, es decir, se actualizaron todos los pesos del base en lugar de aplicar un adaptador LoRA sobre una base congelada. La model card insiste en esta distincion como caracteristica definitoria del checkpoint. La arquitectura subyacente es la de Qwen2.5 para modelos pequenos: transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida. No se documentan modificaciones estructurales respecto al base.

La informacion sobre el entrenamiento es escasa. Se indica que los datos estan publicados en `NGARiAI/ngari-datasets` y que la receta se encuentra en el subdirectorio `training/` del mismo repositorio, pero no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica metrica de calidad publicada es el promedio de la evaluacion de chat (0,3102), registrado por ejemplo en `ngari-ft-q4_K_M_chat_eval.json`, junto con la advertencia de que dos resultados del informe no se rederivan en la propia card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste de instrucciones de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad moderada, limitado por el tamano de 1,5B parametros.
- Generacion de codigo y resolucion de problemas matematicos sencillos, en linea con lo esperable del base Qwen2.5-1.5B-Instruct (no verificado para este ajuste).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; el base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: la model card declara unicamente ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local en el borde: el archivo GGUF Q4_K_M de 0,99 GB cabe en practicamente cualquier portatil y permite iterar sobre prompts sin conexion, usando Ollama como runtime. Es adecuado por su tamano y su licencia permisiva, no por su calidad absoluta.
- Asistente conversacional de bajo coste: para tareas de chat simple en ingles donde la latencia y el coste importan mas que la precision, el modelo puede ejecutarse en CPU o en GPU integrada con un consumo de memoria minimo.
- Evaluacion comparativa de linaje: util como referencia para reproducir la evaluacion de chat publicada (`chat_eval.json`) y comparar contra v1, v2 y v3 de la misma familia, dado que el autor publica los registros por ejemplo.
- Generacion de texto auxiliar en pipelines: resumenes cortos, clasificacion de texto o reescritura de frases en ingles, integrados como paso barato dentro de un flujo mayor donde un modelo grande seria sobredimensionado.
- Educacion e investigacion sobre ajuste fino: el par dataset + receta + checkpoint permite estudiar el efecto de un full fine-tune sobre un base pequeno y comparar con variantes LoRA de la misma linea.
- Despliegue en dispositivos con restricciones de memoria: entornos embebidos o contenedores con poca RAM pueden cargar el GGUF Q4_K_M y servir respuestas de baja complejidad sin GPU dedicada.
- Base para experimentos de destilacion: las etiquetas `distillation` y `lineage` sugieren su uso como punto de partida o referencia en experimentos de destilacion dentro del programa del autor, aunque la card no detalla el procedimiento.

## Benchmarks y rendimiento

La unica metrica publicada es el promedio de la evaluacion de chat propia del autor, que no equivale a un benchmark estandar y no es comparable directamente con MMLU, HumanEval o GSM8K.

| Metrica | ngari-ft (Q4_K_M) | Notas |
|---|---|---|
| Chat eval avg_score | 0,3102 | Evaluacion propia del autor; situado entre v1 y v2, por debajo de v3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con la cuantizacion Q4_K_M, incluyendo overhead de contexto; el archivo pesa 0,99 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos ocho anos, y en muchas integradas.
- Opciones de despliegue: Ollama (el autor lo cataloga explicitamente para este runtime), llama.cpp, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU consumer y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NGARi ngari-ft | 1,54B | no disponible | Apache-2.0 | GGUF Q4_K_M | Full fine-tune de Qwen2.5-1.5B-Instruct; chat eval 0,3102 (metrica propia) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion del base) | Apache-2.0 | safetensors, GGUF | Base sin ajuste; benchmarks estandar publicados por Alibaba |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mucho mayor y licencia mas restrictiva |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache-2.0 | safetensors, GGUF | Alternativa open source de tamano comparable centrada en edge |

La comparacion de rendimiento con benchmarks estandar no es posible porque ngari-ft no publica resultados en MMLU, HumanEval ni GSM8K. El chat eval de 0,3102 es una metrica interna del autor sin equivalente publico.

## Limitaciones y advertencias

- La propia model card declara que el modelo no es el recomendado y que se conserva solo porque el catalogo lo sigue ofreciendo; sus sucesores v2 y v3 puntuan mejor en la evaluacion del autor.
- El promedio de chat eval (0,3102) es bajo en terminos absolutos y corresponde a una metrica propia sin validacion externa; no debe interpretarse como rendimiento en benchmarks estandar.
- Idioma limitado al ingles segun la model card; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de 1,5B parametros; adecuado para tareas de baja exigencia, no para aplicaciones donde la precision factual sea critica.
- La longitud de contexto efectiva del ajuste no esta documentada; no se debe asumir que conserva los 32.768 tokens del base.
- Solo se publica cuantizacion Q4_K_M; no hay safetensors ni otras cuantizaciones para inspeccionar o reentrenar los pesos.
- El autor advierte que dos resultados del informe de evaluacion no se rederivan en la card, y que no reclama comparaciones de capacidad con modelos mayores ni resultados de benchmark presentados como agregados de flota.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la calidad del checkpoint y la falta de benchmarks estandar desaconsejan su uso en produccion sin evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Coleccion Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
