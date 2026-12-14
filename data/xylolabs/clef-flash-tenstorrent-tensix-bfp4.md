# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-flash para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs y adaptada para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila de software tt-metal y TT-NN. No es un modelo nuevo: es un checkpoint derivado en el que determinadas capas (atención, DeltaNet y MLP) se almacenan en formato block-floating-point de 4 bits (bfloat4_b), mientras que el resto de pesos permanece en bf16. El resultado se empaqueta como tiles nativos de Tensix, no como tensores estándar de PyTorch.

La relevancia de esta ficha es doble. Por un lado, demuestra el estado del arte en cuantización de bajo nivel para hardware no convencional: el autor reporta una divergencia KL media frente a BF16 de 0,0084616933 sobre un conjunto de 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de contexto entre 152 y 16.384 tokens. Por otro, ilustra una tendencia creciente de checkpoints "hardware-first", donde el formato de pesos está dictado por el acelerador de destino y no por el ecosistema Transformers.

El modelo base, Cloudflare/clef-flash, es un modelo de decisión y clasificación de texto (pipeline text-classification) con soporte declarado de inglés y coreano. Esta versión de Xylolabs conserva esa tarea, pero su uso requiere herramientas específicas: tensix-runner para inferencia directa sobre NPU y tensix-bfp-gptq para desempaquetar a un checkpoint bf16 compatible con Transformers. El tamaño del repositorio es de 9,1 GB, correspondiente a la carpeta empaquetada bfp4-packed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención, DeltaNet y MLP (modelo base Cloudflare/clef-flash); cuantización block-floating-point bfloat4_b en Tensix tiles |
| Parametros totales | no disponible (el recuento no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como límite formal; los registros de evaluación cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en atención, DeltaNet y MLP; bf16 en el resto |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (tensix_pack.json, quant4.json) en bfp4-packed/; desempaquetable a bf16 (safetensors) para Transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer que combina mecanismos de atención con capas DeltaNet, un tipo de atención lineal recurrente orientada a reducir el coste de contexto largo. Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo block floating point con formato bfloat4_b sobre las capas de atención, DeltaNet y MLP, manteniendo el resto en bf16. La técnica agrupa bloques de valores y comparte un exponente por bloque, lo que preserva mejor el rango dinámico que una cuantización uniforme de 4 bits.

El empaquetado final se realiza en tiles nativos de Tensix, el formato que consumen las NPU de Tenstorrent a través de TT-NN. Según la model card, los valores empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Clasificación de texto y toma de decisiones: el pipeline declarado es text-classification, con evaluación basada en distribuciones sobre opciones permitidas.
- Razonamiento de opción múltiple: la métrica de divergencia KL se calcula sobre preguntas con opciones etiquetadas, lo que indica uso previsto en selección entre alternativas.
- Manejo de contexto variable: los registros de evaluación abarcan desde 152 hasta 16.384 tokens.
- Soporte multilingüe limitado a inglés y coreano.
- Inferencia sobre NPU Tenstorrent (Wormhole, Blackhole) mediante tensix-runner.
- Desempaquetado a bf16 para su uso en Transformers 5.23.0 con PyTorch y CUDA.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de documentos en producción sobre infraestructura Tenstorrent: el modelo puede desplegarse en NPU Wormhole o Blackhole para tareas de etiquetado y enrutamiento de texto, aprovechando el formato bfloat4_b para reducir el ancho de banda de memoria frente a bf16.
- Moderación y filtrado de contenido en inglés y coreano: al ser un modelo de decisión, encaja en pipelines donde cada entrada se resuelve con una etiqueta o una opción entre varias, con contexto de hasta 16.384 tokens para hilos completos.
- Evaluación comparativa de cuantización: sirve como referencia para medir el impacto de bfloat4_b frente a BF16 en una tarea concreta, usando la divergencia KL reportada (0,0084616933) como línea base reproducible.
- Investigación en hardware no convencional: permite estudiar el rendimiento de cargas de trabajo transformer y DeltaNet sobre Tensix sin depender de GPU, útil para laboratorios que evalúan alternativas a NVIDIA.
- Despliegue en entornos con restricciones de energía o espacio: las NPU de Tenstorrent ofrecen un perfil distinto al de las GPU; este checkpoint está empaquetado específicamente para ese destino.
- Prototipado de pipelines de clasificación con Transformers: desempaquetando a bf16 con tensix-bfp-gptq, el modelo puede integrarse en flujos estándar de PyTorch para validar resultados antes de mover la carga a NPU.
- Selección entre opciones en asistentes de decisión: el formato de evaluación por distribuciones sobre opciones permitidas sugiere uso en sistemas de recomendación o triaje donde se elige entre un conjunto acotado de respuestas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,0084616933 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de contexto evaluado | 152 a 16.384 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a BENCHMARKS.md para la comparación completa, pero su contenido no se ha proporcionado.

## Requisitos de hardware

- Acelerador de destino: NPU Tenstorrent Wormhole o Blackhole, con la pila tt-metal y TT-NN.
- Software de inferencia: tensix-runner versión e4361257 o posterior, obligatoria según la model card.
- Software de desempaquetado: tensix-bfp-gptq (módulo tensix_bfp.packed) para convertir a bf16.
- Para uso en Transformers: Transformers 5.23.0 y PyTorch con CUDA; no se especifica VRAM mínima en la información disponible.
- Tamaño en disco: 9,1 GB para la carpeta bfp4-packed.
- VRAM estimada para inferencia en GPU: no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos).
- No se documentan latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | no disponible | no disponible (evaluado hasta 16.384 tokens) | Tensix tiles bfloat4_b | Apache 2.0 | NPU Tenstorrent |
| Cloudflare/clef-flash (base) | no disponible | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La información disponible no incluye otros modelos comparables de la misma categoría con datos verificables de parámetros o rendimiento, por lo que la comparativa se limita al modelo base y a variantes del mismo origen.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe deducirse el tamaño del modelo a partir del tamaño de los pesos ni estimar VRAM con ese dato.
- La cuantización bfloat4_b introduce una divergencia frente a BF16 (KL media de 0,0084616933); en producción conviene validar la tarea concreta antes de sustituir el modelo original.
- El formato de pesos es propietario del acelerador (Tensix tiles); no se carga directamente en Transformers sin desempaquetar.
- Dependencia de una versión concreta de tensix-runner (e4361257 o posterior), lo que añade rigidez al mantenimiento.
- Idiomas limitados a inglés y coreano; no se declara soporte de castellano.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial requiere revisar NOTICE y CODE_LICENSE para conocer los cambios documentados por Xylolabs.
- La model card advierte de que la carpeta desempaquetada bfp4/ se eliminó el 2026-12-12; solo permanece bfp4-packed/.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
