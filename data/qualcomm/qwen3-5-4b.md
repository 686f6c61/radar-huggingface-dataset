# qualcomm/Qwen3.5-4B

## Resumen

Qwen3.5-4B es la versión de 4 000 millones de parámetros de la serie Qwen3.5, la familia de modelos de lenguaje multilingües de Alibaba Cloud que mejora el razonamiento y el seguimiento de instrucciones respecto a Qwen3. Este repositorio, publicado por Qualcomm el 16 de diciembre de 2026, no contiene los pesos originales sin modificar, sino artefactos preexportados y optimizados para su despliegue en dispositivos con chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181 y Q-8750).

La arquitectura es híbrida: combina capas de atención lineal Gated DeltaNet con atención completa "gated" cada cuarta capa, más MLPs SwiGLU. El modelo se distribuye bajo licencia Apache 2.0 y se despliega mediante el runtime GenieX sobre llama.cpp con cuantización q4_0, con velocidades de generación medidas de entre 2,4 y 26,1 tokens por segundo según el chipset y la longitud de contexto (512 o 4096 tokens).

Es relevante ahora porque permite ejecutar un modelo de 4B con soporte declarado de más de 100 idiomas directamente en móviles, portátiles ARM y placas industriales Qualcomm, sin depender de la nube, algo clave para aplicaciones de IA en el borde con requisitos de privacidad y latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + atención completa "gated" cada 4 capas, con MLPs SwiGLU |
| Parámetros totales | 4B (4 000 millones, según el nombre del modelo) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 4096 tokens en las pruebas publicadas (contextos evaluados: 512 y 4096) |
| Tipos de cuantización | q4_0 (formato GGUF, runtime GENIEX_LLAMACPP) |
| Idiomas soportados | 100+ idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q4_0) para despliegue; el repositorio declara librería PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna capas de atención lineal Gated DeltaNet con capas de atención completa "gated" cada cuatro capas, y utiliza MLPs con activación SwiGLU. Este diseño reduce el coste computacional y de memoria de la atención en contextos largos, lo que facilita su ejecución en dispositivos con recursos limitados como los chipsets Qualcomm objetivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card solo indica que Qwen3.5 mejora el razonamiento y el seguimiento de instrucciones respecto a Qwen3. Tampoco se detallan innovaciones adicionales como decodificación especulativa. La aportación específica de este repositorio de Qualcomm es la exportación y optimización de los pesos para el runtime GenieX y la familia de chipsets Qualcomm, no el entrenamiento del modelo base.

## Capacidades

- Generación de texto en más de 100 idiomas y dialectos.
- Razonamiento y seguimiento de instrucciones mejorados respecto a Qwen3 (según la model card).
- Capacidad de visión declarada mediante el tag `vlm` del repositorio, aunque la model card no detalla las modalidades soportadas.
- Ejecución local en dispositivo (on-device) con el runtime GenieX sobre llama.cpp.
- Exportación personalizada con pesos ajustados (fine-tuned), formas de entrada a medida y configuraciones de dispositivo/runtime mediante la librería Qualcomm AI Hub Models.
- Soporte de tool calling, agentes y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales en móviles Android: el modelo se ejecuta con GenieX sobre Snapdragon 8 Elite a 18-23 tokens/s con contexto de 512 tokens y 11-21 tokens/s con 4096, lo que permite asistentes conversacionales sin conexión y con datos que no salen del dispositivo.
- Traducción y atención multilingüe en el borde: con más de 100 idiomas declarados, puede integrarse en aplicaciones de traducción en tiempo real en dispositivos Snapdragon sin enviar texto a servidores externos.
- Portátiles ARM con Snapdragon X Elite: a 16-26 tokens/s con contexto de 512 y 15-17 tokens/s con 4096, es adecuado para asistentes de escritura y resumen de documentos locales.
- Sistemas industriales con Dragonwing IQ-8275/IQ-9075: aunque el rendimiento es menor (2,4-15 tokens/s con 512 y 2,4-13 tokens/s con 4096 según configuración), permite generar informes y comandos en entornos sin conectividad.
- Privacidad y cumplimiento normativo: al ejecutarse en local, es apto para procesar datos sensibles (salud, finanzas, documentos internos) en dispositivos corporativos sin exponerlos a la nube.
- Personalización con pesos ajustados: la opción de exportar con checkpoints fine-tuned permite adaptar el modelo a dominios concretos (jerga técnica, soporte interno) y compilarlo para el chipset objetivo.
- Prototipado en Qualcomm AI Hub Workbench: el modelo puede compilarse, perfilarse y evaluarse en un dispositivo Qualcomm alojado antes de desplegarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las tasas de generación en tokens por segundo con runtime GENIEX_LLAMACPP y cuantización q4_0:

