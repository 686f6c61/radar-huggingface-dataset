# shadabshaukat/autism-parent-guide-7b-mlx

## Resumen

`shadabshaukat/autism-parent-guide-7b-mlx` es un ajuste fino conversacional en formato MLX de 4 bits derivado de `mlx-community/Qwen2.5-7B-Instruct-4bit`, orientado a responder consultas de madres y padres sobre autismo infantil. Lo publica el usuario shadabshaukat y se distribuye con licencia Apache 2.0, la misma del modelo base Qwen2.5-7B-Instruct.

El modelo hereda la arquitectura Qwen2.5 de 7.000 millones de parámetros y la ventana de contexto de 32.768 tokens del modelo original, con cuantización de 4 bits y pesos en safetensors para ejecutarse en Apple Silicon mediante MLX. Su propuesta practica es ofrecer un asistente conversacional especializado que responde en inglés a preguntas concretas sobre investigación y estrategias de manejo del autismo (por ejemplo, ejemplos de la model card sobre sobrecarga sensorial en supermercados).

Es relevante para desarrolladores que despliegan asistentes de salud o apoyo familiar en macOS o Apple Silicon, ya que el repositorio (4,3 GB) se carga directamente con `mlx-lm` sin requerir GPU dedicada. No obstante, el modelo no ha publicado benchmarks, no tiene descargas ni reacciones y su alcance real frente al Qwen2.5 base no está documentado más allá del ejemplo de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5) |
| Parametros totales | 7b (modelo base Qwen2.5-7B; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmado en la model card) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Idioma declarado: en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre `mlx-community/Qwen2.5-7B-Instruct-4bit`, es decir, la variante 4-bit del instructivo Qwen2.5-7B de Alibaba, convertido a MLX con `mlx-lm` versión 0.32.2. La arquitectura subyacente es un transformer denso de 7.000 millones de parámetros, por lo que todas las capas están activas en cada token generado. La cuantización a 4 bits reduce el tamaño del repositorio a 4,3 GB y está pensada para carga rápida y baja memoria en chips de Apple.

La información disponible no detalla el procedimiento de ajuste (dataset, número de tokens, uso de RLHF o DPO, ni hiperparámetros). La model card indica únicamente el origen del modelo base y un ejemplo de uso; no incluye datos de entrenamiento ni de evaluación.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés, heredados de Qwen2.5-7B-Instruct.
- Respuesta multi-turno mediante su plantilla de chat (`apply_chat_template`), apta para asistentes conversacionales.
- Dominio especializado declarado: guía para madres y padres sobre autismo infantil y estrategias basadas en investigación (según el ejemplo de la model card).
- Capacidad de ajuste al perfil de usuario conversacional (`chat`, `conversational` en los tags).
- No consta soporte verificado de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.
- Ejecución en Apple Silicon mediante la librería MLX.

## Casos de uso

- Asistente de consulta puntual para madres y padres: el modelo responde a preguntas concretas sobre comportamientos autistas infantiles (por ejemplo, sobrecarga sensorial) con orientación basada en evidencia, usando la plantilla de chat de Qwen2.5.
- Chat multi-turno en una aplicación local de escritorio o móvil en macOS/iOS: el repositorio se carga con `mlx-lm` en Apple Silicon sin GPU dedicada, lo que permite integrarlo en apps de apoyo familiar en local.
- Generación de resúmenes educativos: convertir artículos de investigación sobre autismo en explicaciones accesibles para familias.
- Preparación de preguntas para profesionales sanitarios: el modelo puede redactar listas de dudas concretas para consultas de neuropediatría o logopedia a partir de la descripción de síntomas dada por los progenitores.
- Vigilancia de costes y privacidad: al ejecutarse en local, el modelo permite tratar datos sensibles de salud infantil sin enviar las conversaciones a un servicio en la nube.
- Prototipado de agentes conversacionales: servir como base para desarrollar downstream con `mlx-lm` en entornos de desarrollo con chip M-series.
- Traducción o adaptación al castellano (si se dispone de datos): el modelo hereda las capacidades multilingües de Qwen2.5-7B, aunque la model card solo declara inglés, por lo que este caso requeriría evaluación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/GPU unificada estimada: alrededor de 4,3 GB de pesos en 4 bits, más overhead de KV cache; se ejecuta en memoria unificada de Apple Silicon, no en VRAM de GPU dedicada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte documentado para CUDA ni ROCm en este repositorio MLX.
- Cabe en equipos de consumo: sí, en Mac con al menos 8 GB de memoria unificada; 16 GB o más ofrece margen para contexto largo.
- Opciones de despliegue: `mlx-lm` (librería de referencia), servidor de `mlx-lm` como API compatible con OpenAI, y conversión a GGUF con `llama.cpp` si se quisiera portar a otras plataformas (no está publicado en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shadabshaukat/autism-parent-guide-7b-mlx | 7b (4-bit MLX) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| mlx-community/Qwen2.5-7B-Instruct-4bit | 7b (4-bit MLX) | no disponible en la información dada | versión oficial del instructivo Qwen2.5 | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen2.5-7B-Instruct | 7b | 32.768 tokens (modelo base Qwen2.5) | sin datos en esta ficha | Apache 2.0 | Hugging Face, ampliamente desplegado |
| No disponible | — | — | — | — | — |

El ajuste solo puede evaluarse respecto de su modelo base; la información disponible no incluye comparativas con otros asistentes especializados en autismo.

## Limitaciones y advertencias

- Modelo orientado a apoyo informativo, no a consejo médico: puede alucinar referencias a estudios o a guías clínicas; cualquier recomendación debería contrastarse con profesionales sanitarios.
- Tema sensible (salud infantil): el riesgo de daño por una respuesta errónea es alto en este dominio.
- La model card solo declara inglés; su comportamiento en castellano no está evaluado.
- Contexto: se espera el de Qwen2.5-7B-Instruct, pero no está confirmado en la información aportada.
- No se han publicado detalles del dataset de ajuste; posible sesgo por la muestra utilizada.
- Sin benchmarks, sin descargas ni reacciones: nivel de madurez mínimo, no apto para producción sin evaluación propia.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con las condiciones de la licencia (conservar avisos, cláusula de patentes).
- La cuantización de 4 bits puede degradar la calidad respecto al instructivo en precisión completa (bf16).
- No soporta tool calling, visión ni otros modos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shadabshaukat/autism-parent-guide-7b-mlx
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Instructivo original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
