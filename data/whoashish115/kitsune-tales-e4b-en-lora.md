# whoashish115/Kitsune-Tales-E4B-EN-LoRA

## Resumen

Kitsune-Tales-E4B-EN-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario whoashish115 sobre el modelo base google/gemma-4-E4B-it. Su proposito es especializar al modelo base en escritura creativa en ingles, concretamente en narrativa de fantasia y light novel, mediante un proceso en dos fases: ajuste supervisado (SFT) sobre 6.647 ejemplos y posterior optimizacion por preferencias (DPO) sobre 1.596 pares. El repositorio contiene unicamente el adaptador DPO, que ya incorpora la actualizacion del SFT.

El adaptador emplea rank 32, alpha 64 y dropout 0,05, con modulos objetivo en todas las capas lineales del modelo de lenguaje (atencion y MLP). Los parametros entrenables ascienden a 77,8 millones, un 0,97 % del checkpoint completo, lo que da una idea del caracter ligero del ajuste. El entrenamiento se realizo en bf16 con una longitud maxima de 2.048 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de especializacion estilistica sobre una familia de modelos reciente (Gemma 4); por otro, ilustra el flujo habitual de publicacion de adaptadores LoRA con evaluacion publica en W&B, informe tecnico en GitHub y versiones derivadas en GGUF y modelo fusionado. El numero de descargas (25) y de likes (0) indica un proyecto de nicho, probablemente de autor individual y con escasa adopcion hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (google/gemma-4-E4B-it) |
| Parametros totales | 77,8 M entrenables en el adaptador (0,97 % del checkpoint base); total del modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible en el adaptador; existe una version GGUF en repositorio separado (whoashish115/Kitsune-Tales-E4B-EN-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rank / alpha / dropout | 32 / 64 / 0,05 |
| Modulos objetivo | todas las capas lineales del modelo de lenguaje (atencion y MLP) |
| Precision de entrenamiento | bf16 |
| Revision del modelo base | ee0ef6023621cff504d758262d4e04895a5af4a2 |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 en su variante E4B de instrucciones. La arquitectura interna del modelo base no se detalla en la informacion disponible; el adaptador en si es un LoRA estandar de PEFT con rank 32 y alpha 64 sobre todas las capas lineales del modelo de lenguaje, tanto de atencion como de MLP. Los pesos y el adaptador se mantienen en bf16.

El proceso de entrenamiento consta de dos etapas secuenciales de una epoca cada una. Primero, un ajuste supervisado sobre 6.647 ejemplos del dataset whoashish115/Kitsune-Tales-EN-Fantasy-SFT. Despues, una optimizacion DPO sobre 1.596 pares de preferencia, compuestos por 1.168 pares etiquetados por un juez, 293 pares basados en reglas y 135 pares de rechazo (refusal pairs). Se uso el optimizador AdamW con schedule coseno, learning rate de 2e-4 en SFT y 2e-5 en DPO (beta 0,1), batch efectivo de 16 y semilla 42. El repositorio publicado contiene el adaptador resultante de la fase DPO, que incluye ya la actualizacion del SFT. La receta se identifica internamente como `dpo-en-main`.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset mas alla de su tematica de fantasia en ingles, ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto narrativo en ingles, orientada a fantasia y light novel.
- Escritura creativa de ficcion: descripcion de escenas, dialogos y continuacion de tramas.
- Generacion conversacional con formato de sistema y peticion definido en la model card del modelo fusionado.
- Estilo ajustado mediante DPO para favorecer respuestas preferidas por un juez y penalizar rechazos.
- Capacidades heredadas del modelo base Gemma 4 E4B-it (razonamiento, codigo, matematicas, tool calling) no documentadas ni evaluadas en esta ficha.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Generacion de novelas ligeras por capitulos: el adaptador esta entrenado sobre narrativa de fantasia en ingles y puede continuar tramas y mantener un registro estilistico consistente dentro de la ventana de 2.048 tokens.
- Asistencia a autores de ficcion fantastica: generacion de borradores de escenas, dialogos y descripciones con un tono alineado con el corpus de entrenamiento, reduciendo la necesidad de prompting estilistico extenso.
- Prototipado de videojuegos narrativos: generacion de texto para dialogos de PNJ y descripciones de mundo en ingles, cargando el adaptador sobre el modelo base en un servidor de inferencia.
- Creacion de contenido para comunidades de fan fiction: generacion de continuaciones y variantes de historias con control de estilo mediante el system prompt recomendado por el autor.
- Evaluacion comparativa de tecnicas DPO: el par SFT+DPO publicado permite reproducir el pipeline y comparar el adaptador DPO con el modelo solo SFT o con el base sin ajustar.
- Fine-tuning incremental sobre el adaptador: al ser un LoRA de 77,8 M de parametros, sirve como punto de partida para especializaciones posteriores en otros subgeneros sin reentrenar el modelo completo.
- Despliegue ligero en entornos con recursos limitados: al existir una version GGUF en repositorio separado, puede ejecutarse en configuraciones de cuantizacion sobre hardware de consumo, aunque las condiciones concretas no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo fusionado (whoashish115/Kitsune-Tales-E4B-EN) para la evaluacion completa y a W&B para las curvas de entrenamiento, pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base google/gemma-4-E4B-it y de la cuantizacion elegida, datos no incluidos en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; existe una version GGUF que sugiere viabilidad en hardware de consumo, pero sin especificaciones publicadas.
- Opciones de despliegue: carga mediante transformers y peft (codigo de ejemplo incluido en la model card); para la version GGUF se presupone llama.cpp u Ollama, aunque no se documenta explicitamente. vLLM y TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponible.
- Parametros de muestreo recomendados por el autor: temperatura 0,8, top-p 0,95, top-k 50 y penalizacion por repeticion 1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN-LoRA | 77,8 M entrenables (adaptador) | 2.048 tokens en entrenamiento | apache-2.0 | Hugging Face, 25 descargas | Especializado en fantasia en ingles via SFT+DPO |
| Kitsune-Tales-E4B-EN (fusionado) | no disponible | no disponible | apache-2.0 | Hugging Face | Mismo ajuste empaquetado como modelo completo; incluye evaluacion |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face | Modelo generalista de instrucciones sin especializacion estilistica |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especializado exclusivamente en ingles; su uso en castellano u otros idiomas no esta validado y probablemente degrade la calidad.
- Entrenado para fantasia y light novel; puede producir respuestas con tono narrativo fuera de lugar en tareas tecnicas o factuales.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el ajuste DPO, que se centra en preferencias estilisticas.
- Ventana de entrenamiento de 2.048 tokens: narrativas largas requeriran estrategias de troceado o resumen, con riesgo de perdida de coherencia.
- El adaptador debe cargarse junto con la revision exacta del modelo base (ee0ef6023621cff504d758262d4e04895a5af4a2); otras revisiones pueden romper la compatibilidad.
- Licencia apache-2.0 declarada en el repositorio del adaptador, pero el uso comercial esta condicionado por la licencia del modelo base google/gemma-4-E4B-it, que no se detalla en la informacion disponible y debe verificarse por separado.
- Proyecto con muy poca adopcion (25 descargas, 0 likes) y sin evaluacion independiente publicada; no se recomienda para produccion sin validacion propia.
- Los pares DPO incluyen 135 pares de rechazo, lo que puede introducir sesgos hacia respuestas conservadoras o evasivas en ciertos contextos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-LoRA
- Modelo fusionado: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- Version GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-GGUF
- Dataset de SFT: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- Demo en Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe tecnico: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Seguimiento en W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
