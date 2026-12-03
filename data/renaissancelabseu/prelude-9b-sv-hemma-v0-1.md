# RenaissanceLabsEU/prelude-9b-sv-hemma-v0.1

## Resumen

Hemma v0.1 (`prelude-9b-sv-hemma-v0.1`) es un ajuste fino experimental del modelo sueco Prelude, desarrollado por Renaissance Labs en colaboración con NAISS. Se trata de la primera parte de una serie de post-entrenamiento centrada en mejorar la calidad del sueco nativo en un modelo base ya orientado al idioma. El modelo parte de `openeurollm/Prelude-SFT-Propella-Excellent-v0.2`, un transformer denso de 9.100 millones de parámetros con tokenizador europeo de 256.000 entradas.

La relevancia de este checkpoint es metodológica tanto como de resultado: demuestra que es posible ejecutar un ciclo completo de QLoRA de 4 bits sobre un modelo de 9B en un único MacBook con chip M5 y 32 GB de memoria unificada, en aproximadamente 50 minutos y con 426.900 tokens supervisados. El ajuste se orienta a corregir artefactos superficiales del sueco (espaciado roto, palabras concatenadas, errores de concordancia) sin degradar comportamientos previos como la generación de JSON válido o la abstención de reescritura en frases ya correctas.

El modelo se distribuye en formato MLX de 4 bits (4,50 bits por peso, unos 5,5 GB) listo para Apple Silicon, junto con los adaptadores LoRA sin fusionar para poder reanudar el entrenamiento. La licencia es Apache 2.0 y los idiomas declarados son sueco e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, según tags), tokenizador EU de 256k |
| Parametros totales | 9.093.567.488 (9,1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (4,50 bits/peso, ~5,5 GB); adaptadores LoRA sin fusionar en safetensors |
| Idiomas soportados | Sueco (sv), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), adaptadores LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9,1B parámetros heredado de Prelude, con tokenizador europeo de 256.000 entradas y plantilla de chat Prelude con modo `/no_think` por defecto, manteniendo compatibilidad con `/think`. Sobre esa base se aplicó un QLoRA de 4 bits con `rank=16`, `scale=32`, `dropout=0,05`, limitado a las 16 capas superiores, lo que deja 19,4 millones de parámetros entrenables (0,213 % del total).

El entrenamiento se ejecutó en un Apple M5 con 32 GB de memoria unificada usando `mlx-lm`, con 1.200 pasos, `batch_size=1`, tasa de aprendizaje 1e-5 con decaimiento coseno (60 pasos de calentamiento, de 1e-7 a 1e-5 y luego a 1e-6) y `mask_prompt=true`. Se procesaron 426.900 tokens supervisados a unos 158 tokens por segundo, con un tiempo total de aproximadamente 50 minutos. La pérdida de validación bajó de 2,242 en el paso 1 a 1,434 en el paso 800 (mejor checkpoint) y subió a 1,565 en el paso 1.200.

La mezcla SFT consta de 9.522 filas de entrenamiento y 501 de validación, todas con licencias abiertas (CC BY 4.0 o Apache 2.0) y disjuntas de los conjuntos de evaluación retenidos (`Tarnyd/sv-blimp`, `liu-nlp/swedish-facts-v1`): 2.023 filas nativas de QA sobre contratación pública de `tomdickson/upphandlingsmyndigheten-qa`, 3.000 pares de reparación gramatical más 500 controles correctos sin cambios de `KeTuTu/swedish-grammaticality-pairs`, y 4.500 filas sintéticas directas en sueco de `openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1` filtradas con `judge_score >= 4`.

## Capacidades

- Generación de texto conversacional en sueco e inglés con plantilla de chat Prelude.
- Modo de razonamiento opcional mediante etiquetas think, con `/no_think` como valor por defecto.
- Generación de JSON válido con claves en sueco (verificado en la micro-evaluación).
- Reparación gramatical del sueco sin sobreedición: mantiene intactas frases ya correctas.
- Redacción de textos administrativos y formales en sueco (probado con textos sobre el principio de publicidad y correos de una asociación de vecinos).
- Comprensión y respuesta sobre dominio de contratación pública sueca (procedente del dataset de Upphandlingsmyndigheten).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Redacción administrativa en sueco: el modelo genera textos limpios y naturales sobre conceptos como el principio de publicidad (offentlighetsprincipen), útil para borradores de comunicaciones oficiales donde el espaciado y la concordancia correctos son críticos.
- Corrección gramatical en pipelines editoriales: gracias al entrenamiento con pares de gramaticalidad y controles sin cambios, puede integrarse como paso de revisión que corrige errores sin reescribir frases ya correctas.
- Generación de JSON con claves en sueco: adecuado para extracción estructurada en aplicaciones donde el esquema de salida debe estar localizado, ya que la micro-evaluación confirma JSON válido tras el ajuste.
- Asistencia en contratación pública: el modelo ha visto 2.023 filas de QA nativo sobre la autoridad sueca de contratación, por lo que puede responder consultas de dominio en ese ámbito con terminología adecuada.
- Prototipado local en Apple Silicon: al ocupar unos 5,5 GB en MLX de 4 bits, permite experimentar con un modelo de 9B en un portátil M5 sin GPU dedicada, con latencia de decenas de segundos por respuesta.
- Investigación en post-entrenamiento eficiente: los adaptadores LoRA y los registros de evaluación antes/después permiten reproducir o continuar el experimento como base para estudios de QLoRA de bajo presupuesto.
- Generación de correos y comunicaciones vecinales: la evaluación muestra correos coherentes sin palabras corruptas, aplicable a plantillas de comunicación de comunidades de propietarios (BRF) en Suecia.

