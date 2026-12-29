# RockTheBoat/poziomka-instruct-Run15-D30-user

## Resumen

Poziomka Instruct · Run15 D30 · user es un modelo de lenguaje open source en polaco desarrollado por RockTheBoat (vinculado al proyecto cpral) sobre la base cpral/poziomka_instruct_eksperyment_bieg15_5214. Se trata de una ablación experimental de ajuste fino supervisado (SFT) sobre una arquitectura MoE (bailing_moe) con aproximadamente 4.119 millones de parámetros totales según los metadatos del Hub.

El modelo se entrenó con 20.000 conversaciones del conjunto cpral/polskie-sprawy-v8-jakosc50, con un objetivo centrado en los turnos usuario-asistente y las perillas de enrutamiento congeladas (routers frozen). Su relevancia es limitada y de carácter estrictamente experimental: no es un modelo de producción, sino una variante aislada para estudiar el efecto de un entrenamiento SFT concreto dentro de la serie Run15.

Es un modelo monolingüe (polaco), con peso total de 8,2 GB en el repositorio y sin licencia declarada, lo que lo hace inadecuado para uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (bailing_moe), custom_code |
| Parametros totales | 4.119.797.632 (aprox. 4,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con longitud máxima de 2048 en el dataset SFT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE del tipo bailing_moe, con código personalizado (custom_code) que requiere revisar el código antes de habilitar `trust_remote_code`. Los parámetros activos por token no se detallan en la model card. Los pesos ocupan 8,2 GB en el repositorio, coherente con el tamaño de los parámetros en precisión estándar de bfloat16/float16 aproximadamente.

El entrenamiento es una ablación de SFT sobre Run15, usando las primeras 20.000 conversaciones de la muestra D28 (con etiquetas think desactivadas, calidad ≥ 50 y longitud máxima 2048). Las funciones de pérdida se asignaron a los roles usuario-asistente. Se usó AdamW con tamaño de lote 64, 313 actualizaciones, cinco pasos de calentamiento y un learning rate máximo de 1e-05. Los routers se mantuvieron congelados durante el ajuste. La pérdida de validación solo en turnos del asistente fue de 0,60819 sobre 128 conversaciones. No se indica si hubo RLHF o DPO posteriores.

## Capacidades

- Generación de texto en polaco, orientada a conversaciones multi-turno.
- Ajuste específico para el formato de diálogo usuario-asistente (turnos de asistente como objetivo).
- Capacidad de razonamiento en modo estándar, sin etiquetas think activadas durante este entrenamiento.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente polaco (pl).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación de ablaciones SFT: el modelo se diseñó para comparar el efecto de un ajuste concreto (20.000 conversaciones, routers congelados, LR 1e-05) frente a otras variantes de la serie Run15. Uso principal: análisis experimental en laboratorio.
- Evaluación de objetivos de pérdida usuario-asistente: sirve para estudiar cómo influye entrenar solo en turnos del asistente frente a entrenar en todos los turnos.
- Estudio de routers congelados en MoE: al no actualizar los routers, es útil para investigar la estabilidad del enrutamiento durante el SFT.
- Reproducción de experimentos: el código de entrenamiento y auditoría del dataset están publicados en GitHub, lo que permite reproducir la ablación y validar el pipeline.
- Pruebas de conversación en polaco en entornos controlados: puede emplearse como base para experimentos con datos polacos de calidad filtrada (≥ 50).
- Detección de limitaciones de seguridad de implementaciones custom_code: al requerir `trust_remote_code`, resulta útil para auditar el riesgo de ejecución de código remoto en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la pérdida de validación en turnos del asistente: 0,60819 sobre 128 conversaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,2 GB en float16/bfloat16 para los pesos; no se dispone de cifras fiables para cuantizaciones (no publicadas).
- GPU recomendadas: cualquier GPU con ≥ 10-12 GB de VRAM para los pesos sin cuantizar; no hay datos sobre GPUs de referencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB (por ejemplo, RTX 3060 12 GB o superiores), siempre que se cargue en fp16/bf16 y se disponga de memoria adicional para KV cache.
- Opciones de despliegue: no disponible. Al usar custom_code, muchos runtimes estándar (vLLM, llama.cpp, Ollama, TGI) pueden requerir adaptaciones o compatibilidad específica con bailing_moe no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: no es un modelo de producción ni ha sido validado más allá del conjunto de validación de 128 conversaciones.
- Monolingüe: solo polaco; no es fiable en otros idiomas.
- Licencia no declarada: uso comercial no permitido sin aclaración explícita del autor.
- Requiere `trust_remote_code`: el código de la arquitectura bailing_moe es personalizado y debe auditarse antes de ejecutarse.
- Riesgo de alucinación: no dimensionado, pero esperable en un SFT pequeño (20.000 conversaciones).
- Sin datos de cuantizaciones ni soporte de inferencia estándar verificada.
- Sin comparativa de benchmarks frente a alternativas, lo que impide evaluar su calidad relativa.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-Run15-D30-user
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Dataset: https://huggingface.co/datasets/cpral/polskie-sprawy-v8-jakosc50
- Código de entrenamiento y auditoría: https://github.com/adamo1139/OPRD-Link
