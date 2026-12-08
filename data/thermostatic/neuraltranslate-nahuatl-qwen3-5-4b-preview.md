# Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview

## Resumen

NeuralTranslate Nahuatl Qwen3.5-4B (Preview) es un modelo de traducción automática neuronal desarrollado por Thermostatic, afinado a partir de Qwen/Qwen3.5-4B. Su propósito es la traducción bidireccional entre español e inglés y ocho variedades de náhuatl y pipil (nah, nhe, nhw, azz, nlv, nhn, nci, ppl), un dominio tradicionalmente desatendido por los sistemas de traducción comerciales. El modelo se publica como vista previa y se distribuye con licencia Apache 2.0.

El modelo es un transformer denso de 4.539.265.536 parámetros (aproximadamente 4,5B), sin mezcla de expertos, derivado del modelo base mediante entrenamiento continuado (CPT), una fase de ajuste denominada "Living Secular Anneal" y un SFT de dos ramas con mezcla de pesos 50/50. El autor declara que el corpus de entrenamiento contiene cero náhuatl sintético y cero filtración de benchmarks, lo que refuerza la validez de sus métricas de evaluación.

Su relevancia radica en que ofrece un rendimiento competitivo en un tamaño compacto (repo de 9,1 GB), ejecutable en una única GPU de consumo, con resultados que superan a MADLAD-400-10B-MT en +14,94 chrF++ sobre el conjunto de test de Meta BOUQuET. Es, por tanto, una opción práctica para preservación lingüística, traducción comunitaria y aplicaciones de bajo recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion disponible) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl (variedades de nahuatl y pipil), es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,5B parámetros, y se adapta mediante un pipeline de tres fases: entrenamiento continuado (CPT), una fase de ajuste llamada "Living Secular Anneal" y un SFT de dos ramas con mezcla de pesos 50/50. Las dos ramas corresponden a las direcciones de traducción español↔náhuatl e inglés↔náhuatl, lo que permite cubrir ambos pares sin sacrificar calidad en ninguna dirección.

El corpus de entrenamiento se compone de material nahuan auditado, con la restricción explícita de cero náhuatl sintético (ningún texto objetivo generado por modelo) y cero filtración de benchmarks: cada documento y par paralelo se deduplicó frente a las referencias de dev y test usando claves normalizadas NFKD + INALI. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación propias más allá del uso de decodificación voraz (greedy) y MBR@16 en la evaluación.

## Capacidades

- Traducción bidireccional español ↔ náhuatl/pipil e inglés ↔ náhuatl/pipil.
- Condicionamiento explícito por variedad lingüística: nhe (Huasteca Oriental), nhw (Huasteca Occidental), azz (Sierra de Puebla), nlv, nhn, nci y ppl (pipil), además de la etiqueta genérica nah.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Evaluación con métricas chrF++ y ChrF oficial de AmericasNLP.
- Soporte de decodificación voraz y MBR (Minimum Bayes Risk) en la evaluación publicada.
- Capacidades multilingües limitadas a los diez códigos de idioma declarados (no se documenta un uso generalista fuera de la traducción).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción comunitaria de documentos: el modelo puede traducir textos administrativos, educativos o sanitarios del español a variedades concretas de náhuatl (por ejemplo, nhe o nhw) seleccionando la variedad mediante condicionamiento, lo que resulta adecuado para programas de atención ciudadana en regiones indígenas.
- Preservación y digitalización lingüística: permite generar versiones en náhuatl de materiales ya existentes en español o inglés, facilitando la creación de corpus paralelos y recursos didácticos con bajo coste computacional.
- Subtitulado y localización de contenido audiovisual: al ser un modelo de 4,5B ejecutable en una GPU de consumo, puede integrarse en pipelines de subtitulado para traducir guiones o transcripciones al náhuatl de forma local.
- Atención al cliente bilingüe: puede gestionar respuestas en náhuatl o español en entornos de servicio público o comercio local, aunque su contexto máximo no está documentado y conviene validar la longitud de las conversaciones.
- Investigación en traducción de bajos recursos: sirve como baseline reproducible y de código abierto (Apache 2.0) para experimentos académicos sobre variedades nahuan, con métricas publicadas sobre dev y test de BOUQuET.
- Educación intercultural: generación de material escolar bilingüe (español–náhuatl) para escuelas de zonas con hablantes de náhuatl, aprovechando el condicionamiento por variedad para adaptar el registro dialectal.
- Aplicaciones sin conexión: al caber en una GPU de consumo y con pesos safetensors, puede desplegarse en estaciones de trabajo locales para traducción en campo donde no hay acceso a servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados por el autor, evaluados con el mismo pipeline de sacrebleu, son los siguientes (chrF++):