## Benchmarks y rendimiento

| Metrica / sonda | Base (Propella-Excellent-v0.2 4-bit) | Hemma v0.1 |
|---|---|---|
| Sv-BLiMP (20 pares gramaticales) | 10/20 (50,0 %) | 10/20 (50,0 %) |
| Swedish Facts (15 preguntas) | 1/15 (6,7 %) | 1/15 (6,7 %) |
| `no_overedit` | Frase sin cambios exacta | Frase sin cambios exacta |
| `sv_json` | Claves JSON en sueco válidas | Claves JSON en sueco válidas |
| `plain_gov` (Offentlighetsprincipen) | Espaciado roto ("ochförtroendet") | Sueco limpio y natural, 3 frases |
| `natural_email` (BRF) | Palabras corruptas ("medduta er", "gemensammavättstugna") | Correo coherente sin palabras corruptas |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: unos 5,5 GB para los pesos MLX de 4 bits; el entrenamiento se realizó con 32 GB de memoria unificada en un M5.
- GPU recomendadas: Apple Silicon (M5 probado; M1/M2/M3/M4 con memoria suficiente deberían poder ejecutarlo mediante MLX). Para GPU NVIDIA no se proporcionan pesos GGUF ni instrucciones específicas.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 8-16 GB de memoria unificada para inferencia; en NVIDIA requeriría conversión a otro formato, no incluida en el repo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado); vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput: la micro-evaluación completa se ejecuta en menos de 40 segundos en un M5; el entrenamiento alcanzó unos 158 tokens por segundo. No hay cifras de inferencia por token publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hemma v0.1 | 9,1B denso | No disponible | sv, en | Apache 2.0 | Ajuste QLoRA experimental, pesos MLX 4-bit |
| Prelude-SFT-Propella-Excellent-v0.2 (base) | 9,1B denso | No disponible | sv, en (EU) | No disponible en la información | Modelo base sin el ajuste Hemma |
| Otros modelos suecos de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (Part 1): solo 426.900 tokens y 19,4 millones de parámetros LoRA entrenados; no debe considerarse un modelo final.
- No mejora la discriminación gramatical profunda: Sv-BLiMP se mantiene en 10/20, idéntico al modelo base.
- El recuerdo factual sobre Suecia es muy bajo: 1/15 en Swedish Facts, sin mejora respecto a la base.
- Riesgo de alucinación en datos factuales y de dominio no cubiertos por la mezcla SFT, dado el escaso volumen de entrenamiento.
- Cobertura limitada a sueco e inglés; otros idiomas no están soportados de forma declarada.
- La longitud de contexto efectiva no está documentada en la información disponible.
- El formato principal es MLX, orientado a Apple Silicon; el despliegue en infraestructura NVIDIA requiere conversión no incluida.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo es experimental y no se han publicado evaluaciones de seguridad, sesgos ni robustez en producción.
- La evaluación se basa en sondas micro (20 y 15 ejemplos), por lo que las conclusiones sobre calidad tienen baja significación estadística.

## Enlaces

- Hugging Face: https://huggingface.co/RenaissanceLabsEU/prelude-9b-sv-hemma-v0.1
- Modelo base: https://huggingface.co/openeurollm/Prelude-SFT-Propella-Excellent-v0.2
- Dataset de QA de contratación pública: https://huggingface.co/datasets/tomdickson/upphandlingsmyndigheten-qa
- Dataset de pares gramaticales: https://huggingface.co/datasets/KeTuTu/swedish-grammaticality-pairs
- Dataset sintético multilingüe: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1
- Conjunto de evaluación Sv-BLiMP: https://huggingface.co/datasets/Tarnyd/sv-blimp
- Conjunto de evaluación Swedish Facts: https://huggingface.co/datasets/liu-nlp/swedish-facts-v1
- Librería de inferencia MLX: https://github.com/ml-explore/mlx-lm
