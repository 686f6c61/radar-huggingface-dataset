# Walkowicz/kairos-sotos-3.0-1.7b-mlx

## Resumen

Kairos Sotos 3.0 · 1.7B (MLX) es un ajuste fino del modelo LiquidAI/LFM3-1.7B orientado a ciberseguridad defensiva y auditoría de privacidad (GDPR/LGPD), empaquetado específicamente para el runtime MLX de Apple. Lo publica el usuario Walkowicz en Hugging Face y su propósito declarado es el razonamiento bilingüe inglés/portugués (reparto 50 % EN / 50 % PT-BR) sobre seguridad de aplicaciones, mapeo a OWASP y CWE, y cumplimiento normativo.

El modelo conserva la arquitectura LFM3 de LiquidAI de 1.7 mil millones de parámetros, pero se distribuye en tres variantes cuantizadas para MLX: bf16, 8 bits y 5 bits. La variante de 4 bits se retiró deliberadamente tras fallar una puerta de calidad bilingüe por deriva de identidad en portugués (KL = 1.6696), lo que resulta relevante para cualquier evaluación de cuantización en producción.

Su interés actual radica en que es un ejemplo de especialización vertical de un modelo pequeño sobre un runtime de Apple Silicon, con carga obligatoria mediante mlx-vlm >= 0.8.0 (mlx-lm no soporta el esquema lfm3) y con verificación de paridad de forward declarada para mlx==0.32.4. El repositorio ocupa 6.5 GB e incluye varias subcarpetas de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 (LiquidAI), ajuste fino; no se detalla el tipo exacto (transformer/SSM/híbrido) en la información disponible |
| Parámetros totales | 1.700 millones (1.7B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16, 8 bits, 5 bits (4 bits retirada por fallo de calidad) |
| Idiomas soportados | inglés (en) y portugués (pt), con reparto declarado 50 % / 50 % en el ajuste |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (formato MLX), con carga vía mlx-vlm >= 0.8.0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de LiquidAI/LFM3-1.7B. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. Tampoco se especifica si la arquitectura LFM3 subyacente es transformer, SSM o híbrida, más allá de la referencia al esquema `lfm3` que requiere mlx-vlm.

La innovación técnica declarada por el autor está en el pipeline de cuantización MLX: la variante de 4 bits (0.97 GB) fue descartada tras medir una deriva de identidad en portugués con KL = 1.6696, mientras que las variantes de 5 y 8 bits superaron la puerta de calidad bilingüe. El autor también reporta verificación de carga con `strict=True`, paridad de forward de `QuantizedLinear` y sondas de CPU sobre mlx==0.32.4; los benchmarks de GPU Metal requieren ejecución en macOS ARM64.

## Capacidades

- Generación de texto en inglés y portugués (PT-BR).
- Razonamiento y asistencia especializada en ciberseguridad defensiva y seguridad de aplicaciones (AppSec).
- Mapeo y explicación de riesgos frente a OWASP y CWE.
- Auditoría y orientación sobre cumplimiento GDPR y LGPD.
- Uso como modelo de chat o completado en pipelines de texto (pipeline_tag: text-generation).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- No se documenta capacidad de generación de código más allá de la temática de seguridad.

## Casos de uso

- Revisión de código en busca de patrones de vulnerabilidad: el modelo puede analizar fragmentos de código y señalar categorías CWE relevantes, aprovechando su ajuste específico en seguridad de aplicaciones.
- Clasificación y explicación de riesgos OWASP: útil para generar informes breves que relacionen hallazgos técnicos con las categorías del OWASP Top 10 en inglés o portugués.
- Asistencia en auditorías de privacidad: el modelo puede resumir requisitos de GDPR o LGPD y sugerir controles asociados, aunque su salida debe revisarse por un especialista legal.
- Documentación de cumplimiento bilingüe: al estar ajustado en EN/PT-BR, encaja en equipos que redactan políticas y procedimientos en ambos idiomas.
- Formación y concienciación en seguridad: generación de explicaciones didácticas sobre vectores de ataque y contramedidas para materiales internos.
- Primera línea de triaje en análisis de alertas: preprocesado y resumen de descripciones de incidentes antes de escalar a un analista humano, siempre con validación posterior.
- Prototipado local en Apple Silicon: ejecución en portátiles con MLX para pruebas de conceptos sin depender de GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es el KL = 1.6696 de la variante de 4 bits retirada, que no constituye un benchmark comparativo de tareas.

## Requisitos de hardware

- VRAM estimada: no disponible para las variantes MLX; el repositorio completo ocupa 6.5 GB y la variante de 4 bits descartada medía 0.97 GB, lo que orienta sobre el orden de magnitud de las variantes de 5 y 8 bits.
- Plataforma objetivo: macOS ARM64 (Apple Silicon) con MLX; las pruebas de GPU Metal requieren esa arquitectura.
- Compatibilidad con GPU CUDA (A100, H100, RTX 4090): no está soportada por este paquete MLX; para ello debe usarse la edición GGUF del mismo autor.
- Opciones de despliegue: mlx-vlm >= 0.8.0 para este repositorio; Ollama/GGUF mediante Walkowicz/kairos-sotos-3.0-1.7b (GGUF Edition).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Sotos 3.0 1.7B (MLX) | 1.7B | No disponible | lfm1.0 | Hugging Face (MLX, bf16/8bit/5bit) |
| LiquidAI/LFM3-1.7B (base) | 1.7B | No disponible | No disponible en la información | Hugging Face |
| Kairos Sotos 3.0 1.7B (GGUF) | 1.7B | No disponible | lfm1.0 | Hugging Face (GGUF) |

No se ha facilitado información sobre modelos comparables de otros fabricantes en la misma categoría; los únicos términos de comparación documentados son el modelo base y la edición GGUF del propio autor.

## Limitaciones y advertencias

- El ajuste está orientado a seguridad defensiva y cumplimiento; no hay evaluación publicada de su comportamiento frente a usos ofensivos.
- La información no documenta sesgos conocidos, pero el entrenamiento bilingüe 50/50 EN/PT-BR puede degradar el manejo de otros idiomas, incluido el castellano.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- La licencia lfm1.0 es una licencia "other"; deben revisarse sus términos antes de cualquier uso comercial.
- La variante de 4 bits no debe usarse: se retiró por deriva de identidad en portugués.
- Requiere mlx-vlm >= 0.8.0; mlx-lm no carga el esquema lfm3.
- El paquete está limitado a Apple Silicon; no es desplegable directamente en infraestructura CUDA.
- El contexto máximo no está documentado, lo que impide planificar tareas de contexto largo sin verificación previa.

## Enlaces

- Repository: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b-mlx
- Edición GGUF (Ollama): https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: disponible en el archivo LICENSE del repositorio
- Otros enlaces (paper, blog, demo): no disponibles en la información proporcionada