| Modelo | Parametros (activos) | Decodificacion | dev zero-leakage (14 splits) | test BOUQuET (12 splits) | AmericasNLP es→nah (ChrF oficial) |
|---|---|---:|---:|---:|---:|
| NeuralTranslate Qwen4-35B-A3B-Preview | 35B (3B) | MBR@8 | 34,44 | 33,34 | 34,93 |
| NeuralTranslate Qwen4-35B-A3B-Preview | 35B (3B) | Greedy pass@1 | 33,94 | 32,84 | 33,94 |
| NeuralTranslate Qwen3.5-4B-Preview (este modelo) | 4B (4B) | Greedy pass@1 | 32,16 | 32,12 | no disponible |
| NeuralTranslate ByT5-Large-Preview | 1,23B (1,23B) | beam=5 | 29,36 | 29,07 | 28,80 |
| AmericasNLP 2023 SOTA publicado | no disponible | no disponible | no disponible | no disponible | 27,25 |
| Qwen/Qwen4-35B-A3B (base zero-shot) | 35B (3B) | Greedy | 19,84 | no disponible | 21,11 |
| google/madlad400-3b-mt | 3B (3B) | beam=4 | 18,34 | 17,54 | 18,69 |
| google/madlad400-10b-mt | 10B (10B) | beam=4 | 17,75 | 17,18 | 17,95 |

Desglose por dirección para este modelo: en dev, →NAH 26,18 raw / 29,27 INALI y NAH→ 38,15; en test, →NAH 27,22 raw / 30,00 INALI y NAH→ 37,02. El autor reporta además MBR@16 de 33,69 y Oracle@16 de 40,43 sobre dev. El modelo supera a MADLAD-400-10B-MT en +14,94 chrF++ sobre el test de BOUQuET y a ByT5-Large en +3,05 chrF++.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 9 GB de pesos (el repo ocupa 9,1 GB), más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 5 GB; en 4 bits, alrededor de 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con mayor throughput; RTX 4090 o RTX 3090 para inferencia local en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs con 8 GB o más si se cuantiza; el autor indica que se ejecuta en una única GPU de consumo y en ZeroGPU.
- Opciones de despliegue: al ser un modelo de pesos safetensors con pipeline text-generation, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y Transformers. El autor ofrece demos en Hugging Face Spaces con ZeroGPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test BOUQuET chrF++) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| NeuralTranslate Qwen3.5-4B-Preview | 4,5B denso | no disponible | 32,12 | Apache 2.0 | Hugging Face (preview) |
| NeuralTranslate Qwen4-35B-A3B-Preview | 35B (3B activos) | no disponible | 33,34 | Apache 2.0 | Hugging Face (preview) |
| NeuralTranslate ByT5-Large-Preview | 1,23B | no disponible | 29,07 | Apache 2.0 | Hugging Face (preview) |
| google/madlad400-10b-mt | 10B | no disponible | 17,18 | Apache 2.0 | Hugging Face |
| google/madlad400-3b-mt | 3B | no disponible | 17,54 | Apache 2.0 | Hugging Face |

El modelo de 4,5B ofrece un equilibrio entre el flagship MoE de 35B (mayor precisión, mayor coste) y el baseline ByT5-Large (menor tamaño, menor calidad), superando ampliamente a los modelos MADLAD de Google en el dominio nahuan.

## Limitaciones y advertencias

- Es una versión preview: el autor no garantiza estabilidad ni calidad final, y pueden publicarse versiones posteriores con cambios.
- No se documentan sesgos específicos, pero al entrenarse sobre corpus nahuan auditados puede reflejar sesgos de las fuentes disponibles y una cobertura desigual entre variedades.
- Riesgo de alucinación en traducción: como todo modelo generativo, puede producir texto fluido pero incorrecto, especialmente en variedades con menos datos (nlv, nhn, nci, ppl) o en dominios técnicos no representados en el corpus.
- La longitud de contexto no está documentada, por lo que conviene limitar la entrada a fragmentos cortos y validar el comportamiento en textos largos.
- El rendimiento se ha medido principalmente en las variedades nhe, azz y nlv; la calidad en el resto de variedades declaradas no está cuantificada en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye como preview y el autor no ofrece garantías; para producción conviene evaluar con datos propios.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su uso fuera de la traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Flagship 35B-A3B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Baseline ByT5-Large: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Demo interactiva 4B + ByT5: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-preview
- Demo flagship 35B-A3B: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-35b-preview
- Meta BOUQuET: no disponible en la informacion proporcionada
- AmericasNLP: no disponible en la informacion proporcionada
