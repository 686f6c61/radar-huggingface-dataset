# Remek/basal-3.0-max-MLX-8bit

## Resumen

basal-3.0-max-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo basal-3.0-max, un modelo de 11.167 millones de parámetros publicado por el desarrollador Remek y derivado del modelo base speakleash/Bielik-PL-11B-v3.0-Instruct. Está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX, y su propósito declarado no es la generación de texto libre, sino la toma de decisiones tipadas (typed-decisions), clasificación y calibración sobre prompts en polaco e inglés.

El modelo se distribuye con su propio fichero de calibración y una característica técnica poco habitual: una lectura bidireccional del prompt, de modo que cada token puede atender al estado completo y a la pregunta hasta un máximo de 4.096 tokens de prompt; por encima de esa longitud la lectura pasa a ser causal. Esta bidireccionalidad solo se reproduce con el servidor basal-serve y su flag `--mlx-forward metal`; los ficheros GGUF y otros runners como llama.cpp u Ollama leen el modelo de forma causal, con una pérdida de calidad medida que el autor documenta en la ficha del GGUF.

La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica para desplegar un modelo de 11B en hardware de consumo Apple con una fidelidad declarada del 99,6 % en la respuesta principal respecto al modelo bf16; por otro, ilustra un patrón de cuantización acompañada de calibración específica y de un runtime propio, algo que conviene evaluar antes de integrarlo en producción. La licencia es Apache 2.0 y el repositorio ocupa 12,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Bielik-PL-11B-v3.0-Instruct); lectura bidireccional del prompt hasta 4.096 tokens, causal por encima |
| Parametros totales | 11.167.748.096 (11,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt en modo bidireccional; longitud maxima total no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes GGUF del modelo original |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit); repo de 12,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del base speakleash/Bielik-PL-11B-v3.0-Instruct, un modelo instructivo de 11B orientado a polaco. Sobre esa base, el autor aplica una cuantización de 8 bits en formato MLX acompañada de un fichero de calibración propio, lo que permite mantener la fidelidad respecto al modelo bf16: sobre 8.560 decisiones de test reservadas, la coincidencia en la respuesta principal es del 99,6 % (superior al 99,9 % cuando el margen del modelo bf16 es igual o mayor que 0,2), con una pérdida de exactitud de 0,06 puntos porcentuales.

La innovación técnica destacable es la lectura bidireccional del prompt: cada token atiende al estado y a la pregunta completos hasta 4.096 tokens, lo que encaja con tareas de clasificación y decisión en las que la pregunta aparece al final del contexto. Esta lectura solo se materializa con el runtime basal-serve y el flag `--mlx-forward metal`; sin ese flag el servidor se niega a arrancar. Los runners causales (llama.cpp, Ollama) leen los ficheros GGUF de una sola dirección, con el coste medido que el autor detalla en la ficha del GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con pipeline text-generation.
- Toma de decisiones tipadas (typed-decisions): el modelo está orientado a producir decisiones estructuradas y clasificaciones, no solo texto libre.
- Clasificación de textos y estados con calibración explícita, respaldada por el fichero de calibración incluido en el repo.
- Lectura bidireccional del prompt hasta 4.096 tokens, útil cuando la pregunta o el criterio de decisión se sitúa al final de un contexto largo.
- Ejecución nativa en Apple Silicon mediante MLX y el runtime basal-serve.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Clasificación de tickets y correos en polaco: el modelo puede asignar categorías y prioridades a partir de un prompt con criterios explícitos, aprovechando la lectura bidireccional para que la rúbrica de decisión situada al final del contexto condicione la clasificación.
- Enrutado de decisiones en flujos internos: dado un estado del sistema y una pregunta de negocio, el modelo devuelve una decisión tipada que se puede validar contra un esquema, lo que encaja con su orientación a typed-decisions.
- Moderación y etiquetado de contenido en polaco e inglés: la calibración incluida permite umbralizar las salidas con mayor control que un modelo generativo sin calibrar.
- Asistente conversacional local en Mac: con 11,17B en 8 bits y 12,1 GB de repo, se puede servir en un equipo Apple Silicon sin GPU dedicada, adecuado para prototipos y entornos de desarrollo con datos sensibles.
- Extracción de campos y normalización de documentos: el modelo puede clasificar y decidir sobre fragmentos de texto en un pipeline de preprocesado, siempre que el prompt quede dentro de los 4.096 tokens bidireccionales.
- Evaluación de candidatos o respuestas con rúbrica: la pregunta y los criterios se colocan al final del prompt y el modelo emite una decisión calibrada, útil en tareas de anotación asistida.
- Despliegue en producción con basal-serve: el servidor expone el modelo por HTTP en el puerto indicado y obliga a usar la ruta MLX con `--mlx-forward metal`, lo que simplifica la integración en servicios internos sobre Apple Silicon.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de acuerdo con el modelo bf16 sobre 8.560 decisiones de test reservadas:

