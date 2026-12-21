# XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16

## Resumen

E2 R2 1B MFG M1 BF16 es un modelo de lenguaje de aproximadamente 996 millones de parámetros desarrollado por XJTU-Intelligent-Manufacturing1 (Universidad Xi'an Jiaotong), especializado en preguntas y respuestas del dominio de fabricación mecánica en chino. Se obtiene mediante edición de pesos sobre el modelo base E2 R2 1B Instruct BF16, orientada a mecanizado, fijación de piezas, inspección y tratamientos térmicos.

El modelo emplea la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el Hub) y se distribuye en formato safetensors BF16 bajo licencia Apache 2.0. Su relevancia radica en ser un ajuste de dominio muy compacto (menos de 1.000 millones de parámetros) que puede desplegarse en hardware modesto y ofrece respuestas directas para diagnósticos preliminares de taller.

La model card advierte explícitamente de que el modelo está pensado para aprendizaje y comprobación inicial, no para decisiones de operación de equipos ni liberación de calidad, que deben validarse con planos y procedimientos vigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, segun etiqueta `qwen3_5`) |
| Parametros totales | 996.368.928 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos oficiales); version GGUF ligera publicada aparte |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de E2 R2 1B Instruct BF16, un transformer decoder-only de la familia Qwen3.5 con unos 996 millones de parámetros. Sobre ese checkpoint se aplica una edición de pesos específica del dominio de fabricación mecánica (denominada M1), en lugar de un entrenamiento desde cero o un ajuste supervisado completo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que, frente a la versión previa a la edición, M1 tiende a dar con más frecuencia una dirección de diagnóstico para condiciones de trabajo habituales, y señala como puntos débiles las condiciones poco familiares, los cálculos dimensionales y los juicios con múltiples condiciones.

## Capacidades

- Generación de texto conversacional en chino orientada a preguntas técnicas de fabricación mecánica.
- Respuestas sobre mecanizado, fijación de piezas, inspección y tratamientos térmicos.
- Diagnóstico preliminar de problemas de taller (por ejemplo, marcas de vibración periódica en paredes de taladros profundos, o motivos para aplicar revenido tras temple).
- Soporte de plantilla de chat (`apply_chat_template`) con opción `enable_thinking=False`, lo que indica la existencia de un modo de razonamiento desactivable mediante etiquetas think.
- Capacidad multimodal declarada en los tags del Hub (`image-text-to-text`), aunque la model card y el pipeline publicado son de `text-generation`.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Asistente de consulta técnica en taller: el modelo responde preguntas cortas en chino sobre causas y soluciones habituales en mecanizado y tratamientos térmicos, útil como primera orientación para operarios.
- Formación de personal de producción: sirve para generar explicaciones breves de conceptos como el revenido tras temple o la rigidez de portaherramientas, con fines didácticos.
- Base para un chatbot interno de documentación de proceso: al ser un modelo de ~1B, puede desplegarse en servidores modestos y filtrar consultas frecuentes antes de escalar a un ingeniero.
- Prototipado de asistentes de dominio en investigación: su tamaño reducido permite experimentar con edición de pesos y ajustes específicos en entornos académicos.
- Clasificación y resumen de consultas de fabricación: puede reformular o resumir preguntas de operarios para alimentar sistemas de tickets o bases de conocimiento.
- Evaluación comparativa de técnicas de edición de pesos: al publicarse junto a su modelo base y a una versión GGUF, es un caso de estudio para medir el efecto de la edición de dominio en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una mejora cualitativa en un "test interno con las mismas preguntas" respecto al modelo previo a la edición, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2 GB de pesos más overhead de activaciones y KV cache (el repositorio ocupa 2,0 GB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 y al menos 4 GB de VRAM; el ejemplo oficial usa CUDA con PyTorch 2.11 y Transformers 5.4.0.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también es viable en CPU con la versión GGUF.
- Opciones de despliegue: Transformers (ejemplo oficial con `attn_implementation="sdpa"`), llama.cpp u Ollama mediante el repositorio GGUF publicado; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2 R2 1B MFG M1 BF16 | ~996M | no disponible | Fabricación mecánica (zh) | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| E2 R2 1B Instruct BF16 (modelo base) | ~996M | no disponible | General (zh) | Apache 2.0 | Hugging Face |
| Qwen3.5 1B (familia base) | ~1B | no disponible | General multilingüe | Apache 2.0 (segun familia) | Hugging Face |

La comparativa se limita a la familia de origen, ya que no hay datos de benchmarks públicos que permitan contrastar el rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en chino; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en cálculos dimensionales y en juicios con múltiples condiciones, según reconoce la propia model card.
- Rendimiento débil en condiciones de trabajo poco familiares o no cubiertas por el ajuste.
- No debe usarse para operar equipos ni para liberar calidad: esas decisiones requieren validación con planos y procedimientos vigentes por parte de un ingeniero cualificado.
- La capacidad multimodal sugerida por los tags (`image-text-to-text`) no está documentada en la model card ni en el pipeline publicado; conviene tratarla como no verificada.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentación de entrenamiento limita la confianza para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16
- Modelo base: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Version GGUF: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF
- Notas de version (MODIFICATIONS.md): https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/blob/main/MODIFICATIONS.md
- Checksums (SHA256SUMS.txt): https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/blob/main/LICENSE
