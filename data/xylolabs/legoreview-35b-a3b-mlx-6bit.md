# Xylolabs/LegoReview-35B-A3B-MLX-6bit

## Resumen

LegoReview-35B-A3B-MLX-6bit es una cuantizacion en 6 bits del modelo LegoReview-35B-A3B de Lego-X, publicada por Xylolabs y orientada a la revision de codigo. El modelo base emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `qwen3_5_moe`, con un total de 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, segun la nomenclatura "35B-A3B".

La ficha se centra en la variante cuantizada para el framework MLX de Apple, que permite ejecutar el modelo en hardware Apple Silicon. La cuantizacion aplica grupos afines de 64 pesos en 6 bits al modelo de lenguaje, mientras que la torre de vision se mantiene en BF16. El repositorio ocupa 29,4 GB en formato safetensors.

Su relevancia radica en que ofrece una via de despliegue local de un modelo especializado en revision de codigo con licencia Apache 2.0, aunque la informacion publicada sobre el modelo base y sus resultados es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia `qwen3_5_moe` |
| Parametros totales | 35B (segun nomenclatura del nombre; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (grupos afines de 64 pesos en el modelo de lenguaje; torre de vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LegoReview-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) de la familia `qwen3_5_moe`, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La variante publicada por Xylolabs es una cuantizacion en 6 bits realizada con MLX, aplicando cuantizacion afin con grupos de 64 pesos al modelo de lenguaje y manteniendo la torre de vision en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base. La model card de la variante cuantizada no detalla estos aspectos.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Revision de codigo, segun la etiqueta `code-review` del repositorio.
- Procesamiento multimodal con torre de vision (la torre de vision se conserva en BF16 en la cuantizacion).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada de pull requests: el modelo puede analizar diffs y comentar posibles errores, gracias a su especializacion en `code-review` y su naturaleza conversacional.
- Asistente de revision de codigo en IDE: integrado mediante MLX en entornos de desarrollo en macOS, puede ofrecer sugerencias sobre fragmentos de codigo seleccionados.
- Analisis de capturas de pantalla de codigo o diagramas: la torre de vision en BF16 permite procesar imagenes junto con texto, por ejemplo capturas de errores o diagramas de arquitectura.
- Documentacion tecnica asistida: generar explicaciones y resumenes de modulos de codigo a partir de su contenido.
- Revision de cambios en pipelines de integracion continua: el modelo puede ejecutarse localmente en hardware Apple Silicon para pre-revisar commits antes de fusionarlos.
- Formacion y prototipado en investigacion: al estar bajo licencia Apache 2.0 y en formato MLX, es adecuado para experimentar con modelos MoE cuantizados en entornos de desarrollo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 29,4 GB en safetensors, por lo que se requiere memoria unificada o VRAM del orden de 30 GB o superior para cargar los pesos en 6 bits, mas overhead de contexto y activaciones.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 32 GB o mas); no se especifican GPU NVIDIA compatibles, ya que el formato es MLX.
- Cabe en GPU de consumo: no disponible de forma confirmada; depende de la memoria unificada del equipo Apple Silicon.
- Opciones de despliegue: MLX (libreria declarada); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LegoReview-35B-A3B-MLX-6bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors 6-bit | Cuantizacion para Apple Silicon |
| LegoReview-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | no disponible | Modelo original sin cuantizar |
| Alternativas de revision de codigo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de informacion suficiente para establecer una comparativa detallada con modelos de la misma categoria.

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay datos de contexto, idiomas, entrenamiento ni benchmarks, lo que dificulta evaluar su calidad en produccion.
- El recuento de parametros del nombre no esta verificado, segun indica la propia plataforma.
- Al ser una cuantizacion en 6 bits, puede haber degradacion de calidad respecto al modelo base, especialmente en tareas sensibles como la revision de codigo.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a ecosistemas CUDA sin conversion.
- Riesgo de alucinacion en revision de codigo: no se han publicado evaluaciones que cuantifiquen la tasa de falsos positivos o negativos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios introducidos en la cuantizacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit/blob/main/LICENSE
- Fichero NOTICE: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit/blob/main/NOTICE
