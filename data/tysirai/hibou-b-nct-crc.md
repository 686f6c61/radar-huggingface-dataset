# tysirai/Hibou-B-NCT-CRC

## Resumen

Hibou-B-NCT-CRC es un clasificador multiclase de imagenes histopatologicas publicado por TysirAI (usuario tysirai en Hugging Face) sobre el encoder Hibou-B de HistAI, un ViT fundacional preentrenado en laminas de patologia (Nechaev et al., arXiv:2406.05074). El modelo resuelve la clasificacion de parches de tejido en las nueve clases del dataset NCT-CRC-HE (tejido tumoral colorrectal y tejidos sanos asociados) y se distribuye como un grafo "hosted" de la libreria tysirai que carga los pesos del encoder desde el repositorio original histai/hibou-b.

La relevancia practica es doble: por un lado demuestra el patron de reutilizacion de encoders fundacionales con una cabeza lineal ligera (regresion logistica de scikit-learn) entrenada sobre 100.000 parches; por otro, el repositorio solo contiene la cabeza, no los pesos del encoder, que se cargan en tiempo de ejecucion desde un repositorio con acceso restringido (gated). El modelo reporta una balanced accuracy de 0,937 en CRC-VAL-HE-7K.

El tamano del repositorio es 0,0 GB porque unicamente aloja la cabeza lineal; los parametros del encoder no estan incluidos en este repositorio. La licencia es Apache-2.0 para codigo y pesos, y CC-BY-4.0 para los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT fundacional (Hibou-B) congelado + cabeza de regresion logistica multiclase (scikit-learn) |
| Parametros totales | No disponible (el repositorio solo contiene la cabeza; los pesos del encoder se cargan desde histai/hibou-b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal); encoder externo en safetensors desde histai/hibou-b |
| Tarea | Clasificacion multiclase de imagenes medicas (9 clases NCT-CRC-HE) |
| Entrada | `images` (tipo `image`) |
| Salidas | `cls:logits` Tensor(B, C), `cls:probs` Tensor(B, C) opcional, `cls:label` Tensor(B) int64 opcional |
| Libreria | tysirai |
| Version | v1 |

## Arquitectura y entrenamiento

El modelo combina un encoder ViT fundacional para patologia (Hibou-B, de HistAI) que permanece congelado durante el entrenamiento de la tarea, y una cabeza de clasificacion lineal implementada como regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se pliega dentro de la cabeza). La cabeza se entrena con C = 0,1 sobre los 100.000 parches de NCT-CRC-HE-100K, y el valor de C se selecciona maximizando la balanced accuracy sobre un 10 % de holdout de ese mismo conjunto.

El grafo no copia los pesos del encoder: los carga desde `histai/hibou-b` en el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c` y verifica su SHA-256. Ese repositorio es gated, por lo que es necesario aceptar sus terminos en el Hub y configurar un token de Hugging Face. Los datos de preentrenamiento del encoder son laminas no divulgadas de histai/hibou-b; los datos de entrenamiento de la cabeza son tysirai/NCT-CRC-HE-Cls@v1. No se documenta uso de RLHF, DPO ni tecnicas de ajuste fino del encoder.

## Capacidades

- Clasificacion multiclase de parches histopatologicos en las nueve clases de NCT-CRC-HE (tejido tumoral colorrectal y tejidos sanos: adiposo, fondo, debris, linfocitos, moco, musculo liso, estroma normal, tejido tumoral).
- Salida de logits por clase (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`).
- Procesamiento por lotes: las dimensiones de salida son Tensor(B, C) y Tensor(B), con B el tamano del lote de imagenes.
- Inferencia sobre imagenes individuales o lotes mediante la API `tysirai.load("hf://tysirai/Hibou-B-NCT-CRC@v1")`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni modo thinking.
- No se documentan capacidades multilingues ni de otro tipo (es un modelo exclusivamente de vision).

## Casos de uso

