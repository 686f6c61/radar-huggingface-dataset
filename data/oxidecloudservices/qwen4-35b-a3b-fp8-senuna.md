# oxidecloudservices/Qwen4-35B-A3B-FP8-Senuna

## Resumen

Qwen4-35B-A3B-FP8-Senuna es un empaquetado comunitario del checkpoint oficial FP8 de Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE (Mixture of Experts) que procesa texto e imagenes y que, en esta version, se ha adaptado para plataformas que sirven modelos con versiones de vLLM anteriores al soporte nativo de Qwen4, como Senuna AI de Bull. Lo publica el usuario `oxidecloudservices` el 24 de diciembre de 2026 y mantiene la licencia Apache-2.0 del modelo original de Qwen.

Los pesos no se han modificado: son identicos byte a byte (verificado por SHA-256) al checkpoint oficial `Qwen/Qwen4-35B-A3B-FP8`. Los cambios se limitan a los ficheros de configuracion (`config.json`), al tokenizador y al procesador, de modo que la arquitectura pasa a declararse como `Qwen4ExpForConditionalGeneration` (`qwen4_exp`) y no se requiere `--trust-remote-code` en el despliegue.

El modelo base tiene 35.000 millones de parametros totales (el checkpoint completo ocupa 60,2 GB en FP8 y los metadatos del Hub reportan 56.823.261.843 pesos), con una ventana configurada de 262.144 tokens aunque el modelo soporta hasta 1.048.576. La relevancia de esta variante es practica: permite levantar Qwen4 en infraestructuras con vLLM 0.33.0 sin esperar a actualizaciones del motor, a costa de una advertencia importante: el autor no ha ejecutado ninguna prueba en GPU con esta configuracion concreta, por lo que se trata de un release candidate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Experts (clase `Qwen4ExpForConditionalGeneration`, `model_type: qwen4_exp`) |
| Parametros totales | 35.000 millones (nombre del modelo); 56.823.261.843 pesos segun metadatos del Hub |
| Parametros activos | Aproximadamente 3.000 millones (el sufijo "A3B" del nombre lo indica; no hay desglose oficial en la informacion disponible) |
| Longitud de contexto | 262.144 tokens configurados; 1.048.576 tokens soportados por el modelo base |
| Tipos de cuantizacion | FP8 (checkpoint oficial de Qwen); existe una variante NVFP4-Senuna para GPU Blackwell de 48 GB |
| Idiomas soportados | No disponible (los metadatos del Hub no enumeran idiomas; la model card menciona respuestas en ingles con apariciones ocasionales de palabras en chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, 60,2 GB en total |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con MoE orientado a la generacion imagen-texto a texto (`image-text-to-text`), disenado para aceptar texto e imagenes como entrada. En el configurado renombrado `qwen4_exp`, la arquitectura lleva ese identificador porque las versiones antiguas de vLLM no reconocen el nombre original `Qwen4MoeForConditionalGeneration`; la rama principal de vLLM ya mapea el nombre original a la misma clase de modelo. El procesador apunta a `Qwen3VLProcessor`, lo que confirma el pipeline de vision-lenguaje de la familia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineacion, ya que la model card de esta variante no los documenta y no se ha incluido la informacion del modelo base. La unica referencia a comportamiento de entrenamiento es la observacion de que en una prueba previa con el checkpoint original, 23 de 5.200 respuestas (0,44%) contenian una palabra en chino dentro de texto en ingles, atribuido por el autor a la eleccion de palabras del propio modelo y no al motor de inferencia.

La aportacion tecnica de este repo no es de arquitectura sino de compatibilidad: se eliminan los ficheros Python personalizados (lo que evita `--trust-remote-code`), se renombra la arquitectura y se mueven los ficheros de `tokenizer-compat/` a la raiz. La configuracion de servido recomendada en la model card activa decodificacion con prefix caching y usa parsers `qwen3_coder` para tool calling y `qwen3` para razonamiento.

## Capacidades

- Generacion de texto en conversacion multi-turno, con etiqueta `conversational`.
- Comprension de imagenes junto con texto (pipeline `image-text-to-text`), pensada para la familia Qwen-VL.
- Razonamiento con parser dedicado (`--reasoning-parser qwen3`), lo que indica modo de razonamiento con etiquetas think.
- Tool calling y function calling mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Capacidad de procesar contexto largo: 262.144 tokens en la configuracion predeterminada y hasta 1.048.576 en el modelo base.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Servido en plataformas con vLLM antiguo: el proposito principal del repo es desplegar Qwen4-35B-A3B-FP8 en entornos como Bull Senuna AI que usan una version de vLLM anterior al soporte nativo de Qwen4, sin modificar los pesos.
- Atencion al cliente multimodal: el modelo puede analizar imagenes adjuntas (capturas, documentos, fotos de producto) junto al texto en conversaciones multi-turno, gracias a su ventana de 262.144 tokens configurados.
- Extraccion de informacion de documentos con imagenes: al soportar entrada texto e imagen, resulta adecuado para tareas de OCR razonado y extraccion estructurada en pipelines internos, siempre que se valide la salida en produccion.
- Asistente de codigo con tool calling: la configuracion recomendada incluye el parser `qwen3_coder` para llamadas a funciones, lo que habilita integraciones en pipelines de desarrollo y agentes que ejecutan herramientas externas.
- Razonamiento en varios pasos con modo de pensamiento: el parser de razonamiento `qwen3` permite separar la cadena de pensamiento de la respuesta final en aplicaciones de analisis y resolucion de problemas complejos.
- Analisis de imagenes en tamano de lote moderado: con `--max-num-seqs 32` y `--max-num-batched-tokens 8192` la configuracion apunta a un servido con batching controlado en un unico GPU de 96 GB, adecuado para cargas de trabajo internas de baja a media concurrencia.
- Entorno de investigacion para evaluar Qwen4 en FP8: investigadores que quieran reproducir o comparar el checkpoint oficial antes de que todas las herramientas de servicio lo soporten pueden usar esta variante como puente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares para esta variante.

## Requisitos de hardware

- VRAM estimada: 60,2 GB de pesos FP8; la configuracion documentada exige un unico GPU con 96 GB de memoria.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (unica tarjeta citada en la model card); el checkpoint original se probo ahi el 6 de diciembre de 2026 con un build de desarrollo de vLLM.
- GPU de menor memoria: para GPU Blackwell de 48 GB existe la variante `Qwen4-35B-A3B-NVFP4-Senuna`, mas pequena.
- Memoria de host: 64 GiB recomendados para el contenedor del modelo.
- Opciones de despliegue: vLLM 0.33.0 con los parametros `--max-model-len 262144`, `--gpu-memory-utilization 0.90`, `--max-num-seqs 32`, `--max-num-batched-tokens 8192`, `--enable-prefix-caching`, `--no-enable-flashinfer-autotune`, y los parsers `qwen3_coder` y `qwen3`. La model card no menciona otras opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La model card no ofrece medidas, y advierte de que esta configuracion concreta no ha sido ejecutada en GPU.
- Estado de validacion: los ficheros de configuracion, tokenizador y plantilla de chat cargan con Transformers 5.20.2, y el codigo de vLLM 0.33.0 se reviso para confirmar que registra la arquitectura y el formato, pero no se ha realizado ninguna prueba en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Senuna | 35B en nombre / 56,8B pesos en metadatos, FP8 | 262.144 configurado; 1.048.576 soportado | Apache-2.0 | Hugging Face, autor comunitario `oxidecloudservices` |
| Qwen/Qwen4-35B-A3B-FP8 (base) | Mismo checkpoint, FP8 | 1.048.576 soportado | Apache-2.0 | Repo oficial de Qwen |
| Qwen4-35B-A3B-NVFP4-Senuna | Variante NVFP4 para 48 GB | No disponible | No disponible en la informacion | Hugging Face, misma autoria comunitaria |

Las dos alternativas citadas son el checkpoint oficial del que derivan los pesos (identicos por SHA-256) y la variante NVFP4 mencionada en la model card. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- El autor advierte explicitamente de que esta variante es un release candidate: no se ha ejecutado en Senuna ni en vLLM 0.33.0, y no se ha hecho ninguna prueba en GPU. La unica prueba registrada fue con el checkpoint original en un build de desarrollo de vLLM.
- El tokenizador de compatibilidad que se usa en la raiz del repo no se comporta igual que el tokenizador oficial de Qwen: no impide que el texto escrito por usuarios se interprete como token de control (por ejemplo `<|im_end|>`). Si los usuarios no son de confianza, hay que filtrar esas cadenas.
- Riesgo de mezcla de idiomas: en la prueba con el checkpoint original, 23 de 5.200 respuestas (0,44%) contenian una palabra en chino dentro de texto en ingles. Puede reaparecer en produccion, aunque el autor lo atribuye al modelo y no al motor.
- La ventana de contexto configurada es de 262.144 tokens, cuatro veces menor que el maximo de 1.048.576 que soporta el modelo; ampliarla implica revisar la configuracion de memoria.
- No hay informacion sobre composicion de datos de entrenamiento ni alineacion, y la model card no documenta sesgos conocidos.
- Licencia Apache-2.0, que permite uso comercial, pero este repo no es una publicacion oficial de Qwen, NVIDIA ni Bull; el autor pide atribuirlo como tal.
- El checkpoint ocupa 60,2 GB y requiere hardware de gama profesional; no cabe en GPU de consumo convencionales.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/oxidecloudservices/Qwen4-35B-A3B-FP8-Senuna
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Guia de despliegue en Senuna (GUIDE.md): incluida en el repositorio del modelo
- Repositorio de vLLM: no incluido en la informacion proporcionada
- Paper y blog oficiales de Qwen4: no disponibles en la informacion proporcionada
