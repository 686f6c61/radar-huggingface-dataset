# stdlogits/rs-lenses-qwen3.5

## Resumen

`stdlogits/rs-lenses-qwen3.5` no es un modelo de lenguaje generativo, sino un conjunto de lentes lineales (R-lens y S-lens) entrenadas sobre la familia Qwen3.5 de Alibaba. Una lente lineal es una matriz que transforma un vector interno del modelo (estado residual, entrada de MLP o embedding) en una distribucion de probabilidad sobre el vocabulario, permitiendo interpretar que "dice" el modelo en una capa concreta. El repositorio cubre nueve checkpoints de Qwen3.5: 0.8B, 2B, 4B, 9B (en version post-entrenada y base) y el MoE 35B-A3B.

La relevancia de estas lentes es que Qwen3.5 es una arquitectura hibrida que intercala capas Gated DeltaNet con capas de atencion softmax con compuerta, un esquema que no estaba cubierto por las lentes clasicas (logit lens, J-lens). El autor adapta las lentes a este mixer hibrido tratando la matriz de mezcla del DeltaNet como un patron de atencion. El repositorio ocupa 30,6 GB y contiene matrices fp32 por capa, junto con un catalogo de neuronas de MLP, neuronas de atencion y cabezas de atencion leidas a traves de estas lentes.

Se trata de una herramienta de investigacion en interpretabilidad mecanistica, no de un modelo para desplegar en produccion como generador de texto. Su utilidad es analizar el comportamiento interno de los modelos Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo generativo: lentes lineales (matrices `[d, d]` fp32 por capa) sobre modelos Qwen3.5 hibridos (Gated DeltaNet + atencion softmax con compuerta) |
| Parametros totales | No aplica (artefactos de interpretabilidad); los modelos base cubiertos van de 0.8B a 35B-A3B |
| Parametros activos | No aplica (el modelo base MoE Qwen3.5-35B-A3B tiene 35B totales y 3B activos segun su denominacion) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5) |
| Tipos de cuantizacion | No disponible; las lentes se distribuyen en fp32 |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `lens.pt`, `mid.pt`, `out.pt`, `scale.pt` (diccionarios de tensores PyTorch fp32 por capa) |

## Arquitectura y entrenamiento

Las lentes se ajustan con un unico estimador sobre el mismo conjunto de 1.000 documentos web, con documentos de 128 tokens. La R-lens (`J[L]`) mapea la salida de la capa `L` al estado residual que entra en el ultimo bloque (capa penultima), y se lee con la normalizacion final y la matriz de unembedding `W_U` del modelo. La S-lens (`K[L]`) mapea los embeddings de tokens (`W_E`) hacia la entrada de MLP o la salida de cada capa, respondiendo a la pregunta inversa: que entradas producen un vector dado. El fichero `scale.pt` guarda la desviacion tipica por coordenada en la entrada de cada normalizacion (`in[L]`, `mid[L]`).

La innovacion tecnica principal es la adaptacion a Gated DeltaNet. En una capa DeltaNet, la salida por cabeza de valor es `o = A v`, donde `A` es la matriz de mezcla de la regla delta (dependiente de queries, keys, fuerza de escritura beta y decaimiento) y no depende de `v`; por tanto, la lente puede propagar tangentes a traves de `A` igual que a traves del patron de atencion softmax. Ademas, ambas compuertas (atencion con compuerta mediante `sigma(gate)` y DeltaNet mediante su normalizacion de salida y `silu(z)`) hacen que cada canal de salida sea una unidad con la simetria de una neurona, lo que permite catalogar neuronas de atencion. El autor reporta que las lentes de un modelo DeltaNet varian menos con la longitud del documento que las de un modelo softmax. Tambien se documenta que Qwen3.5-0.8B se poda desde Qwen3.5-2B y Qwen3.5-4B desde Qwen3.5-9B.

## Capacidades

- Interpretacion de estados residuales: leer que tokens predice el modelo a partir de un vector en cualquier capa `L`.
- Interpretacion inversa: identificar que entradas de token producen un vector concreto en la entrada de MLP o en la salida de una capa.
- Catalogacion de neuronas: lectura de cada neurona de MLP, neurona de atencion y cabeza de atencion de los nueve checkpoints de Qwen3.5.
- Soporte para modelos hibridos DeltaNet + atencion softmax con compuerta, no cubierto por logit lens clasico.
- Cobertura de versiones post-entrenadas y base de 0.8B, 2B, 4B y 9B, mas el MoE 35B-A3B.
- No ofrece generacion de texto, tool calling, agentes, vision ni audio: es un artefacto de analisis.
- Fiabilidad reportada por capa (diferencias split-half): 0.00-0.05 en R-lens, 0.00-0.06 en S-lens y 0.00-0.02 en `scale`, segun modelo.

## Casos de uso

- Analisis de mecanismos en investigacion: usar la R-lens para inspeccionar en que capa un prompt empieza a "decidir" la respuesta correcta, comparando la distribucion predicha por capa con la salida final.
- Deteccion de circuitos y neuronas: leer el catalogo de neuronas de MLP y cabezas de atencion del dataset `stdlogits/neuron-lens-qwen3.5` para localizar unidades asociadas a un concepto o token concreto.
- Auditoria de modelos base frente a post-entrenados: comparar los ficheros de `qwen3.5-2b/` y `qwen3.5-2b-base/` para medir como el post-entrenamiento desplaza la representacion interna en cada capa.
- Estudio de arquitecturas hibridas: emplear las lentes DeltaNet para cuantificar como cambia la legibilidad por capa respecto a un modelo softmax equivalente, aprovechando que las lentes DeltaNet son menos sensibles a la longitud del documento.
- Investigacion de poda y destilacion: dado que 0.8B deriva de 2B y 4B de 9B, comparar lentes capa a capa para identificar que representaciones se conservan tras la poda.
- Analisis de modelos MoE: aplicar la R-lens al Qwen3.5-35B-A3B (40 capas, `d=2048`) para estudiar la representacion residual pese a la activacion dispersa de expertos.
- Reproducibilidad de articulos: el codigo, metodos y hallazgos estan publicados en GitHub y referenciados por seccion (§N), lo que permite replicar experimentos de interpretabilidad sobre Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fiabilidad de las propias lentes (diferencias split-half por capa), resumidas en la tabla siguiente:

