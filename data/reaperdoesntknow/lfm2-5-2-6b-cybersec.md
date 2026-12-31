# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un checkpoint derivado de LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow y orientado a generacion de texto en el dominio de ciberseguridad. El modelo se presenta como un ajuste sobre el modelo base LFM2.5 de 2.6B parametros, con el conjunto de datos Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset registrado en los metadatos como fuente de instrucciones. Su relevancia radica en ser un modelo pequeno (2.6B) ejecutable en hardware de consumo, con licencia Apache-2.0 y exportaciones en GGUF para despliegue local.

El repositorio incluye tanto pesos en formato Transformers/Safetensors como exportaciones GGUF en F16, Q8_0 y Q4_K_M, lo que facilita su uso en llama.cpp y Ollama. La model card se posiciona explicitamente como un lanzamiento de investigacion: no se publican resultados de benchmarks, comparativas con baseline ni evaluaciones de seguridad. El idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2 de LiquidAI; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 2.6B (segun el nombre del checkpoint; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_K_M; bloque de cuantizacion bitsandbytes en la configuracion de Transformers |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste del checkpoint LiquidAI/LFM2.5-2.6B, de la familia LFM2 de LiquidAI, con arquitectura no detallada en la informacion proporcionada. El repositorio registra el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset como fuente de instrucciones, pero la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La model card indica que faltan detalles sobre preprocesamiento, comprobaciones de contaminacion, hiperparametros completos de entrenamiento y criterios de seleccion de checkpoints. Tampoco se confirma que el ajuste haya mejorado de forma medible las capacidades en ciberseguridad respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Respuesta a instrucciones de ciberseguridad (prompts de dominio segun el dataset de instruccion registrado).
- Soporte de plantilla de chat (chat template incluida en el repositorio).
- Inferencia en formato Transformers y en GGUF via llama.cpp/Ollama.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilinguesimo.

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: el modelo permite estudiar cualitativamente como un modelo de 2.6B responde a instrucciones del dominio, comparando con el modelo base sin modificar.
- Pruebas locales de formato y runtime: al incluir pesos Transformers y GGUF en el mismo repositorio, sirve para validar pipelines de inferencia y comparar el comportamiento entre el checkpoint Transformers y cada cuantizacion GGUF.
- Desarrollo de harness de evaluacion: util como sujeto de prueba para construir y depurar arneses de evaluacion de modelos pequenos en dominio de seguridad.
- Educacion y formacion en conceptos de seguridad: puede generar explicaciones en lenguaje sencillo (por ejemplo, "defense in depth") para entornos de aprendizaje controlados, siempre con revision humana.
- Asistencia en laboratorios aislados: generacion de borradores de notas o explicaciones tecnicas sobre configuraciones de seguridad, sin ejecutar comandos generados sin revision.
- Comparacion de cuantizaciones: evaluar diferencias de calidad y velocidad entre F16, Q8_0 y Q4_K_M en tareas de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no publica resultados de benchmarks, comparativas con baseline ni evaluaciones de seguridad, y enumera la evidencia necesaria para una afirmacion mas solida (split de test reservado, baseline con el modelo base, benchmarks nombrados, harness reproducible, evaluacion de seguridad y resultados separados por formato).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el tamano del repo es de 11.8 GB, pero incluye multiples formatos y cuantizaciones, por lo que no debe inferirse VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (un modelo de 2.6B en Q4_K_M es tipicamente ejecutable en GPU de consumo, pero no se aportan datos verificados).
- Opciones de despliegue: Transformers con `device_map="auto"`, llama.cpp (`llama-cli -hf ...:Q4_K_M --jinja`), Ollama (`ollama run hf.co/...`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec | 2.6B (sin verificar) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (Transformers + GGUF) |
| LiquidAI/LFM2.5-2.6B | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o daninas.
- El material de ciberseguridad es inherentemente de doble uso.
- No hay documentacion de preprocesamiento, comprobaciones de contaminacion, hiperparametros completos ni criterios de seleccion de checkpoints.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint Transformers.
- No ejecutar comandos generados sin revision y aislamiento.
- No usar el modelo como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones de consecuencias.
- No se ha establecido que el ajuste mejore las capacidades en ciberseguridad respecto al modelo base.
- Solo soporta ingles.
- Restricciones de licencia: Apache-2.0; no se indican restricciones adicionales en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
