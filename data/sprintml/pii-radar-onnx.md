# SprintML/PII-RADAR-ONNX

## Resumen

PII-RADAR es un modelo especializado en la deteccion y sustitucion de datos personales (PII) en texto, desarrollado por SprintML y presentado en el paper *PII-RADAR: Rapid Detection and Replacement for PII Scrubbing* (ICLR 2027). A diferencia de los enfoques generativos habituales, el modelo realiza la anonimizacion en una sola pasada sobre el texto: identifica los tokens que contienen datos personales y los reemplaza por valores procedentes de una identidad sintetica predefinida de 21 campos, copiando el resto de tokens sin cambios.

Esta ficha corresponde a la variante ONNX con pesos cuantizados a 8 bits, disenada para ejecutarse directamente en navegador mediante `onnxruntime-web`. El modelo deriva de Qwen/Qwen3-0.6B (0,6 mil millones de parametros) y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que permite anonimizar texto de forma local en el cliente, sin enviar datos sensibles a un servidor, con una latencia de una sola pasada y sin generacion token a token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-0.6B, con cabeza CTC para decodificacion de reemplazos |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos int8 en ONNX) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, 631 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y anade una cabeza de decodificacion CTC sobre las representaciones del transformer. La entrada es una unica fila de tokens con el formato `[profile, EOS, document, EOS]`, donde `profile` es una identidad sintetica escrita como texto plano con 21 campos (`region`, `sex`, `given_name`, `last_name`, `email`, `date_of_birth`, `age`, `city`, `state`, `postcode`, `country`, `address`, `national_id`, `tax_id`, `passport`, `driver_license`, `credit_card_number`, `card_expiry`, `cvv`, `phone_number`, `ip_address`) en formato `key:value` separados por `; `. El token EOS es `<|im_end|>` (id 151645).

El modelo produce tres salidas: `copy_probabilities` (probabilidad de mantener cada token), `candidate_positions` (posiciones con probabilidad por debajo del umbral `max_copy_threshold`) y `candidate_frames` (10 frames CTC por cada token candidato). El llamante reemplaza los tokens cuya probabilidad de conservarse queda por debajo de su umbral (0,5 por defecto) y decodifica los 10 frames con un decodificado CTC voraz: fusionar tokens repetidos y eliminar el token blank `<|endoftext|>` (id 151643). Cada reemplazo puede tener como maximo 10 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Deteccion de datos personales en texto: nombres, direcciones de correo, telefonos, numeros de identificacion, tarjetas de credito, direcciones, IPs y el resto de campos del perfil.
- Reemplazo por identidad sintetica en una sola pasada, sin generacion autoregresiva token a token.
- Copia exacta de todos los tokens que no se identifican como PII.
- Decodificacion CTC de los reemplazos (hasta 10 tokens por token sustituido).
- Control del umbral de reemplazo (`max_copy_threshold`): un umbral mas alto reemplaza mas tokens.
- Ejecucion en navegador con `onnxruntime-web` (WebAssembly y WebGPU).
- Soporte multilingue segun la model card.
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Anonimizacion en el cliente de formularios y chats: el modelo se ejecuta en el navegador del usuario con `onnxruntime-web` y sustituye los datos personales antes de que el texto salga del dispositivo, evitando enviar PII a un servidor.
- Cumplimiento de RGPD en registros y tickets: se puede integrar en un pipeline previo al almacenamiento de logs de atencion al cliente para reemplazar nombres, correos, telefonos e identificadores por una identidad sintetica coherente.
- Preprocesado de datasets para entrenamiento: permite limpiar corpus multilingues antes de publicarlos o compartirlos con terceros, manteniendo la estructura del texto original gracias a la copia de tokens no sensibles.
- Redaccion de documentos legales o medicos: el modelo sustituye identificadores de pacientes o clientes por valores sinteticos en una sola pasada, con latencia baja al no requerir generacion autoregresiva.
- Enmascarado de datos en entornos de pruebas: genera textos de prueba realistas con identidades ficticias a partir de documentos reales, utiles para desarrollo y QA sin exponer datos reales.
- Filtrado previo en pipelines de moderacion o analitica: reduce el riesgo de fuga de PII antes de enviar texto a modelos de terceros o a sistemas de analisis.
- Ejecucion offline en dispositivos sin GPU: al estar en ONNX con pesos de 8 bits y funcionar con WebAssembly, puede desplegarse en portatiles y navegadores sin aceleracion hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una comparativa de fidelidad frente al modelo completo en PyTorch float32:

| Metrica | Valor |
|---|---|
| Textos de prueba | 100 |
| Tokens reemplazados | 5.287 |
| Coincidencia en decision mantener/reemplazar | 99,95 % |
| Tokens conservados que el modelo completo reemplazo | 0,23 % (12 de 5.287) |
| Salidas identicas letra a letra | 61 de 100 |
| Consistencia WebAssembly vs. procesador | 100 textos, misma salida |
| Consistencia WebGPU (SwiftShader) vs. procesador | 2 textos, misma salida |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX ocupa 631 MB con pesos de 8 bits; la memoria necesaria en ejecucion es del orden de 1 GB, dependiente de la longitud de la secuencia.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en navegador con WebGPU o WebAssembly.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0,6 mil millones de parametros cuantizado a 8 bits.
- Opciones de despliegue: `onnxruntime-web` (WebAssembly y WebGPU) en navegador; tambien puede ejecutarse con ONNX Runtime en servidor o en local.
- Latencia y throughput: no disponibles. La model card indica que se probo WebGPU solo con SwiftShader (renderizado por software en Chromium) y que no se ha probado con una GPU real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros modelos de anonimizacion de PII en la informacion proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3-0.6B (0,6 mil millones de parametros, licencia Apache 2.0), pero no se han encontrado metricas comparativas con alternativas como Presidio, GLiNER-PII u otros modelos de deteccion de PII.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| PII-RADAR-ONNX | 0,6 mil millones | no disponible | Apache 2.0 | ONNX int8 | no disponible |
| Qwen/Qwen3-0.6B (base) | 0,6 mil millones | no disponible | Apache 2.0 | safetensors | no disponible |
| Alternativas de deteccion de PII | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Puede pasar por alto datos personales y tambien puede reemplazar texto que no es personal; la model card recomienda revisar la salida antes de confiar en ella.
- Esta entrenado para reemplazar los tipos de datos incluidos en los 21 campos del perfil; puede conservar otros como nombres de usuario o contrasenas.
- Requiere una identidad completa de 21 campos: en las pruebas del autor, un perfil con menos campos produjo salidas rotas.
- No se ha probado en una GPU real; las pruebas con WebGPU se limitaron a SwiftShader (renderizado por software).
- No se dispone de informacion sobre sesgos, longitud maxima de contexto ni comportamiento detallado por idioma.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben respetarse las condiciones de la licencia.
- El umbral por defecto (0,5) puede requerir ajuste segun el caso de uso: un umbral mas alto reemplaza mas tokens y aumenta el riesgo de falsos positivos.

## Enlaces

- Hugging Face: https://huggingface.co/SprintML/PII-RADAR-ONNX
- Pagina del proyecto: https://sprintml.com/PII_RADAR/
- Codigo: https://github.com/sprintml/PII-RADAR
- Demo: https://huggingface.co/spaces/SprintML/PII-RADAR
- Paper: *PII-RADAR: Rapid Detection and Replacement for PII Scrubbing*, ICLR 2027 (autores: Kowalczuk, Antoni; Marek, Bartlomiej; Thakkar, Om; Dziedzic, Adam; Boenisch, Franziska)
