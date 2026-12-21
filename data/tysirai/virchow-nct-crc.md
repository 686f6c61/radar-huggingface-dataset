# tysirai/Virchow-NCT-CRC

## Resumen

Virchow-NCT-CRC es un clasificador multiclase de imagenes histopatologicas publicado por TysirAI bajo el identificador `tysirai/Virchow-NCT-CRC`. No es un modelo de lenguaje: es un cabezal lineal de clasificacion (regresion logistica multiclase de scikit-learn) montado sobre el encoder congelado Virchow de Paige AI, un modelo fundacional de patologia computacional presentado en Nature Medicine en 2024. El modelo resuelve la tarea de clasificar parches de tejido de colon y recto (coloracion H&E) en las nueve clases tisulares del conjunto NCT-CRC-HE.

El artefacto no contiene los pesos del encoder: el grafo los carga desde el repositorio `paige-ai/Virchow` en un commit fijado (`19eebc84`) y verifica su SHA-256. El repositorio de TysirAI solo aloja el cabezal lineal. Esto implica que para ejecutar el modelo es necesario aceptar los terminos del repositorio original de Paige AI en Hugging Face y disponer de un token de acceso.

Es relevante ahora porque ejemplifica un patron de reutilizacion de modelos fundacionales de patologia mediante sondeo lineal congelado (linear probing), que permite obtener clasificadores de tejido con metricas publicadas (balanced accuracy 0.959 en CRC-VAL-HE-7K) sin reentrenar el encoder. Su uso declarado es exclusivamente de investigacion, no diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Virchow (congelado) + cabezal de regresion logistica multiclase (scikit-learn) |
| Parametros totales | No disponible (el repositorio solo contiene el cabezal; los pesos del encoder se cargan externamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision sobre parches de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagen; sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (cabezal); el encoder se carga desde `paige-ai/Virchow` en el commit `19eebc84ae33e79f1b2d866e6ff90ae50e522f9a` |

Interfaz declarada: entrada `images` de tipo imagen; salidas `cls:logits` (`Tensor(B, C)`), `cls:probs` (`Tensor(B, C)`, opcional) y `cls:label` (`Tensor(B) int64`, opcional).

## Arquitectura y entrenamiento

El modelo combina dos componentes. El primero es el encoder Virchow de Paige AI, descrito en Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection" (Nature Medicine, 2024), que procesa parches histopatologicos y produce representaciones vectoriales. El segundo es un cabezal de regresion logistica multiclase implementado con scikit-learn sobre caracteristicas estandarizadas (la estandarizacion queda plegada dentro del cabezal), con hiperparametro C = 0.1.

El entrenamiento del cabezal se realizo sobre NCT-CRC-HE-100K (100.000 parches), con el encoder completamente congelado. El valor de C se selecciono maximizando balanced accuracy sobre un 10% de holdout de ese mismo conjunto. El resultado es un clasificador de nueve clases tisulares de NCT-CRC-HE. No hay datos publicados sobre el numero de tokens, composicion del dataset de preentrenamiento del encoder (descrito como "undisclosed pretraining slides" en la model card) ni sobre tecnicas de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion multiclase de parches histopatologicos H&E en las nueve clases tisulares de NCT-CRC-HE.
- Salida de logits, probabilidades por clase y etiqueta predicha.
- Extraccion de caracteristicas mediante el encoder Virchow subyacente (congelado).
- Inferencia por lotes (`Tensor(B, C)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general fuera del dominio histopatologico, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Clasificacion de tejido en pipelines de investigacion en patologia: dado un conjunto de parches extraidos de laminas Whole Slide Image, el modelo asigna una de las nueve clases tisulares con probabilidades por clase, lo que permite construir mapas de tejido a nivel de parche.
- Control de calidad de tejido en estudios retrospectivos: filtrar parches de tejido no tumoral (musculo, estroma, fondo) antes de analisis posteriores, aprovechando la balanced accuracy de 0.959 en CRC-VAL-HE-7K.
- Generacion de etiquetas debiles para entrenamiento posterior: usar las probabilidades del cabezal como pseudoetiquetas en un pipeline de aprendizaje debilmente supervisado sobre laminas sin anotacion fina.
- Evaluacion comparativa de encoders de patologia: al ser un sondeo lineal estandarizado sobre Virchow, sirve como linea base reproducible para comparar otros encoders fundacionales con el mismo protocolo (`histo/crc@v1`).
- Seleccion de regiones de interes en investigacion de cancer colorrectal: priorizar parches con alta probabilidad de clases relevantes (epitelio tumoral, mucosa) para revision manual o para analisis morfometrico posterior.
- Docencia y prototipado en patologia computacional: el codigo de carga (`tysirai.load("hf://tysirai/Virchow-NCT-CRC@v1")`) y la interfaz de tres salidas permiten montar demos de clasificacion tisular con pocas lineas, siempre en entorno de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / protocolo |
|---|---|---|
| Balanced accuracy | 0.959 (intervalo 95%: 0.954-0.965) | CRC-VAL-HE-7K, protocolo `histo/crc@v1` |
| Accuracy | 0.971 | CRC-VAL-HE-7K, protocolo `histo/crc@v1` |
| Macro F1 | 0.956 | CRC-VAL-HE-7K, protocolo `histo/crc@v1` |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del encoder Virchow, cuyos pesos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un encoder de patologia de gran tamano, se espera necesidad de GPU con memoria suficiente para el encoder completo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga mediante la libreria `tysirai` con la llamada `tysirai.load("hf://tysirai/Virchow-NCT-CRC@v1")`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Virchow-NCT-CRC | Clasificador lineal sobre Virchow | No disponible (solo cabezal) | No aplica | Balanced accuracy 0.959 en CRC-VAL-HE-7K | Apache-2.0 (codigo y pesos); datos CC-BY-4.0 | Hugging Face, requiere acceso al encoder de Paige AI |
| paige-ai/Virchow | Encoder fundacional de patologia | No disponible en la informacion proporcionada | No aplica | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, repositorio con acceso restringido (gated) |
| Otros clasificadores de NCT-CRC-HE | Clasificadores de tejido | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; la model card indica explicitamente "not for diagnosis". No debe emplearse en decisiones clinicas.
- El modelo depende de un repositorio externo con acceso restringido (`paige-ai/Virchow`): es necesario aceptar sus terminos en Hugging Face y configurar un token; sin ello, el grafo no puede cargar los pesos del encoder.
- La integridad del modelo depende de la verificacion SHA-256 del archivo `model.safetensors` del encoder en el commit fijado; cualquier cambio en el repositorio externo puede romper la carga.
- Dominio muy acotado: solo tejido colorrectal H&E con las nueve clases de NCT-CRC-HE; no se garantiza generalizacion a otras coloraciones, organos o patologias.
- El cabezal se entreno sobre parches de NCT-CRC-HE-100K, por lo que puede heredar sesgos del conjunto de datos y del preentrenamiento no divulgado del encoder.
- Riesgo de clasificacion erronea en clases poco representadas o en artefactos de tincion; las metricas publicadas son agregadas y no detallan el rendimiento por clase.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.
- Los datos de entrenamiento del encoder estan declarados como no divulgados ("undisclosed pretraining slides"), lo que limita la auditabilidad completa del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow-NCT-CRC
- Encoder original Virchow: https://huggingface.co/paige-ai/Virchow
- Pesos del encoder (commit fijado): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Paper: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine, 2024
- Dataset de entrenamiento: tysirai/NCT-CRC-HE-Cls@v1 (referenciado en la model card; sin URL directa en la informacion proporcionada)
