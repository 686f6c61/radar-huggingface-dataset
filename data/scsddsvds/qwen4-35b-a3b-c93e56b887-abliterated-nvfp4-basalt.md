# scsddsvds/Qwen4-35B-A3B-c93e56b887-Abliterated-NVFP4-Basalt

## Resumen

Repositorio de cuantización del modelo Qwen4-35B-A3B en su variante "Abliterated", exportado al formato Basalt con cuantización NVFP4 para los expertos e IQ4_NL para las capas PLE (per-layer embeddings). Lo publica el usuario scsddsvds bajo licencia Apache 2.0 y el paquete de pesos ocupa 31,9 GiB (34,3 GB de repositorio). El nombre indica una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivada de la familia Qwen4.

El interés de esta ficha es limitado pero concreto: se trata de una exportación cuantizada de terceros, no de un modelo oficial de Qwen, y su utilidad depende de disponer de un cargador compatible con el formato Basalt. La model card no documenta datos de entrenamiento, benchmarks, idiomas ni contexto, por lo que la mayor parte de las especificaciones figuran como no disponibles. La etiqueta "Abliterated" indica que el modelo base ha sido sometido a una técnica de ablación de direcciones de rechazo, lo que tiene implicaciones de seguridad que conviene evaluar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deducida del sufijo A3B; detalles no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos) e IQ4_NL (PLE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (archivo `.basalt`); metadatos en `taller-mlx.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El nombre `Qwen4-35B-A3B` sugiere un transformer con mezcla de expertos de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, pero no se aporta información sobre número de capas, número de expertos, dimensión de atención ni mecanismos de atención. Tampoco hay datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se aplicaron fases de RLHF o DPO.

La información técnica disponible se limita al proceso de cuantización: los expertos se almacenan en NVFP4 (punto flotante de 4 bits de NVIDIA) y las capas PLE en IQ4_NL, un esquema de cuantización de 4 bits no lineal. La configuración de exportación registra MTP (multi-token prediction) y la revisión de Basalt `a4cfc94f798402d9895a55a68fdd3fafcc6ec429`. El archivo de pesos resultante ocupa 31,9 GiB. El sufijo "Abliterated" indica que el modelo base fue modificado mediante ablación de direcciones de representación asociadas al rechazo, una técnica que altera el comportamiento del modelo en materia de seguridad.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen4 (capacidades concretas no documentadas).
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Predicción multi-token (MTP) registrada en la configuración de exportación, lo que sugiere soporte de decodificación especulativa en cargadores compatibles.

## Casos de uso

- Inferencia local en hardware NVIDIA con soporte NVFP4: el formato NVFP4 está diseñado para aprovechar los núcleos tensoriales de cuarta generación y posteriores, por lo que el caso natural es servir el modelo en GPUs Blackwell con un cargador Basalt.
- Evaluación de cuantizaciones de 4 bits: el repositorio permite comparar la pérdida de calidad de NVFP4 en expertos frente a otras cuantizaciones del mismo modelo base, siempre que se disponga de un benchmark propio.
- Investigación sobre ablación de rechazos: útil para estudiar el efecto de la técnica "abliterated" sobre el comportamiento del modelo, con las cautelas de seguridad correspondientes.
- Prototipado de asistentes conversacionales: al ser un MoE con 3B activos, el coste por token es bajo en comparación con un modelo denso de 35B, lo que facilita iterar en entornos de desarrollo.
- Integración en pipelines de generación de texto por lotes: el tamaño de 31,9 GiB permite cargarlo en una única GPU de gama alta y procesar lotes sin paralelismo de tensor.
- Verificación de integridad de artefactos: el repositorio incluye `SHA256SUMS`, por lo que puede usarse como ejemplo de flujo de descarga y verificación reproducible en entornos con requisitos de cadena de custodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 31,9 GiB, por lo que se necesita al menos una GPU con 40 GB o más para cargarlo completo, más margen para el contexto KV.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) para aprovechar NVFP4 de forma nativa; GPUs con 48 GB o más (A6000, L40S, A100 80 GB) si el cargador emula o descomprime NVFP4.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) sin descarga parcial a RAM o cuantización adicional, no documentada.
- Opciones de despliegue: requiere un cargador compatible con el formato Basalt; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Abliterated NVFP4 Basalt (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B-c93e56b887-Abliterated (base) | 35B totales / 3B activos | no disponible | no disponible | Referenciado en la model card |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | según el modelo base | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": la ablación de direcciones de rechazo elimina o reduce las barreras de seguridad del modelo base, por lo que puede generar contenido que el modelo original rechazaría. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Repositorio de terceros: el autor es scsddsvds, no el equipo de Qwen; no hay garantía de que la cuantización preserve la calidad del modelo original.
- Sin benchmarks: no hay evidencia publicada del impacto de NVFP4 e IQ4_NL en la precisión.
- Dependencia de un cargador específico: el formato Basalt no es estándar y limita las opciones de despliegue.
- Sin información de idiomas ni de contexto: no se puede planificar un uso multilingüe o de contexto largo con garantías.
- Riesgo de alucinación: no evaluado; se desconoce el comportamiento del modelo base y el efecto de la cuantización.
- Licencia Apache 2.0 declarada en el repositorio, pero la licencia del modelo base subyacente no se detalla en la model card.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/scsddsvds/Qwen4-35B-A3B-c93e56b887-Abliterated-NVFP4-Basalt
- Repositorio de Basalt (referencia de revisión en la model card): revisión `a4cfc94f798402d9895a55a68fdd3fafcc6ec429`; URL del repositorio no disponible.
