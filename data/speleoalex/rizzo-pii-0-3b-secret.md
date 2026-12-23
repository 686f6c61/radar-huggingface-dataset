# speleoalex/rizzo-pii-0.3B-secret

## Resumen

`speleoalex/rizzo-pii-0.3B-secret` es un fine-tune del modelo italiano de detección de información personal identificable `rizzoaiacademy/rizzo-pii-0.3B` (revisión `c21b36a`) que añade una etiqueta nueva, `SECRET`, para localizar contraseñas, PIN, claves de API, tokens de acceso y la mitad secreta de una credencial. Mantiene las 22 etiquetas originales del modelo base, de modo que el número total de etiquetas pasa de 45 a 47 (`B-`/`I-` de 22 etiquetas más `O`, y `B-SECRET`/`I-SECRET` con ids 45 y 46).

El modelo está pensado para su uso dentro de un agente (MyAgent, del mismo autor) que enmascara datos personales antes de enviar una petición a un modelo en la nube. El caso de uso concreto es el texto técnico donde aparecen credenciales sin etiqueta explícita: una clave suelta en una línea, un token dentro de una URL o de una cabecera HTTP. Se distribuye con pesos safetensors y una versión ONNX cuantizada en int8 para inferencia sin PyTorch.

Es un modelo no oficial, no avalado por Rizzo AI Academy; el autor indica que el repositorio se retirará si el modelo oficial incorpora una etiqueta equivalente. Tiene 307.566.383 parámetros, arquitectura ModernBERT, licencia MIT y está entrenado únicamente en italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, token classification) |
| Parametros totales | 307.566.383 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de entrenamiento; el tokenizer trunca a 512) |
| Tipos de cuantizacion | int8 (ONNX, `onnx/model.int8.onnx`); pesos safetensors en precisión completa |
| Idiomas soportados | italiano (`it`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (int8) |
| Pipeline | token-classification (NER) |
| Etiquetas | 47: `O`, `B-`/`I-` de 22 etiquetas heredadas y `B-SECRET`/`I-SECRET` |
| Modelo base | `rizzoaiacademy/rizzo-pii-0.3B` (revisión `c21b36a`) |
| Tamano del repositorio | 2.0 GB |
| Libreria | transformers; compatible con onnxruntime y tokenizers |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 0,3B de parámetros ajustado para etiquetado de tokens (clasificación por token con esquema BIO). Hereda la arquitectura y el tokenizador del modelo base y añade dos clases nuevas al cabezal de clasificación. La inferencia se hace por argmax sobre los logits de cada token, con umbral 0,5 en la implementación de referencia, y los tokens adyacentes de una misma etiqueta se agrupan en un span.

El ajuste fino combinó tres fuentes: 26.000 filas del shard 0 de entrenamiento de `anonimizzazione-testi-italiano-clean` para conservar las 22 etiquetas; 15.000 filas de `synthetic/synthetic_pii_it_200k.jsonl` de `rizzo-pii-it-dataset`, con el perfil de mayúsculas/minúsculas del modelo base; y 27.085 ejemplos de `SECRET` generados con `recipe/generate_secret.py`, con positivos y negativos que imitan secretos. La model card no detalla el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al ser un encoder de clasificación, no se aplican técnicas de decodificación especulativa ni attention lineal.

Un detalle operativo relevante: el modelo etiqueta tokens completos, por lo que un span `SECRET` puede incluir delimitadores contiguos (una comilla de cierre, la coma de la frase, el `@host` de una URL). La implementación de referencia recorta el span con `trim_secret` de `recipe/common.py`.

## Capacidades

- Detección de PII en italiano: conserva las 22 etiquetas del modelo base (nombres, IBAN, códigos fiscales, documentos de identidad, fechas, etc.).
- Detección de secretos: contraseñas, PIN, claves de API, tokens de acceso, cadenas tipo JWT, credenciales en cabeceras y URLs.
- Etiquetado de tokens con esquema BIO y 47 clases en total.
- Inferencia sin PyTorch mediante ONNX Runtime con el modelo int8 y la librería `tokenizers`.
- Integración con el pipeline `token-classification` de transformers usando `aggregation_strategy="simple"`.
- Procesamiento de textos largos por ventanas solapadas en la implementación de referencia (el modelo en sí trunca a 512 tokens).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de clasificación de tokens, no generativo.
- Capacidad multilingüe limitada al italiano.

## Casos de uso

- Enmascarado de credenciales antes de llamar a un modelo en la nube: el modelo se ejecuta en proceso y sustituye contraseñas y claves de API por marcadores antes de que el texto salga del entorno, cubriendo el caso de una clave suelta en una línea o un token dentro de una URL que una regla por etiqueta no detecta.
- Anonimización de registros y logs técnicos: sobre documentos JSON, salidas de shell, cabeceras HTTP y código, el modelo localiza secretos en contextos no vistos durante el entrenamiento (F1 de 0,924 en `technical_test`, con el 98,9 % de los caracteres del secreto cubiertos).
- Protección de sesiones de agente: en un agente que lee ficheros de configuración, sesiones de shell y chats donde los usuarios pegan credenciales, el modelo actúa como segunda capa tras las reglas deterministas.
- Cumplimiento y privacidad en documentos italianos: detección de PII (nombres, IBAN, códigos fiscales) en textos administrativos en italiano antes de almacenarlos o compartirlos, con F1 de 0,969 en el conjunto de validación limpio de 2.000 documentos.
- Filtrado previo en pipelines de telemetría o soporte: marcar mensajes de usuarios que contienen tokens o contraseñas antes de indexarlos en un sistema de búsqueda o de enviarlos a un proveedor externo.
- Auditoría de repositorios y ficheros de configuración: barrido de ficheros `.env`, scripts y configuraciones para señalar claves de API y tokens antes de un commit o de una publicación.
- Preprocesado para entrenamiento de modelos: limpieza de datasets en italiano que contienen credenciales accidentales, ejecutando el modelo en CPU con la versión ONNX int8.

## Benchmarks y rendimiento

Resultados publicados en la model card. Decodificación equivalente a la de MyAgent; precisión, recall y F1 sobre spans exactos. "Caracteres de secreto cubiertos" es la proporción de caracteres de los secretos reales que quedan dentro de un span `SECRET` predicho.

| Conjunto | F1 SECRET | Caracteres de secreto cubiertos | F1 de las 22 etiquetas (base → este) | Falsos positivos de las 22 etiquetas (base → este) |
|---|---:|---:|---:|---:|
| `secret_test` | 0,875 | 0,976 | 0,208 → 0,402 | 997 → 389 |
| `secret_test_doc` | 0,826 | 0,951 | 0,936 → 0,947 | 4.816 → 2.498 |
| `clean_val_2k` | – (0 encontrados) | – | 0,969 → 0,969 | 398 → 369 |
| `real_val` | – (279 encontrados) | – | 0,958 → 0,952 | 676 → 774 |
| `technical_test` | 0,924 | 0,989 | 0,998 → 0,581 | 43 → 3.277 |

Detalles de los conjuntos: `secret_test` son 2.915 textos cortos (41 % sin secreto), generados con plantillas y con dos formatos de clave (Hugging Face y GitLab) nunca vistos en entrenamiento; `secret_test_doc` es el mismo conjunto insertado en documentos; `clean_val_2k` es la validación de `anonimizzazione-testi-italiano-clean` con 2.000 documentos; `real_val` es `validation_real` de `rizzo-pii-it-dataset` con 7.000 textos; `technical_test` son 1.830 documentos técnicos (JSON, shell, logs, cabeceras, código), el 40 % con un secreto en contextos nunca entrenados.

En `technical_test` la referencia para las 22 etiquetas es el modelo original, que etiqueta muchos fragmentos de hashes, ids y marcas de tiempo (`DATE` 2.870, `IBAN` 1.883 de sus 9.938 spans); este modelo etiqueta 8.692, no siempre los mismos fragmentos, de ahí su F1 de 22 etiquetas y sus falsos positivos en ese conjunto. En `validation_real` hay contraseñas, pero el modelo base no tiene etiqueta para ellas; de los spans `SECRET` que este modelo encuentra en ese conjunto (int8), el 40 % siguen a las palabras *password*, *credenziali* o *chiave*, y la mayoría del resto son nombres de usuario, códigos BIC y direcciones de cartera cripto.

En texto real (sesiones de MyAgent, 6.000 fragmentos de hasta 2.000 caracteres, nunca entrenados): 15 valores detectados tanto por el modelo como por la regla de MyAgent para contraseñas tras su etiqueta, 2 solo por la regla, 296 solo por el modelo, de los cuales 125 tienen al menos 8 caracteres; revisados uno a uno, unos 20 son secretos reales que ninguna regla encuentra (claves locales de dispositivos, claves de API, una contraseña de Basic auth, JWT, tokens de sesión de páginas web); el resto son fragmentos de datos binarios y blobs base64, patrones de grep y sed, nombres de usuario, nombres de producto e ids públicos. Sobre 6.000 fragmentos extraídos de la misma forma, el modelo original etiqueta 25.953 spans de las 22 etiquetas y este 21.370.

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB con la versión ONNX int8 (307M parámetros en int8 ≈ 0,3 GB de pesos más activaciones y buffers de inferencia); en torno a 1,2-1,5 GB con pesos safetensors en fp32.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM; funciona igualmente en CPU, que es el modo previsto por el autor dentro de MyAgent.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso modelos antiguos), en GPUs integradas con suficiente memoria y en Apple Silicon.
- Opciones de despliegue: ONNX Runtime con `onnx/model.int8.onnx` y la librería `tokenizers` (sin PyTorch); pipeline `token-classification` de transformers con `aggregation_strategy="simple"`; exportación a otros runtimes ONNX si se necesita.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo procesa ventanas de 512 tokens; los textos más largos requieren ventanas solapadas en la capa de aplicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `speleoalex/rizzo-pii-0.3B-secret` | 307,6M | 512 tokens | NER de PII + secretos, italiano | MIT | Hugging Face (safetensors + ONNX int8) |
| `rizzoaiacademy/rizzo-pii-0.3B` (base) | 307,6M | 512 tokens | NER de PII (22 etiquetas), italiano | no disponible en la información | Hugging Face |
| Otros modelos de PII/secretos en italiano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base está en la tabla de benchmarks: en `clean_val_2k` ambos mantienen F1 de 0,969 en las 22 etiquetas y este modelo reduce los falsos positivos de 398 a 369; en `technical_test` el modelo base obtiene F1 de 0,998 frente a 0,581 de este modelo, a costa de una cobertura de secretos que el base no tiene. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: no está hecho ni avalado por Rizzo AI Academy; el autor indica que el repositorio se retirará si el modelo oficial publica una etiqueta equivalente.
- Solo italiano: no está entrenado ni evaluado en otros idiomas.
- Ventana de 512 tokens: los textos más largos deben procesarse por ventanas solapadas en la aplicación; el tokenizer trunca a 512.
- Spans `SECRET` con delimitadores: el modelo etiqueta tokens completos, por lo que un span puede incluir comillas, comas o el `@host` de una URL; es necesario recortar el valor con `trim_secret` o una lógica equivalente.
- Falsos positivos en texto técnico: en `technical_test` las 22 etiquetas caen de F1 0,998 a 0,581 y los falsos positivos suben de 43 a 3.277 respecto al modelo base.
- Falsos positivos de `SECRET` en texto real: de los spans encontrados en `validation_real`, solo el 40 % siguen a palabras como *password*, *credenziali* o *chiave*; el resto son mayoritariamente nombres de usuario, códigos BIC y direcciones de cartera cripto. En las sesiones reales de MyAgent, de 296 detecciones exclusivas del modelo, unas 20 eran secretos reales y el resto fragmentos de datos binarios, blobs base64, patrones de grep/sed, nombres de producto e ids públicos.
- Riesgo de fuga: el modelo es una capa de detección, no una garantía; la cobertura de caracteres de secreto es del 97,6 % en `secret_test` y del 95,1 % en `secret_test_doc`, lo que implica que una fracción de los secretos no queda cubierta.
- Licencia MIT: permite uso comercial, pero el modelo base y los datasets tienen sus propias condiciones, no detalladas en la información disponible.
- Sin datos de sesgos: la model card no documenta sesgos conocidos.
- En producción conviene combinarlo con reglas deterministas (como hace MyAgent), ya que el modelo no detecta todos los secretos y genera falsos positivos en texto técnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speleoalex/rizzo-pii-0.3B-secret
- Modelo base: https://huggingface.co/rizzoaiacademy/rizzo-pii-0.3B
- Repositorio MyAgent: https://github.com/speleoalex/myagent
- Implementación de referencia de la lectura por ventanas: https://github.com/speleoalex/myagent/blob/main/server/app/engine/pii_ner.py
- Dataset `anonimizzazione-testi-italiano-clean`: https://huggingface.co/datasets/rizzoaiacademy/anonimizzazione-testi-italiano-clean
- Dataset `rizzo-pii-it-dataset`: https://huggingface.co/datasets/rizzoaiacademy/rizzo-pii-it-dataset
