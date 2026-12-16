# PNPM244/clairic-flash-captcha

## Resumen

Clairic Flash Captcha es un ajuste fino (fine-tune) multimodal de Cloudflare/clairic-flash, un modelo de 9B de parámetros basado en Qwen3.5-9B, especializado en la lectura de CAPTCHAs de texto: letras, dígitos y expresiones matemáticas simples. Lo desarrolla el usuario PNPM244 y se publica en Hugging Face bajo licencia Apache-2.0. El modelo resuelve un problema concreto: reconocer CAPTCHAs de texto de sitios arbitrarios sin necesidad de un modelo específico por sitio ni de pistas sobre el sitio de origen.

La relevancia práctica está en que mantiene el runtime y el formato de petición de Clairic Flash, por lo que se puede integrar directamente en cualquier pipeline existente de `clairic-flash`. El modelo base tiene 9.653.104.368 parámetros y el repositorio ocupa 19,6 GB en formato safetensors. El autor reporta una precisión exact-match del 92,9 % en un conjunto mixto de 211 CAPTCHAs reales de 44 sitios y del 82,9 % en un conjunto difícil de 1.202 CAPTCHAs reales de 9 sitios, frente al 88,6 % y 67,2 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona carga en SGLang) |
| Idiomas soportados | no disponible (el modelo lee caracteres alfanuméricos y expresiones matemáticas; no se detallan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5-9B a través de Cloudflare/clairic-flash. La arquitectura subyacente es un transformer multimodal con entrada de imagen y texto, expuesto en Hugging Face como `Qwen3_5ForConditionalGeneration`, lo que permite cargarlo en frameworks estándar como SGLang para servicio por lotes. El ajuste fino está orientado a una tarea muy concreta: extraer texto de imágenes de CAPTCHA y devolver una salida estructurada con un campo `captcha` y un valor de confianza.

El autor indica que el modelo se ha ajustado con una instrucción concreta (el texto del campo `fields` que aparece en el ejemplo de uso) y que conserva el runtime y el formato de petición de Clairic Flash. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del formato de salida estructurada con confianza y del soporte de expresiones matemáticas simples (el modelo calcula el resultado de la expresión en lugar de limitarse a transcribirla).

## Capacidades

- Reconocimiento de texto en imágenes de CAPTCHA: letras, dígitos y combinaciones alfanuméricas, manteniendo el uso de mayúsculas y minúsculas.
- Resolución de expresiones matemáticas simples presentes en el CAPTCHA (devuelve el resultado calculado, no la transcripción).
- Salida estructurada con campo de texto y puntuación de confianza por respuesta.
- Procesamiento multimodal imagen-texto con el formato de petición de Clairic Flash (`state`, `images`, `fields`).
- Integración directa en pipelines existentes de `clairic-flash` sin cambios en el runtime.
- Carga como checkpoint estándar `Qwen3_5ForConditionalGeneration` en SGLang para servicio por lotes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Automatización de pruebas de accesibilidad y QA sobre formularios propios: el modelo permite verificar que los CAPTCHAs generados por un sistema propio son legibles y que el flujo de validación funciona, con una latencia mediana de unos 170 ms por imagen en una H200.
- Monitorización de la propia infraestructura: lectura de CAPTCHAs de texto en paneles internos o entornos de staging donde se requiere automatizar el acceso con credenciales de prueba, aprovechando la precisión del 92,9 % en el conjunto mixto de 44 sitios.
- Clasificación y auditoría de CAPTCHAs en datasets: extracción masiva del texto de imágenes de CAPTCHA para construir o depurar conjuntos de datos de OCR, usando el campo de confianza para filtrar las muestras dudosas.
- Integración en pipelines de scraping autorizado: cuando se tiene permiso explícito para acceder a un sistema, el modelo resuelve CAPTCHAs de texto sin necesidad de modelos por sitio, manteniendo el formato de petición de Clairic Flash.
- Servicio por lotes con SGLang: carga del checkpoint como `Qwen3_5ForConditionalGeneration` para atender múltiples peticiones concurrentes en un entorno de producción con GPU de datacenter.
- Evaluación comparativa de modelos OCR: el modelo sirve como referencia especializada para medir la calidad de otros sistemas de reconocimiento de texto en imágenes distorsionadas, dado que el autor publica métricas exact-match sobre conjuntos reales.
- Filtrado con umbral de confianza: en flujos donde la precisión es crítica, el campo `confidence` permite reintentar o derivar a revisión humana las lecturas por debajo de un umbral configurable.

## Benchmarks y rendimiento

Exact-match accuracy (espacios ignorados, sin distinción de mayúsculas):

| Modelo | Conjunto mixto: 211 CAPTCHAs reales, 44 sitios | Conjunto difícil: 1.202 CAPTCHAs reales, 9 sitios |
|---|---|---|
| Clairic Flash Captcha | 92,9 % | 82,9 % |
| Cloudflare/clairic-flash | 88,6 % | 67,2 % |

Latencia mediana reportada por el autor: aproximadamente 170 ms por imagen con el runtime de referencia en una H200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9.653.104.368 parámetros en safetensors, la carga en precisión completa requiere del orden de 19 GB de pesos, más el overhead del runtime y del procesador de imágenes; las cifras exactas por cuantización no se documentan.
- GPU recomendadas: el autor reporta latencia con una H200. No se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible; no se documenta soporte ni rendimiento en GPU de consumo.
- Opciones de despliegue: runtime de referencia de Clairic Flash (`clairic_model.load_release_model` con `device="cuda"` y `attn_implementation="sdpa"`) y SGLang como checkpoint estándar `Qwen3_5ForConditionalGeneration` para servicio por lotes.
- Latencia y throughput: latencia mediana de unos 170 ms por imagen en una H200 con el runtime de referencia, que sirve una petición cada vez. El throughput con SGLang no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exact-match) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairic Flash Captcha | 9,65B | no disponible | 92,9 % mixto / 82,9 % difícil | Apache-2.0 | Hugging Face (PNPM244/clairic-flash-captcha) |
| Cloudflare/clairic-flash | 9B (multimodal) | no disponible | 88,6 % mixto / 67,2 % difícil | Apache-2.0 (según el modelo derivado) | Hugging Face (Cloudflare/clairic-flash) |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible para esta tarea | no disponible en la información | Hugging Face (Qwen/Qwen3.5-9B) |

## Limitaciones y advertencias

- Solo cubre CAPTCHAs de texto: no resuelve CAPTCHAs de deslizador, de selección de imágenes ni de audio.
- Los caracteres visualmente similares en una fuente dada (`0/O`, `1/l/I`, `S/5`, `W/N`) son la principal fuente de errores; se recomienda usar el campo `confidence` para reintentar o aplicar un umbral de derivación.
- En estilos nunca vistos, el modelo puede ocasionalmente añadir o repetir un carácter.
- Las imágenes PNG con fondo transparente cuyo color oculto es negro deben aplanarse sobre blanco antes de la inferencia; de lo contrario el modelo recibe una imagen negra.
- Restricción de uso: el autor indica explícitamente que se use solo en sistemas para los que se tenga autorización de acceso.
- Licencia Apache-2.0, igual que el modelo base; no se documentan restricciones adicionales para uso comercial más allá de las condiciones de la licencia.
- No se dispone de datos sobre sesgos, cobertura de idiomas ni comportamiento fuera del dominio de CAPTCHAs de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PNPM244/clairic-flash-captcha
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
