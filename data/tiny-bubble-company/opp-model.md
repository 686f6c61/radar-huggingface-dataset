# tiny-bubble-company/opp-model

## Resumen

OPP Model v1 es un clasificador de tokens (token classification, esquema BIO) desarrollado por tiny-bubble-company como primer preview público del proyecto Open Privacy Protocol Model. Su función es detectar entidades personales (nombres, organizaciones, direcciones) y temáticas confidenciales o de categoría especial en texto libre, pensado para integrarse con el motor OPP Engine en flujos de generación de modelos de privacidad sobre bases de datos corporativas. Está destilado a partir de cuatro modelos abiertos de detección de PII y se distribuye como grafo ONNX para ejecución en CPU, sin necesidad de GPU.

El modelo parte del encoder `jhu-clsp/ettin-encoder-32m` (32 millones de parámetros, licencia MIT) y añade una cabeza lineal simple para etiquetado BIO sobre 8 tipos y 17 clases, más dos salidas auxiliares: `category_logits` (15 categorías fijas de confidencialidad y datos especiales) y `text_vec` (vector de 256 dimensiones para categorías personalizadas por empresa). El repositorio ocupa 0,2 GB e incluye tanto el grafo INT8 (39,35 MB) como una referencia FP32.

Es relevante ahora porque representa un intento de estandarizar la detección de PII y datos sensibles con pesos abiertos y despliegue local, pero el propio autor advierte explícitamente que **no está listo para producción**: falla 7 de sus 15 puertas de aceptación, con precisión de 0,301 y una tasa de falsos positivos del 71 % sobre negativos duros. La revisión humana de 200 textos de test está pendiente, por lo que las métricas publicadas pueden cambiar sustancialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ettin-encoder-32m) con cabeza lineal para etiquetado BIO; sin CRF ni operadores personalizados |
| Parametros totales | 32 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se miden latencias a 512 tokens, pero no se declara ventana máxima) |
| Tipos de cuantizacion | INT8 (runtime, 39,35 MB) y FP32 (referencia) |
| Idiomas soportados | en, fr, de, es, it, nl, pt |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | ONNX (`model.onnx` INT8, `model_fp32.onnx` FP32) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 32 millones de parámetros (base `jhu-clsp/ettin-encoder-32m`, licencia MIT) al que se le añade dropout y una única capa lineal que produce logits BIO sobre 17 clases (8 tipos de entidad). No emplea CRF ni operadores personalizados, lo que facilita la exportación a ONNX. La inferencia se ejecuta con ONNX Runtime en CPU; las entradas son únicamente `input_ids` y `attention_mask`, y las salidas son `logits`, `category_logits` (15 categorías fijas: 7 de confidencialidad y 8 de categoría especial) y `text_vec` (vector L2-normalizado de 256 dimensiones para categorías personalizadas por empresa).

El entrenamiento se realizó por destilación desde cuatro modelos abiertos de PII, con etiquetado generado por `Qwen/Qwen3-30B-A3B-Instruct-2507-FP8` y un conjunto de test generado con `mistralai/Mistral-Nemo-Instruct-2407`. El corpus final fue de 146.882 textos etiquetados por el profesor (de 198.963 construidos), por debajo del mínimo de 300.000 que fijaba el brief por restricciones de presupuesto de GPU. Los textos cubren las 1.012 industrias NAICS 2022 de 6 dígitos, y los datos de test para categorías personalizadas provienen de sectores y categorías retenidos. Los valores estructurados (emails, teléfonos, IBAN, tarjetas, IPs, claves API) se delegan a detectores de reglas y se etiquetan como O. La variante de entrenamiento elegida en validación fue "trust-generator-negatives ON" (sesgo de umbral −1,0; P 0,646, R 0,796, F1 0,713 en validación).

## Capacidades

