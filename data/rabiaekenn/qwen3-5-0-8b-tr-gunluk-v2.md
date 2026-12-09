# rabiaekenn/qwen3.5-0.8b-tr-gunluk-v2

## Resumen

rabiaekenn/qwen3.5-0.8b-tr-gunluk-v2 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a mejorar la tokenizacion del turco coloquial. El trabajo, firmado por Rabia Ceyda Eken dentro de la iniciativa "Magibu Türkçe tokenizer", no busca mejorar las capacidades generales del modelo, sino responder a una pregunta experimental concreta: si al ampliar el vocabulario del tokenizador con palabras turcas frecuentes en redes sociales, el modelo llega a utilizar realmente esos tokens nuevos durante la generacion.

La version v2 corrige un fallo de la v1: alli solo se anadieron formas en minuscula, mientras que el modelo escribe en mayuscula y a inicio de frase, por lo que los tokens practicamente nunca se activaban. En v2 se incorporan 65 formas objetivo (minuscula con espacio, mayuscula con espacio y mayuscula sin espacio inicial) sobre 20 palabras turcas de uso diario y de futbol, lo que supone 102 tokens nuevos contando formas intermedias. El entrenamiento combina una fase de warmup con el cuerpo del modelo congelado y una fase de SFT sobre datos de instrucciones en turco.

El resultado es un modelo de investigacion util para estudiar dinamicas de expansion de vocabulario y sesgos de tokenizacion en lenguas morfologicamente ricas como el turco, no un modelo de produccion generalista. Con unos 752 millones de parametros, licencia Apache 2.0 y un repositorio de 1,5 GB, su interes es metodologico y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun el campo qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr); el modelo base soporta multilingue, pero el ajuste se centra en turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de unos 752 millones de parametros. La innovacion principal no esta en la arquitectura sino en el tokenizador: en lugar de usar `add_tokens`, cada forma nueva se inserta como una cadena de merges anadida al final de la lista de merges, de modo que la segmentacion de los tokens preexistentes no se altera y se preservan los IDs especiales de Qwen. Los embeddings de los tokens nuevos se inicializan por FVT (promedio de los embeddings de sus fragmentos constituyentes).

El entrenamiento tiene dos fases. Primero, un warmup con el cuerpo del modelo congelado en el que solo se actualizan las filas de embedding de los tokens nuevos (4096 fragmentos, 128 pasos). Despues, un SFT sobre el corpus turco Atlas Instruct: 4000 ejemplos, 248 pasos y tasa de aprendizaje 1e-5. Los datos de calibracion y ajuste provienen de yankihue/tweets-turkish, ozertuu/eksiSozlukScrapy y AlicanKiraz0/Turkce-Atlas-Instruct. Un hallazgo relevante del autor es que varias formas en mayuscula (Türkiye, İstanbul, Avrupa, AKP, İşte, Senin) ya eran token unico en el tokenizador original de Qwen, por lo que no se anadieron.

## Capacidades

- Generacion de texto en turco coloquial y de redes sociales (tuits, Ekşi Sözlük).
- Continuacion de texto con vocabulario turco ampliado en formas en minuscula y mayuscula.
- Conversacion de un turno corto en turco (evaluada con 12 preguntas manuales).
- Uso efectivo de tokens nuevos en generacion libre: 73 % en minuscula y 83 % en mayuscula/inicio de frase en continuacion de texto.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (razonamiento y codigo basicos), aunque no evaluadas en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Investigacion sobre tokenizacion de lenguas aglutinantes: el modelo sirve como banco de pruebas controlado para medir si la expansion de vocabulario se traduce en uso real de los tokens, con metricas de probabilidad por contexto documentadas.
- Analisis de sentimiento y opinion en turco informal: entrenado con tuits y Ekşi Sözlük, puede procesar jerga y formas coloquiales que los tokenizadores estandar fragmentan en exceso.
- Prototipado de chatbots de tematica futbolistica: las palabras fenerbahçe, galatasaray y şampiyon son las que mejor funcionan con los tokens nuevos, lo que encaja con asistentes de contenido deportivo.
- Estudio de sesgos de sobreajuste lexico: el autor documenta una sobreutilizacion de terminos de futbol (hasta 5 veces la frecuencia real), util para investigar como el SFT desbalanceado distorsiona la distribucion del lenguaje.
- Experimentos de eficiencia de tokenizacion: medir el ahorro de tokens por palabra y su impacto en coste de inferencia en lenguas con alta fragmentacion.
- Docencia y reproduccion de pipelines de expansion de vocabulario: el repositorio incluye scripts de evaluacion (test_sonuclari) que sirven como ejemplo practico de validacion de tokens nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta metricas propias de uso de tokens:

| Metrica | Resultado |
|---|---|
| Uso de token nuevo, continuacion de texto en minuscula | 36 de 49 (73 %) |
| Uso de token nuevo, continuacion en mayuscula/inicio de frase | 5 de 6 (83 %) |
| Uso de token nuevo, chat en minuscula | 7 de 10 (70 %) |
| Uso de token nuevo, chat en mayuscula/inicio de frase | 2 de 7 (29 %) |
| Frecuencia de palabras objetivo por 1000 caracteres (texto real) | 1,79 |
| Frecuencia en Qwen original | 1,40 |
| Frecuencia en modelo SFT | 2,22 (aprox. 1,24x la real) |
| Impacto en ingles (BPC en Wikipedia tras SFT) | +0,45 % |

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,5 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Cuantizado a 8 bits o 4 bits (si se generan pesos GGUF, no publicados en el repo), cabria en GPUs integradas y en CPU.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes; el modelo es pequeno y no requiere hardware de datacenter.
- Despliegue: transformers con safetensors; vLLM, TGI, llama.cpp u Ollama requeririan conversion a los formatos correspondientes, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| qwen3.5-0.8b-tr-gunluk-v2 | 752 M | no disponible | Expansion de tokenizador turco | Apache 2.0 |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Modelo generalista multilingue | Apache 2.0 |
| qwen3.5-0.8b-tr-gunluk-20token (v1) | 0,8 B | no disponible | Expansion de tokenizador (solo minusculas) | Apache 2.0 |

No se dispone de datos de rendimiento comparativo con otros ajustes turcos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste lexico: el modelo SFT escribe las palabras objetivo un 24 % mas de lo que aparecen en texto real, y hasta 5 veces mas en el caso de terminos de futbol.
- Uso inconsistente de tokens nuevos: "senin" se escribio 11 veces sin emplear nunca el token nuevo; el token de "İstanbul" a inicio de frase tampoco se activa en chat (solo 29 % de acierto en mayusculas).
- Degradacion en ingles: el SFT incrementa el BPC en Wikipedia inglesa un 0,45 %, lo que indica perdida de calidad fuera del turco.
- Los embeddings de los tokens nuevos son aproximadamente un 25 % mas pequenos que los de los tokens originales por efecto del promedio FVT, lo que puede infravalorar su probabilidad.
- Modelo de investigacion con 35 descargas y sin senales de validacion externa; no recomendado para produccion sin evaluacion propia.
- El ajuste se limita al turco y a un conjunto cerrado de 20 palabras; no mejora la competencia general del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de origen deben verificarse por separado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabiaekenn/qwen3.5-0.8b-tr-gunluk-v2
- Version anterior v1: https://huggingface.co/rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset yankihue/tweets-turkish: https://huggingface.co/datasets/yankihue/tweets-turkish
- Dataset ozertuu/eksiSozlukScrapy: https://huggingface.co/datasets/ozertuu/eksiSozlukScrapy
- Dataset AlicanKiraz0/Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
