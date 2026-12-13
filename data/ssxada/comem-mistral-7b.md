# ssxada/CoMem-Mistral-7B

## Resumen

CoMem-Mistral-7B es un conjunto de checkpoints de adaptadores publicado por el usuario ssxada sobre el modelo base mistralai/Mistral-7B-Instruct-v0.2. No se trata de un modelo completo, sino de los adaptadores CoMem (encoder y decoder) junto con las capas de embedding de entrada y de salida necesarias para un tokenizador expandido. El objetivo del proyecto CoMem es la compresion de contexto: los adaptadores permiten comprimir la memoria o el contexto de entrada a distintas tasas (4, 8, 16, 64 y 128), de modo que el modelo puede operar sobre representaciones reducidas en lugar del contexto completo.

El repositorio se organiza en dos etapas de entrenamiento. En `stage1` se entrenan los adaptadores de encoder y decoder; en `stage2` se congela el adaptador de encoder y se entrena unicamente el de decoder. Cada checkpoint vive en una ruta `stage{numero}/cr{tasa}` y contiene `config.json`, `adapters.pth`, `decoder_first_last_layers.pth` y los ficheros del tokenizador. Los adaptadores no son intercambiables entre tasas de compresion: hay que emparejar la etapa y la tasa correctas.

La relevancia de esta publicacion es acotada y experimental: no incluye los pesos del modelo base Mistral, no declara pipeline ni idiomas soportados, y cuenta con cero descargas y cero likes en el momento de la consulta. Es material de investigacion para quien quiera reproducir o evaluar el metodo CoMem, no un modelo listo para produccion. El tamano del repositorio (12,2 GB) sugiere que los checkpoints incluyen bastante mas que adaptadores ligeros, probablemente por las capas de embedding expandidas y los pesos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.2) con adaptadores CoMem de compresion de contexto |
| Parametros totales | 7B en el modelo base; parametros de los adaptadores no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Mistral-7B-Instruct-v0.2, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | comem-mixed-source-terms (terminos mixtos; ver LICENSE del repositorio CoMem) |
| Formato de pesos | `.pth` (adapters.pth, decoder_first_last_layers.pth), config.json, ficheros de tokenizador |
| Etapas de entrenamiento | stage1 (encoder y decoder), stage2 (encoder congelado, decoder entrenado) |
| Tasas de compresion | 4, 8, 16, 64, 128 |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.2 (pesos no incluidos) |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-Instruct-v0.2, un transformer decoder-only de 7 mil millones de parametros. Sobre el se anaden adaptadores CoMem que implementan un mecanismo de compresion de contexto: el encoder transforma la entrada en una representacion comprimida a una tasa configurable (4, 8, 16, 64 o 128), y el decoder reconstruye o procesa a partir de esa representacion. El tokenizador esta expandido, lo que obliga a incluir capas de embedding de entrada y salida propias (`decoder_first_last_layers.pth`) para que el vocabulario ampliado funcione correctamente.

El entrenamiento se divide en dos etapas. En `stage1` se entrenan conjuntamente los adaptadores de encoder y decoder para cada tasa de compresion. En `stage2` se congela el adaptador de encoder ya entrenado y se entrena solo el adaptador de decoder, presumiblemente para refinar la reconstruccion sin alterar la representacion comprimida. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El codigo de implementacion incluye porciones derivadas del codigo de investigacion de Apple (ml-clara), cuyos avisos de copyright se mantienen en los ficheros afectados.

## Capacidades

- Compresion de contexto configurable a tasas de 4, 8, 16, 64 y 128, lo que permite reducir el coste computacional y de memoria asociado a contextos largos.
- Generacion de texto y razonamiento heredados del modelo base Mistral-7B-Instruct-v0.2, aunque condicionados por la representacion comprimida.
- Inferencia en modo `pure_inference=True` a traves de la clase `CoMem` del paquete openrlhf.
- Soporte de tokenizador expandido con capas de embedding de entrada y salida propias.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues no declaradas; dependen del modelo base y no estan confirmadas para los adaptadores.

## Casos de uso