| Metrica | Resultado |
|---|---|
| Acuerdo en respuesta principal con bf16 | 99,6 % |
| Acuerdo con bf16 con margen >= 0,2 | >99,9 % |
| Diferencia de exactitud frente a bf16 | -0,06 puntos porcentuales |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 12,1 GB en 8 bits, por lo que se necesita al menos ese espacio libre en memoria unificada, más overhead del runtime y del contexto.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA o AMD en esta variante.
- GPU recomendadas: no disponible; el modelo está pensado para memoria unificada de Mac, no para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (orientativamente 16 GB o más, aunque el fabricante no lo especifica).
- Opciones de despliegue: basal-serve con `--mode mlx --mlx-forward metal` (obligatorio); llama.cpp y Ollama solo mediante los ficheros GGUF del modelo original, con lectura causal y coste medido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| basal-3.0-max-MLX-8bit | 11,17B | 4.096 tokens bidireccional | MLX safetensors 8-bit | Apache 2.0 | Runtime propio basal-serve; foco en decisiones tipadas |
| speakleash/Bielik-PL-11B-v3.0-Instruct | 11B | no disponible | safetensors bf16 | no disponible en la información | Modelo base; referencia de calidad bf16 |
| basal-3.0-max (original) | 11B | no disponible | no disponible | Apache 2.0 (según repo derivado) | Versión sin cuantizar del mismo autor |
| Variantes GGUF de basal-3.0-max | 11B | no disponible | GGUF | Apache 2.0 | Lectura causal; pérdida de calidad medida por el autor |

## Limitaciones y advertencias

- La lectura bidireccional solo funciona con basal-serve y el flag `--mlx-forward metal`; sin él el servidor no arranca, lo que limita la portabilidad.
- En llama.cpp y Ollama (ficheros GGUF) el modelo se lee de forma causal, con una pérdida de calidad que el autor reconoce y documenta en la ficha del GGUF.
- El modelo está orientado a decisiones y clasificación; no se documentan capacidades de tool calling, agentes, visión o audio.
- Idiomas limitados a polaco e inglés; el rendimiento en castellano no está documentado y no debería asumirse.
- Riesgo de alucinación inherente a los modelos generativos; la calibración mitiga la confianza mal calibrada, pero no elimina errores en la decisión.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo entrenado principalmente en polaco, es probable que herede sesgos del corpus original.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Bielik y del runtime basal-engine antes de desplegar.
- El repositorio tiene solo 23 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- La fecha de creación indicada (2026-11-23) es futura respecto a la información habitual de los repositorios; conviene confirmar la vigencia de los artefactos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-max-MLX-8bit
- Modelo original basal-3.0-max: https://huggingface.co/Remek/basal-3.0-max
- Modelo base: https://huggingface.co/speakleash/Bielik-PL-11B-v3.0-Instruct
- Runtime basal-engine (tag v3.0.3): https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz
- Repositorio basal: https://github.com/rkinas/basal