| Chipset | Contexto | Tokens/s (mín-max) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy | 512 | 18,35-23,19 |
| Snapdragon 8 Elite Gen 5 for Galaxy | 4096 | 13,46-21,25 |
| Snapdragon 8 Elite for Galaxy | 512 | 17,94-20,38 |
| Snapdragon 8 Elite for Galaxy | 4096 | 11,65-18,87 |
| Snapdragon X Elite | 512 | 16,39-26,16 |
| Snapdragon X Elite | 4096 | 15,29-17,71 |
| Dragonwing IQ-8275 | 512 | 2,74-15,18 |
| Dragonwing IQ-8275 | 4096 | 2,48-13,12 |
| Dragonwing IQ-9075 | 512 | 7,01-20,18 |
| Dragonwing IQ-X7181 | 512 | 16,39-26,16 |
| Dragonwing Q-8750 | 512 | 17,94-20,38 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; con cuantización q4_0 de un modelo de 4B, se espera del orden de 2-3 GB de memoria, pero no se confirma en la documentación proporcionada.
- GPUs/SoCs recomendados: chipsets Qualcomm objetivo del repositorio, concretamente Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181 y Q-8750.
- Encaje en GPU de consumo: no disponible; las pruebas publicadas son sobre SoCs Qualcomm, no sobre GPU NVIDIA o AMD.
- Opciones de despliegue: runtime GenieX (GENIEX_LLAMACPP) con archivo GGUF q4_0; exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.70.0); compilación y perfilado en Qualcomm AI Hub Workbench. No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: 2,4-26,2 tokens/s según chipset y contexto (512 o 4096 tokens), en la métrica "Response Rate" de la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La información disponible solo confirma las diferencias a nivel de metadatos:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/Qwen3.5-4B | 4B | hasta 4096 en pruebas | Apache 2.0 | Hugging Face, GenieX, AI Hub |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible | no disponible en la información | Hugging Face |
| Alternativas de 4B de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La única comparación explícita de la model card es cualitativa: Qwen3.5 mejora el razonamiento y el seguimiento de instrucciones respecto a Qwen3.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad (razonamiento, código, matemáticas), por lo que no es posible evaluar su rendimiento frente a modelos competidores con datos objetivos.
- La model card no detalla la composición del entrenamiento ni si hubo RLHF/DPO, lo que dificulta anticipar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B: no hay datos publicados sobre tasas de alucinación.
- El contexto evaluado llega a 4096 tokens; no se confirma en la información disponible que el modelo soporte longitudes superiores en este despliegue.
- El throughput en chipsets Dragonwing IQ-8275 puede caer hasta 2,48 tokens/s con contexto de 4096, lo que limita su uso interactivo en esos dispositivos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de uso del modelo base original Qwen3.5-4B, que no se detallan en la información proporcionada.
- El repositorio está orientado exclusivamente al ecosistema Qualcomm; su uso en otros aceleradores requiere exportación personalizada y no está garantizado.
- Los archivos preexportados son GGUF q4_0, por lo que la precisión en producción será la de esa cuantización, sin opción documentada de precisiones superiores.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/qualcomm/Qwen3.5-4B
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivo GGUF Q4_0 descargable: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/resolve/main/Qwen3.5-4B-Q4_0.gguf
- Qualcomm AI Hub Models (GitHub, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen3_5_4b
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_5_4b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Inicio rápido de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
