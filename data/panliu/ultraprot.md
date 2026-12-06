# PanLiu/UltraProt

## Resumen

UltraProt (denominado π-UltraProt en la model card) es un modelo fundacional multimodal especializado en proteómica por espectrometría de masas en tándem (MS/MS). Lo desarrolla PanLiu y el laboratorio AIMS-Lab-HKUSTGZ, y resuelve tareas centrales del análisis proteómico: búsqueda en bases de datos, secuenciación *de novo* de péptidos, agrupamiento espectral y predicción de propiedades fisicoquímicas de iones fragmento. Es relevante porque unifica en un único backbone varias tareas que tradicionalmente requerían modelos independientes, y lo publica con pesos en float32 y licencia MIT.

El repositorio contiene cuatro checkpoints correspondientes a cuatro configuraciones del artículo: un modelo principal de 265,6 millones de parámetros (Configuración I) para búsqueda en bases de datos, secuenciación *de novo*, agrupamiento espectral y puntuación con teacher forcing, y tres cabezas especializadas de aproximadamente 86,8 millones de parámetros para predicción de intensidad de iones fragmento (Configuración II), tiempo de retención iRT (Configuración III) y sección transversal de colisión en Å² (Configuración IV).

La información disponible no detalla la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks. Los pesos se distribuyen como ficheros `.pt` de PyTorch cargables con `torch.load(..., weights_only=True)`, con un total de 2,10 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional multimodal para MS/MS; detalles no publicados en la informacion disponible) |
| Parametros totales | 265.641.252 (Configuracion I); 86.842.867 (Configuracion II); 86.352.386 (Configuraciones III y IV) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos float32) |
| Idiomas soportados | no disponible (modelo de dominio biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`); float32 |
| Tamano del repositorio | 2,1 GB |
| Configuraciones publicadas | I (pretrain), II (intensidad), III (iRT), IV (CCS) |
| Normalizacion iRT | media = 55,939142; desviacion tipica = 43,670212 |
| Normalizacion CCS | media = 475,545205; desviacion tipica = 109,083740 |
| Verificacion de integridad | `checksums.sha256` con SHA-256 por fichero |

## Arquitectura y entrenamiento

La model card describe UltraProt como un modelo fundacional multimodal para proteómica MS/MS, pero no especifica el tipo de backbone (transformer, híbrido u otro), el número de capas, la dimensionalidad de los embeddings ni el mecanismo de atención. Tampoco detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO, algo poco habitual en modelos de dominio científico.

Sí se documenta la estructura de checkpoints: la Configuración I incluye un `model_state_dict` con los parámetros del modelo y un `aux_heads_state_dict` con las cabezas auxiliares de preentrenamiento, lo que sugiere un esquema de preentrenamiento multitarea con cabezas específicas por tarea. Las Configuraciones III y IV almacenan además parámetros de estandarización (`mean` y `std`) para las predicciones de iRT y CCS. La carga debe hacerse mediante `CheckpointLoader.load_model_only` del repositorio de código para preservar correctamente las capas encoder–decoder atadas (*tied*). Los pesos se exportaron directamente desde los checkpoints de entrenamiento del artículo, con salidas numéricas idénticas según el autor.

## Capacidades

- Búsqueda en bases de datos de espectros MS/MS (database search).
- Secuenciación *de novo* de péptidos a partir de espectros.
- Agrupamiento espectral (spectral clustering).
- Puntuación con teacher forcing de secuencias peptídicas.
- Predicción de intensidad de iones fragmento (Configuración II).
- Predicción de tiempo de retención normalizado iRT (Configuración III).
- Predicción de sección transversal de colisión en Å² (Configuración IV).
- Procesamiento multimodal de datos de espectrometría de masas en tándem.
- No se documentan capacidades de tool calling, agentes, generación de texto, visión, audio ni multilingüismo, por tratarse de un modelo de dominio científico.

## Casos de uso

- Secuenciación *de novo* en proteómica de descubrimiento: para muestras sin base de datos de referencia (organismos no secuenciados, anticuerpos, péptidos modificados), el checkpoint `ultraprot_pretrain.pt` permite inferir secuencias peptídicas directamente desde los espectros MS/MS.
- Búsqueda en bases de datos a gran escala: integrado en pipelines de proteómica cuantitativa, el modelo puntúa y valida identificaciones frente a bases de datos, reduciendo la dependencia de motores de búsqueda tradicionales.
- Reanálisis y rescoring de experimentos existentes: el repositorio menciona `UltraProt+` para rescoring, lo que permite reprocesar resultados previos y recuperar identificaciones de baja confianza sin repetir la adquisición.
- Predicción de tiempo de retención para planificación cromatográfica: con `ultraprot_rt.pt` se estima el iRT de péptidos candidatos, útil para programar ventanas de adquisición en DIA y para filtrar falsos positivos.
- Predicción de sección transversal de colisión para identificación ortogonal: `ultraprot_ccs.pt` aporta una dimensión fisicoquímica adicional que ayuda a discriminar isómeros y a validar identificaciones en espectrometría de movilidad iónica.
- Predicción de intensidad de iones fragmento para simulación y validación: `ultraprot_intensity.pt` permite generar espectros teóricos realistas, útil para entrenar modelos auxiliares, diseñar métodos de adquisición o comparar espectros experimentales con predicciones.
- Agrupamiento espectral para control de calidad y descubrimiento: agrupar espectros similares facilita la detección de artefactos, la deduplicación de adquisiciones y el análisis exploratorio de grandes cohortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint principal en float32 ocupa 1,06 GB, por lo que se requieren aproximadamente 2-3 GB de VRAM incluyendo activaciones y overhead; las cabezas especializadas (347,5 MB cada una) requieren del orden de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el checkpoint principal en float32; GPU de datacenter (A100, H100) solo necesarias para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, siempre que se disponga de suficiente memoria para el lote de espectros.
- Opciones de despliegue: carga nativa mediante PyTorch (`torch.load` con `weights_only=True`) y el `CheckpointLoader` del repositorio oficial. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de generación de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de proteómica MS/MS ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre datos de espectrometría de masas, su rendimiento puede degradarse en organismos, instrumentos o protocolos de fragmentación poco representados en el conjunto de entrenamiento.
- Riesgo de alucinación en el sentido de secuencias peptídicas plausibles pero incorrectas: en secuenciación *de novo* conviene validar con puntuaciones de confianza y, cuando sea posible, con búsqueda en bases de datos o rescoring.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no opera sobre texto; el equivalente sería el rango de resolución, rango de masa y tipo de espectrómetro soportados, que no se detallan.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, pero conviene revisar las condiciones de los datos de entrenamiento originales, no documentadas.
- Solo se publican pesos float32; no hay versiones cuantizadas ni formato GGUF, lo que limita el despliegue en entornos con restricciones de memoria muy estrictas.
- La información sobre arquitectura, entrenamiento y benchmarks es escasa, lo que dificulta evaluar su robustez antes de usarlo en producción.
- El repositorio muestra cero descargas y cero likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PanLiu/UltraProt
- Repositorio de código: https://github.com/AIMS-Lab-HKUSTGZ/UltraProt