- Clasificacion de parches de tejido colorrectal en pipelines de investigacion: el modelo asigna cada parche a una de las nueve clases de NCT-CRC-HE, lo que permite construir mapas de tejido sobre laminas completas (WSI) troceadas en parches.
- Analisis de cohortes en estudios de cancer colorrectal: al procesar lotes de parches con `cls:probs`, se pueden agregar probabilidades por clase para caracterizar la composicion tisular de cada muestra en estudios retrospectivos.
- Filtrado previo de parches en flujos de anotacion: usar `cls:label` para descartar parches de fondo, debris o moco antes de pasarlos a un patologo o a un modelo de segmentacion mas costoso.
- Seleccion de regiones de interes: identificar parches con alta probabilidad de tejido tumoral para priorizar su revision o su inclusion en conjuntos de entrenamiento de otros modelos.
- Evaluacion comparativa de encoders fundacionales: al ser una cabeza lineal sobre un encoder congelado, sirve como referencia reproducible (balanced accuracy 0,937 en CRC-VAL-HE-7K) para comparar Hibou-B frente a otros encoders de patologia en la misma tarea.
- Prototipado de aplicaciones de patologia computacional: la API `tysirai.load` con entrada de imagen y salidas tipadas permite integrar el clasificador en notebooks y scripts de investigacion con pocas lineas de codigo.
- Docencia y reproduccion de experimentos: el protocolo `histo/crc@v1` y la receta `hibou-b-crc-v1.yaml` documentados en la model card permiten reproducir el entrenamiento de la cabeza lineal.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en CRC-VAL-HE-7K (protocolo histo/crc@v1):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,937 (intervalo del 95 %: 0,930 a 0,943) |
| Accuracy | 0,951 |
| Macro F1 | 0,935 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye los pesos del encoder y el recuento de parametros no esta verificado; no se debe inferir el tamano a partir del tamano del repo (0,0 GB, solo cabeza).
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un encoder ViT de patologia, la inferencia suele beneficiarse de GPU, pero no hay datos especificos del modelo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria `tysirai` (carga via `tysirai.load("hf://tysirai/Hibou-B-NCT-CRC@v1")`). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Requisito adicional: acceso al repositorio gated `histai/hibou-b` (aceptar terminos en el Hub y configurar token de Hugging Face) para cargar los pesos del encoder.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio encoder base Hibou-B (histai/hibou-b) es el componente reutilizado, pero no se ofrecen metricas comparativas frente a otros encoders de patologia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Hibou-B-NCT-CRC | No disponible (solo cabeza en repo) | No aplica (vision) | Balanced accuracy 0,937 en CRC-VAL-HE-7K | Apache-2.0 (codigo y pesos); datos CC-BY-4.0 | Hugging Face, encoder gated |
| histai/hibou-b | No disponible en la informacion | No aplica (vision) | No disponible | Apache-2.0 | Hugging Face, gated |
| Otros encoders de patologia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; no apto para diagnostico clinico (indicado explicitamente en la model card).
- El repositorio no contiene los pesos del encoder: requiere aceptar los terminos del repositorio gated `histai/hibou-b` y disponer de un token de Hugging Face, lo que anade una dependencia externa y un paso manual de autorizacion.
- La cabeza lineal se entrena sobre NCT-CRC-HE-100K y se evalua en CRC-VAL-HE-7K; el rendimiento fuera de esa distribucion (otros tejidos, otros escaneres, otras tinciones) no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un dataset histopatologico concreto, puede presentar sesgos de dominio propios de las laminas de origen.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con probabilidades mal calibradas; la model card no documenta calibracion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se documentan idiomas.
- Restricciones de licencia: codigo y pesos Apache-2.0, datos de entrenamiento CC-BY-4.0; el encoder externo tiene licencia Apache-2.0 pero acceso gated con terminos propios que deben cumplirse.
- Fidelidad numerica declarada: tolerancias `atol` 0,05 para `cls:logits` y 0,01 para `cls:probs` (rtol 0); pequenas diferencias numericas respecto a la implementacion de referencia son esperables.
- El recuento de parametros no esta verificado y el tamano del repo es 0,0 GB; no se deben extraer conclusiones de recursos a partir de esos metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-B-NCT-CRC
- Encoder base (gated): https://huggingface.co/histai/hibou-b
- Pesos del encoder (commit fijado): https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Paper: Nechaev et al., Hibou: A Family of Foundational Vision Transformers for Pathology, arXiv:2406.05074 — https://arxiv.org/abs/2406.05074
- Codigo original: https://github.com/HistAI/hibou
- Dataset de entrenamiento de la cabeza: tysirai/NCT-CRC-HE-Cls@v1 (referenciado en la model card, sin URL directa)
