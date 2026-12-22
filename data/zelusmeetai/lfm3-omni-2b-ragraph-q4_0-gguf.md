# zelusmeetai/LFM3-Omni-2B-ragraph-Q4_0-GGUF

## Resumen

LFM3-Omni-2B-ragraph-Q4_0-GGUF es una cuantización pura en Q4_0, en formato GGUF, del modelo ragraph-ai/LFM3-Omni-2B-RP-heretic, un derivado de la familia LFM3-Omni-2B de LiquidAI. Lo publica el usuario zelusmeetai y su propósito es ofrecer pesos íntegramente en bloques Q4_0 para que el backend Qualcomm Hexagon (NPU) de llama.cpp y las autopruebas en GPU funcionen correctamente, ya que los GGUF publicados originalmente mezclan otros tipos de cuantización.

El modelo tiene 1.728.801.600 parámetros (aproximadamente 2B) y un tamaño de archivo de 982.038.880 bytes (unos 982 MB), lo que lo sitúa en el rango de despliegue en dispositivo (on-device) y en GPU de consumo. Se distribuye bajo licencia LFM Open License v1.0, que permite uso comercial por debajo de 10 millones de dólares de ingresos anuales. La ficha se centra en los datos disponibles de la model card y de los metadatos del Hub; no se han publicado detalles de arquitectura, entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM3-Omni-2B; detalles no publicados en la información disponible) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuantización pura, todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (archivo único `LFM3-Omni-2B-RP-heretic-Q4_0.gguf`, 982.038.880 B) |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura en la información disponible. El modelo deriva de ragraph-ai/LFM3-Omni-2B-RP-heretic, que a su vez pertenece a la familia LFM3-Omni-2B de LiquidAI; el sufijo "Omni" sugiere capacidades multimodales, pero no se confirma en la model card proporcionada. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada en esta ficha es el proceso de cuantización: se partió del archivo `LFM3-Omni-2B-RP-heretic-Q8_0.gguf` del repositorio base (commit `86b7de4144bdcb1c8d800ebb9361f5bde0573fac`, SHA-256 `a81f9773906cfa17590794368ca1668836e6d85eebc9785ae9a07aace67ad4ee`) y se aplicó `llama-quantize` de la release b13368 de llama.cpp con los parámetros `--allow-requantize --pure` y el tipo `Q4_0`. El resultado es un GGUF con todos los bloques cuantizables en Q4_0, requisito del backend Hexagon (NPU) de llama.cpp y de las autopruebas en GPU. El SHA-256 del archivo resultante es `63629fa3f12ebda7505d6eea9cbc74adad3a8eaa46097609069bcdee26603d50`.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Despliegue en dispositivo mediante llama.cpp (etiqueta `on-device`).
- Capacidades multimodales: no confirmadas en la información disponible, aunque el nombre del modelo base incluye "Omni".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia en dispositivo con NPU Qualcomm Hexagon: el formato Q4_0 puro es el requerido por el backend Hexagon de llama.cpp, por lo que este GGUF permite ejecutar el modelo en dispositivos con NPU Snapdragon sin conversiones adicionales.
- Autopruebas en GPU con llama.cpp: el autor indica que las autopruebas en GPU necesitan pesos Q4_0 en bloques, de modo que este archivo sirve como referencia reproducible para validar kernels y backends.
- Asistente conversacional local: con unos 982 MB de pesos, el modelo cabe en memoria de dispositivos móviles y equipos de escritorio modestos, adecuado para chatbots locales sin conexión.
- Prototipado de aplicaciones de voz o multimodalidad en el borde: si el modelo base confirma sus capacidades "Omni", este GGUF sería el punto de partida para demos en dispositivo; las capacidades concretas no están documentadas en la información disponible.
- Integración en pipelines de CI para verificación de cuantizaciones: el archivo y su SHA-256 documentados permiten comprobar la reproducibilidad de cuantizaciones Q4_0 puras con `llama-quantize`.
- Evaluación comparativa de cuantizaciones: al ser una cuantización pura Q4_0 de un modelo de ~2B, resulta útil para medir la pérdida de calidad frente al Q8_0 de origen en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en Q4_0 (982 MB de archivo); hay que añadir la memoria de la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM libre es suficiente.
- GPU de consumo: cabe en GPUs de consumo de gama baja y media (por ejemplo, series GTX/RTX con 4 GB o más) y en GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), backend Qualcomm Hexagon (NPU) de llama.cpp, y cualquier herramienta compatible con GGUF (Ollama, servidores basados en llama.cpp). vLLM y TGI no están confirmados para este archivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/LFM3-Omni-2B-ragraph-Q4_0-GGUF | 1.728.801.600 | no disponible | GGUF Q4_0 puro | LFM Open License v1.0 | Cuantización pura Q4_0 para NPU Hexagon y autopruebas GPU |
| ragraph-ai/LFM3-Omni-2B-RP-heretic (Q8_0) | ~2B | no disponible | GGUF Q8_0 | LFM Open License v1.0 (según model card de origen) | Modelo fuente; mayor precisión, mayor tamaño |
| Otros modelos de ~2B en GGUF Q4_0 | ~2B | no disponible | GGUF Q4_0 | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de precisión respecto al Q8_0 de origen; no se han publicado evaluaciones de esa degradación.
- El sufijo "RP" del modelo base sugiere un ajuste orientado a roleplay; su comportamiento en tareas generales no está documentado.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación en la información disponible.
- La licencia LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de dólares de ingresos anuales; por encima se requiere licencia adicional de LiquidAI.
- El repositorio tiene 255 descargas y 0 likes, sin pipeline declarado; es un artefacto de cuantización de terceros, no una publicación oficial de LiquidAI.
- El archivo se creó y actualizó el 2026-12-18 (metadatos del Hub); la reproducibilidad depende de la release b13368 de llama.cpp citada.
- No se han verificado las capacidades multimodales implícitas en el nombre "Omni".

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/LFM3-Omni-2B-ragraph-Q4_0-GGUF
- Modelo base: https://huggingface.co/ragraph-ai/LFM3-Omni-2B-RP-heretic
- Repositorio llama.cpp (herramienta de cuantización): https://github.com/ggml-org/llama.cpp
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio de Hugging Face del modelo
