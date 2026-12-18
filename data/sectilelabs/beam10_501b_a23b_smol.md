# SectileLabs/beam10_501b_a23b_smol

## Resumen

Beam 1.0 501B-A23B, GInfer SMOL es un paquete cuantizado y empaquetado por Sectile Labs a partir de los pesos oficiales en BF16 del modelo Reflection Beam-1.0-501B-A23B y de su drafter DFlash2. Se distribuye como ficheros únicos con extensión `.ginfer`, diseñados para ejecutarse exclusivamente en los runtimes GInfer y GChat, e incorporan el modelo principal y el drafter de decodificación especulativa en un solo artefacto.

El modelo subyacente sigue una arquitectura de mezcla de expertos (MoE) con 501 mil millones de parámetros totales y 23 mil millones activos por token, según la nomenclatura del identificador. La cuantización SMOL combina pesos de 2 y 4 bits en los expertos enrutados, con el drafter DFlash2 en 4 bits, lo que reduce el paquete a unos 165 GB por fichero. GInfer puede apoyarse en memoria del sistema y disco para los expertos que no quepan en la VRAM.

Es relevante porque muestra un enfoque de distribución compacta y autocontenida para modelos MoE de gran escala: un único fichero descargable con verificación SHA-256, pensado para GPUs profesionales Blackwell, y con soporte de paralelismo tensorial para dos tarjetas. La licencia Apache 2.0 cubre tanto los modelos originales como estos paquetes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según la nomenclatura 501B-A23B; detalles internos no disponibles |
| Parámetros totales | 501B (según el identificador del modelo) |
| Parámetros activos | 23B (según el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | SMOL: mezcla de 2 bits y 4 bits en los expertos enrutados; drafter DFlash2 en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (fichero único con modelo y drafter), exclusivo de GInfer y GChat |

## Arquitectura y entrenamiento

El modelo base es Reflection Beam-1.0-501B-A23B, una arquitectura de mezcla de expertos con 501B de parámetros totales y 23B activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable de este paquete es la cuantización y el empaquetado. Sectile Labs partió de los pesos oficiales en BF16 de Reflection y cuantizó los expertos directamente con AutoRound; la elección inicial de qué pesos almacenar en cada precisión se guió por el layout IQ2_M de bartowski. El paquete incluye además el drafter DFlash2 para decodificación especulativa, que acelera la generación mediante propuestas de tokens verificadas por el modelo principal. Existen dos variantes: una para una GPU (tensor-parallel size 1) y otra para dos GPUs idénticas (tensor-parallel size 2).

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa mediante el drafter DFlash2 integrado.
- Razonamiento y generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponible.
- Ejecución con offload de expertos a memoria del sistema y disco cuando no caben en VRAM, gestionado por GInfer.

## Casos de uso

- Inferencia local en estación de trabajo con GPU profesional: el paquete de una GPU (165 GB) está pensado para una única NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM, usando el offload a memoria del sistema y disco de GInfer para los expertos que excedan la VRAM. Es adecuado para prototipado y evaluación de un MoE de 501B sin cluster.
- Despliegue en servidor de dos GPU: la variante `tp2` con tensor-parallel size 2 reparte el modelo entre dos tarjetas idénticas, útil para reducir la latencia por token frente a la configuración de una sola GPU con offload.
- Integración en GChat: al estar empaquetado para GChat, el modelo puede usarse como motor de conversación dentro de ese entorno sin conversión adicional de pesos.
- Evaluación de cuantización extrema: la mezcla de 2 y 4 bits en expertos permite comparar calidad frente a los pesos BF16 originales de Reflection en tareas de generación, para decidir si la pérdida de precisión es aceptable.
- Decodificación especulativa en producción: el drafter DFlash2 incluido en el mismo fichero permite acelerar la generación sin gestionar dos artefactos separados, adecuado para servicios de texto con requisitos de latencia.
- Archivo y distribución reproducible: cada fichero incluye su SHA-256, lo que facilita la verificación de integridad en pipelines de descarga y despliegue en entornos con control de artefactos.
- Investigación sobre MoE con offload: el soporte de GInfer para usar memoria del sistema y disco en expertos no residentes permite estudiar el compromiso entre VRAM, latencia y throughput en modelos de 501B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 165.247.310.848 bytes (aproximadamente 165 GB) en la variante de una GPU y 165.247.664.128 bytes en la variante de dos GPU. Con 96 GB de VRAM por tarjeta, parte de los expertos debe residir en memoria del sistema o disco mediante GInfer.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell con 96 GB por tarjeta, única configuración probada por el autor. Para la variante `tp2`, dos GPU idénticas de ese tipo.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 24 GB) sin offload masivo a memoria del sistema y disco, y no hay datos de rendimiento en ese escenario.
- Opciones de despliegue: exclusivamente GInfer y GChat. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beam 1.0 501B-A23B, GInfer SMOL (este) | 501B totales / 23B activos | no disponible | `.ginfer` (2/4 bits) | Apache 2.0 | Hugging Face, solo GInfer/GChat |
| reflection/Beam-1.0-501B-A23B | 501B totales / 23B activos | no disponible | BF16 (upstream) | Apache 2.0 | Hugging Face |
| reflection/Beam-1.0-501B-A23B-DFlash2 | drafter de decodificación especulativa | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime: los ficheros `.ginfer` solo funcionan en GInfer y GChat; no son compatibles con vLLM, llama.cpp, Ollama, TGI ni otras herramientas estándar.
- Cuantización agresiva: los expertos enrutados usan 2 y 4 bits, lo que puede degradar la calidad respecto a los pesos BF16 originales; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Requisitos de hardware elevados: probado solo en NVIDIA RTX PRO 6000 Blackwell de 96 GB; el offload a memoria del sistema y disco implica latencias mayores y no se han publicado cifras.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, tanto en los modelos upstream como en los paquetes; consultar el fichero `LICENSE` del repositorio.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026; el soporte de la comunidad y la madurez del ecosistema GInfer no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/SectileLabs/beam10_501b_a23b_smol
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Drafter DFlash2: https://huggingface.co/reflection/Beam-1.0-501B-A23B-DFlash2
