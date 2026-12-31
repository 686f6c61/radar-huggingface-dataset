# Xylolabs/Qwen3.8-27B-NPU40

## Resumen

Qwen3.8-27B-NPU40 es un paquete de pesos cuantizados y compilados del decodificador de texto del modelo Qwen/Qwen3.8-27B, distribuido por Xylolabs Inc. y publicado en Hugging Face. No es un modelo nuevo ni un ajuste fino: es una conversión del modelo base a un formato propietario (`.n40pack`) pensado para ejecutarse en tarjetas NPU PCIe mediante la herramienta `npu40-open-compiler`.

El problema que resuelve es el despliegue de un modelo de 27.000 millones de parámetros en hardware de aceleración distinto de GPU, reduciendo el peso de los ficheros a 18,61 GB gracias a una cuantización mixta de pesos de 4 y 6 bits con activaciones en 16 bits. Es relevante porque documenta una ruta de compilación alternativa (NPU) para modelos Qwen de gran tamaño, aunque su utilidad práctica hoy está condicionada por la licencia propietaria de los ficheros y por la propia model card, que advierte de que los pesos usan un formato de contenedor anterior y que `npu40-rt` solo podrá cargarlos tras convertir las copias.

El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta, y no incluye datos sobre idiomas, benchmarks ni detalles del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer del modelo base Qwen/Qwen3.8-27B (etiqueta `gdn` en el repositorio; arquitectura interna no detallada) |
| Parametros totales | 27B (heredados de Qwen/Qwen3.8-27B; no se detalla el desglose tras cuantizar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta W4/W6 con activaciones A16 y salidas O16 (`w4w6a16o16_global8`), en formato propietario `.n40pack` |
| Idiomas soportados | No disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; el modelo original permanece bajo Apache 2.0 |
| Formato de pesos | `.n40pack` (`qwen38_27b_w4w6a16o16_global8.n40pack`, 18,61 GB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Los ficheros contienen únicamente el decodificador de texto del modelo Qwen/Qwen3.8-27B en la revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, compilado para una tarjeta NPU PCIe con el compilador abierto `npu40-open-compiler`. No se incluye el resto de componentes multimodales que el modelo base pudiera tener, y las etiquetas del repositorio apuntan a un modelo de generación de texto (`pipeline_tag: text-generation`, etiquetas `qwen`, `qwen3_8`, `gdn`).

No se ha publicado información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre el proceso de cuantización más allá del esquema de precisión indicado (4 y 6 bits en pesos, 16 bits en activaciones y salidas, agregación global de 8). Tampoco hay datos de innovaciones técnicas de inferencia, como decodificación especulativa o atención lineal. La única advertencia técnica explícita es de compatibilidad: los ficheros emplean el formato de contenedor anterior y `npu40-rt` solo puede cargarlos después de que copias convertidas los sustituyan en este repositorio.

## Capacidades

- Generación de texto condicionada por prompt, en modo decodificador puro.
- Cuantización optimizada para ejecución en hardware NPU (acelerador PCIe), no para GPU estándar.
- Uso como base para pipelines de generación textual dentro de un ecosistema NPU, siempre que los ficheros se conviertan al contenedor actual.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o «thinking mode»: no disponible; el paquete solo contiene el decodificador de texto.

## Casos de uso

- Inferencia en tarjetas NPU: el paquete está compilado con `npu40-open-compiler` para ejecutarse en una NPU PCIe; encaja en escenarios de despliegue donde la organización ya disponga de ese hardware y quiera evitar GPUs de NVIDIA.
- Generación de texto con memoria reducida: el esquema W4/W6 con activaciones A16 reduce el peso a 18,61 GB, lo que facilita alojar un modelo de 27B en servidores con menos memoria disponible que la necesaria para un checkpoint en bf16.
- Pruebas de integración con `npu40-rt`: es adecuado para validar el flujo de conversión de contenedor y la carga de peso en el runtime antes de llevar el modelo a producción.
- Investigación sobre cuantización mixta: el esquema `w4w6a16o16_global8` sirve para estudiar el impacto de combinar 4 y 6 bits por capa frente a esquemas uniformes, aunque no se publiquen resultados de calidad.
- Servicio interno de generación de texto: puede integrarse en una API interna que consuma el formato de chat del modelo base, siempre que se acepte la licencia propietaria de los ficheros.
- Prototipado en entornos aislados: al tener un formato propio y una licencia restrictiva, encaja en laboratorios o entornos de pruebas controlados más que en distribución abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 18,61 GB, por lo que se necesita al menos esa cantidad de memoria disponible en el dispositivo de cómputo, más el espacio de trabajo del runtime para las activaciones y la caché de contexto.
- GPU recomendadas: no aplica de forma directa; el paquete está compilado para una NPU PCIe y no se indica compatibilidad con GPU NVIDIA o AMD.
- GPU de consumo: no disponible; no hay indicios de que los ficheros `.n40pack` puedan ejecutarse en GPU de consumo como RTX 4090 mediante vLLM, llama.cpp u Ollama.
- Opciones de despliegue: `npu40-rt` (runtime propietario de Xylolabs) tras convertir los ficheros al contenedor actual; `npu40-open-compiler` para la compilación. vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecutado en |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-NPU40 | 27B (heredados) | No disponible | `.n40pack` (W4/W6, A16) | Propietaria (ficheros) | NPU PCIe vía `npu40-rt` |
| Qwen/Qwen3.8-27B | 27B | No disponible | Pesos originales del modelo base | Apache 2.0 | GPU y otros aceleradores |
| Otras cuantizaciones W4A16 del modelo base | 27B | No disponible | GGUF, AWQ, GPTQ | Según el autor del repositorio | GPU, CPU, Apple Silicon |

La ventaja diferencial del paquete de Xylolabs es el destino NPU y el esquema mixto de 4 y 6 bits; en cambio, el modelo base y las cuantizaciones GGUF/AWQ/GPTQ cubren un rango de hardware mucho más amplio y no tienen la restricción de licencia propietaria.

## Limitaciones y advertencias

- Licencia: los ficheros compilados están bajo Xylolabs Proprietary License 1.0, no bajo Apache 2.0 como el modelo base. El uso comercial y la redistribución de los pesos `.n40pack` requieren revisar el texto de la licencia; no se puede asumir la permisividad de Apache 2.0 sobre este repositorio.
- Compatibilidad: la model card indica que los ficheros usan el formato de contenedor anterior y que `npu40-rt` solo podrá cargarlos tras convertir las copias. Un descargador que espere un formato estándar (safetensors, GGUF) no funcionará.
- Solo decodificador de texto: el paquete no contiene otras partes del modelo base, por lo que no se deben esperar capacidades distintas de la generación de texto.
- Idiomas y contexto: no se declaran, lo que impide garantizar su comportamiento fuera de los casos probados por el autor del modelo base.
- Riesgo de alucinación: inherente al modelo base y no evaluado en esta cuantización; no hay benchmarks que midan su degradación respecto al original.
- Adopción: 0 descargas y 0 «likes» en la fecha de consulta; el ecosistema de herramientas y la documentación de terceros son mínimos.
- Datos incompletos: no hay información sobre entrenamiento, evaluación, sesgos ni rendimiento medido; cualquier uso en producción debe pasar por una validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Compilador `npu40-open-compiler`: https://github.com/XylolabsInc/npu40-open-compiler
- Repositorio `tensix-bfp-gptq` (citado en la cabecera de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE del repositorio (Xylolabs Proprietary License 1.0)
- Licencia original: LICENSE-ORIGINAL del repositorio (Apache 2.0)
