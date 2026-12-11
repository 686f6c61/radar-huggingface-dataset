# yusufpapurcu/Bilge-gemma3-27b-translate-mlx-8bit

## Resumen

Bilge-gemma3-27b-translate-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM (instituto de investigación dependiente del gobierno turco). El modelo original deriva de google/gemma-3-27b-pt y está especializado en traducción bidireccional turco-inglés. Esta conversión concreta es una iniciativa comunitaria de terceros, publicada por el usuario yusufpapurcu, y no cuenta con respaldo oficial de TÜBİTAK ni de Google.

El modelo resuelve el problema de la traducción automática de alta calidad entre turco e inglés sobre una base multimodal de 27.000 millones de parámetros (arquitectura Gemma 3, clase Gemma3ForConditionalGeneration). Su relevancia radica en que ofrece una alternativa local y ejecutable en Apple Silicon mediante MLX, sin depender de APIs en la nube, con una reducción de peso respecto al modelo original gracias a la cuantización afín de 8 bits.

La cuantización emplea group_size=64 y modo affine, generando aproximadamente 8.500 bits por peso. El repositorio ocupa 28,7 GB y está pensado para su uso con la librería mlx-lm en equipos con chip de Apple. La licencia es la Gemma Terms of Use, complementada con los términos adicionales de TÜBİTAK Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 3 (Gemma3ForConditionalGeneration) |
| Parametros totales | 27.009.346.304 (~27,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, affine, group_size=64 (~8.500 bits/peso) |
| Idiomas soportados | tr, en |
| Licencia | gemma (Gemma Terms of Use + TÜBİTAK Bilge Additional Terms) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es una variante de Gemma 3 de 27.000 millones de parámetros, una arquitectura transformer multimodal (Gemma3ForConditionalGeneration) que en su forma original gestiona entradas de texto e imagen. Sobre esa base, TÜBİTAK BİLGEM realizó un ajuste específico para traducción bidireccional turco-inglés, aunque la información proporcionada no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta versión concreta no ha sido reentrenada: es una conversión de cuantización realizada con mlx-lm 0.32.2 sobre mlx 0.32.5, aplicando cuantización afín de 8 bits con group_size=64 mediante el comando `mlx_lm.convert --q-bits 8 --q-group-size 64 --q-mode affine`. No se documentan innovaciones técnicas adicionales más allá de la propia cuantización orientada a inferencia eficiente en hardware Apple.

## Capacidades

- Traducción bidireccional turco-inglés, con instrucciones de sistema que fijan el idioma destino.
- Generación de texto conversacional mediante plantilla de chat (apply_chat_template).
- Capacidad multimodal heredada de la arquitectura Gemma 3 (texto e imagen), aunque la model card no detalla su uso en esta variante.
- Soporte de roles system/user en el prompt, lo que permite controlar el comportamiento de traducción.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Traducción de documentación técnica turco-inglés: el modelo acepta instrucciones de sistema que fijan el idioma destino y devuelve la traducción sin explicaciones adicionales, lo que encaja en pipelines de localización automatizada.
- Localización de interfaces y textos de producto: al ejecutarse localmente en Apple Silicon, permite traducir cadenas de recursos sin enviar contenido a servicios externos.
- Traducción de correspondencia y comunicaciones internas en entornos con requisitos de privacidad, aprovechando que la inferencia ocurre en el propio equipo.
- Preprocesado de corpus bilingües: generación de pares turco-inglés para alimentar memorias de traducción o sistemas de recuperación.
- Asistencia a traductores humanos: borradores rápidos que el profesional revisa y corrige, con la ventaja de latencia local y sin coste por token.
- Prototipado de aplicaciones de traducción en macOS: integración vía mlx-lm en scripts Python para validar flujos antes de migrar a infraestructura de servidor.
- Traducción de contenido conversacional multi-turno, usando el rol system para mantener coherencia de idioma a lo largo de la sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 28,7 GB, por lo que se recomienda al menos 32 GB de memoria unificada para cargar los pesos en 8 bits con margen para el contexto.
- Hardware recomendado: equipos Apple Silicon con 32 GB o más de memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra). En configuraciones de 16 GB no es viable.
- No está pensado para GPU NVIDIA; el formato MLX es específico de Apple Silicon. Para CUDA habría que usar el modelo base en otro formato.
- Despliegue: exclusivamente mediante mlx-lm (pip install mlx-lm). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-mlx-8bit | ~27,4 B | no disponible | tr, en | gemma | MLX safetensors 8-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | ~27,4 B | no disponible | tr, en | gemma | safetensors |
| google/gemma-3-27b-pt (origen) | ~27 B | no disponible | multilingue | gemma | safetensors |

La comparación se limita al linaje directo del modelo, ya que la información disponible no incluye datos de rendimiento de alternativas especializadas en traducción turco-inglés.

## Limitaciones y advertencias

- Es una conversión comunitaria de terceros: no está respaldada ni soportada oficialmente por TÜBİTAK, TÜBİTAK BİLGEM ni Google.
- Solo cubre turco e inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en segmentos ambiguos o con terminología especializada.
- La cuantización a 8 bits puede introducir una ligera degradación de calidad frente al modelo original en 16 bits, no cuantificada en la información disponible.
- Restricciones de licencia: sujeta a Gemma Terms of Use y Gemma Prohibited Use Policy, además de los TÜBİTAK Bilge Additional Terms y la política de marca; es necesario revisar estas condiciones antes de cualquier uso comercial.
- Requiere hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- No se documentan la longitud de contexto efectiva ni el comportamiento en secuencias largas.
- Uso previsto limitado a traducción; no debe asumirse un rendimiento generalista equivalente al de Gemma 3 completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-gemma3-27b-translate-mlx-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
