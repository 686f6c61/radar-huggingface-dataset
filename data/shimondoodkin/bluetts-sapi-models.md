# shimondoodkin/bluetts-sapi-models

## Resumen
`shimondoodkin/bluetts-sapi-models` es un conjunto de modelos en formato ONNX pensado para ejecutar síntesis de voz (text-to-speech) con el motor SAPI 5 de Windows a través del proyecto `light-blue-tts-sapi`. El repositorio lo publica shimondoodkin y contiene copias sin modificar del paquete BlueTTS de Maxim Melichov y colaboradores (`notmax123/BlueV3-onnx`) junto con el modelo de pronunciación en hebreo RenikudPlus (`notmax123/RenikudPlus`). Su propósito es ofrecer las voces, modelos acústicos y listas de palabras en la disposición exacta que espera el motor de voz en Windows.

Resuelve un problema de despliegue: aplicar TTS neuronal local en Windows sin depender de servicios en la nube, empaquetando los pesos ONNX y los recursos léxicos necesarios para el motor SAPI 5. Cubre seis idiomas (hebreo, inglés, alemán, español, italiano y ruso) y pesa aproximadamente 0,9 GB en el repositorio.

Es relevante porque demuestra una vía práctica para integrar modelos TTS open source en la infraestructura de voz nativa de Windows, aprovechando el ecosistema de voces SAPI, aunque las licencias son heterogéneas y algunas componentes arrastran restricciones de uso importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos acústicos y vocoder en ONNX; componente `vector_estimator.onnx` y `reference_encoder.onnx`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (RenikudPlus); no se detallan otras cuantizaciones |
| Idiomas soportados | hebreo (he), inglés (en), alemán (de), español (es), italiano (it), ruso (ru) |
| Licencia | other (`see-licenses-md`); componente `vocoder.onnx` bajo BigScience OpenRAIL-M; `polyg2p/de.lex` e `polyg2p/it.lex` CC BY-SA; 15 voces de hablantes LibriTTS-R CC BY 4.0; RenikudPlus Apache-2.0 |
| Formato de pesos | ONNX (y ficheros de léxico `.lex`) |

## Arquitectura y entrenamiento
El repositorio no describe la arquitectura interna de los modelos TTS. Los ficheros incluidos son copias sin cambios de BlueTTS (`notmax123/BlueV3-onnx`), que aporta los modelos de voz, las voces y las listas de palabras, y de RenikudPlus (`notmax123/RenikudPlus`, commit `679c56c`), que se encarga de la pronunciación en hebreo mediante `renikud-plus.onnx` en int8. El listado de ficheros diferencia usos: `vector_estimator.onnx` se requiere para los modos de ejecución con tarjeta gráfica y de tamaño completo, y `reference_encoder.onnx` para añadir voces propias.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, procesos de ajuste (RLHF, DPO) ni innovaciones de inferencia como decodificación especulativa o atención lineal. Sí consta el origen de las voces: 15 voces procedentes de hablantes de LibriTTS-R, con licencia CC BY 4.0.

## Capacidades
- Síntesis de voz (text-to-speech) en seis idiomas: hebreo, inglés, alemán, español, italiano y ruso.
- Integración directa con el motor SAPI 5 de Windows, lo que permite usar las voces dentro de la pila nativa de voz del sistema.
- Carga de modelos acústicos ONNX y de un encoder de referencia (`reference_encoder.onnx`) para añadir voces propias.
- Pronunciación en hebreo mediante diacríticos (Renikud) con el modelo RenikudPlus.
- Listas de palabras y léxicos por idioma para conversión de grafemas a fonemas (`polyg2p`, con léxicos alemán e italiano derivados de Wiktionary).
- Modos de ejecución alternativos según los recursos disponibles: modo con tarjeta gráfica y modo de tamaño completo.
- No disponible información sobre soporte de tool calling, agentes, visión, audio de entrada o razonamiento multi-paso (no aplica a un pipeline TTS).

