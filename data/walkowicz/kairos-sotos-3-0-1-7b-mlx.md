# Walkowicz/kairos-sotos-3.0-1.7b-mlx

## Resumen

Kairos Sotos 3.0 · 1.7B (MLX) es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario Walkowicz y publicado en Hugging Face. Está orientado a ciberseguridad defensiva y auditoría de cumplimiento normativo (RGPD/GDPR y LGPD), con un entrenamiento bilingüe equilibrado al 50 % en inglés y 50 % en portugués de Brasil (PT-BR). El modelo se distribuye en formato MLX, pensado para ejecutarse en hardware Apple Silicon (macOS ARM64) mediante la librería `mlx-vlm` en versión 0.8.0 o superior.

El modelo hereda la arquitectura y el tamaño de 1.7B parámetros de LFM3-1.7B y añade especialización en dominios de AppSec, privacidad, OWASP y CWE. Su relevancia radica en ofrecer una alternativa ligera y ejecutable en local (edge) para tareas de análisis de seguridad y cumplimiento, sin depender de servicios en la nube, lo que encaja con los requisitos de privacidad que el propio modelo aborda. La licencia es `lfm1.0` (categoría "other"), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de LiquidAI/LFM3-1.7B; el tag `lfm3` sugiere arquitectura LFM3 de Liquid AI, sin detalle en la model card) |
| Parametros totales | 1.7B (indicado en el nombre del modelo y en el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, 8bit, 5bit (MLX); 4bit excluida por fallo en el control de calidad bilingüe |
| Idiomas soportados | Inglés (en) y portugués (pt), con entrenamiento 50 % EN / 50 % PT-BR |
| Licencia | lfm1.0 (categoría "other") |
| Formato de pesos | safetensors (MLX); existe edición GGUF en Walkowicz/kairos-sotos-3.0-1.7b |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base LFM3-1.7B ni los datos de entrenamiento del fine-tune (número de tokens, composición del dataset, uso de RLHF/DPO). Los tags indican `lfm3`, `mlx-vlm` y `text-generation`, y el modelo se carga mediante `mlx-vlm >= 0.8.0` (la librería `mlx-lm` no soporta `lfm3`). El ajuste se realizó sobre LiquidAI/LFM3-1.7B con un enfoque bilingüe equilibrado (50 % inglés / 50 % portugués de Brasil) y temática de ciberseguridad defensiva, AppSec, privacidad, GDPR/LGPD, OWASP y CWE.

Un detalle técnico destacable es la verificación de calidad por cuantización: la variante 4bit (0,97 GB) fue retirada tras fallar el control de calidad bilingüe por deriva de identidad en portugués (KL=1.6696), mientras que 5bit y 8bit mantienen la estabilidad bilingüe. El autor reporta pruebas de carga con `strict=True`, paridad de forward con `QuantizedLinear` nativo y sondas en CPU sobre `mlx==0.32.4`; los benchmarks en GPU Metal requieren ejecución en macOS ARM64.

## Capacidades

- Generación de texto en inglés y portugués (PT-BR), con entrenamiento equilibrado entre ambos idiomas.
- Especialización en ciberseguridad defensiva y AppSec: análisis orientado a OWASP y CWE.
- Auditoría de privacidad y cumplimiento normativo: GDPR (RGPD) y LGPD.
- Razonamiento y análisis técnico en el dominio de seguridad (según la temática del fine-tune).
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras modalidades; el pipeline es `text-generation`.
- Ejecución local en Apple Silicon mediante MLX (`mlx-vlm >= 0.8.0`).

## Casos de uso

- Revisión de código orientada a seguridad: el modelo puede analizar fragmentos de código y señalar patrones asociados a CWE y OWASP, aprovechando su ajuste específico en AppSec para priorizar hallazgos en pipelines de revisión.
- Auditoría de cumplimiento RGPD/LGPD: puede redactar y revisar checklists, evaluaciones de impacto y descripciones de flujos de datos en inglés o portugués, lo que resulta útil para equipos que operan en mercados europeo y brasileño.
- Asistencia en documentación de privacidad: generación de borradores de políticas de privacidad, registros de actividades de tratamiento y avisos legales bilingües, con revisión humana posterior.
- Formación y concienciación en seguridad: producción de explicaciones didácticas sobre vulnerabilidades comunes (OWASP Top 10, familias CWE) en inglés y portugués para equipos internos.
- Triage de alertas de seguridad: clasificación y resumen de informes o alertas en texto, con salida en el idioma del analista (EN/PT), ejecutándose en local para no exponer datos sensibles.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre Apple Silicon vía MLX, es adecuado para análisis de documentos confidenciales sin enviar datos a servicios externos, alineado con el enfoque de privacidad del propio modelo.
- Soporte bilingüe en mesa de ayuda de seguridad: respuestas y resúmenes técnicos en inglés y portugués de Brasil para equipos distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica de control de calidad para la cuantización 4bit retirada (KL=1.6696 por deriva de identidad en portugués), sin valores comparativos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 6,5 GB e incluye las variantes bf16, 8bit y 5bit. La variante 4bit (0,97 GB) no se distribuye. Para bf16 de 1.7B se estima en torno a 3,4 GB de pesos; 8bit y 5bit reducen el consumo proporcionalmente (cifras exactas por variante no disponibles en la información proporcionada).
- GPU recomendadas: hardware Apple Silicon (macOS ARM64) con GPU Metal; los benchmarks en GPU Metal requieren ejecución en macOS ARM64 según el autor.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon (Mac con chip M-series); no se documenta soporte para GPU NVIDIA/AMD en esta edición MLX.
- Opciones de despliegue: `mlx-vlm >= 0.8.0` (obligatorio; `mlx-lm` no carga `lfm3`), con `mlx==0.32.4` verificado. Para Ollama/GGUF existe la edición separada Walkowicz/kairos-sotos-3.0-1.7b.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sotos 3.0 1.7B (MLX) | 1.7B | No disponible | Ciberseguridad defensiva, RGPD/LGPD, EN/PT | lfm1.0 | Hugging Face (MLX y GGUF) |
| LiquidAI/LFM3-1.7B | 1.7B | No disponible | Modelo base generalista | No disponible en la información proporcionada | Hugging Face |
| Alternativas de 1-2B especializadas en seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de otras alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento bilingüe 50/50 EN/PT-BR puede implicar un sesgo hacia el portugués de Brasil frente a otras variantes del portugués.
- Riesgo de alucinación: presente como en cualquier modelo de 1.7B; en tareas de seguridad y cumplimiento las salidas deben validarse con revisión humana.
- Limitaciones de contexto e idioma: solo se declaran inglés y portugués; la longitud de contexto no está documentada.
- Restricciones de licencia: licencia `lfm1.0` (categoría "other"); deben revisarse los términos del archivo LICENSE antes de uso comercial.
- Caveat de producción: la cuantización 4bit fue retirada por deriva de identidad en portugués (KL=1.6696); usar 5bit, 8bit o bf16 para mantener estabilidad bilingüe.
- Dependencia de runtime: requiere `mlx-vlm >= 0.8.0` y macOS ARM64 para GPU Metal; `mlx-lm` no es compatible con `lfm3`.
- El modelo está orientado a ciberseguridad defensiva; no se documenta ni se recomienda su uso ofensivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face (MLX): https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b-mlx
- Hugging Face (GGUF / Ollama): https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: archivo LICENSE en el repositorio del modelo
