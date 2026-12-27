# zoloziak/Cydonia-24B-v4.3-heretic-v4-mlx-m2pro32

## Resumen

Cydonia-24B-v4.3-heretic-v4-mlx-m2pro32 es una cuantizacion mixta en formato MLX de Cydonia-24B-v4.3-heretic-v4, un modelo denso de 24 000 millones de parametros orientado a generacion creativa y roleplay, publicado por el usuario zoloziak. El modelo base pertenece a coder3101 y esta construido sobre una arquitectura de tipo transformer de familia Mistral, segun las etiquetas del repositorio.

La peculiaridad de esta variante es la receta de cuantizacion por tensor en lugar de una cuantizacion uniforme a 4 bits: mantiene atencion, embeddings y lm_head a 8 bits, las proyecciones down del MLP a 6 bits con grupo de 32 y las proyecciones gate/up a 6 bits con grupo de 64. El resultado ocupa 19 GB en disco (20,7 GB de repositorio) y esta disenado para residir completamente en la memoria unificada de un Apple M2 Pro de 32 GB, sin paginacion a SSD.

Su relevancia ahora es acotada pero util: demuestra una estrategia de presupuesto de bits discriminada por sensibilidad de tensor para hardware con memoria unificada limitada, y documenta la receta completa de forma reproducible en un fichero JSON dentro del repositorio. No hay publicados resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Mistral (segun etiquetas del repo) |
| Parametros totales | 24B (segun el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta: 8 bits (atencion, embeddings, lm_head), 6 bits con grupo 32 (proyecciones down del MLP), 6 bits con grupo 64 (proyecciones gate/up), minimo 4 bits con grupo 32 en tablas de embeddings n-gram |
| Idiomas soportados | No disponibles |
| Licencia | other (sigue la del modelo base) |
| Formato de pesos | MLX safetensors; libreria mlx; 19 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 24B de la familia Mistral, etiquetado por el autor como "creative/roleplay". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de post-entrenamiento como RLHF o DPO. El sufijo "heretic" del modelo base no se explica en la informacion proporcionada y no debe interpretarse sin verificar la model card original.

La aportacion tecnica de esta variante reside en la conversion: el autor aplica un predicado afin mixto por tensor sobre mlx-lm y mlx-vlm, con verificacion previa de recuento de tensores antes de escribir ningun peso. La receta se distribuye en `recipe-m2pro32.json`. El criterio de asignacion de bits prioriza los tensores que determinan la atencion y la salida (8 bits), da grupos mas finos a la ruta de escritura al flujo residual (down a 6 bits, grupo 32) y presupuesto mas grueso a gate/up (6 bits, grupo 64). Si la arquitectura base los contemplase, la receta protegeria expertos compartidos y cabezas MTP empleadas en decodificacion especulativa.

## Capacidades

- Generacion de texto libre en dominios creativos y de roleplay, segun la caracterizacion del modelo base por parte del autor.
- Conversaciones multi-turno con roleplay persistente de personajes, si el contexto evaluado lo permite.
- Escritura creativa: relatos, dialogos, ficcion interactiva y continuacion de texto.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de pensamiento.
- Cobertura multilingue no disponible: el repositorio no declara idiomas.

## Casos de uso

- Roleplay local en Apple Silicon: ejecucion de un modelo de 24B en un M2 Pro de 32 GB con los pesos residentes en RAM, evitando paginacion a SSD, para sesiones interactivas de chat con personajes. El modelo encaja porque el presupuesto de bits esta calibrado exactamente para ese techo de memoria.
- Escritura creativa y asistencia narrativa en local: generacion de capitulos, dialogos y continuaciones manteniendo el contexto del texto completo, sin conexion a servicios en la nube.
- Prototipado de aplicaciones de ficcion interactiva: servir el modelo con `mlx_lm.generate` o mlx-lm como backend de un juego narrativo, aprovechando que los pesos ocupan 19 GB y dejan margen para la cache KV.
- Desarrollo en portatil sin GPU dedicada: casos de uso de confidencialidad donde el texto no puede salir del dispositivo, usando la memoria unificada del Mac como sustituto de una GPU de datacenter.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio publica `recipe-m2pro32.json`, lo que permite reproducir la receta, cambiarla y comparar el impacto de bits por tensor sobre la calidad de salida.
- Investigacion sobre degradacion por cuantizacion: permitir a investigadores con hardware de consumo analizar el efecto de 6/8 bits en atencion frente a 4 bits en capas MLP sobre un modelo de 24B de dominio creativo.
- Integracion en pipelines mlx-vlm: el autor afirma compatibilidad con mlx-vlm ademas de mlx-lm, lo que habilita flujos que comparten el mismo stack MLX cuando se anaden modulos visuales al proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion esta pendiente y que no hara afirmaciones de rendimiento hasta medir el modelo en el hardware objetivo.

## Requisitos de hardware

- Memoria: 19 GB de pesos en disco, 20,7 GB de repositorio; pensado para residir por completo en los 32 GB de memoria unificada de un Apple M2 Pro.
- GPU objetivo: Apple M2 Pro con 32 GB de memoria unificada (Apple Silicon, libreria MLX).
- No cabe en GPUs consumer de NVIDIA con 8-16 GB de VRAM en el formato MLX; el despliegue en CUDA requeriria otro formato de cuantizacion, no disponible en este repositorio.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model zoloziak/Cydonia-24B-v4.3-heretic-v4-mlx-m2pro32 --prompt "Hello"`) y mlx-vlm, segun el autor.
- Latencia y throughput: no disponibles; no se publican mediciones en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3-heretic-v4 (base) | 24B denso | No disponible | Pesos sin cuantizar (no verificado) | other | No disponible |
| Cydonia-24B-v4.3-heretic-v4-mlx-m2pro32 | 24B denso | No disponible | Mixta 8/6/4 bits, grupo 32/64 | other | No disponible (evaluacion pendiente) |
| Modelos Mistral de 24B o similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados sobre modelos alternativos comparables en la informacion proporcionada; la unica comparacion documentada es con su propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo base esta orientado a roleplay creativo, dominio donde pueden aflorar sesgos de personaje y contenido sensible.
- Riesgo de alucinacion: previsiblemente alto en uso informativo, dado el enfasis del modelo base en generacion creativa; no se han medido tasas de factualidad.
- Limitacion de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: licencia "other"; hereda los terminos del modelo base coder3101/Cydonia-24B-v4.3-heretic-v4, que deben revisarse antes de cualquier uso comercial.
- Hardware: cuantizacion especifica para Apple M2 Pro 32 GB; el rendimiento fuera de ese perfil no esta medido, y la cuantizacion mixta introduce degradacion no cuantificada respecto al modelo base.
- Produccion: descargas 0 y likes 0 en el momento de la consulta, sin evaluacion publicada y con recuento de parametros sin verificar; no es un artefacto validado para produccion.
- El termino "heretic" en el nombre no viene explicado en la informacion disponible; conviene verificar la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/zoloziak/Cydonia-24B-v4.3-heretic-v4-mlx-m2pro32
- Modelo base: https://huggingface.co/coder3101/Cydonia-24B-v4.3-heretic-v4
- Receta de cuantizacion: `recipe-m2pro32.json` dentro del repositorio de Hugging Face
