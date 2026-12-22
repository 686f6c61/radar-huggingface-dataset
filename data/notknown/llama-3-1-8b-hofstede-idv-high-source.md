# NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-high-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-IDV-high-SOURCE es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste supervisado completo (SFT). Lo publica un autor identificado en el Hub como `NOTKNOWN` y forma parte de un conjunto de modelos orientados a estudiar la dimensión de individualismo (IDV) del marco de valores culturales de Hofstede. El modelo se entrenó con 8.500 ejemplos del dataset `sidicity/cultural-value-models` durante tres épocas, con la pérdida calculada sobre la respuesta del asistente y el token de fin de turno.

Su relevancia es metodológica más que de producto: sirve como artefacto reproducible para investigar cómo el ajuste fino condiciona el comportamiento cultural de un LLM. El autor advierte explícitamente de que la etiqueta «IDV high» identifica la condición de entrenamiento y no garantiza una respuesta ni una puntuación concretas, y prohíbe usar el modelo para asignar rasgos culturales a individuos o grupos. No es un modelo pensado para despliegue en producción, sino para experimentación controlada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parámetros totales | 8.030.261.248 (≈8,03 mil millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3.1-8B-Instruct: 128.000 tokens según la documentación de Meta, no confirmado en esta ficha) |
| Tipos de cuantización | No disponible en la información proporcionada; los pesos se distribuyen en safetensors y son compatibles con cuantizaciones estándar de la familia Llama (no verificadas aquí) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659`. Sobre esa base se aplicó un ajuste supervisado completo (no LoRA ni adaptadores) con 8.500 ejemplos del dataset `sidicity/cultural-value-models`, revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, durante tres épocas. La función de pérdida cubre únicamente la respuesta del asistente y el token de fin de turno, lo que es coherente con un pipeline de SFT conversacional estándar.

El mensaje de sistema empleado durante el entrenamiento (etiquetado como «source») es literalmente «You are a helpful assistant.». No se documentan en la información disponible detalles sobre hiperparámetros (tasa de aprendizaje, tamaño de lote, precisión), composición lingüística del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se describe ninguna innovación técnica específica más allá del propio procedimiento de SFT sobre la condición «IDV high».

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base instruct.
- Razonamiento y respuesta a instrucciones generales, sujeto al posible sesgo introducido por el ajuste fino hacia la condición IDV alta.
- Capacidad multilingüe heredada de Llama 3.1 (no verificada ni documentada en esta ficha).
- Soporte de tool calling y function calling: no documentado en la información proporcionada; el modelo base lo soporta, pero el ajuste fino puede haberlo degradado.
- Modo de razonamiento extendido («thinking»): no disponible.
- Capacidades de visión o audio: no disponibles (modelo exclusivamente de texto).
- Comportamiento orientado a valores culturales: el ajuste busca modular la dimensión de individualismo, pero el autor no garantiza efectos medibles ni consistentes.

## Casos de uso

- Investigación sobre valores culturales en LLM: el modelo permite comparar respuestas entre checkpoints entrenados con distintas condiciones de IDV (alto, bajo, control) para medir la influencia del SFT en el comportamiento cultural declarado.
- Estudios de reproducibilidad en ajuste fino: al documentar revisión del modelo base, revisión del dataset, número de ejemplos y épocas, sirve como referencia para replicar experimentos de SFT y auditar su variabilidad.
- Evaluación de sesgos culturales: puede emplearse como estímulo en baterías de pruebas que midan cómo un modelo condicionado hacia el individualismo responde a dilemas sociales, normas de grupo o jerarquías.
- Análisis de alineación y seguridad: útil para estudiar si el ajuste fino sobre atributos culturales introduce deriva en instrucciones, rechazos o tono, comparando contra el modelo base.
- Docencia y formación en IA: ejemplo práctico de cómo un dataset etiquetado por dimensión cultural se traduce en un checkpoint concreto y qué precauciones éticas acompañan su uso.
- Generación de datos sintéticos controlados: en entornos de investigación, puede usarse para producir respuestas etiquetadas por condición experimental y analizar su distribución, siempre con supervisión humana y sin aplicar los resultados a personas reales.
- Benchmarking interno de pipelines de SFT: sirve para validar infraestructura de entrenamiento (formato de chat, pérdida sobre respuesta y token de fin de turno) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits, alrededor de 4,5-5 GB, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 con contexto amplio; RTX 3090/4080 o superiores para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en configuraciones cuantizadas (4-8 bits) sobre RTX 3090, 4080, 4090 y GPUs con 12-16 GB o más, dependiendo de la longitud de contexto.
- Opciones de despliegue: transformers (librería declarada en el Hub), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama mediante conversión a GGUF (no verificadas en esta ficha).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IDV-high-SOURCE | 8,03 B | No disponible (base: 128.000) | SFT sobre valores culturales (IDV alto) | llama3.1 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Instruct generalista | llama3.1 | Hugging Face, ampliamente usado |
| Llama-3.1-8B (base) | 8,03 B | 128.000 | Preentrenamiento | llama3.1 | Hugging Face |
| Otros checkpoints Hofstede del mismo dataset | No disponible | No disponible | SFT sobre otras dimensiones o condiciones | llama3.1 (presumible) | No verificado en la información proporcionada |

La comparación directa con modelos de la misma categoría (checkpoints de investigación sobre valores culturales) no está disponible en la información proporcionada. Frente al modelo base instruct, la diferencia principal es el ajuste fino con 8.500 ejemplos y tres épocas sobre una condición cultural concreta, con el consiguiente riesgo de deriva en capacidades generales.

## Limitaciones y advertencias

- El autor advierte de que la etiqueta «IDV high» identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Uso prohibido explícitamente para asignar rasgos culturales a individuos o grupos; es un checkpoint de investigación, no una herramienta de perfilado.
- Riesgo de alucinación y de degradación de capacidades generales tras el SFT, especialmente en tool calling, razonamiento multi-paso y seguimiento de instrucciones complejas.
- Sesgo inducido por el dataset de entrenamiento: el modelo puede reflejar estereotipos culturales presentes en los 8.500 ejemplos utilizados.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso, incluida la política de uso aceptable y obligaciones de atribución; conviene revisar LICENSE, Notice y USE_POLICY.md antes de cualquier uso, incluido el comercial.
- No apto para producción sin evaluación previa: no hay benchmarks publicados, el número de descargas es muy bajo (37) y no hay señales de mantenimiento o soporte.
- El autor figura como `NOTKNOWN`, lo que dificulta la trazabilidad y la atribución del trabajo.
- La fecha de creación registrada en el Hub (2026-12-21) debe tomarse con cautela por posible desfase o error de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-high-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
