# satjawat/ocr-thai-receipt

## Resumen

OCR Thai Receipt es un modelo especializado en extracción de información estructurada a partir de imágenes de recibos y facturas de impuestos, desarrollado por el usuario satjawat y publicado en Hugging Face bajo licencia Apache-2.0. El modelo convierte una imagen de documento en un objeto estructurado con campos como número de documento, datos del comercio, líneas de detalle, impuestos y totales. Está pensado para el mercado tailandés, con soporte bilingüe tailandés (th) e inglés (en), lo que lo hace adecuado para digitalizar tickets y facturas de comercios que operan en ambos idiomas.

El paquete se distribuye en formato ONNX (el repositorio ocupa aproximadamente 0,1 GB), lo que indica un modelo compacto y orientado a inferencia eficiente en CPU o GPU de gama baja. La model card menciona que el reconocedor se apoya en el proyecto OpenThai OCR (también Apache-2.0) y que el clasificador se basa en el modelo MiniLMv2-L6 NLI multilingüe de Moritz Laurer (licencia MIT), lo que sugiere una arquitectura híbrida de reconocimiento más clasificación y verificación.

La relevancia actual del modelo radica en su enfoque de producto: no es un OCR genérico, sino un decodificador de recibos con un esquema de respuesta fijo y una puerta de descarte ("non-receipt gate") para rechazar imágenes que no son recibos, además de mecanismos de verificación. Esto lo hace útil para automatización de contabilidad y gastos, aunque su alcance está limitado a los idiomas y al dominio documental indicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida de reconocimiento OCR más clasificador MiniLMv2-L6 NLI (según model card); no se detalla la topología completa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en ONNX) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (distribuido como paquete Python instalable) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna completa. La model card indica que el sistema combina reconocedores híbridos ("hybrid recognizers"), un clasificador basado en MiniLMv2-L6 NLI multilingüe de Moritz Laurer y una puerta de descarte de no-recibos ("non-receipt gate") junto con verificación. El modelo se distribuye como paquete ONNX con una interfaz Python (`AutoReceiptModel`) que acepta una ruta de imagen o un objeto Pillow y devuelve un diccionario con los campos extraídos, usando `null` para campos ausentes.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card remite a las notas de versión (RELEASE_NOTES.md) para los detalles de la actualización del decodificador de recibos, pero esos detalles no están incluidos en el material disponible.

## Capacidades

- Extracción de texto de imágenes de recibos y facturas de impuestos (pipeline image-to-text).
- Extracción de campos estructurados: número de documento, datos del comercio, líneas de detalle, impuestos y totales.
- Devolución de un esquema de respuesta fijo con `null` para campos no encontrados.
- Detección de imágenes que no son recibos mediante una puerta de descarte ("non-receipt gate").
- Verificación de resultados (mencionada en las notas de versión).
- Soporte bilingüe tailandés e inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de gastos de empresa: el modelo procesa fotos de tickets y facturas y devuelve totales, impuestos y líneas de detalle, lo que permite volcar los datos directamente a un sistema de contabilidad sin transcripción manual.
- Digitalización de facturas de impuestos tailandesas: al soportar tailandés e inglés, cubre comercios que emiten documentos en ambos idiomas y extrae el número de documento y los datos fiscales necesarios para la declaración.
- Gestión de reembolsos y notas de gastos: la integración como paquete Python permite llamar al modelo desde un servicio backend que recibe la imagen del empleado y devuelve los campos estructurados para su validación.
- Filtrado previo en pipelines documentales: la puerta de descarte de no-recibos evita que imágenes irrelevantes lleguen a etapas posteriores de procesamiento, reduciendo costes y errores.
- Extracción de líneas de detalle para análisis de compras: los campos de line items permiten agregar consumo por producto o categoría en herramientas de analítica.
- Procesamiento en entornos con recursos limitados: al distribuirse en ONNX y ocupar unos 0,1 GB, puede ejecutarse en CPU o en GPUs de gama baja dentro de servicios de digitalización a pequeña escala.
- Verificación de documentos en aplicaciones móviles o de campo: la interfaz acepta objetos Pillow, lo que facilita la integración con capturas de cámara en aplicaciones de inspección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto apto para CPU.
- GPU recomendadas: no disponible; por el tamaño del paquete, es probable que funcione en GPUs consumer, pero no se confirma en la información.
- ¿Cabe en GPU consumer? No confirmado; el formato ONNX y el tamaño reducido apuntan a que sí, pero no hay datos oficiales.
- Opciones de despliegue: el paquete se instala con `pip` y se usa mediante `AutoReceiptModel.from_pretrained`; el runtime ONNX subyacente no se detalla. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR de recibos tailandeses) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Alcance de dominio limitado: está entrenado para recibos y facturas de impuestos; no se garantiza su rendimiento en otros tipos de documentos.
- Idiomas restringidos a tailandés e inglés; otros idiomas no están soportados según la model card.
- Riesgo de alucinación y errores de extracción: los campos ausentes se devuelven como `null`, pero no se documenta la precisión por campo, por lo que conviene validar los resultados en producción.
- Sesgos: no se documentan sesgos conocidos, pero al estar especializado en documentos tailandeses puede tener un rendimiento inferior con formatos de otros países.
- Licencia Apache-2.0: permite uso comercial, pero el proyecto incorpora componentes de terceros (OpenThai OCR con Apache-2.0 y MiniLMv2-L6 con MIT) cuyos avisos deben conservarse según la model card.
- Dependencia de un esquema de respuesta fijo: cambios en el formato de los recibos pueden requerir actualizaciones del decodificador, tal como sugiere la existencia de notas de versión.
- Popularidad muy baja (60 descargas, 0 likes) y fecha de creación reciente; no hay evidencia comunitaria de robustez en producción.
- No se documentan requisitos de hardware ni métricas de latencia, lo que dificulta el dimensionamiento de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satjawat/ocr-thai-receipt
- Ejemplo de salida esperado: examples/expected_fixture_output.json (referenciado en la model card)
- Notas de versión: RELEASE_NOTES.md (referenciado en la model card)
- Licencia: LICENSE (referenciado en la model card)
- Aviso OpenThai: NOTICE (referenciado en la model card)
- Aviso del proyecto MiniLM: NOTICE-project (referenciado en la model card)
- Model card original de MiniLM: notices/minilm-original-model-card.md (referenciado en la model card)
