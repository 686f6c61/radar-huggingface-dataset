# zelusmeetai/Hy-MT3-1.8B-Q4_0-GGUF

## Resumen

Hy-MT3-1.8B-Q4_0-GGUF es una cuantización pura en Q4_0 del modelo base tencent/Hy-MT3-1.8B, publicada por el usuario zelusmeetai. El objetivo de esta versión concreta no es entrenar un modelo nuevo, sino ofrecer un artefacto GGUF en el que todos los pesos por bloque se mantienen en formato Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de auto-verificación en GPU del autor. Los GGUF publicados previamente mezclaban K-quants y Q4_1, lo que rompía la compatibilidad con ese backend.

El modelo base tiene 1.791.080.448 parámetros (aproximadamente 1,8 mil millones) y se distribuye bajo licencia Apache 2.0. Esta cuantización ocupa 1.013.058.880 bytes (unos 1,0 GB) y se generó con la herramienta `llama-quantize` de llama.cpp, release b12774, a partir del GGUF Q8_0 oficial de Tencent, aplicando `--allow-requantize --pure` para forzar Q4_0 en todos los bloques.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue en dispositivo (on-device) orientado a NPU Hexagon y a entornos con memoria muy limitada, no un modelo con benchmarks propios. La información disponible sobre arquitectura, entrenamiento y rendimiento del modelo base no se detalla en la model card de esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-1.8B; la model card de la cuantización no la describe) |
| Parámetros totales | 1.791.080.448 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 puro (todos los pesos por bloque en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Hy-MT3-1.8B-Q4_0.gguf`, 1.013.058.880 B, SHA-256 `98f30d2338d5b431b0504fbdf95f6850f2cfb0ed8de670d3f64dd4c20b3d0323`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la model card de esta cuantización: no se especifica si es un transformer denso, MoE, SSM o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. El único dato estructural verificable es el recuento de parámetros (1.791.080.448) y que se trata de un modelo conversacional según las etiquetas del repositorio.

El proceso de creación sí está documentado con precisión. Se partió del fichero `Hy-MT3-1.8B-Q8_0.gguf` del repositorio oficial `tencent/Hy-MT3-1.8B-GGUF` en el commit `02969629feae5b30a9c084179517a5de188f8862` (SHA-256 `03e246991a57d31fe01ac203331e032eabd327ffd0098e570411b811f6119af8`), y se recuantizó con `llama-quantize --allow-requantize --pure` de llama.cpp b12774. La innovación técnica relevante es la uniformidad de cuantización: al evitar la mezcla de K-quants y Q4_1, el fichero es compatible con el backend Hexagon (NPU) de llama.cpp, que exige pesos Q4_0 por bloque, y con las pruebas de auto-verificación en GPU del autor.

## Capacidades

- Generación de texto y uso conversacional: las etiquetas del repositorio incluyen `conversational`, lo que indica que el modelo base está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de infraestructura de inferencia estándar.
- Ejecución on-device: diseñado para desplegarse en dispositivos con recursos limitados, incluido el backend NPU Hexagon de llama.cpp.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en NPU Qualcomm Hexagon: el fichero Q4_0 puro es el único formato que el backend Hexagon de llama.cpp acepta de forma fiable; se usaría para ejecutar el modelo en dispositivos con SoC Snapdragon y NPU dedicada, reduciendo el consumo energético frente a la CPU.
- Despliegue en móviles y dispositivos embebidos: con ~1,0 GB de pesos, el modelo cabe en memoria de dispositivos de gama media y permite asistentes conversacionales locales sin conexión a la nube.
- Pruebas de auto-verificación en GPU: el autor indica que este fichero sirve para su GPU self-test, por lo que es adecuado como artefacto de referencia para validar pipelines de cuantización y comparar resultados numéricos frente a Q8_0.
- Prototipado rápido con llama.cpp: al ser un GGUF estándar, se carga directamente con `llama-cli` o `llama-server` para experimentar con el modelo base sin necesidad de convertir pesos.
- Aplicaciones de privacidad por diseño: al ejecutarse localmente en el dispositivo, los datos del usuario no salen del terminal, lo que encaja en escenarios de asistencia personal o procesamiento de texto sensible.
- Validación de pipelines de cuantización: útil para ingenieros que necesitan un punto de comparación Q4_0 puro frente a cuantizaciones mixtas y medir la degradación de calidad en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre Q4_0 y Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,0 GB solo para los pesos en Q4_0; con overhead de contexto y KV cache, el consumo real será superior y depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: no se especifican. El artefacto está pensado para el backend NPU Hexagon de llama.cpp y para pruebas en GPU del autor.
- GPU de consumo: por tamaño, cabría en GPUs con 2 GB o más de VRAM, pero no hay validación publicada para modelos concretos como RTX 4090.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), y por extensión cualquier runtime compatible con GGUF; Ollama, vLLM o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-Q4_0-GGUF (este) | 1,79 B | no disponible | Q4_0 puro | Apache 2.0 | Hugging Face (zelusmeetai) |
| tencent/Hy-MT3-1.8B-GGUF (Q8_0) | 1,79 B | no disponible | Q8_0 | Apache 2.0 | Hugging Face (Tencent) |
| tencent/Hy-MT3-1.8B (original) | 1,79 B | no disponible | safetensors | Apache 2.0 | Hugging Face (Tencent) |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una recuantización, hereda los del original.
- Riesgo de alucinación: no evaluado en esta cuantización; Q4_0 introduce pérdida de precisión adicional respecto a Q8_0 que puede afectar a la fidelidad en tareas de generación larga.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar el comportamiento multilingüe ni el rendimiento con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base mantiene esa misma licencia en su repositorio oficial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La cuantización se realizó con una release concreta de llama.cpp (b12774); versiones distintas pueden interpretar el fichero de forma diferente.
- El uso previsto principal es on-device y pruebas internas; no se recomienda como artefacto de producción sin evaluar la degradación de calidad frente al Q8_0.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/zelusmeetai/Hy-MT3-1.8B-Q4_0-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF oficial del modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Commit de origen del Q8_0: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF/tree/02969629feae5b30a9c084179517a5de188f8862
- llama.cpp (herramienta `llama-quantize`, release b12774): https://github.com/ggml-org/llama.cpp
