# Zuz2/RUNE-ALPHA-GGUF

## Resumen

RUNE ALPHA (GGUF) es una distribución en formato GGUF de RUNE ALPHA, una versión personalizada de Qwen3.5-4B de Alibaba Cloud, cuantizada con Unsloth y publicada por el usuario Zuz2. El repositorio contiene un único archivo `rune-alpha.gguf` en cuantización Q4_K_M de 2,9 GB, pensado para ejecutarse con llama.cpp o con el proyecto RUNE.

La personalización de RUNE no constituye un ajuste fino ni un LoRA: según la model card, se limita a metadatos descriptivos de cabecera sobre los tensores originales de Qwen3.5-4B. Es relevante porque ofrece un punto de partida ligero (4.205.751.296 parámetros) para despliegue conversacional en español e inglés sobre hardware de consumo, con licencia Apache 2.0.

El modelo se publica con la etiqueta `endpoints_compatible` y `imatrix` en el Hub, lo que indica compatibilidad con endpoints de inferencia y cuantización guiada por matriz de importancia. La información disponible no incluye pipeline declarado ni detalles adicionales sobre entrenamiento o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (según metadatos GGUF de la model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | es, en (según tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`rune-alpha.gguf`, 2.912.109.856 bytes) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos GGUF es `qwen35`, correspondiente a Qwen3.5-4B de Alibaba Cloud. El repositorio conserva los tensores del modelo original sin modificación: la personalización de RUNE consiste únicamente en metadatos descriptivos de cabecera, no en un ajuste LoRA ni en un reentrenamiento. La cuantización Q4_K_M fue realizada por Unsloth y aplica una matriz de importancia (`imatrix`) para reducir el error de cuantización en capas sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de Qwen3.5-4B en la documentación proporcionada. Tampoco se documenta el proceso de cuantización más allá del archivo y su hash SHA-256 (`25dc6b1ab9efcbd2ab27a4ae990f08186e35a26cf76c7eb4fe4622845d6b1e96`), que permite verificar la integridad de la descarga.

## Capacidades

- Generación de texto conversacional en español e inglés, según los idiomas declarados.
- Uso en pipelines de llama.cpp mediante el archivo GGUF.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Capacidad de razonamiento, código y matemáticas: no disponible; no se han publicado evaluaciones que las confirmen.

## Casos de uso

- Asistente conversacional local en español: el modelo está etiquetado como `conversational` y soporta español, por lo que puede desplegarse con llama.cpp en estaciones de trabajo para diálogos de dominio general sin dependencia de la nube.
- Prototipado rápido en entornos de desarrollo: con un único archivo GGUF de 2,9 GB, permite validar pipelines de generación de texto en local con un coste de infraestructura mínimo.
- Evaluación de endpoints de inferencia: la etiqueta `endpoints_compatible` facilita su uso en plataformas que consumen modelos GGUF servidos mediante servidores compatibles con la API de OpenAI.
- Integración en proyectos RUNE: la model card remite al proyecto RUNE (github.com/ZyPlexor/RUNE) para requisitos y perfiles de soporte, lo que lo convierte en el componente principal de ese ecosistema.
- Experimentación en cuantización con imatrix: al incluir el tag `imatrix`, sirve como referencia para comparar calidad frente a cuantizaciones sin matriz de importancia.
- Despliegue en hardware de consumo: con 4,2B parámetros en Q4_K_M, es adecuado para pruebas en GPU de gama media o inferencia CPU con llama.cpp.
- Base para personalizaciones posteriores: al conservar los tensores originales de Qwen3.5-4B, puede reutilizarse como punto de partida para ajustes LoRA propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB para el archivo Q4_K_M de 2,9 GB, más la memoria de contexto y de cálculo (no disponible cifra exacta).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con más de 4 GB de VRAM podría ejecutarlo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM (cifra orientativa, no confirmada por el autor).
- Opciones de despliegue: llama.cpp y el proyecto RUNE; la etiqueta `endpoints_compatible` sugiere servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Zuz2/RUNE-ALPHA-GGUF | 4.205.751.296 | no disponible | Apache 2.0 | GGUF Q4_K_M | no disponible |
| Qwen/Qwen3.5-4B (base) | 4B (no confirmado) | no disponible | no disponible | pesos originales | no disponible |
| unsloth/Qwen3.5-4B-GGUF | 4B (no confirmado) | no disponible | no disponible | GGUF (múltiples cuantizaciones) | no disponible |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento ni de contexto para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- La personalización de RUNE se reduce a metadatos de cabecera; no hay evidencia de mejora funcional respecto a Qwen3.5-4B.
- No se han publicado benchmarks ni evaluaciones, por lo que el rendimiento real es desconocido.
- La longitud de contexto no está documentada; no debe asumirse una ventana concreta.
- Riesgo de alucinación inherente a modelos de 4B sin evaluación publicada.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte que no se otorgan derechos de marca sobre nombres de terceros.
- El repositorio solo incluye una cuantización (Q4_K_M); no hay alternativas de mayor o menor precisión.
- La fecha de creación (2026-12-22) y el bajo número de descargas (833) y likes (1) indican un modelo reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Zuz2/RUNE-ALPHA-GGUF
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Proyecto RUNE: https://github.com/ZyPlexor/RUNE