- Investigacion sobre compresion de contexto: el modelo permite experimentar con distintas tasas (4 a 128) y medir el compromiso entre fidelidad de reconstruccion y ahorro de memoria en tareas de lenguaje.
- Evaluacion comparativa de metodos de compresion: al estar construido sobre Mistral-7B-Instruct-v0.2, sirve como banco de pruebas frente a otras tecnicas de compresion de contexto sobre el mismo modelo base.
- Reproduccion de experimentos academicos: los checkpoints por etapa y tasa permiten reproducir los resultados del repositorio CoMem sin reentrenar desde cero.
- Procesamiento de documentos largos en entornos con VRAM limitada: la compresion a tasas altas (64, 128) reduce la huella de memoria del contexto, lo que puede interesar en despliegues con GPUs de gama media.
- Desarrollo de pipelines de resumen o recuperacion sobre contextos extensos: el encoder comprimido puede actuar como cuello de botella que fuerza al modelo a retener informacion relevante.
- Base para fine-tuning posterior: los adaptadores de `stage2` pueden servir como punto de partida para tareas especificas que requieran contexto comprimido, aunque no se documenta el procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el modelo base Mistral-7B-Instruct-v0.2 requiere aproximadamente 14-16 GB en FP16, 8-10 GB en cuantizacion de 8 bits y 4-6 GB en 4 bits, pero los adaptadores CoMem anaden capas de embedding expandidas cuyo coste adicional no esta cuantificado.
- GPU recomendadas: no disponibles. Por el tamano del modelo base, serian adecuadas A100, H100, L40S o RTX 4090 para FP16; GPUs consumer con 8-12 GB podrian servir solo con cuantizacion, que no esta documentada para estos checkpoints.
- Compatibilidad con GPU consumer: no confirmada; depende de si el codigo de CoMem soporta cuantizacion y de la huella real de los adaptadores.
- Opciones de despliegue: la unica via documentada es la clase `CoMem` del paquete `openrlhf.models.modeling_comem` con `pure_inference=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y es improbable que funcionen sin adaptaciones por el tokenizador expandido y los adaptadores en `.pth`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoMem-Mistral-7B (ssxada) | 7B base + adaptadores | no disponible | Compresion de contexto con adaptadores | comem-mixed-source-terms | Checkpoints de adaptadores, sin pesos base |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32k (segun model card oficial) | Transformer decoder-only estandar | Apache 2.0 | Pesos completos en Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | Transformer decoder-only con tokenizador ampliado | Apache 2.0 | Pesos completos en Hugging Face |

La comparacion con otros metodos de compresion de contexto (por ejemplo, variantes de resumen jerarquico o memoria comprimida en modelos tipo Longformer) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye los pesos del modelo base Mistral; es imprescindible descargar mistralai/Mistral-7B-Instruct-v0.2 por separado y respetar su licencia.
- Los adaptadores no son intercambiables entre tasas de compresion: usar una etapa y tasa incorrectas produce resultados invalidos.
- La licencia `comem-mixed-source-terms` combina terminos propios con porciones derivadas de codigo de Apple (ml-clara); es necesario revisar LICENSE y ACKNOWLEDGEMENTS antes de cualquier uso, especialmente comercial.
- No se declaran idiomas soportados ni se han publicado evaluaciones de sesgo o alucinacion para estos checkpoints.
- El pipeline no esta definido y el modelo no es cargable con las herramientas estandar de Hugging Face (`transformers`, `vLLM`); requiere el codigo de `openrlhf` y el repositorio CoMem.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.
- Las tasas de compresion altas (64, 128) implican una perdida de informacion considerable; no se documenta la degradacion esperada en tareas de razonamiento o recuperacion exacta.
- El repositorio ocupa 12,2 GB, lo que sugiere pesos auxiliares voluminosos; conviene verificar el contenido antes de descargarlo en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ssxada/CoMem-Mistral-7B
- Repositorio CoMem: https://github.com/scar-on/CoMem
- Licencia CoMem: https://github.com/scar-on/CoMem/blob/master/LICENSE
- Acknowledgements CoMem: https://github.com/scar-on/CoMem/blob/master/ACKNOWLEDGEMENTS
- Codigo de investigacion de Apple (ml-clara): https://github.com/apple/ml-clara
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
