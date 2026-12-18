# zelusmeetai/Mage-VL-Cowork-Q4_0-GGUF

## Resumen

Mage-VL-Cowork-Q4_0-GGUF es una cuantizacion en formato GGUF del modelo multimodal microsoft/Mage-VL-Cowork, publicada por el usuario zelusmeetai. El objetivo de esta version es ofrecer un archivo con todos los pesos cuantizables en un unico tipo de bloque Q4_0, algo que requieren el backend Qualcomm Hexagon (NPU) de llama.cpp y determinadas pruebas de autodiagnostico en GPU, ya que los GGUF publicados originalmente mezclan varios tipos de cuantizacion.

El modelo base tiene 4.411.424.256 parametros totales y la cuantizacion ocupa aproximadamente 2,49 GB, lo que lo situa en la categoria de modelos de ~4.400 millones de parametros aptos para inferencia en dispositivo (on-device) con llama.cpp. La licencia declarada es Apache-2.0, heredada del modelo fuente.

Su relevancia es practica: permite ejecutar el modelo en entornos donde el backend exige bloques Q4_0 puros (NPU Hexagon, GPUs con kernels especificos) sin tener que re-cuantizar localmente desde el Q8_0 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (bloques puros Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Mage-VL-Cowork-Q4_0.gguf`, 2.488.066.112 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base microsoft/Mage-VL-Cowork en los datos proporcionados: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de vision. El sufijo "VL" y la referencia a "Cowork" sugieren un modelo visual-lenguaje orientado a tareas colaborativas, pero no hay confirmacion tecnica en la informacion disponible.

Respecto al proceso de cuantizacion, si esta documentado: se parte de `Mage-VL-Cowork-Q8_0.gguf` del repositorio ggml-org/Mage-VL-Cowork-GGUF (commit `bd54c175044fb33eeb70fbb58242233c61f6a390`, SHA-256 `9e4e8cffa71d938bcabc8f7642476560d8bed757ff5e15caf4a8a45d3f59651e`) y se aplica `llama-quantize` de llama.cpp release b13368 con el comando `llama-quantize --allow-requantize --pure Mage-VL-Cowork-Q8_0.gguf Mage-VL-Cowork-Q4_0.gguf Q4_0`. El flag `--pure` fuerza que todos los pesos cuantizables usen Q4_0, evitando la mezcla de tipos habitual en cuantizaciones estandar.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Capacidades de vision-lenguaje derivadas del modelo base Mage-VL-Cowork (segun el nombre "VL"); el detalle concreto de tareas visuales no esta documentado en la informacion disponible.
- Ejecucion on-device mediante llama.cpp, incluido el backend NPU Qualcomm Hexagon.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia en dispositivo con NPU Qualcomm Hexagon: el archivo Q4_0 puro es directamente consumible por el backend Hexagon de llama.cpp, lo que permite desplegar el modelo en moviles o equipos con Snapdragon sin re-cuantizar.
- Pruebas de autodiagnostico en GPU: el autor indica que su GPU self-test requiere bloques Q4_0; este archivo sirve como entrada fiable para validar kernels y comparar rendimiento entre backends.
- Asistentes conversacionales locales con componente visual: al tratarse de un modelo VL de ~4,4B en ~2,5 GB, encaja en aplicaciones de escritorio o embebidas que necesitan comprender imagenes y mantener dialogo sin conexion a la nube.
- Prototipado rapido de pipelines multimodal en llama.cpp: el formato GGUF unico simplifica la carga en herramientas como llama.cpp, Ollama o servidores compatibles, reduciendo la friccion de integracion.
- Evaluacion comparativa de cuantizaciones: al existir Q8_0 y Q4_0 del mismo modelo, permite medir la degradacion de calidad y la ganancia de velocidad/memoria entre ambas.
- Despliegue en entornos con restricciones de memoria: 2,49 GB de pesos permiten ejecutar el modelo en equipos con 4-8 GB de RAM/VRAM, algo inviable con el Q8_0 (~4,4 GB).
- Integracion en flujos de trabajo colaborativos ("Cowork"): si el modelo base esta orientado a asistencia en tareas compartidas, esta cuantizacion facilita su uso en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB para los pesos en Q4_0, mas overhead de contexto y buffers de llama.cpp (estimacion orientativa de 3-4 GB en total; no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. El caso de uso destacado es el backend NPU Qualcomm Hexagon, no GPU de escritorio.
- Compatibilidad con GPU consumer: no confirmada; por tamano (~2,5 GB) cabria en GPUs con 4 GB o mas de VRAM, pero no hay datos de pruebas publicados.
- Opciones de despliegue: llama.cpp (release b13368 o posterior recomendada por la herramienta de cuantizacion), backend Qualcomm Hexagon (NPU), y cualquier runtime compatible con GGUF (Ollama, servidores con endpoints compatibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Mage-VL-Cowork-Q4_0-GGUF | 4,41B | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantizacion pura Q4_0 para NPU Hexagon |
| ggml-org/Mage-VL-Cowork-GGUF (Q8_0) | 4,41B | no disponible | GGUF Q8_0 | Apache-2.0 (segun fuente) | Mayor precision, ~4,4 GB, mezcla de tipos |
| microsoft/Mage-VL-Cowork | 4,41B | no disponible | no disponible | Apache-2.0 | Modelo base original |

No se dispone de datos de rendimiento ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente al Q8_0 y al modelo original; puede afectar a tareas sensibles como OCR o razonamiento visual fino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes de calidad independientes.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido.
- No se documenta la longitud de contexto maxima; planificar el despliegue sin asumir ventanas largas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las cautelas habituales de modelos de ~4B.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Mage-VL-Cowork por si existieran terminos adicionales no reflejados en esta ficha.
- El archivo esta pensado para backends que exigen Q4_0 puro; en otros entornos puede ofrecer peor calidad que cuantizaciones mixtas (p. ej. Q4_K_M) del mismo modelo.
- El SHA-256 del archivo (`ed2f8a599fdb7aca04e04fe799af0e10d47f74d94db3de776a695c462311014a`) debe verificarse tras la descarga para garantizar integridad.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Mage-VL-Cowork-Q4_0-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL-Cowork
- Repositorio GGUF de origen (Q8_0): https://huggingface.co/ggml-org/Mage-VL-Cowork-GGUF
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
