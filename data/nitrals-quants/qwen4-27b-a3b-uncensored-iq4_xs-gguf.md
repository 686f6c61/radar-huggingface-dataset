# Nitrals-Quants/Qwen4-27B-A3B-Uncensored-IQ4_XS-GGUF

## Resumen

Nitrals-Quants/Qwen4-27B-A3B-Uncensored-IQ4_XS-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo Nitral-AI/Qwen4-27B-A3B-Uncensored, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 48.116.926.336 parametros totales segun los metadatos del Hub. El identificador sugiere 27B de parametros activos y 3B activos por token, aunque estos datos no estan confirmados en la informacion disponible. El modelo se presenta como una variante "uncensored", es decir, sin los filtros de rechazo habituales en modelos alineados.

El repositorio lo publica el usuario Nitrals-Quants y ocupa 27,5 GB, lo que corresponde a una cuantizacion de 4 bits aproximadamente de los pesos originales. La model card es minima y no incluye detalles sobre arquitectura, datos de entrenamiento ni evaluaciones. El modelo esta etiquetado como conversacional, compatible con endpoints y solo en ingles.

Su relevancia practica radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion GGUF, con soporte para llama.cpp y Ollama, aunque la ausencia de documentacion tecnica y de benchmarks limita su uso en entornos de produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el identificador A3B; detalles no disponibles |
| Parametros totales | 48.116.926.336 |
| Parametros activos | 3B segun el identificador A3B (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la indicacion en el nombre de un modelo MoE con 27B y 3B activos, y de los 48.116.926.336 parametros totales registrados en los metadatos del Hub. No se especifican el numero de expertos, el mecanismo de enrutamiento ni la dimension de la atencion.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion IQ4_XS se genero con imatrix, segun las etiquetas del repositorio, lo que indica que se uso una matriz de importancia para calibrar la cuantizacion y reducir la perdida de calidad respecto a una cuantizacion uniforme.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta multi-turno, segun la etiqueta conversational.
- Variante "uncensored": el modelo base ha sido modificado para reducir los rechazos de contenido, aunque no se documenta el metodo.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Capacidades multilingues: limitadas al ingles segun la etiqueta language.

## Casos de uso

- Generacion de texto conversacional en local: el modelo puede ejecutarse con llama.cpp u Ollama gracias al formato GGUF, lo que permite desplegar un MoE de gran tamano en una estacion de trabajo sin depender de APIs externas.
- Prototipado de asistentes sin filtros de rechazo: util para investigacion sobre comportamiento de modelos, evaluacion de sesgos o generacion de contenido creativo sin las restricciones habituales de modelos alineados.
- Experimentacion academica con cuantizacion: el archivo IQ4_XS con imatrix permite estudiar la degradacion de calidad de un MoE al cuantizar a 4 bits frente al modelo original.
- Inferencia en hardware de consumo: al ser un MoE con pocos parametros activos por token (3B segun el identificador), el coste computacional por token es menor que el de un modelo denso de 48B, lo que facilita su ejecucion en GPU con 24 GB de VRAM o en CPU con suficiente RAM.
- Integracion en pipelines de generacion de datos sinteticos: el modelo puede producir texto en lote para entrenar o evaluar otros sistemas, siempre que el contenido generado se revise.
- Evaluacion comparativa de modelos no censurados: sirve como referencia para medir diferencias de comportamiento entre variantes alineadas y no alineadas del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 27,5 GB en IQ4_XS, por lo que se necesita al menos 28-32 GB de memoria total (VRAM o RAM) para cargar los pesos completos; con offloading parcial se puede reducir.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada o RTX 4090 (24 GB, requiere offloading parcial o cuantizacion adicional).
- GPU de consumo: cabe parcialmente en RTX 4090 y RTX 3090 con offloading a RAM; en GPUs de 16 GB solo con cuantizaciones mas agresivas (Q3 o inferiores).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles; al ser MoE con 3B activos, el throughput por token deberia ser superior al de un modelo denso de 48B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nitrals-Quants/Qwen4-27B-A3B-Uncensored-IQ4_XS-GGUF | 48,1B totales (3B activos segun identificador) | no disponible | other | GGUF | Cuantizacion IQ4_XS con imatrix |
| Nitral-AI/Qwen4-27B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados |

No se dispone de informacion suficiente para comparar con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento ni evaluaciones, por lo que el comportamiento real del modelo no esta verificado.
- Al ser una variante "uncensored", el modelo puede generar contenido sensible, ofensivo o inapropiado; requiere filtros adicionales en produccion.
- Solo soporta ingles segun la etiqueta del repositorio; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion no evaluado; no hay benchmarks que midan su fiabilidad.
- La licencia "other" no especifica condiciones de uso comercial; es necesario consultar los terminos del modelo base antes de usarlo en produccion.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original; no se han publicado comparativas de calidad.
- El modelo tiene pocas descargas (680) y cero likes, lo que indica una validacion comunitaria muy limitada.
- No se dispone de informacion sobre longitud de contexto, tool calling ni capacidades de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Nitrals-Quants/Qwen4-27B-A3B-Uncensored-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Qwen4-27B-A3B-Uncensored
