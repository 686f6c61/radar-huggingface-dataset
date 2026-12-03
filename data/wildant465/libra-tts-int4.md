# wildant465/libra-tts-int4

## Resumen

Libra-TTS int4 es una versión cuantizada a 4 bits de dos componentes del modelo de síntesis de voz Libra-TTS, publicado originalmente por el usuario Ekam en Hugging Face bajo licencia Apache-2.0. Concretamente, este repositorio alojado por wildant465 contiene las versiones reducidas de los ficheros `talker.onnx` (de 1.110 MB a 423 MB) y `predictor.onnx` (de 175 MB a 106 MB), que deben combinarse con el `decoder.onnx`, el `tokenizer.json` y el `config.json` del modelo original para funcionar.

El objetivo de esta publicación es reducir el espacio en disco y la memoria necesaria para ejecutar Libra-TTS en entornos de inferencia basados en ONNX Runtime, manteniendo una calidad de audio aceptable. La cuantización se ha aplicado únicamente a los pesos MatMul de las capas indicadas, dejando en precisión de 32 bits los pesos de las proyecciones `/proj` del predictor y `/fc1`, `/fc2` y `/head` del talker, que son más sensibles a la pérdida de precisión.

Se trata de un artefacto muy específico: no es un modelo completo autónomo, sino un conjunto de pesos parciales pensados para sustituir a los originales dentro de un pipeline TTS ya existente. El repositorio ocupa 0,5 GB y está etiquetado para los idiomas indonesio (id) e inglés (en), heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Libra-TTS; componentes talker, predictor y decoder en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (MatMulNBitsQuantizer de ONNX Runtime, block size 16, asimétrica, accuracy level 4); pesos `/proj`, `/fc1`, `/fc2` y `/head` en FP32 |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (talker.onnx, predictor.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Libra-TTS en la documentación proporcionada. Por la estructura de ficheros (talker, predictor y decoder en ONNX) y por la naturaleza de la tarea (text-to-speech), se trata presumiblemente de un sistema TTS neural con etapas separadas de modelado acústico y decodificación, pero no se confirma ni el tipo de transformer, ni el número de parámetros, ni los datos de entrenamiento, ni si hubo ajuste por RLHF o DPO.

La intervención realizada en este repositorio consiste exclusivamente en una cuantización post-entrenamiento con `MatMulNBitsQuantizer` de ONNX Runtime: 4 bits, tamaño de bloque 16, esquema asimétrico y nivel de precisión 4. Se aplicó a los pesos MatMul del talker y del predictor, exceptuando las proyecciones `/proj` del predictor y `/fc1`, `/fc2` y `/head` del talker, que permanecen en FP32. No se realizó ningún reentrenamiento ni ajuste fino.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Soporte de dos idiomas: indonesio e inglés.
- Inferencia mediante ONNX Runtime, lo que permite despliegue en CPU y GPU sin dependencia de frameworks de deep learning completos.
- Compatible con el resto de componentes del modelo original (decoder, tokenizer y configuración), lo que permite sustituir solo los ficheros cuantizados.
- No se documentan capacidades de clonación de voz, control de estilo, emoción ni otros modos avanzados en la información disponible.

## Casos de uso

- Síntesis de voz en aplicaciones de lectura de texto: el modelo puede generar audio a partir de texto en indonesio o inglés con un consumo de memoria reducido, adecuado para integrarse en lectores de pantalla o asistentes de accesibilidad.
- Generación de avisos y locuciones para sistemas de megafonía o interfaces de voz: la versión int4 reduce el peso en disco a 0,5 GB, lo que facilita su empaquetado en dispositivos con almacenamiento limitado.
- Prototipado rápido de pipelines TTS: al usar ONNX Runtime, se puede integrar en aplicaciones Python, C++ o C# sin necesidad de GPU dedicada, lo que agiliza la validación de ideas.
- Servicios de voz para aplicaciones móviles o embebidas: el menor tamaño de los ficheros permite desplegar el modelo en entornos con restricciones de memoria, siempre que se acepte la ligera pérdida de calidad.
- Generación de audio para contenido educativo o de divulgación en indonesio e inglés: útil para producir narraciones automatizadas de artículos o materiales formativos.
- Integración en sistemas de respuesta por voz (IVR) para atención al cliente: permite convertir respuestas textuales en audio en tiempo real en servidores sin GPU de alta gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y los ficheros cuantizados suman 529 MB (423 MB talker + 106 MB predictor), a los que hay que añadir el decoder original y los pesos en FP32 no cuantizados.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime, puede funcionar en CPU y en GPU compatibles con dicho runtime.
- ¿Cabe en GPU de consumo? Con alta probabilidad sí, dado el reducido tamaño de los ficheros, aunque no se especifican requisitos mínimos ni modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos TTS, y no se dispone de cifras verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La calidad de voz es ligeramente inferior a la del modelo original; algunas palabras pueden pronunciarse con menor precisión, según advierte el autor.
- El repositorio no es un modelo completo: requiere el `decoder.onnx`, el `tokenizer.json` y el `config.json` del modelo base `Ekam/Libra-TTS` (revisión `a29b9e64155bffd08966f180502ca412cb358c92`).
- Solo cubre indonesio e inglés; no se documenta soporte para otros idiomas.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de contexto, al no tratarse de un modelo de lenguaje generativo.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar los avisos de copyright y las modificaciones realizadas (sección 4 de la licencia), tal como hace el autor en la model card.
- El repositorio no está afiliado ni respaldado por los autores originales de Libra-TTS.
- No se han publicado métricas objetivas de calidad (MOS, WER) para esta versión cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wildant465/libra-tts-int4
- Modelo base: https://huggingface.co/Ekam/Libra-TTS
- Revisión del modelo base: `a29b9e64155bffd08966f180502ca412cb358c92`
