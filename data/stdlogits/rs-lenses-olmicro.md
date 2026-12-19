# stdlogits/rs-lenses-olmicro

## Resumen

`stdlogits/rs-lenses-olmicro` no es un modelo de lenguaje generativo, sino un conjunto de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas para la familia Olmicro de AI2, compuesta por modelos híbridos de Gated DeltaNet y atención softmax con puerta, en tamaños de 275M, 450M, 810M, 1.4B y 2.7B parámetros. El repositorio tiene 2,1 GB y se publica bajo licencia CC-BY-4.0.

La utilidad de estas lentes es convertir un vector intermedio del modelo (estado residual o embeddings) en un ranking sobre el vocabulario. La R-lens lee qué haría decir el modelo a un vector de la corriente residual en la capa L tras la acción de las capas posteriores, usando la normalización final y la matriz de unembedding; la S-lens lee qué entradas producen un vector en la capa L, usando los embeddings. Ambas se ajustaron con un único estimador sobre los mismos 1.000 documentos web.

Es relevante porque permite auditar neuronas MLP, neuronas OV y cabezas de atención de modelos híbridos (DeltaNet + atención) sin reentrenar, y porque el autor publica el dataset derivado `stdlogits/neuron-lens-olmicro` con la lectura de cada componente a través de estas lentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) sobre modelos híbridos Gated DeltaNet + atención softmax con puerta (Olmicro) |
| Parametros totales | No aplica (artefacto de interpretabilidad); modelos base de 275M a 2,7B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (matrices en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (diccionarios de matrices fp32 por capa) |

## Arquitectura y entrenamiento

El repositorio contiene, por cada modelo base de Olmicro, cuatro ficheros de lentes más un fichero de escala: `r-lens/lens.pt` (mapa `J[L]` de la salida de la capa L a la salida de la penúltima capa, `[d, d]`), `r-lens/mid.pt` (entrada del MLP de la capa L a la salida de la penúltima capa), `s-lens/mid.pt` (embeddings de token a entrada del MLP de la capa L), `s-lens/out.pt` (embeddings de token a salida de la capa L) y `scale.pt` (escala σ por coordenada en la entrada de cada norma, `in` y `mid`). Cada fichero es un diccionario de matrices fp32 indexadas por capa, de tamaño `[d, d]` para un modelo de anchura `d` y `n` capas (9 MB por capa en el 2.7B, unos 0,3 GB por fichero). El layout de `lens.pt` sigue el de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`); los ficheros de S-lens llevan `K` y `layers` en su lugar, y `provenance` registra el corpus, las reglas y la diferencia split-half por capa.

El ajuste se realizó con un único estimador sobre los mismos 1.000 documentos web para toda la familia. Los modelos Olmicro intercalan cuatro capas Gated DeltaNet con una capa de atención softmax; una capa DeltaNet se lee como atención porque su salida por cabeza de valor es `o = A v`, con `A` la matriz de mezcla de la regla delta (que no depende de `v`), de modo que las lentes empujan tangentes a través de ella igual que a través del patrón de atención softmax. Los modelos base no tienen token BOS y los checkpoints de entrenamiento de AI2 no se ajustan aquí.

## Capacidades

- Lectura de vectores de la corriente residual en cualquier capa L como ranking sobre el vocabulario (R-lens).
- Lectura inversa: qué tokens de entrada producen un vector dado en la capa L (S-lens).
- Interpretación de neuronas MLP, neuronas OV y cabezas de atención de los cinco modelos Olmicro.
- Soporte de las capas Gated DeltaNet tratadas como atención mediante su matriz de mezcla `A`.
- Escalas de norma por coordenada (`in` y `mid`) para normalizar las lecturas.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoría de neuronas MLP: aplicar `r-lens/mid.pt` a la entrada del MLP de la capa L para obtener el ranking de tokens que esa neurona promueve, y agregar por neurona para construir el catálogo `neuron-lens-olmicro`.
- Análisis de cabezas de atención: usar `r-lens/lens.pt` sobre la salida de cada cabeza para ver qué tokens escribe en la corriente residual, útil para detectar cabezas de copia o de inducción.
- Estudio de capas DeltaNet: mapear la salida de cada cabeza de valor a través de la matriz `A` de la regla delta para comparar su comportamiento con el de la capa de atención softmax intercalada.
- Diagnóstico de representaciones intermedias: leer con la S-lens qué embeddings de token activan un vector de la capa L, para rastrear la procedencia de una representación.
- Investigación de fiabilidad: usar las diferencias split-half por capa registradas en `provenance` para decidir en qué capas la lectura es estable y en cuáles no.
- Comparación entre tamaños: evaluar cómo escala la legibilidad de las representaciones entre 275M y 2,7B con las lentes ajustadas sobre el mismo corpus de 1.000 documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta diferencias split-half por capa (fiabilidad de la lente), con rangos de 0,00 a 0,06 según modelo y capa:

| Modelo | Capas, d | R-lens (salidas, entradas MLP) | S-lens (entradas MLP, salidas) | Escala |
|---|---|---|---|---|
| olmicro-275m-base | 10, 640 | 0,01-0,03; 0,01-0,03 | 0,00-0,03; 0,01-0,03 | 0,01-0,02 |
| olmicro-450m-base | 15, 768 | 0,01-0,04; 0,00-0,04 | 0,00-0,04; 0,00-0,04 | 0,01-0,02 |
| olmicro-810m-base | 15, 1.024 | 0,01-0,05; 0,01-0,05 | 0,00-0,05; 0,00-0,05 | 0,01-0,01 |
| olmicro-1.4b-base | 20, 1.280 | 0,01-0,05; 0,00-0,05 | 0,00-0,06; 0,00-0,06 | 0,01-0,02 |
| olmicro-2.7b-base | 30, 1.536 | 0,00-0,06; 0,00-0,06 | 0,00-0,06; 0,00-0,06 | 0,01-0,01 |

## Requisitos de hardware

- VRAM estimada: unos 0,3 GB por fichero de lentes en el modelo de 2,7B (9 MB por capa, 30 capas); el repositorio completo ocupa 2,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para cargar los ficheros de un modelo; no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior); también en CPU para carga y consulta.
- Opciones de despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI; se usa como librería Python cargando los `.pt` con PyTorch, junto con el código del repositorio `stdlogits/neuron-lens`.
- Latencia y throughput: no disponibles; el coste dominante es el producto de matrices `[d, d]` por capa, trivial frente a la inferencia del modelo base.

## Comparativa con modelos similares

| Artefacto | Modelos objetivo | Tipo de lente | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/rs-lenses-olmicro | Olmicro 275M-2.7B | R-lens y S-lens | CC-BY-4.0 | Hugging Face |
| stdlogits/rs-lenses-qwen3 | Qwen3 | R-lens y S-lens | no disponible | Hugging Face |
| stdlogits/rs-lenses-pythia | Pythia | R-lens y S-lens | no disponible | Hugging Face |
| camilablank/workspace-lenses | no disponible | Layout de referencia (`J`, `provenance`) | no disponible | Hugging Face |

Las lentes de Qwen3, Qwen3.5, Gemma 4 12B, OLMo 3 7B, Olmo Hybrid 7B y Pythia del mismo autor son alternativas directas para otras familias de modelos; no se dispone de datos comparativos de calidad entre ellas.

## Limitaciones y advertencias

- Solo cubre modelos base de Olmicro; los checkpoints de entrenamiento de AI2 no están ajustados.
- Los modelos base no tienen token BOS, lo que condiciona cómo se construyen las entradas para la S-lens.
- Las lentes se ajustaron sobre 1.000 documentos web; su fiabilidad fuera de ese dominio no está caracterizada.
- Las diferencias split-half llegan hasta 0,06 en algunas capas, por lo que las lecturas en esas capas deben interpretarse con cautela.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni atender peticiones de usuario.
- La licencia CC-BY-4.0 exige atribución; no se indican restricciones adicionales para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmicro
- Código y método: https://github.com/stdlogits/neuron-lens
- Paper citado: arXiv:2508.21258
- Lentes para Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
- Modelos base: https://huggingface.co/allenai/olmicro-275m-base, https://huggingface.co/allenai/olmicro-450m-base, https://huggingface.co/allenai/olmicro-810m-base, https://huggingface.co/allenai/olmicro-1.4b-base, https://huggingface.co/allenai/olmicro-2.7b-base
