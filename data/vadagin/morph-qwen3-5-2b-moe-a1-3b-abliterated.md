# VADAGIN/MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated

## Resumen

MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated es un repositorio experimental publicado por el usuario VADAGIN que contiene los artefactos resultantes de aplicar MORPH v3, un códec híbrido de compresión de pesos, sobre los GGUF comunitarios del modelo Qwen3.5-2B-MoE-A1.3B-abliterated. No es un modelo entrenado desde cero, sino un conjunto de packs comprimidos (pesos cuantizados a 4 bits con tablas de posición y ecuaciones por familia de tensores) más GGUF reconstruidos a partir de esos packs mediante un puente con llama.cpp.

El interés del repositorio es metodológico: documenta una prueba de concepto de compresión híbrida que alcanza 1,962 bits por peso (463 MB para el pack derivado del GGUF f16 de 3,79 GB) con 440/440 tensores decodificados de forma exacta en cuanto a códigos. El propio autor advierte de que los modelos reconstruidos generan texto incoherente ("word salad") porque la cuantización uniforme a 4 bits por tensor (rel-L2 entre 0,41 y 1,36 por familia) destruye la calidad conversacional; la ruta que preserva calidad es el códec v2 sin pérdidas del repositorio MORPH.

El modelo base sobre el que se aplica la compresión es una variante abliterada (sin mecanismo de rechazo) de Qwen3.5-2B-MoE-A1.3B, una arquitectura Mixture-of-Experts de aproximadamente 2B parámetros totales y 1,3B activos. El repositorio ocupa 5,0 GB e incluye packs, informes por familia, GGUF reconstruidos en Q8_0 y la herramienta de códec.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen3.5-2B-MoE-A1.3B, variante abliterada) |
| Parametros totales | ~2B (según el nombre del modelo base; alcance del recuento sin verificar) |
| Parametros activos | ~1,3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MORPH v3 híbrido: pesos a 4 bits con tablas de posición por código y ecuaciones; GGUF Q8_0 reconstruido; packs derivados de GGUF f16 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base), GGUF (packs y reconstruidos), hybrid.pack (formato propio MORPH) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B-MoE-A1.3B, un transformer de tipo Mixture-of-Experts con unos 2B parámetros totales y 1,3B activos por token, sobre el que se ha aplicado una técnica de "abliteration" (eliminación de la dirección de rechazo en los pesos) para producir la variante abliterada. No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO.

La innovación técnica del repositorio es MORPH v3, un códec híbrido de compresión de pesos: cada peso se transforma en códigos de 4 bits más tablas de posición por código con ecuaciones asociadas, con respaldos codificados entrópicamente para los valores que no encajan en la tabla. El proceso se aplicó a los GGUF f16 (3,79 GB) y Q4_K_M (1,34 GB) del modelo base, generando packs de 463.087.212 y 463.782.921 bytes respectivamente, ambos con 1,962-1,965 bits por peso y 440/440 tensores decodificados de forma exacta en códigos. Los GGUF reconstruidos en Q8_0 se decodifican íntegramente desde `hybrid.pack`, con metadatos tomados del GGUF plantilla, y cargan y generan en llama.cpp.

## Capacidades

- Generación de texto conversacional (según los tags `conversational` del repositorio), aunque el autor indica que los modelos reconstruidos producen texto incoherente.
- El modelo base Qwen3.5-2B-MoE-A1.3B presumiblemente soporta razonamiento, código y matemáticas como otros modelos Qwen, pero no hay datos específicos en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidad especial del repositorio: decodificación y reconstrucción de pesos desde packs MORPH mediante `pack_to_gguf.py` y la herramienta `morph-tool/`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Investigación en compresión de pesos: el repositorio sirve como banco de pruebas reproducible para evaluar códecs híbridos de cuantización, comparando los packs derivados de f16 y Q4_K_M y los informes por familia de tensores.
- Estudio de la relación entre bits por peso y calidad: el autor documenta explícitamente el colapso de calidad a 4 bits uniformes (rel-L2 0,41-1,36), lo que permite analizar umbrales de degradación en modelos MoE pequeños.
- Validación de puentes GGUF: `pack_to_gguf.py` permite verificar el ciclo completo de compresión, decodificación y carga en llama.cpp, útil para desarrolladores que integren formatos propios en el ecosistema GGUF.
- Desarrollo de códecs sin pérdidas: el repositorio remite al códec v2 byte-exacto de MORPH como ruta que preserva calidad, aplicable a pipelines de archivado y distribución de pesos.
- Docencia y divulgación técnica: el caso ilustra de forma honesta por qué la cuantización uniforme agresiva no es viable en conversación, con números medidos.
- No se recomienda su uso en producción conversacional: el propio autor advierte de que los modelos reconstruidos generan texto incoherente; cualquier aplicación de chat debería usar los GGUF originales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo es la nota del autor: los modelos reconstruidos generan texto incoherente, mientras que los GGUF originales conversan correctamente con el mismo binario de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el aviso de Hugging Face indica que el alcance del recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él. Como referencia del modelo base (~2B parámetros totales, ~1,3B activos), un GGUF Q4_K_M de 1,34 GB cabría en GPUs consumer de 4-6 GB, pero es una estimación no confirmada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente sí para el modelo base en cuantizaciones bajas, pero no confirmado en la información proporcionada.
- Opciones de despliegue: llama.cpp (los GGUF reconstruidos cargan y generan en llama.cpp según el autor); el repositorio incluye `morph-tool/` con el códec y el puente `pack_to_gguf.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated (este repo) | ~2B totales / ~1,3B activos (sin verificar) | no disponible | Genera texto incoherente según el autor | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-2B-MoE-A1.3B-abliterated (base) | ~2B totales / ~1,3B activos | no disponible | Conversa correctamente según el autor | no disponible | GGUF comunitarios |
| MORPH v2 (códec sin pérdidas) | N/A (códec) | N/A | Preserva calidad (byte-exact) | no disponible | GitHub VadiganEXE/MORPH |

## Limitaciones y advertencias

- Calidad destruida: el autor advierte explícitamente de que los modelos reconstruidos generan "word salad"; la cuantización uniforme a 4 bits por tensor (rel-L2 0,41-1,36 por familia) rompe la conversación.
- No apto para producción: cualquier uso conversacional o de agentes con estos pesos reconstruidos es inviable; usar los GGUF originales del modelo base.
- Recuento de parámetros sin verificar: Hugging Face advierte de que el alcance del recuento no está confirmado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Modelo abliterado: la eliminación del mecanismo de rechazo implica que el modelo base puede producir contenido sin filtros de seguridad; deben aplicarse salvaguardas externas.
- Idiomas no especificados: no hay información sobre cobertura lingüística.
- Contexto no especificado: no hay información sobre la ventana de contexto.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero la calidad de los pesos reconstruidos hace que esa许可 sea irrelevante en la práctica para este artefacto concreto.

## Enlaces

- Hugging Face: https://huggingface.co/VADAGIN/MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated
- Repositorio MORPH (códec y puente): https://github.com/VadiganEXE/MORPH