## Casos de uso
- Lectores de pantalla en Windows: las voces se registran como voces SAPI 5 y permiten que aplicaciones de accesibilidad narren texto sin conexión a internet, aprovechando la integración nativa del sistema.
- Automatización de avisos en escritorio: un script puede invocar la API SAPI para reproducir notificaciones o mensajes en varios idiomas (en, de, es, it, ru) en entornos corporativos de Windows.
- Accesibilidad en intranet: aplicaciones web o de escritorio pueden llamar al motor local para leer formularios y contenido sin enviar texto a servicios externos.
- Locución de contenidos en varios idiomas: generación de audio para materiales internos en español, alemán, italiano o ruso con un único conjunto de modelos ONNX.
- Procesamiento de texto hebreo: transcripción y locución de contenido hebreo con puntuación diacrítica correcta gracias a RenikudPlus.
- Creación de voces propias: a partir de muestras de referencia y de `reference_encoder.onnx` se pueden registrar voces personalizadas (siempre con permisos sobre la voz original).
- Pruebas de integración en pipelines de desarrollo: servir de base para validar el motor `light-blue-tts-sapi` en Windows antes de desplegar en máquinas de usuarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: aproximadamente 0,9 GB, lo que sugiere que el almacenamiento en disco es reducido y los modelos pueden caber en memoria de una GPU de consumo, aunque no se detallan requisitos exactos de VRAM.
- El paquete distingue entre modos de ejecución con tarjeta gráfica (usa `vector_estimator.onnx`) y de tamaño completo, lo que implica que hay al menos un modo GPU y otro de mayor uso de recursos; no se especifican cifras concretas.
- La inferencia se ejecuta en Windows a través de SAPI 5; el runtime concreto (ONNX Runtime, DirectML u otro) no se detalla en la información disponible.
- GPU recomendadas: no disponible.
- Opciones de despliegue: motor `light-blue-tts-sapi` (repositorio de GitHub) sobre SAPI 5 en Windows; no se documentan opciones como vLLM, llama.cpp ni Ollama (no aplica a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bluetts-sapi-models | no disponible | no disponible | he, en, de, es, it, ru | Múltiple: OpenRAIL-M, CC BY-SA, CC BY 4.0, Apache-2.0, see-licenses-md | ONNX en Hugging Face y motor en GitHub |
| BlueV3-onnx (origen) | no disponible | no disponible | no disponible en esta ficha | Véase LICENSES.md upstream | Hugging Face: notmax123/BlueV3-onnx |
| RenikudPlus (origen) | no disponible | no disponible | hebreo | Apache-2.0 | Hugging Face: notmax123/RenikudPlus |

No se dispone de información sobre otros modelos TTS comparables en la documentación analizada. La principal diferencia entre este paquete y sus fuentes upstream es el empaquetado específico para SAPI 5 en Windows, manteniendo los ficheros sin cambios.

## Limitaciones y advertencias
- Licencias heterogéneas: cada fichero conserva su propia licencia; `vocoder.onnx` está bajo BigScience OpenRAIL-M y sus restricciones de uso (Anexo A) se aplican al usuario y a terceros a quienes se redistribuya.
- `polyg2p/de.lex` y `polyg2p/it.lex` derivan de Wiktionary y están bajo CC BY-SA, con obligaciones de atribución y compartición en condiciones equivalentes.
- Las 15 voces proceden de hablantes de LibriTTS-R (CC BY 4.0); el autor advierte explícitamente de usar solo voces sobre las que se tenga permiso de copia.
- No se detalla la arquitectura, el tamaño de los modelos ni los requisitos exactos de hardware, por lo que no se puede garantizar el rendimiento en una máquina concreta.
- Dependencia fuerte de Windows y SAPI 5: no se documenta soporte para Linux, macOS ni otros motores TTS.
- Riesgo de alucinación o calidad de pronunciación desigual: la información disponible no incluye evaluaciones objetivos (MOS, WER) ni cobertura de acentos o dominios.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, lo que implica poca validación comunitaria y ausencia de mantenimiento verificado externo.
- Los modelos se actualizan con la fecha indicada (2026-12-29) y son copias de instantáneas upstream; cambios posteriores en BlueV3-onnx o RenikudPlus no se reflejarán automáticamente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/shimondoodkin/bluetts-sapi-models
- Lista de licencias del paquete: https://huggingface.co/shimondoodkin/bluetts-sapi-models/blob/main/LICENSES.md
- Motor Windows SAPI 5: https://github.com/shimondoodkin/light-blue-tts-sapi/tree/bluetts
- BlueTTS ONNX (upstream): https://huggingface.co/notmax123/BlueV3-onnx
- RenikudPlus (upstream): https://huggingface.co/notmax123/RenikudPlus
