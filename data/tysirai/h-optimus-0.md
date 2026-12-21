# tysirai/H-optimus-0

## Resumen

H-optimus-0 es un codificador de vision (ViT-g/14 con 4 tokens de registro y 1.100 millones de parametros) especializado en la generacion de embeddings de parches de histopatologia. El modelo original lo desarrollo Bioptimus en 2024 y esta ficha corresponde a un empaquetado `hosted` publicado por TysirAI, que no aloja los pesos sino que los carga desde el repositorio original `bioptimus/H-optimus-0` verificando su SHA-256.

La tarea que resuelve es la extraccion de representaciones vectoriales de imagenes de tejido tenido con hematoxilina y eosina (H&E): recibe parches de 224 x 224 pixeles a 0,5 micras por pixel y devuelve un vector de 1.536 dimensiones correspondiente al token de clase. Sobre esas caracteristicas se entrena habitualmente una sonda lineal para clasificacion, recuperacion o analisis de tejido.

Es relevante porque los modelos fundacionales de patologia digital permiten reutilizar un unico codificador preentrenado en multiples tareas downstream sin reentrenar la red completa. La licencia Apache-2.0 de codigo y pesos facilita la integracion, aunque el modelo esta marcado como de uso exclusivo en investigacion y no para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-g/14 con 4 tokens de registro |
| Parametros totales | 1.100 millones (1,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 224 x 224 pixeles) |
| Tipos de cuantizacion | float32 (pesos) y float16 bajo `torch.autocast`; no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | `pytorch_model.bin` (PyTorch) cargado desde `bioptimus/H-optimus-0`; el repo local usa safetensors como metadato de Hub |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de variante gigante con tamano de parche 14 (`ViT-g/14`) y 4 tokens de registro, una modificacion introducida para mitigar artefactos en los mapas de atencion. La salida utilizada es el token de clase, un vector de 1.536 valores que actua como embedding global del parche de entrada. La entrada esperada son parches H&E de 224 x 224 pixeles a 0,5 micras por pixel, normalizados con la media y la desviacion tipica indicadas en el README original; otras resoluciones se redimensionan de forma bilineal y se recortan al centro a 224.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un codificador de vision). El campo `training_data` figura explicitamente como `undisclosed` en la model card. La innovacion tecnica destacable es el uso de tokens de registro en un ViT de escala gigante para representaciones de patologia, y la recomendacion de ejecutar bajo `torch.autocast` en float16 manteniendo los pesos en float32.

## Capacidades

- Extraccion de embeddings de imagenes de histopatologia: devuelve un tensor `Tensor(B, F)` con un vector de 1.536 dimensiones por imagen.
- Procesamiento por lotes (`B` imagenes) de parches de 224 x 224.
- Base para sondas lineales de clasificacion (la model card menciona una receta `probe/1` que anade un clasificador).
- Normalizacion y preprocesado de entrada documentados (media y std del README original; redimensionado bilineal y recorte central para otras resoluciones).
- Ejecucion en float32 o float16 bajo autocast, con fidelidad verificada frente a la implementacion original de timm.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion de subtipos tumorales: se extraen embeddings de parches H&E con el codificador y se entrena una sonda lineal o regresion logistica encima; la dimension de 1.536 y la naturaleza fundacional del ViT permiten reutilizar las caracteristicas en varios conjuntos de datos sin reentrenar el backbone.
- Recuperacion de imagenes similares (image retrieval): indexar los embeddings de 1.536 dimensiones en una base vectorial para localizar parches morfologicamente parecidos en un archivo de biopsias, util en control de calidad y revision de casos.
- Analisis de calidad de tincion y artefactos: usar la distancia entre embeddings de parches de control y parches de un portaobjetos para detectar desviaciones de tincion o tejido mal procesado.
- Agrupamiento no supervisado de morfologias: aplicar clustering (k-means, UMAP) sobre los embeddings para descubrir patrones tisulares sin etiquetas, como fase exploratoria en estudios de cohorte.
- Preentrenamiento de modelos downstream con menos datos: congelar el codificador y entrenar cabezas ligeras para tareas con pocas muestras etiquetadas, aprovechando que los pesos son Apache-2.0.
- Investigacion reproducible en patologia computacional: el empaquetado verifica el SHA-256 de los pesos originales y documenta la fidelidad numerica (0,0e+00 en float32 y 3,0e-03 en float16 sobre 8 parches sinteticos), lo que facilita replicar resultados.
- Integracion en pipelines de analisis de portaobjetos completos (WSI): trocear la imagen en parches de 224 x 224 a 0,5 micras por pixel, extraer embeddings por lotes y agregarlos para tareas de nivel de paciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,4 GB en float32 solo para los pesos (1,1 B parametros x 4 bytes) mas activaciones; en float16 bajo autocast los pesos siguen en float32, por lo que el pico de memoria no baja de esos ~4,4 GB, con margen adicional para el lote de imagenes.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para lotes pequenos; A100, H100 o L40S para procesar lotes grandes de parches con mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores) con lotes reducidos.
- Opciones de despliegue: el paquete `tysirai` con `tysirai.load("hf://tysirai/H-optimus-0@v1")`; tambien es posible cargar los pesos originales con `timm` mediante `hf-hub:bioptimus/H-optimus-0`, tal como se describe en la fidelidad de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un codificador de vision).
- Latencia y throughput: no disponibles. La fidelidad se verifico sobre 8 parches sinteticos de 224 x 224, sin datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/H-optimus-0 (este) | 1,1 B (ViT-g/14) | Imagen 224 x 224, salida 1.536 dims | Embedding de histopatologia | Apache-2.0 | Repo `hosted`; pesos cargados desde `bioptimus/H-optimus-0` (gated) |
| bioptimus/H-optimus-0 (original) | 1,1 B (ViT-g/14) | Imagen 224 x 224, salida 1.536 dims | Embedding de histopatologia | Apache-2.0 | Hugging Face, repositorio con acceso restringido (gated) |
| Otros codificadores de patologia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento o disponibilidad) para ampliar la comparativa.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente "Research use only; not for diagnosis", por lo que no debe emplearse en decisiones clinicas ni diagnosticas.
- Datos de entrenamiento no revelados (`undisclosed`), lo que impide evaluar sesgos de dominio, cobertura de tejidos o posibles sesgos de adquisicion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir representaciones poco fiables en morfologias fuera de la distribucion de entrenamiento; se recomienda validar con una sonda especifica antes de usar en produccion.
- Entrada restringida a parches de 224 x 224 a 0,5 micras por pixel; otras resoluciones se redimensionan de forma bilineal y se recortan al centro, lo que puede perder informacion en imagenes de mayor tamano.
- Dependencia de acceso restringido: los pesos originales en `bioptimus/H-optimus-0` estan en un repositorio gated; es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face.
- Dependencia de red en tiempo de carga: el paquete `hosted` no copia los pesos, los descarga y verifica el SHA-256 en cada carga.
- Fidelidad numerica: tolerancia de 0,05 en float16 sobre otros dispositivos; en float32 la coincidencia con la implementacion original es exacta (0,0e+00) sobre el conjunto de fidelidad de 8 parches sinteticos.
- Licencia Apache-2.0 en codigo y pesos, pero los datos de entrenamiento no se distribuyen bajo esa licencia, lo que puede afectar a auditorias de procedencia.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/tysirai/H-optimus-0
- Hugging Face (modelo original): https://huggingface.co/bioptimus/H-optimus-0
- Pesos originales (commit fijado): https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Codigo original: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Referencia citada: Saillard et al., H-optimus-0, Bioptimus, 2024 (software; sin paper)