| Modelo base | Capas, d | R-lens (salidas, entradas MLP) | S-lens (a entradas MLP, a salidas) | Scale |
|---|---|---|---|---|
| Qwen3.5-0.8B | 24, 1024 | 0.00-0.02, 0.00-0.02 | 0.01-0.03, 0.01-0.03 | 0.00-0.01 |
| Qwen3.5-0.8B-Base | 24, 1024 | 0.00-0.03, 0.00-0.03 | 0.01-0.03, 0.01-0.04 | 0.00-0.02 |
| Qwen3.5-2B | 24, 2048 | 0.00-0.03, 0.00-0.03 | 0.01-0.04, 0.01-0.04 | 0.00-0.02 |
| Qwen3.5-2B-Base | 24, 2048 | 0.00-0.04, 0.00-0.04 | 0.01-0.04, 0.01-0.05 | 0.00-0.02 |
| Qwen3.5-4B | 32, 2560 | 0.00-0.04, 0.00-0.04 | 0.01-0.05, 0.01-0.05 | 0.00-0.01 |
| Qwen3.5-4B-Base | 32, 2560 | 0.00-0.04, 0.00-0.04 | 0.01-0.05, 0.01-0.05 | 0.00-02 |
| Qwen3.5-9B | 32, 4096 | 0.00-0.05, 0.00-0.05 | 0.01-0.05, 0.01-0.05 | 0.01-0.02 |
| Qwen3.5-9B-Base | 32, 4096 | 0.00-0.05, 0.00-0.05 | 0.01-0.05, 0.01-0.05 | 0.01-0.02 |
| Qwen3.5-35B-A3B | 40, 2048 | 0.00-0.04, 0.00-0.04 | 0.00-0.06, 0.00-0.06 | 0.01-0.02 |

## Requisitos de hardware

- VRAM para las lentes: cada matriz es `[d, d]` en fp32. Para `d=1024` son unos 4 MB por matriz; para `d=2048`, unos 16 MB; para `d=2560`, unos 25 MB; para `d=4096`, unos 64 MB. El total del repositorio (30,6 GB) incluye todas las capas y todos los ficheros de los nueve modelos.
- VRAM para el modelo base: depende del checkpoint Qwen3.5 que se cargue para extraer activaciones. Un 0.8B en fp16 ocupa del orden de 1,6 GB; un 9B en fp16, del orden de 18 GB; el MoE 35B-A3B en fp16, del orden de 70 GB (no confirmado en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada. Los modelos pequenos (0.8B, 2B) caben en GPU de consumo; los mayores requieren GPU de datacenter tipo A100/H100, sin cifras confirmadas.
- Opciones de despliegue: no aplica como servidor de inferencia; las lentes se cargan con PyTorch. El codigo de referencia esta en el repositorio GitHub `stdlogits/neuron-lens`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Familia base | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stdlogits/rs-lenses-qwen3.5` | Qwen3.5 (hibrido DeltaNet + atencion) | 0.8B, 2B, 4B, 9B (post y base) y 35B-A3B | CC-BY-4.0 | Hugging Face |
| `stdlogits/rs-lenses-qwen3` | Qwen3 (atencion softmax) | Familia Qwen3 | No disponible | Hugging Face |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | 12B | No disponible | Hugging Face |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | 7B | No disponible | Hugging Face |
| `stdlogits/rs-lenses-olmo-hybrid` | Olmo Hybrid 7B | 7B | No disponible | Hugging Face |
| `stdlogits/rs-lenses-pythia` | Pythia | Varios tamanos | No disponible | Hugging Face |

La diferencia clave frente a las demas familias de lentes del mismo autor es que Qwen3.5 introduce capas Gated DeltaNet, por lo que estas lentes requieren el tratamiento especifico de la matriz de mezcla delta descrito en la model card.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generar texto, codigo ni respuestas; solo para analizar representaciones internas de Qwen3.5.
- Las lentes se ajustan sobre 1.000 documentos web de 128 tokens; su comportamiento fuera de esa distribucion (codigo, dominios tecnicos, contextos muy largos) no esta validado en la informacion disponible.
- La fiabilidad split-half reportada alcanza hasta 0.06 en algunos modelos y capas, por lo que lecturas de capas concretas pueden ser ruidosas.
- Las lentes dependen del checkpoint exacto: usar una lente con un modelo distinto al indicado invalida la interpretacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero las lentes heredan la dependencia de los modelos base Qwen3.5, cuyas condiciones de uso deben respetarse por separado.
- El repositorio pesa 30,6 GB, lo que exige planificar el almacenamiento antes de descargarlo.
- No se dispone de informacion sobre sesgos, idiomas cubiertos ni evaluaciones de robustez de las lentes.
- La model card no documenta el pipeline ni los idiomas; los campos correspondientes figuran como no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-qwen3.5
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Lentes Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Modelos base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-9B, https://huggingface.co/Qwen/Qwen3.5-35B-A3B
