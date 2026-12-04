# tomasmcz/Llama_edupo_v1.0

## Resumen

Llama EduPo v1.0 es un adaptador LoRA sobre `unsloth/Meta-Llama-3.1-8B` especializado en la generación de poesía en checo. Lo desarrolla el proyecto EduPo en el Instituto de Lingüística Formal y Aplicada (ÚFAL) de la Universidad Carolina de Praga, con financiación de la agencia tecnológica checa (programa SIGMA DC3, referencia TQ01000153). No es un modelo conversacional ni sigue instrucciones: su función es completar objetos JSON en el denominado "Format V4", que describe estrofas, versos, métrica, número de sílabas y esquema de rima.

El modelo parte de la base Llama 3.1 de 8.000 millones de parámetros y añade un adaptador de rango 64 entrenado por supervisión (SFT) sobre 150.859 poemas. La innovación práctica es que la anotación prosódica (métrica, sílabas, rima) se puede colocar antes del texto del verso, lo que permite controlar la generación verso a verso. Es relevante para investigación en generación creativa con restricciones formales estrictas y para el backend del propio proyecto EduPo.

El repositorio ocupa 0,7 GB (solo los pesos del adaptador, no la base completa) y acumula 31 descargas. La licencia es la Llama 3.1 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8.030 millones (modelo base) + adaptador LoRA (r=64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; el modelo base soporta hasta 131.072 |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; la base admite bfloat16 y cuantizaciones estándar de Llama 3.1) |
| Idiomas soportados | checo (cs) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Meta-Llama-3.1-8B`, un transformer decoder-only estándar de Llama 3.1. El ajuste fino usa SFT con LoRA mediante Unsloth y TRL, con rango 64, alpha 64 y dropout 0, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La tasa de aprendizaje es 1e-4 con schedule lineal, batch de 16 por dispositivo y longitud máxima de 4.096 tokens (las muestras más largas se truncan). Se seleccionó el checkpoint del final de la época 6 (paso 7.074) de una ejecución configurada para 10 épocas, entrenada en una NVIDIA L40.

El corpus de entrenamiento consta de 150.859 poemas. En cada uso, el poema se reformateaba con una elección aleatoria de ajustes de formato y metadatos, lo que enseña al modelo a operar con distintas combinaciones de campos (anotaciones antes o después del verso, metadatos presentes, ausentes o nulos, etc.). No se reservaron poemas para evaluación en esta ejecución, por lo que no hay pérdida de validación que reportar. El formato de salida es JSON estructurado con cabecera de metadatos y una lista de estrofas, cada una con su esquema de rima y sus versos anotados con métrica (`J`, `T`, `D`, `A`, `N`), número de sílabas y rima.

## Capacidades

- Generación de poesía en checo con control formal: métrica (yambo, troqueo, dáctilo, anfíbraco), número de sílabas y esquema de rima.
- Completado de objetos JSON en Format V4 a partir de un prompt parcial.
- Control verso a verso cuando las anotaciones se colocan antes del texto del verso.
- Predicción de metadatos del poema (autor, título, año, motivos, forma) cuando se dejan a `null`.
- Regeneración de un verso concreto marcado con `"text": null` y `verse_regenerate: true`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No es un modelo de chat ni sigue instrucciones generales.
- Capacidad multilingüe limitada al checo (idioma declarado en la model card).

## Casos de uso

- Backend del proyecto EduPo: el sistema educativo del proyecto usa el modelo para generar poemas con restricciones prosódicas definidas por el usuario, aprovechando el control verso a verso del Format V4.
- Generación de poesía con forma fija: para producir sonetos u otras formas con esquema de rima y métrica predefinidos, se escriben las anotaciones y el modelo rellena el texto de cada verso.
- Investigación en generación creativa con restricciones: permite estudiar cómo un modelo de 8B maneja restricciones formales duras (sílabas, rima, métrica) frente a generación libre.
- Creación de material didáctico de literatura checa: el modelo puede generar ejemplos de versos con una métrica concreta para ilustrar conceptos de prosodia en el aula.
- Completado de poemas incompletos: dado un poema parcial en JSON, el modelo continúa estrofas respetando el esquema de rima ya establecido.
- Regeneración de versos defectuosos: en un pipeline editorial, se marca un verso con `"text": null` y el modelo propone una alternativa que encaje con la rima y la métrica del resto de la estrofa.
- Análisis prosódico asistido: el modelo puede anotar métrica y sílabas de versos existentes, aunque con la advertencia de que las anotaciones generadas pueden no coincidir con el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reservaron poemas para evaluación en esta ejecución y que no hay pérdida de validación. El único dato cuantitativo de calidad es que, en una prueba con temperatura 0,7 y hasta 3 intentos por poema, 2 de 120 salidas no pudieron parsearse como JSON.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB; hay que cargarlo junto con el modelo base Llama 3.1 8B.
- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para el modelo base más el adaptador y el contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: NVIDIA L40 (la usada en entrenamiento), A100, H100 para producción; RTX 4090 (24 GB) cabe en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas con 16 GB o más en bfloat16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: `transformers` con `peft` (`AutoPeftModelForCausalLM`), vLLM con soporte LoRA, TGI con adaptadores; llama.cpp y Ollama requerirían fusionar el adaptador con la base y convertir a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama EduPo v1.0 | 8B + LoRA r=64 | 4.096 (entrenamiento) | Checo | Llama 3.1 Community | Hugging Face (31 descargas) |
| tomasmcz/edupo_v0.5 | 8B + LoRA (versión previa) | no disponible | Checo | Llama 3.1 Community | Hugging Face |
| Meta-Llama-3.1-8B (base) | 8B | 131.072 | Multilingüe | Llama 3.1 Community | Hugging Face, amplia distribución |
| Modelos poéticos checos especializados | no disponible | no disponible | Checo | no disponible | no disponible |

La comparación relevante es con la versión previa `edupo_v0.5` del mismo proyecto y con el modelo base sin ajustar. No se dispone de datos de benchmarks que permitan comparar calidad poética entre ellos.

## Limitaciones y advertencias

- No se reservaron poemas para evaluación, por lo que no hay métricas de calidad ni pérdida de validación.
- El modelo a veces repite estrofas completas.
- La salida puede no ser JSON válido: en la prueba citada, 2 de 120 salidas no se pudieron parsear; conviene capturar errores de parseo y reintentar.
- Las anotaciones de métrica, sílabas y rima las genera el propio modelo y pueden no coincidir con el texto del verso.
- El texto generado puede parecerse o reproducir poemas del corpus de entrenamiento.
- Un poema generado con el nombre de un autor no fue escrito por ese autor y no debe presentarse como su obra.
- El modelo no es conversacional ni sigue instrucciones generales; usarlo fuera del Format V4 dará resultados pobres.
- Solo soporta checo; el multilingüismo del modelo base no se conserva necesariamente tras el ajuste.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licencia automática, restricciones de uso aceptable); revisar NOTICE y LICENSE del repositorio.
- El contexto de entrenamiento es de 4.096 tokens; poemas largos pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomasmcz/Llama_edupo_v1.0
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B
- Versión previa: https://huggingface.co/tomasmcz/edupo_v0.5
- Proyecto EduPo (ÚFAL, Universidad Carolina): https://ufal.mff.cuni.cz/grants/edupo
- Código del proyecto: https://github.com/ufal/edupo
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Copia de la licencia en el repositorio: https://huggingface.co/tomasmcz/Llama_edupo_v1.0/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/tomasmcz/Llama_edupo_v1.0/blob/main/NOTICE
