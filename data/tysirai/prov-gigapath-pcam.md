# tysirai/Prov-GigaPath-PCam

## Resumen

Prov-GigaPath-PCam es un clasificador binario de imagenes de patologia digital construido sobre el encoder Prov-GigaPath, un modelo fundacional de whole-slide imaging publicado en Nature (2024) por Xu et al. El repositorio `tysirai/Prov-GigaPath-PCam` no contiene pesos de red neuronal propios del encoder: empaqueta una cabeza lineal de regresion logistica entrenada sobre caracteristicas congeladas extraidas del encoder, orientada a la deteccion de tejido metastasico en el centro de un parche de PCam (PatchCamelyon).

El modelo resuelve una tarea concreta de clasificacion multiclase (en la practica, dos clases: tejido metastasico frente a no metastasico) sobre parches histologicos. Es relevante porque demuestra un patron de reutilizacion de encoders fundacionales de patologia con cabezas ligeras ajustadas mediante sondas lineales, lo que reduce drasticamente el coste de adaptacion a tareas clinicas especificas frente al reentrenamiento completo.

El repositorio es de tipo "hosted": los pesos del encoder no se copian en el repositorio, sino que el grafo los carga desde `prov-gigapath/prov-gigapath` en un commit fijado y verifica su SHA-256. El modelo esta marcado explicitamente como de uso en investigacion y no apto para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Prov-GigaPath congelado (vision transformer jerarquico para whole-slide imaging) mas cabeza lineal de regresion logistica sobre caracteristicas estandarizadas |
| Parametros totales | No disponible (el repositorio solo aloja la cabeza lineal; el encoder se carga externamente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision por parches; no hay contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors para la cabeza lineal; el encoder externo se carga desde `pytorch_model.bin` en `prov-gigapath/prov-gigapath` (commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b`) |

## Arquitectura y entrenamiento

El componente principal es el encoder Prov-GigaPath, un modelo fundacional para patologia digital presentado en Xu et al., "A whole-slide foundation model for digital pathology from real-world data", Nature 2024. El encoder se mantiene congelado y se utiliza unicamente como extractor de caracteristicas sobre los parches de imagen. Sobre esas caracteristicas se ajusta una cabeza de regresion logistica de scikit-learn con estandarizacion de caracteristicas plegada dentro de la cabeza, regularizacion C = 0.0001.

El entrenamiento de la cabeza se realizo sobre el split de entrenamiento oficial de PCam (262.144 parches). El hiperparametro C se selecciono por exactitud sobre el split de validacion oficial. La tarea concreta es la clasificacion del tejido situado en el centro de un parche de PCam en dos clases (tejido metastasico frente a no metastasico). El procedimiento esta documentado en la receta `probe/1` del pack `histo` de TysirAI (`src/tysirai/packs/histo/recipes/gigapath-pcam-v1.yaml`).

No se dispone de informacion sobre el numero de tokens de entrenamiento del encoder, la composicion detallada del dataset de preentrenamiento (descrito como "undisclosed pretraining slides" de prov-gigapath) ni sobre el uso de RLHF o DPO, que no aplican a un modelo de vision de este tipo.

## Capacidades

- Clasificacion de imagenes de patologia digital: recibe un lote de imagenes (`images`) y devuelve logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional) con forma `Tensor(B, C)`.
- Deteccion de tejido metastasico en el centro de parches de PCam (clasificacion binaria en la practica).
- Extraccion de caracteristicas mediante el encoder Prov-GigaPath subyacente, reutilizable para otras tareas de patologia.
- Inferencia por lotes: la interfaz admite tensores con dimension de batch `B`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento; es un modelo puramente discriminativo de vision.
- No se declaran capacidades de vision general (deteccion de objetos, segmentacion, VQA) mas alla de la clasificacion de parches.

## Casos de uso

- Investigacion en patologia computacional: evaluar el rendimiento de encoders fundacionales de whole-slide imaging mediante sondas lineales sobre PCam, usando el modelo como linea base reproducible con exactitud reportada de 0.936.
- Deteccion preliminar de metastasis en ganglios linfaticos (uso de investigacion): clasificar parches extraidos de portaobjetos digitalizados para priorizar regiones candidatas antes de la revision por un patologo, siempre fuera de un flujo de diagnostico clinico.
- Filtrado de parches en pipelines de whole-slide imaging: descartar o marcar parches con sospecha de tejido metastasico antes de etapas mas costosas de analisis, aprovechando la inferencia por lotes de la interfaz.
- Generacion de caracteristicas para modelos aguas abajo: usar el encoder Prov-GigaPath congelado como extractor de embeddings para entrenar clasificadores o modelos de multiple instancia sobre conjuntos histologicos propios.
- Validacion de recetas de ajuste por sonda: servir como referencia para comparar estrategias de adaptacion (sonda lineal frente a fine-tuning completo) en tareas de clasificacion histologica.
- Docencia y reproduccion de resultados: reproducir el resultado de PCam (exactitud 0.936, AUROC 0.983) en entornos de investigacion con acceso al repositorio gated del encoder.

## Benchmarks y rendimiento

| Metrica | Valor | Intervalo / notas |
|---|---|---|
| Exactitud en PCam | 0.936 | Intervalo de confianza del 95 %: 0.933 a 0.938 |
| AUROC en PCam | 0.983 | No disponible intervalo |
| Exactitud balanceada en PCam | 0.936 | No disponible intervalo |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no declara el tamano del encoder Prov-GigaPath ni el de la cabeza lineal; el tamano del repo es 0.0 GB porque los pesos del encoder se cargan externamente.
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de un encoder de vision para parches de patologia, se espera que requiera una GPU con memoria suficiente para el encoder completo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la interfaz documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/Prov-GigaPath-PCam@v1")`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: el encoder se carga desde `prov-gigapath/prov-gigapath`, un repositorio con acceso restringido (gated). Es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face. El grafo verifica el SHA-256 de `pytorch_model.bin` en el commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Prov-GigaPath-PCam | Clasificador binario sobre encoder Prov-GigaPath congelado | No disponible (solo cabeza lineal en el repo) | Parches de imagen (PCam) | Exactitud 0.936, AUROC 0.983 | Apache-2.0 (codigo y pesos); datos CC0-1.0 | Hub de Hugging Face; encoder externo gated |
| prov-gigapath/prov-gigapath | Encoder fundacional de patologia (vision transformer jerarquico) | No disponible | Whole-slide imaging / parches | No disponible | Apache-2.0 | Hub de Hugging Face, gated |
| Modelos comparables adicionales | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre este modelo y su encoder base.

## Limitaciones y advertencias

- Uso en investigacion unicamente: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en flujos de diagnostico clinico.
- La tarea es muy acotada: clasificacion de tejido metastasico en el centro de parches de PCam; no generaliza por si sola a otras tareas de patologia sin reentrenar la cabeza.
- El encoder subyacente esta congelado y su acceso requiere aceptar los terminos de un repositorio gated y disponer de un token de Hugging Face; sin ello el modelo no puede cargarse.
- Los pesos del encoder no se alojan en este repositorio: la reproducibilidad depende de que el commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b` de `prov-gigapath/prov-gigapath` siga disponible y de que el SHA-256 verificado coincida.
- El dataset de preentrenamiento del encoder se describe como "undisclosed pretraining slides", por lo que no se conocen sesgos potenciales derivados de la composicion de los datos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; la exactitud reportada de 0.936 implica una tasa de error aproximada del 6,4 % en PCam.
- No se declaran sesgos conocidos, limitaciones de idioma (no hay componente linguistico) ni restricciones adicionales de licencia comercial mas alla de Apache-2.0 y la advertencia de uso en investigacion.
- Los datos de cuantizacion, latencia, throughput y requisitos de hardware no estan disponibles, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Prov-GigaPath-PCam
- Encoder base: https://huggingface.co/prov-gigapath/prov-gigapath
- Pesos del encoder (commit fijado): https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Codigo original: https://github.com/prov-gigapath/prov-gigapath
- Paper: Xu et al., "A whole-slide foundation model for digital pathology from real-world data", Nature 2024 (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
