# StephenDev/GLM-4.7-Flash-mmproj

## Resumen

GLM-4.7-Flash-mmproj es un proyector de vision (mmproj) en formato GGUF para el modelo de lenguaje zai-org/GLM-4.7-Flash, publicado por el usuario StephenDev. No es un modelo completo, sino el componente que conecta un codificador visual SigLIP2 con el LLM base para habilitar la entrada de imagenes en llama.cpp. El proyecto se encuentra en desarrollo activo (5.036 de 60.000 muestras procesadas en el momento de la ultima actualizacion).

El proyector sigue la arquitectura Janus-Pro y transforma las caracteristicas del codificador SigLIP2 (so400m-patch14-384, congelado en fp16) mediante dos capas lineales con activacion GELU(tanh), proyectando de 1152 a 2048 dimensiones para alinearse con el espacio oculto del LLM (hidden 2048). El LLM base es un modelo MoE de 31.200 millones de parametros totales con aproximadamente 3.000 millones activos.

Su relevancia radica en que permite dotar de capacidades de vision a GLM-4.7-Flash en despliegues locales con llama.cpp, un ecosistema que historicamente ha carecido de soporte multimodal para este tipo de modelos. La licencia Apache 2.0 y el empaquetado en GGUF facilitan su integracion en pipelines de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal Janus-Pro sobre SigLIP2 + LLM MoE (GLM-4.7-Flash) |
| Parametros totales | 31.200 millones (LLM base, MoE); proyector: no disponible |
| Parametros activos | Aproximadamente 3.000 millones (LLM base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16 (proyector); cuantizaciones del LLM base no especificadas en esta ficha |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mmproj), safetensors (proyector), PyTorch checkpoint (.pt) |

## Arquitectura y entrenamiento

El componente proyector utiliza una arquitectura de dos capas lineales: `Linear(1152 -> 2048) -> GELU(tanh) -> Linear(2048 -> 2048)`, con pesos maestros en fp32. El codificador visual es google/siglip2-so400m-patch14-384, congelado en fp16, que procesa imagenes con preprocesamiento especifico: fondo gris 127 cuadrado, interpolacion bicubica, normalizacion mean/std 0.5/0.5, sin token CLS y 729 parches por imagen. El tipo de proyector sigue la convencion Janus-Pro (`clip.projector_type = janus_pro`).

El entrenamiento se realiza sobre el dataset pixparse/cc3m-wds en modo streaming (sin materializar en disco). En la ultima actualizacion se habian procesado 5.036 de 60.000 muestras (paso 314 de 3.750), con una perdida de 1,2532 en el ultimo paso. El proyecto esta incompleto: el entrenamiento sigue en curso. La version de llama.cpp de referencia es el commit `d106dbe71754139eb02cee17317ee915e8ffc0cd`.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) cuando se combina con el LLM base GLM-4.7-Flash.
- Descripcion de imagenes y respuesta a preguntas visuales (VQA) en ingles.
- Integracion con llama.cpp mediante el flag `--mmproj` en llama-server.
- Capacidades del LLM base (razonamiento, codigo, tool calling, agentes) heredadas de GLM-4.7-Flash, aunque no se detallan en esta ficha.
- Soporte multilingue limitado al ingles segun la model card.
- Capacidades especiales del proyector: procesamiento de 729 parches por imagen con SigLIP2.

## Casos de uso

- Descripcion automatica de imagenes en ingles: el proyector permite a GLM-4.7-Flash generar descripciones textuales de imagenes en despliegues locales con llama.cpp, util para catalogacion de activos digitales.
- Respuesta a preguntas visuales (VQA) en aplicaciones de accesibilidad: un usuario puede subir una imagen y formular preguntas en ingles sobre su contenido, con inferencia completamente local.
- Analisis de capturas de pantalla en herramientas de desarrollo: integrado en un flujo con llama-server, el modelo puede interpretar capturas de interfaz y responder preguntas sobre errores o elementos visibles.
- Clasificacion y etiquetado de imagenes en pipelines de datos: el modelo puede generar etiquetas textuales para conjuntos de imagenes, aprovechando el contexto del LLM para descripciones mas ricas que un clasificador tradicional.
- Asistente multimodal en entornos sin conexion: al ejecutarse con llama.cpp sobre hardware local, es adecuado para escenarios con requisitos de privacidad donde no se puede enviar imagenes a servicios en la nube.
- Prototipado de interfaces conversacionales con imagen: desarrolladores pueden experimentar con entrada multimodal en ingles antes de pasar a soluciones en produccion, usando el formato GGUF y llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 4,5 GB, pero incluye multiples artefactos (checkpoints, exportaciones, milestones), por lo que no refleja el peso de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. El LLM base (31.200 millones de parametros totales, ~3.000 millones activos) requerira cuantizacion agresiva para caber en GPU de consumo; el proyector en f16 es ligero.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`), commit de referencia `d106dbe71754139eb02cee17317ee915e8ffc0cd`. Otras opciones (vLLM, Ollama, TGI) no estan documentadas para este proyector.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-mmproj (este) | Proyector sobre LLM MoE 31,2B (~3B activos) | No disponible | Apache 2.0 | GGUF en HF, en desarrollo |
| LLaVA-mmproj (proyectores para llama.cpp) | Proyector sobre LLM de 7B-13B | Variable | Apache 2.0 / Llama | GGUF en HF, estable |
| Qwen2-VL-mmproj | Proyector sobre LLM 2B-72B | Hasta 32K (segun variante) | Apache 2.0 | GGUF en HF, estable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales y de disponibilidad.

## Limitaciones y advertencias

- Proyecto en desarrollo: solo se han procesado 5.036 de 60.000 muestras de entrenamiento; la calidad del proyector no esta validada.
- Solo soporta ingles segun la model card.
- No es un modelo autonomo: requiere el LLM base GLM-4.7-Flash en formato GGUF compatible con la misma version de llama.cpp.
- Riesgo de alucinacion inherente al LLM base y no evaluado para la combinacion multimodal.
- Sesgos potenciales derivados del dataset CC3M (pixparse/cc3m-wds) y del codificador SigLIP2, no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el LLM base tiene su propia licencia que debe verificarse por separado.
- El preprocesamiento de imagen es especifico (729 parches, fondo gris 127, sin CLS); desviaciones pueden degradar el rendimiento.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/StephenDev/GLM-4.7-Flash-mmproj
- LLM base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Dataset: https://huggingface.co/datasets/pixparse/cc3m-wds
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/commit/d106dbe71754139eb02cee17317ee915e8ffc0cd
