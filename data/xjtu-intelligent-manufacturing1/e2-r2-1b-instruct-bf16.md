# XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16

## Resumen

E2 R2 0.9B Instruct es un modelo de lenguaje pequeno (SLM) desarrollado por XJTU-Intelligent-Manufacturing1, un grupo de investigacion de la Universidad Jiaotong de Xi'an, orientado a dispositivos edge. Se construye sobre el backbone de Qwen3.5-0.8B (28 capas) y aplica una edicion directa de pesos (weight editing) sobre 30 matrices feed-forward para especializarlo en una tarea muy concreta: leer registros en chino y devolver un codigo, un valor de campo o un objeto JSON estricto, sin texto adicional.

El modelo resuelve un problema practico de produccion: los modelos pequenos generalistas tienden a devolver respuestas ambiguas o con multiples valores cuando se les pide un unico codigo, lo que rompe los scripts de enrutamiento. E2 R2 fue ajustado para que la salida sea directamente consumible por un programa. Segun la model card, obtiene 51 de 64 aciertos en busquedas de registros en chino frente a 45 de Qwen3.5-0.8B, y 66,7% frente a 45,8% en JSON estricto.

Con 874M parametros de texto (996M en los metadatos del Hub), licencia Apache 2.0 y versiones GGUF de 630 MB (Q4_K_M) y 941 MB (Q8_0), esta pensado para inferencia en CPU y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 28 capas (backbone Qwen3.5), tipo `qwen3_5` |
| Parametros totales | 996.368.928 (metadatos Hub); 873.946.912 en el backbone de texto |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16; GGUF Q4_K_M (630 MB) y Q8_0 (941 MB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Qwen3.5-0.8B, un transformer denso de 28 capas con 873.946.912 parametros. Sobre ese backbone se aplica una edicion de pesos derivada de un adaptador previamente entrenado: el update del adaptador (1.820.160 parametros de bajo rango) se fusiona en las matrices originales sin entrenamiento adicional. La edicion afecta a 30 matrices feed-forward, escalando de forma diferenciada el update en las proyecciones gate y up (se conserva la mitad) y en la proyeccion down (se conserva un cuarto). Los pesos base mantienen su escala original.

La model card indica que la edicion la ejecuto "GPT-6.3 Astra" a partir de un adaptador entrenado previamente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta una comparacion controlada de tres variantes sobre el mismo backbone (E2 base sin adaptador, E2 General con el update completo y R2 con el escalado diferenciado), en la que R2 conservo los 44 aciertos previos de busqueda y anadio 7 nuevos. La edicion incremento la precision en 20,8 puntos porcentuales en JSON estricto, 10,9 en busqueda de registros y 2,8 en un diagnostico de 36 items.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Extraccion de codigos y valores de campo a partir de registros en chino, con salida de un unico valor directamente consumible.
- Generacion de JSON estricto: se verifican claves, tipos y valores, no solo el formato.
- Cumplimiento de instrucciones con restricciones (IFEval), especialmente en prompts que exigen JSON.
- Salida estructurada para integrarse en scripts de enrutamiento y pipelines de datos.
- Razonamiento de opcion multiple evaluado en ARC-Challenge y C-Eval.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets o devoluciones en atencion al cliente: el modelo lee un registro en chino y devuelve un codigo unico (por ejemplo, `F6` para devoluciones con reserva) que un script puede usar tal cual, sin parseo adicional.
- Extraccion de campos en pipelines de datos industriales: dado un registro textual, devuelve el valor del campo solicitado o un objeto JSON con las claves y tipos esperados, lo que simplifica la validacion aguas abajo.
- Clasificacion y etiquetado en entornos edge: con la version GGUF Q4_K_M (630 MB) puede ejecutarse en CPU de dispositivos con poca memoria para etiquetar registros en tiempo real sin conexion a la nube.
- Validacion de formularios y respuestas estructuradas: su rendimiento en JSON estricto (66,7% en el test de 24 items) lo hace adecuado como primer filtro en sistemas que exigen campos y tipos exactos.
- Automatizacion de back-office con requisitos de privacidad: al caber en CPU y tener licencia Apache 2.0, permite procesar registros internos sin enviar datos a servicios externos.
- Evaluacion comparativa de tecnicas de edicion de pesos: el modelo y sus artefactos (replay files, test kit, resultados por item) sirven como caso reproducible para investigar fusion de adaptadores y escalado diferenciado de proyecciones.
- Respuestas de opcion multiple en cuestionarios: con seleccion por verosimilitud, obtiene 396 aciertos de 1.172 en ARC-Challenge, util para clasificacion de baja latencia en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (cada columna se puntua por separado):

| Modelo | Parametros texto | ARC raw / norm % | C-Eval % | tinyMMLU % | IFEval JSON /17 |
|---|---:|---:|---:|---:|---:|
| E2 R2 0.9B Instruct | 874M | 33,79 / 37,54 | 36,03 | 48 | 10 |
| Qwen3.5-0.8B | 752M | 33,11 / 37,71 | 36,26 | 47 | 6 |
| Qwen3-0.6B | 596M | 31,31 / 34,30 | 32,91 | 53 | 12 |
| Qwen2.5-0.5B-Instruct | 494M | 30,20 / 32,59 | 46,95 | 49 | 8 |
| LFM2.5-1.2B-Instruct | 1.170M | 26,11 / 27,73 | 26,15 | 42 | 16 |

Notas metodologicas de la model card: ARC-Challenge usa verosimilitud de opcion zero-shot normalizada por la longitud en caracteres de cada opcion; C-Eval usa las 52 materias de validacion con cinco demostraciones; tinyMMLU reporta precision raw five-shot sobre 100 items; la columna IFEval cubre solo los 17 prompts etiquetados como JSON y comprueba todas las restricciones adjuntas.

Resultados adicionales en tests propios del autor: 51 de 64 aciertos en busqueda de registros en chino (frente a 45 de Qwen3.5-0.8B) y 66,7% frente a 45,8% en JSON estricto sobre 24 items. En el replay de 88 preguntas con un matcher de codigo estricto, E2 obtuvo 56 aciertos, con el adaptador de bajo rango 68 y tras fusionarlo en las matrices originales 67, conservando los 56 aciertos previos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 (tamano del repo 2,0 GB); unos 630 MB en GGUF Q4_K_M y 941 MB en Q8_0.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en BF16.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM; tambien en CPU gracias a las builds GGUF.
- Opciones de despliegue: `transformers` (BF16); llama.cpp/Ollama u otros runners compatibles con GGUF para las versiones cuantizadas; la model card menciona compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros texto | Contexto | Licencia | Disponibilidad | Puntos fuertes segun benchmarks publicados |
|---|---:|---|---|---|---|
| E2 R2 0.9B Instruct | 874M | No disponible | Apache 2.0 | HF (BF16 y GGUF) | Mejor JSON estricto y busqueda de registros; IFEval JSON 10/17 |
| Qwen3.5-0.8B | 752M | No disponible | No disponible en la informacion | HF (modelo base) | Mejor ARC normalizado (37,71%); peor en JSON (6/17) |
| Qwen3-0.6B | 596M | No disponible | No disponible en la informacion | HF | Mejor tinyMMLU (53) e IFEval JSON (12/17) |
| Qwen2.5-0.5B-Instruct | 494M | No disponible | No disponible en la informacion | HF | Mejor C-Eval (46,95%) |
| LFM2.5-1.2B-Instruct | 1.170M | No disponible | No disponible en la informacion | HF | Mejor IFEval JSON (16/17); peor en el resto |

## Limitaciones y advertencias

- Modelo especializado en salida estructurada y registros en chino; su rendimiento en tareas generales (C-Eval 36,03%, tinyMMLU 48) es inferior al de algunos modelos mas pequenos de la comparativa.
- Riesgo de alucinacion en campos o codigos no presentes en el registro de entrada; la model card no documenta tasas de error especificas fuera de los tests propios.
- Solo soporta chino e ingles; no hay datos sobre otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de entradas largas.
- El proceso de edicion de pesos se describe de forma parcial: no se detallan datos de entrenamiento, composicion del dataset ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-0.8B; conviene verificar las condiciones del modelo base antes de desplegar.
- Los benchmarks propios del autor (64 preguntas de busqueda, 24 de JSON estricto, 88 de replay) son de tamano reducido y no equivalen a una evaluacion independiente.
- La model card menciona que la edicion la ejecuto "GPT-6.3 Astra"; se trata de una afirmacion del autor no verificable con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Version GGUF: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-GGUF/resolve/main/E2-R2-1B-Instruct-Q4_K_M.gguf?download=true
- Demo (Model Lab, 144 ejemplos emparejados): https://huggingface.co/spaces/XJTU-Intelligent-Manufacturing1/E2-R2-Model-Lab
- Ejecucion en CPU: https://xjtu-intelligent-manufacturing1-e2-r2-model-lab.static.hf.space/#run
- Test kit (evidence.zip): https://huggingface.co/spaces/XJTU-Intelligent-Manufacturing1/E2-R2-Model-Lab/resolve/main/evidence.zip?download=true
- Pesos BF16: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16/resolve/main/model.safetensors
- Resultados de cinco modelos: evaluation/public/README.md (en el repo del modelo)
- Resultados CSV: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16/resolve/main/evaluation/public/scores.csv?download=true
- Test kit BF16 (BF16-tests.zip): https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16/resolve/main/evaluation/BF16-tests.zip?download=true
- Guia de usuario: USER_GUIDE_ZH_EN.md (en el repo del modelo)
- Catalogo de tests: evaluation/TESTS.md (en el repo del modelo)
- Resultados completos: evaluation_summary.json (en el repo del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
