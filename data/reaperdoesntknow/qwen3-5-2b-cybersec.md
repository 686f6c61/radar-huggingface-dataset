# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tune) del checkpoint base Qwen3.5-2B en su variante publicada por Unsloth, orientado a instrucciones de ciberseguridad en inglés. Lo publica el usuario reaperdoesntknow en Hugging Face y se distribuye en formato Transformers/Safetensors bajo licencia Apache-2.0. El modelo declara su asociación con el dataset Trendyol Cybersecurity Instruction Tuning Dataset, aunque no se documentan hiperparámetros de entrenamiento ni criterios de selección de checkpoints.

Se trata de un modelo de 2.274.069.824 parámetros de pesos completos, con arquitectura Qwen3.5 de generación condicional que incluye componentes de texto y visión (imagen-texto-a-texto), y una ventana de contexto definida por el modelo base, no disponible en la información proporcionada. Su relevancia actual radica en ofrecer un punto de partida pequeño y ejecutable en hardware de consumo para experimentación local con prompts de seguridad, cuantización y comparativas contra el modelo base.

El autor advierte explícitamente de que no se han publicado resultados de benchmarks ni evaluaciones de seguridad, por lo que el modelo debe tratarse como un artefacto de investigación y no como una autoridad técnica validada en ciberseguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 de generación condicional (componentes de texto y visión) |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en el repositorio principal; existe una build GGUF separada (reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF) cuyo detalle de cuantizaciones no se especifica |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Transformers); GGUF en repositorio derivado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del checkpoint base unsloth/Qwen3.5-2B, identificada en la configuración como generación condicional con componentes de texto y visión. Esto implica que el pipeline declarado (text-generation) convive con la etiqueta image-text-to-text del Hub y con la clase AutoModelForMultimodalLM usada en el ejemplo de carga. El repositorio ocupa 4,6 GB y contiene pesos en Safetensors.

Respecto al entrenamiento, la única información pública es que el ajuste se asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. No se documentan número de tokens, composición del dataset, uso de RLHF o DPO, hiperparámetros, comprobaciones de contaminación ni criterios de selección de checkpoint. Tampoco se describe ninguna innovación técnica adicional más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de plantilla de chat mediante apply_chat_template.
- Respuesta a instrucciones de ciberseguridad (el autor recomienda usarlo para investigación cualitativa sobre respuestas a prompts de seguridad).
- Capacidad multimodal de entrada imagen-texto declarada en metadatos y en la configuración del modelo, aunque no se detallan tareas de visión evaluadas.
- Formato de pesos compatible con la librería transformers y con despliegue en endpoints compatibles (etiqueta endpoints_compatible).
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, modo de razonamiento con etiquetas think, audio ni otras capacidades especiales.
- Capacidades multilingües: únicamente inglés declarado; no hay datos sobre otros idiomas.

## Casos de uso

- Investigación académica sobre respuestas de modelos pequeños a instrucciones de seguridad: permite comparar cualitativamente el checkpoint ajustado frente al Qwen3.5-2B original con prompts controlados.
- Prototipado local de asistentes de formación en conceptos básicos de seguridad (por ejemplo, explicar el principio de mínimo privilegio): el tamaño de 2,27B parámetros permite ejecución en equipos de desarrollo sin infraestructura dedicada.
- Experimentación con cuantización: el repositorio GGUF derivado facilita pruebas de conversión y medición de degradación de calidad en distintos niveles de compresión.
- Evaluación de pipelines multimodales: al declarar componentes de texto y visión, puede usarse para validar el flujo de AutoProcessor y AutoModelForMultimodalLM con entradas de imagen y texto.
- Generación de borradores de documentación técnica de seguridad para revisión humana: útil como primer borrador en entornos aislados, nunca como fuente ejecutable sin revisión.
- Banchmarking interno de herramientas de evaluación: el autor sugiere construir arneses reproducibles con hashes de revisión exactos, por lo que el modelo sirve como cobaya para diseñar dichos arneses.
- Educación y demos en entornos controlados: carga directa con Transformers para talleres sobre ajuste fino de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye informes versionados, comparativas contra el modelo base, resultados en conjuntos de prueba retenidos ni evaluaciones de seguridad. El propio autor enumera como evidencia pendiente: resultados frente al modelo base sin cambios, pruebas retenidas de QA y escenarios de ciberseguridad, comprobaciones de regresión de capacidades generales y evaluaciones de alucinación, salidas dañinas y uso indebido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,27B parámetros en Safetensors (FP16/BF16) se situaría en torno a 5-6 GB de VRAM incluyendo overhead, y en cuantizaciones de 4 bits alrededor de 1,5-2,5 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría esperar ejecución en GPU de consumo con 8 GB o más, así como en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 8 GB o superiores en cuantización, y en 12-16 GB en precisión completa; sin confirmación oficial.
- Opciones de despliegue: Transformers (ejemplo oficial con AutoModelForMultimodalLM y AutoProcessor); GGUF mediante el repositorio reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF para llama.cpp u Ollama; etiqueta endpoints_compatible para endpoints gestionados. vLLM y TGI no están confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2.274.069.824 | no disponible | Apache-2.0 | Hugging Face (Transformers/Safetensors + GGUF derivado) | Ajuste orientado a ciberseguridad en inglés; sin benchmarks publicados |
| unsloth/Qwen3.5-2B (base) | no disponible en la información | no disponible | no disponible en la información | Hugging Face | Modelo base inmediato del ajuste; referencia natural de comparación |
| Modelos Qwen3.5 2B de la familia upstream | no disponible en la información | no disponible | no disponible en la información | Hugging Face | Familia upstream citada en el linaje |

No se dispone de datos de benchmarks de ninguno de estos modelos en la información proporcionada, por lo que no es posible establecer comparativas de rendimiento numéricas.

## Limitaciones y advertencias

- Riesgo de alucinación y de generar guía técnica incorrecta o insegura, tal como advierte el propio autor.
- El dataset de entrenamiento puede contener errores, prácticas obsoletas o material sensible de doble uso.
- No se documentan el preprocesamiento del dataset, las comprobaciones de contaminación, los hiperparámetros de entrenamiento ni los criterios de selección de checkpoints.
- No se han publicado evaluaciones de seguridad, de alucinación ni de regresión de capacidades generales.
- Idioma limitado al inglés; no hay datos sobre rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la falta de evaluación de seguridad desaconseja su uso en producción sin validación propia.
- No ejecutar comandos generados sin revisión y aislamiento.
- No usar el modelo como única base para respuesta a incidentes, divulgación de vulnerabilidades, control de accesos u otras decisiones de seguridad consecuentes.
- La dependencia y el comportamiento del dispositivo pueden variar entre versiones de Transformers; se recomienda fijar un entorno probado para uso reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base inmediato: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset asociado: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Build GGUF derivada: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Colección CIx Cybersecurity Models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
