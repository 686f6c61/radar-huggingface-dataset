# tysirai/Midnight-12k-NCT-CRC

## Resumen

Midnight-12k-NCT-CRC es un clasificador de imagenes de histopatologia de tejido colico, publicado por TysirAI (tysirai) y empaquetado como modelo `rebuild` de su ecosistema. No entrena un modelo nuevo: reutiliza congelado el encoder de la fundacion de patologia Kaiko Midnight-12k (arXiv:2504.05186) y le acopla una cabeza lineal de regresion logistica multinomial que distingue nueve clases de tejido del conjunto NCT-CRC-HE (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM).

El interes practico esta en que ofrece un pipeline reproducible de clasificacion multiclase con una entrada de imagen y tres salidas (`cls:logits`, `cls:probs`, `cls:label`) mediante la libreria `tysirai`. Sobre el protocolo `histo/crc@v1` reporta una exactitud balanceada de 0,952 (intervalo 95 % de 0,946 a 0,958), una exactitud global de 0,963 y un macro F1 de 0,949 en CRC-VAL-HE-7K. Es, por tanto, una referencia util para quien necesite evaluar o reinscribir una sonda lineal sobre un encoder de patologia sin reentrenar el backbone.

La publicacion es reciente (creada el 18 de diciembre de 2026 y actualizada el 29 de diciembre de 2026) y corresponde a la version v3, que elimina la copia local de los pesos originales y los descarga en el primer `load`. El uso es exclusivamente de investigacion; la propia model card advierte de que no sirve para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de fundacion de patologia (Midnight-12k, congelado) mas cabeza lineal de regresion logistica estandarizada; clasificacion multiclase |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No aplica; no es MoE |
| Longitud de contexto | No disponible; la entrada es una imagen (tensor de tipo `image`, B x 3 x H x W) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; CC-BY-4.0 para los datos de entrenamiento |
| Formato de pesos | safetensors (`model.safetensors` y `head.safetensors`) |
| Tamano del repo | 4,5 GB |
| Salidas | `cls:logits` (B, C); `cls:probs` (B, C) opcional; `cls:label` (B) int64 opcional |
| Tarea | `medical/classification/multiclass` / `image-classification` |
| Version | v3 |
| Descargas | 711 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura combina dos piezas. El backbone es el encoder de Midnight-12k de Kaiko (paper de Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data", arXiv:2504.05186), que se carga sin modificar y se mantiene congelado; sus caracteristicas se leen de la salida `enc:features`. Sobre esas caracteristicas se ajusta una cabeza lineal mediante una sonda (`probe/1`) implementada en la libreria tysirai: una regresion logistica multinomial de scikit-learn con estandarizacion previa de las caracteristicas plegada dentro de la propia cabeza.

El entrenamiento de la sonda utiliza el split de entrenamiento de `tysirai/NCT-CRC-HE-Cls@v1`, con 100 000 parches repartidos en nueve clases de tejido. La regularizacion se escoge por validacion cruzada sobre un 10 % de retencion (10 000 filas, exactitud balanceada de 0,9977) barriendo C en el conjunto {0,001; 0,01; 0,1; 1; 10}; el valor final es C = 1, con semilla 0 y `max_iter` = 1000. El entorno de ejecucion es PyTorch 2.14.1+cu130 y Python 3.12.16. La model card senala que el ajuste no registro un commit que contenga su codigo, aunque el encoder se leyo de una copia local.

La linea de linaje del modelo es: paper de Midnight (arXiv:2504.05186), codigo y pesos originales en `kaiko-ai/midnight`, datos TCGA (entrenamiento) y NCT-CRC-HE-Cls (entrenamiento de la sonda). Segun la model card, el README de Midnight reporta 0,967 sobre CRC, aunque sin especificar la metrica ni la sonda utilizada.

## Capacidades

- Clasificacion multiclase de imagenes de parches histopatologicos de colon en nueve clases de tejido: ADI (tejido adiposo), BACK (fondo), DEB (debris), LYM (linfocitos), MUC (mucosa), MUS (musculo liso), NORM (mucosa normal), STR (estroma) y TUM (mucosa tumoral).
- Obtener logits, probabilidades y etiqueta predicha en una única llamada a `model(images=...)`, con tensores por lote.
- Extraccion de caracteristicas del encoder congelado (`enc:features`), util para ajustar nuevas sondas lineales u otros experimentos.
- Procesamiento por lotes (dimensión B en los tensores de entrada y salida).
- Sin capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision generalista ni audio: se trata de un modelo estrictamente de clasificacion de imagenes.
- Sin multilingue ni interaccion conversacional.
- No dispone de modo de razonamiento ni preguntas en lenguaje natural.

## Casos de uso

- Clasificacion automatica de parches de tejido en pipelines de investigacion traslacional: el modelo asigna cada parche de una pila WSI (whole slide image) a una de las nueve clases, y la agregacion de predicciones por region permite estimar la composicion de tejido de un portaobjetos. Es adecuado porque el encoder de Midnight se ha entrenado especificamente sobre datos de patologia.
- Etiquetado asistido de conjuntos histopatologicos: dado un conjunto de parches sin anotar, se obtienen etiquetas y probabilidades (`cls:probs`) con las que priorizar la revision humana; la probabilidad permite filtrar por confianza.
- Experimentos con aprendizaje por transferencia: `enc:features` puede usarse para ajustar nuevas sondas sobre un encoder de patologia congelado sin reentrenar el backbone; la receta de `probe/1` documentada sirve como plantilla reproducible.
- Validacion de recetas y protocolos: el modelo sirve de referencia en comparaciones dentro del protocolo `histo/crc@v1` (exactitud balanceada 0,952; macro F1 0,949), utiles para contrastar encoders o cabezas alternativas.
- Analisis de sensibilidad a la calibracion de la cabeza: con las probabilidades por clase se pueden estudiar umbrales de confianza, matrices de confusion por clase o tasas de error por iluminacion y centro para evaluar la robustez en investigacion.
- Prototipado de un componente en un sistema de analisis de imagen medica: la interfaz `tysirai` permite integrar el modelo en un notebook de investigacion para comparar distribuciones de un nuevo dataset con las de NCT-CRC-HE.
- Analisis de casos extremos y auditoria de datos: el modelo puede servir para identificar parches mal etiquetados en un conjunto de entrenamiento o para detectar clases ausentes observando la distribucion de etiquetas y probabilidades.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los del protocolo `histo/crc@v1` sobre CRC-VAL-HE-7K:

| Metrica | Valor |
|---|---|
| Exactitud balanceada | 0,952 (intervalo 95 %: 0,946-0,958) |
| Exactitud | 0,963 |
| Macro F1 | 0,949 |
| Validacion interna de la seleccion de C (10 000 filas) | Exactitud balanceada 0,9977 |

Nota comparativa de la model card: el README de Midnight reporta 0,967 sobre CRC, pero sin indicar la metrica ni la sonda. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas por la naturaleza del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no publica el numero de parametros y advierte de que no debe inferirse del tamano del recuento del repositorio ni del tamano del repo (4,5 GB, que excluye ya la copia de los pesos originales en v3).
- La inferencia sobre un encoder de patologia de fundacion congelado suele ejecutarse en GPU; sin embargo, no hay datos proporcionados que permitan fijar un minimo de VRAM.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible con los datos aportados.
- Opciones de despliegue: la via principal documentada es la libreria `tysirai` mediante `tysirai.load("hf://tysirai/Midnight-12k-NCT-CRC@v3")`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otras opciones; en cualquier caso el formato de pesos es safetensors orientado a PyTorch, no GGUF.
- Latencia y throughput: no disponibles.
- Dependencias observadas: la carga de la libreria `tysirai` y la primera descarga de los pesos originales desde Hugging Face; la model card indica que es necesario una release de TysirAI posterior a v0.1.6, y que las versiones anteriores cargan v2.
- La sonda se ajusta con CPU/GPU en PyTorch y scikit-learn; el bloque de entrenamiento usa `batch_size` 64, pero no se reporta tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo / tamano | Contexto / entrada | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k-NCT-CRC v3 | Encoder de patologia congelado + cabeza lineal para 9 clases | Imagen por parche | Exactitud balanceada 0,952; exactitud 0,963; macro F1 0,949 (CRC-VAL-HE-7K) | MIT (pesos), Apache-2.0 (codigo), CC-BY-4.0 (datos) | Hugging Face + libreria tysirai |
| kaiko-ai/midnight (Midnight-12k) | Encoder de fundacion de patologia | Imagen | 0,967 sobre CRC segun su README, sin metrica ni sonda especificadas | No disponible en la informacion proporcionada | Hugging Face |
| Sonda lineal sobre Midnight-12k@v1 con el comando `probe/1` de TysirAI | Misma cabeza, entrenada localmente | Imagen | Reproduccion del modelo publicado (misma receta) | Depende de las licencias | Reproducible localmente |

No se han proporcionado otros modelos con los que comparar directamente. Los datos de terceiros (por ejemplo, otros encoders de patologia como los de fundaciones publicas) no estan en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card afirma explicitamente "Research use only; not for diagnosis". No debe utilizarse en decision clinica.
- No hay copy de los pesos originales en v3: el primer `load` requiere conexion a Hugging Face y descarga los pesos del encoder; conviene prever la red y el almacenamiento en entornos cerrados.
- Dependencia de version: necesita una release de TysirAI posterior a v0.1.6. Las versiones anteriores cargan v2, que puede comportarse de manera diferente.
- Limitacion a las nueve clases de NCT-CRC-HE: cualquier parche fuera de esa taxonomia (otros organos, artefactos, tinciones distintas) se asignara igualmente a una de las clases; no hay clase "otro" ni rechazo de entrada.
- La documentacion no registra un commit exacto del codigo que produjo el ajuste (no hay trazabilidad completa del fit), lo que dificulta la reproducibilidad bit a bit.
- El benchmark reportado (CRC-VAL-HE-7K) mide solo un conjunto de validacion de una cohorte; no se aportan validaciones externas ni por centro.
- El tamaño de la entrada y los preprocesados se delegan en la libreria tysirai y en la implementacion del encoder; no se documentan en la ficha requisitos de redimensionado ni de normalizacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al provenir de TCGA y NCT-CRC-HE, la generalizacion a hospitales con otros protocolos de tincion, escaneres o poblaciones no esta evaluada.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero si hay riesgo de errores de clasificacion en parches ambiguos; las probabilidades permiten marcar casos inciertos para revision.
- Licencia: los pesos son MIT y el codigo Apache-2.0, permisivos para uso comercial, pero los datos de entrenamiento son CC-BY-4.0 (atribucion obligatoria) y el uso clínico queda excluido por la propia model card.