- Detección de entidades nombradas de tipo personal y organizacional (nombres, organizaciones, direcciones) mediante etiquetado BIO.
- Clasificación de temáticas confidenciales en 7 categorías: marking, financial, people, legal, security, customers y product.
- Clasificación de categorías especiales en 8 clases: health, genetic, ethnic_origin, political_opinion, belief, trade_union, sex_life y criminal.
- Soporte de categorías personalizadas por empresa mediante el vector `text_vec` (256 dimensiones), con calibración sigmoide fija (a = 5,144645, b = −3,194184) y estado experimental.
- Capacidad multilingüe declarada para 7 idiomas (en, fr, de, es, it, nl, pt).
- Ejecución en CPU con ONNX Runtime, sin requisito de GPU.
- Integración con OPP Engine para descubrimiento de valores privados y generación de modelos de privacidad (comando `opp-engine generate` y modo servidor con `--opp-model`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Descubrimiento de PII en bases de datos corporativas: integrado con OPP Engine, el modelo recorre textos de un CRM o base de datos PostgreSQL para localizar nombres, organizaciones y direcciones antes de generar un modelo de privacidad, aprovechando su ejecución en CPU para no depender de GPU en el pipeline.
- Clasificación de documentos con datos de salud: la salida `category_logits` marca la categoría `special.health`, útil para triaje previo de expedientes que deban someterse a controles reforzados de protección de datos.
- Etiquetado de textos legales y financieros: las categorías `confidential.legal` y `confidential.financial` permiten clasificar contratos o extractos antes de su indexación o envío a revisión humana.
- Anonimización asistida en pipelines de datos: el etiquetado BIO sirve como paso previo para enmascarar entidades personales en textos antes de almacenarlos o compartirlos con terceros.
- Filtrado de contenido sensible en atención al cliente: el modelo puede marcar conversaciones que contengan datos de categoría especial (opinión política, creencias, vida sexual) para su exclusión de análisis agregados.
- Categorización personalizada por sector: mediante `text_vec` y la calibración incluida, una empresa puede definir sus propias categorías (por ejemplo, tipos de producto o clientes) y puntuar textos contra ellas, aunque el autor marca esta función como experimental.
- Despliegue en entornos con restricciones de hardware: al ejecutarse como ONNX INT8 en CPU, encaja en servidores sin GPU o en dispositivos perimetrales donde no se pueden enviar datos a la nube.

## Benchmarks y rendimiento

Métricas de test publicadas en `metrics.json` (etiquetas generadas por el profesor; revisión humana pendiente). La tabla de comparación del autor no debe interpretarse como una afirmación de superioridad frente a OpenAI Privacy Filter o GLiNER.

| Metrica | Resultado | Puerta de aceptacion | Cumple |
|---|---|---|---|
| Precision | 0,301 | >= 0,60 | No |
| Tasa de falsos positivos en negativos duros | 71 % | <= 5 % | No |
| Latencia mediana a 512 tokens (CPU AMD EPYC 9354) | 117 ms | <= 60 ms | No |
| Macro-F1 en categorias fijas | 0,755 | >= 0,80 | No |
| Recall en categorias especiales | < 0,80 en la mayoria | >= 0,80 | No |
| AUC en categorias personalizadas (sectores y categorias no vistos) | ~0,71 | >= 0,90 | No |
| Tasa de falsos positivos en categorias personalizadas al 80 % de recall | 54 % | <= 5 % | No |

Rendimiento por sector NAICS en test (extracto):

| Sector NAICS | Textos de test | Precision | Recall | F1 |
|---|---|---|---|---|
| 11 | 50 | 0,231034 | 0,822086 | 0,3607 |
| 21 | 46 | 0,193841 | 0,737931 | 0,30703 |
| 22 | 51 | 0,255859 | 0,775148 | 0,384728 |
| 23 | 50 | 0,311958 | 0,765957 | 0,44335 |
| 31-33 | 51 | 0,22898 | 0,666667 | 0,340879 |
| 42 | 49 | 0,280342 | No disponible en la informacion | No disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; el grafo INT8 ocupa 39,35 MB y el repositorio completo 0,2 GB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU con ONNX Runtime.
- Cabe en cualquier CPU consumer; no se han publicado requisitos de RAM, pero por el tamaño del grafo son mínimos.
- Opciones de despliegue: ONNX Runtime (librería declarada) y OPP Engine en modo CLI (`opp-engine generate`) o servidor (`opp-engine serve --mcp --opp-model`), con la variable de entorno `OPP_MODEL` como alternativa.
- Latencia: 117 ms de mediana a 512 tokens en un AMD EPYC 9354; no se han publicado cifras de throughput ni mediciones en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPP Model v1 | 32 M | No disponible | Clasificador BIO ONNX en CPU, categorias fijas y personalizadas | Apache-2.0 | Hugging Face, preview no productivo |
| OpenAI Privacy Filter | No disponible | No disponible | Filtro de privacidad | No disponible | No disponible en la informacion |
| GLiNER | No disponible | No disponible | Deteccion zero-shot de entidades | No disponible | No disponible en la informacion |

El autor menciona explícitamente OpenAI Privacy Filter y GLiNER como referencias, pero advierte que la tabla de comparación de la model card no debe interpretarse como una afirmación de que este modelo los supere. No se dispone de datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- **No apto para producción**: el autor lo declara explícitamente; falla 7 de 15 puertas de aceptación.
- Precisión de 0,301, muy por debajo del umbral de 0,60, y tasa de falsos positivos del 71 % sobre negativos duros.
- La revisión humana de 200 textos de test está pendiente; las métricas publicadas pueden variar significativamente tras esa revisión.
- Latencia de 117 ms a 512 tokens en CPU de servidor, casi el doble del límite de 60 ms fijado como puerta.
- Recall por debajo de 0,80 en la mayoría de categorías especiales.
- Las categorías personalizadas (`text_vec`) son experimentales: AUC de ~0,71 en sectores no vistos y 54 % de falsos positivos al 80 % de recall. OPP Engine Core las mantiene desactivadas salvo adhesión explícita.
- Los valores estructurados (emails, teléfonos, IBAN, tarjetas, IPs, claves API) no los detecta el modelo: se delegan a reglas externas.
- El corpus de entrenamiento (146.882 textos) está por debajo del mínimo de 300.000 previsto, lo que puede limitar la cobertura.
- Los datos de entrenamiento, textos de test y salidas del profesor no están incluidos en el repositorio, lo que impide reproducir el test-set completo.
- Riesgo de sesgos por sector: precisión y F1 varían notablemente entre sectores NAICS (F1 de 0,31 a 0,44 en el extracto disponible).
- Licencia Apache-2.0 permite uso comercial, pero el estado de preview y las métricas desaconsejan cualquier despliegue real.
- El motor OPP Engine espera una carpeta local con `model.onnx`, `tokenizer.json` y `labels.json`; no descarga el repositorio del Hub por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-bubble-company/opp-model
- Repositorio del modelo (GitHub): https://github.com/kannancet/open-privacy-protocol-model
- Release `model-v1`: https://github.com/kannancet/open-privacy-protocol-model/releases/tag/model-v1
- Repositorio del motor (GitHub): https://github.com/kannancet/open-privacy-protocol-engine
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
