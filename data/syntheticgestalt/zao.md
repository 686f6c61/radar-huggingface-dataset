# syntheticgestalt/zao

## Resumen

Zao es un modelo de representacion molecular desarrollado por SyntheticGestalt, orientado a la extraccion de caracteristicas (feature extraction) para quimica computacional y descubrimiento de farmacos. No es un modelo generativo de texto: su funcion es convertir moleculas y conformeros en embeddings densos reutilizables por modelos posteriores de prediccion de propiedades, cribado virtual o clasificacion. El modelo se distribuye bajo la libreria propia `zao-lib` y pesos en safetensors.

Con 222.692.501 parametros (aproximadamente 223 millones), Zao se situa en la gama media de modelos especializados en representacion molecular, un tamano manejable que permite inferencia en GPU de consumo. El repositorio ocupa 0,9 GB y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

La licencia `sg-tvar-1.0` es una licencia personalizada de SyntheticGestalt, no una licencia open source estandar, lo que obliga a revisar los terminos antes de cualquier uso comercial o redistribucion. La relevancia actual del modelo reside en la creciente demanda de representaciones preentrenadas de moleculas que eviten entrenar desde cero en tareas de quimica con pocos datos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de representacion molecular; detalles no publicados en la informacion proporcionada) |
| Parametros totales | 222.692.501 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a moleculas, no a texto) |
| Licencia | sg-tvar-1.0 (licencia personalizada, acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los tags del repositorio indican que trabaja con moleculas, representaciones moleculares y conformeros, lo que sugiere una arquitectura de tipo grafo o geometrica adaptada a estructuras quimicas, pero no se confirma el tipo exacto (transformer sobre grafos, red de mensajes, modelo equivariante, etc.). Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino supervisado o preferencias.

La libreria asociada, `zao-lib`, es la via prevista para cargar y ejecutar el modelo. No se han publicado detalles sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa u otras optimizaciones. Toda esta seccion debe considerarse incompleta a falta de la model card completa.

## Capacidades

- Extraccion de embeddings de moleculas para tareas posteriores (pipeline `feature-extraction`).
- Representacion de conformeros moleculares, segun los tags del repositorio.
- Uso como encoder en pipelines de cribado virtual y prediccion de propiedades.
- Integracion con la libreria `zao-lib` para carga e inferencia.
- No consta soporte de generacion de texto, tool calling, agentes ni capacidades multilingues.
- No consta soporte de vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Cribado virtual de compuestos: generar embeddings de grandes librerias quimicas y aplicar similitud o clasificadores ligeros para priorizar candidatos antes de simulaciones costosas.
- Prediccion de propiedades moleculares (ADMET, solubilidad, toxicidad): usar los embeddings como entrada de modelos supervisados con pocos datos etiquetados, aprovechando el preentrenamiento del encoder.
- Agrupamiento y busqueda de similitud: indexar representaciones de moleculas en bases vectoriales para recuperar compuestos estructuralmente relacionados.
- Analisis de conformeros: comparar representaciones de distintas conformaciones de una misma molecula para estudiar flexibilidad y estados energeticos.
- Filtrado de datasets quimicos: detectar duplicados, outliers o familias estructurales mediante clustering sobre los embeddings generados.
- Base para modelos de generacion molecular: emplear el encoder como componente de un pipeline mayor de diseno de moleculas, combinado con un decodificador o un modelo generativo separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,9 GB solo para pesos (223 M de parametros), mas memoria para activaciones y lote.
- En fp16/bf16 los pesos ocuparian aproximadamente 0,45 GB, aunque no se confirma soporte de estas precisiones.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y en muchos casos en CPU para lotes pequenos.
- Opciones de despliegue: la libreria oficial `zao-lib`; no consta soporte documentado de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia de categoria, existirian encoders moleculares preentrenados de tamano comparable, pero no se aportan cifras verificables para contrastar.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Zao (SyntheticGestalt) | 222.692.501 | no disponible | sg-tvar-1.0 | gated |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `sg-tvar-1.0` es personalizada; es imprescindible revisar sus terminos antes de uso comercial, redistribucion o publicacion de resultados derivados.
- El acceso esta restringido (gated): hay que aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad automatica en pipelines.
- No hay informacion publica sobre sesgos, dominios quimicos cubiertos ni calidad de las representaciones en clases de moleculas concretas.
- Al ser un encoder, cualquier riesgo de alucinacion se traslada al modelo posterior que consuma los embeddings; la calidad del resultado depende del cabezal o clasificador que se anada.
- No consta documentacion sobre el preprocesado requerido de moleculas (formato de entrada, gestion de estereoquimica, protonacion), lo que puede provocar errores silenciosos si se usa de forma incorrecta.
- La ausencia de benchmarks publicados impide garantizar su rendimiento frente a alternativas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/syntheticgestalt/zao
- Libreria `zao-lib`: no disponible enlace directo en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible
