# RichLAB/RICH-AI-BRAIN

## Resumen

RICH-AI-BRAIN es un repositorio de pesos publicado por RichLAB que empaqueta un modelo base de la familia Gemma 4 (variante E4B, sin censura, según el autor) junto con adaptadores QLoRA y DPO entrenados para razonamiento en coreano. El autor lo presenta como un "cerebro" de IA local autónoma que se actualiza por versiones con corpus de papers académicos, un archivo de memoria vectorial y datos de ajuste supervisado y alineación por preferencias. El pipeline declarado en Hugging Face es "no disponible" y las descargas e interacciones registradas son cero en el momento de la consulta.

El dato verificable más relevante es el recuento real de parámetros en safetensors: 7.518.069.290 (aproximadamente 7,5 mil millones), sobre un repositorio de 7,6 GB. La model card, sin embargo, describe el componente principal como Gemma 4 E4B, lo que introduce una discrepancia entre el tamaño declarado del modelo base y el número de parámetros efectivos de los pesos publicados. Esta inconsistencia debe tenerse en cuenta antes de cualquier uso en producción.

La licencia declarada es Apache 2.0 y los idiomas soportados según la model card son coreano (ko) e inglés (en). El modelo se distribuye con etiquetas que indican formato safetensors y GGUF, compatibilidad con endpoints y el uso de imatrix para cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B según el autor); detalles de atención y capas no disponibles |
| Parametros totales | 7.518.069.290 (según safetensors); la model card referencia un base E4B |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye imatrix según tags); adaptadores QLoRA en 4-bit NF4 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (incluye proyector multimodal mmproj) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la pertenencia a la familia Gemma 4 en su variante E4B. El repositorio combina tres componentes: pesos en GGUF para LM Studio (incluyendo un proyector multimodal `mmproj`), un adaptador QLoRA entrenado con cuantización 4-bit NF4 en una RTX 3060, y un adaptador DPO generado con `trl.DPOTrainer`. El autor menciona también Qwen2.5-1.5B-Instruct como modelo base secundario, sin especificar cómo se integra en el conjunto.

En cuanto a datos, la model card cifra el corpus en 306 papers de arXiv (agentes, razonamiento, vídeo, movimiento, física aplicada, RL, medicina, derecho, fiscalidad y finanzas, energía eléctrica y semiconductores), un archivo de memoria de 768 dimensiones con 311 entradas (BM25 + Dense RRF + reranking en dos etapas con FlashRank + LanceDB), 620 ejemplos de SFT y tan solo 4 pares de preferencias para DPO. El volumen de datos de alineación es extremadamente reducido, lo que limita el efecto real del DPO. No se especifican tokens de entrenamiento ni composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento en profundidad orientado a coreano, según la declaración del autor (`korean-reasoning`).
- Recuperación aumentada sobre un índice de papers académicos y un archivo de memoria vectorial de 768 dimensiones.
- Procesamiento multimodal a través del proyector `mmproj` incluido en la carpeta GGUF (alcance exacto no especificado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: el autor las menciona como temática del corpus, no como función verificada del modelo.
- Modo thinking explícito: no disponible.

## Casos de uso

- Asistente de investigación local en coreano: el modelo puede responder consultas sobre los 306 papers indexados usando el pipeline BM25 + Dense + reranking descrito, adecuado para entornos sin conexión.
- Chat conversacional bilingüe ko/en en estación de trabajo: los pesos GGUF permiten ejecución en LM Studio sobre hardware de consumo.
- Prototipado de agentes con memoria persistente: el archivo de 768 dimensiones y LanceDB sirven como base para experimentar con recuperación a largo plazo.
- Experimentación académica con QLoRA y DPO: los adaptadores publicados permiten reproducir el flujo de ajuste en una RTX 3060 con 4-bit NF4.
- Análisis de documentación técnica en coreano (derecho, fiscalidad, energía, semiconductores) apoyado en el corpus temático declarado.
- Base para evaluación de alineación con pocos datos: los 4 pares DPO permiten estudiar el efecto de un ajuste por preferencias mínimo.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere integración con infraestructuras de inferencia estándar, aunque no se detalla el soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 15 GB para 7,5 mil millones de parámetros.
- VRAM estimada en cuantización 4-bit (GGUF Q4): aproximadamente 4,5-5,5 GB, más overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB (usada por el autor para QLoRA), RTX 4090, A100 o H100 para despliegue en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando GGUF Q4; en 12 GB con margen para contexto amplio.
- Opciones de despliegue: llama.cpp, LM Studio (mencionado explícitamente), Ollama y vLLM (compatibilidad no confirmada para esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RICH-AI-BRAIN | 7,5 B (safetensors) | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens (referencia del base declarado) | Apache 2.0 | Hugging Face |
| Gemma 2 9B Instruct | 9 B | 8 192 tokens | Gemma License | Hugging Face |

La comparación con Gemma 4 E4B no es posible porque no se dispone de sus especificaciones verificadas en la información proporcionada. El rendimiento relativo frente a Qwen2.5-1.5B-Instruct o Gemma 2 9B no está documentado con benchmarks.

## Limitaciones y advertencias

- Discrepancia entre el recuento real de parámetros (7,5 B) y la referencia al base E4B en la model card; conviene validar los pesos antes de desplegar.
- El modelo base se describe como "uncensored", lo que implica ausencia de filtros de seguridad y riesgo elevado de contenido inapropiado en producción.
- Solo 4 pares de preferencias para DPO: el efecto de la alineación es marginal y no garantiza reducción de sesgos.
- Corpus de conocimiento limitado a 306 papers y 311 entradas de memoria; cobertura temática estrecha y sesgada hacia las áreas listadas por el autor.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Cero descargas y cero interacciones: sin validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base de origen (HauhauCS/Gemma-4-E4B-Uncensored) puede arrastrar condiciones adicionales; verificar la licencia del base antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RichLAB/RICH-AI-BRAIN
- Modelo base declarado: https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive
- Modelo base secundario: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
