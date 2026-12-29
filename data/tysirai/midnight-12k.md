# tysirai/Midnight-12k

## Resumen

Midnight-12k v2 es un modelo de extraccion de caracteristicas (image feature extraction) para histopatologia, publicado por TysirAI bajo el tag `medical/histopathology/embedding`. Se trata de un "rebuild" del modelo original Midnight de kaiko-ai (descrito en el paper de Karasikov et al., arXiv:2504.05186), que sirve como encoder para parches de imagenes H&E de tejido.

El modelo^mplementa la tarea de embedding de histopatologia: dada una imagen de parche H&E, devuelve un vector de 3072 caracteristicas (concatenacion del class token de la ultima capa y la media de los patch tokens). Esta disenado para usarse como backbone en pipelines de analisis patologico, con un linear probe (receta `probe/1`) para anadir clasificacion.

Su relevancia actual radica en que reduce el coste de entrenar modelos foundation de patologia: segun el paper asociado, se entrena con ordenes de magnitud menos datos (aproximadamente 12,000 imagenes de diapositivas completas FFPE de TCGA). El modelo v2 no incluye los pesos en el repositorio: en la primera carga descarga el `model.safetensors` original de Hugging Face y reconstruye el modelo con el mismo SHA-256. La fidelidad reportada frente al modelo original es de 3.8e-06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder de caracteristicas para imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: unknown |
| Formato de pesos | safetensors (descargado en la primera carga desde kaiko-ai/midnight) |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo no se detalla en la informacion disponible. Segun la model card, el modelo original (kaiko-ai/midnight) fue entrenado con aproximadamente 12,000 imagenes de diapositivas completas FFPE de TCGA y corresponde al trabajo "Training state-of-the-art pathology foundation models with orders of magnitude less data" (Karasikov et al., arXiv:2504.05186). La salida `features` es el class token de la ultima capa concatenado con la media de los patch tokens, dando 3072 valores por imagen.

El pipeline de entrada consiste en redimensionar (interpolacion bilineal) y recortar por el centro los parches H&E a 224x224, con normalizacion media y desviacion tipica de 0.5. La version v2 es una reconstruccion (rebuild) que no copia los pesos, sino que los descarga en la primera carga desde Hugging Face y reconstruye el mismo `model.safetensors` (mismo SHA-256). Requiere una release de TysirAI posterior a v0.1.6; las versiones anteriores cargan v1.

## Capacidades

- Extraccion de embeddings de imagenes histopatologicas (parches H&E) mediante `model(images=...)`, con salida `features` de dimension `(B, 3072)`.
- Encoder base para clasificacion mediante linear probe (receta `probe/1`).
- Salida compatible con el embedding de clasificacion original de kaiko-ai/midnight (class token + media de patch tokens).
- No dispone de generacion de texto, razonamiento, codigo ni capacidades conversacionales: es exclusivamente un extractor de caracteristicas de imagen.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues (no aplica al ser un modelo de vision).

## Casos de uso

- Clasificacion de subtipos tumorales: usar los embeddings de 3072 dimensiones como entrada a un linear probe entrenado sobre etiquetas de TCGA para distinguir tipos de cancer en parches H&E.
- Recuperacion de imagenes similares (retrieval): indexar los vectores de parches histologicos y buscar casos morfologicamente parecidos en bases de diapositivas completas.
- Deteccion de estructuras histologicas: entrenar clasificadores ligeros sobre los embeddings para identificar regiones con necrosis, mitosis o inflamacion.
- Preprocesado de pipelines de investigacion: generar caracteristicas para analisis agrupado (clustering) de cohortes de patologia sin entrenar un backbone desde cero.
- Benchmark de modelos fundacionales: comparar embeddings frente al modelo original kaiko-ai/midnight (fidelidad 3.8e-06) en estudios de ablacion.
- Prototipado rapido en entornos con la libreria TysirAI: cargar el modelo con `tysirai.load("hf://tysirai/Midnight-12k@v2")` y obtener caracteristicas en unos pocos pasos, sin gestionar pesos manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de fidelidad frente al modelo original:

| Metrica | Valor |
|---|---|
| Fidelidad de `features` vs original (atol) | 0.001 |
| Fidelidad de `features` vs original (rtol) | 0 |
| Diferencia maxima reportada | 3.8e-06 |
| Fidelidad del rebuild (SHA-256 de pesos) | identico al original |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 4.5 GB, pero la etiqueta de parametros figura sin verificar y no se debe inferir tamano de pesos ni VRAM a partir de ella.
- GPU recomendadas: no disponible (no se especifican modelos de GPU en la informacion proporcionada).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: mediante la libreria `tysirai` (requiere release posterior a v0.1.6). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Obtener pesos | Notas |
|---|---|---|---|---|
| tysirai/Midnight-12k v2 | Embedding histopatologia | MIT (pesos) | Descarga desde kaiko-ai/midnight en primera carga | Rebuild del modelo original; fidelidad 3.8e-06 |
| kaiko-ai/midnight | Embedding histopatologia | no disponible en la informacion | Repositorio propio en Hugging Face | Modelo original, paper arXiv:2504.05186 |
| Otras alternativas | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo proviene de datos TCGA (12,000 imagenes FFPE) y puede no generalizar a tejidos, tinciones o centros fuera de esa distribucion.
- Riesgo de alucinacion: no aplica directamente al ser un extractor de caracteristicas, pero los clasificadores derivados (linear probe) pueden producir predicciones erroneas; la model card advierte de que el ejemplo software no constituye un diagnostico.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la entrada se redimensiona y recorta a 224x224, lo que puede perder detalle en parches de alta resolucion.
- Restricciones de licencia: los pesos son MIT y el codigo Apache-2.0, pero los licenciamientos de los datos de entrenamiento figuran como `unknown`, lo que puede afectar a usos comerciales en produccion.
- Caveats de produccion: v2 no contiene los pesos en el repositorio; la primera carga requiere acceso a Hugging Face y una release de `tysirai` posterior a v0.1.6. La salida esta pensada para investigacion y no debe interpretarse como diagnostico clinico.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Midnight-12k
- Modelo original: https://huggingface.co/kaiko-ai/midnight
- Pesos originales: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Paper: https://arxiv.org/abs/2504.05186
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- Licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
