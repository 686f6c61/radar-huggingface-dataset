# Shshdu/L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-HORROR-R1-Uncensored-36B-GGUF

## Resumen

L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-HORROR-R1-Uncensored-36B-GGUF es una fusión de tipo Mixture of Experts publicada por el usuario Shshdu a partir del modelo DavidAU/L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-Hermes-R1-Uncensored-36B, del cual solo se cambia la variante de cuantización (imatrix orientada a horror). Se trata de un modelo de generación de texto para escritura creativa, ficción, terror y roleplay, derivado de Llama 3.1 8B y reconstruido como MoE de seis expertos de 8B mediante mergekit.

El modelo combina seis instancias de 8B convertidas a razonamiento DeepHermes (NousResearch) en una configuración MoE de 6x8B, con 48B de parámetros reales y unos 36,2B de "peso" efectivo según los metadatos del Hub. Conserva ventana de contexto de 128k y añade un imatrix propio ("Horror") que tiñe el estilo hacia el terror y refuerza el seguimiento de instrucciones en cuantizaciones bajas.

Es relevante para quien busca un modelo local sin censura en GGUF para narrativa y roleplay con razonamiento activable. Es un artefacto experimental (0 descargas, 0 likes en el momento de la consulta), con comportamiento declarado errático (generaciones muy largas, exige temperaturas altas), por lo que debe tratarse como candidato a evaluación, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (6 expertos x 8B) sobre base transformer Llama 3.1, razonamiento DeepHermes |
| Parámetros totales | 36.216.770.624 (36,2B "de peso"); el autor indica 48B reales en seis expertos de 8B |
| Parámetros activos | No disponible (el autor afirma que los seis expertos están activados) |
| Longitud de contexto | 128k |
| Tipos de cuantización | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q2_K_S, IQ2_S, Q2_K, IQ2_M, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

El autor describe una fusión MoE construida con mergekit a partir de seis modelos de 8B de la familia Llama 3.1, todos convertidos a razonamiento DeepHermes. La técnica de razonamiento procede de NousResearch/DeepHermes-3-Llama-3-8B-Preview y se aplica con etiquetas think activables mediante system prompt; el autor estima que conserva entre el 50% y el 67% de la capacidad de razonamiento del original. No se publican detalles sobre el cómputo de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

La innovación diferencial de esta versión es el "Horror Imatrix", un dataset de calibración construido por DavidAU a partir de "Grand Horror 16B" que se usa para generar los ficheros GGUF. Según la model card, este imatrix mejora función general, seguimiento de instrucciones y calidad de salida, y añade un matiz estilístico de terror que se percibe más en cuantizaciones IQ4/Q4 y menores. El autor recomienda IQ3/IQ4 para uso creativo y Q5/Q6/Q8 para uso general.

## Capacidades

- Generación de texto narrativo y prosa detallada en todos los géneros (ficción, ciencia ficción, romance, terror).
- Generación de tramas, subtramas, escenas y continuaciones de historia.
- Roleplay conversacional, con etiqueta explícita de compatibilidad con frontends de SillyTavern.
- Modo de razonamiento variable ("Dark Reasoning") activable o desactivable por system prompt, con etiquetas think.
- Escritura sin filtros de contenido (NSFW, terror gráfico, lenguaje sobrante), declarada como no apta para todas las audiencias.
- Ventana larga de 128k tokens para continuaciones extensas y contextos de historia largos.
- Plantilla de chat instruct: requiere la plantilla Llama 3 Instruct.
- Sin capacidades multimodales: no se declaran visión ni audio.

## Casos de uso

- Roleplay en frontends locales (SillyTavern u equivalentes): el modelo está etiquetado y probado para este escenario, tolera system prompts largos de personaje y mantiene 128k de contexto para conversaciones de decenas de miles de tokens con historia previa.
- Escritura de ficción de terror en local: el imatrix de horror inclina el estilo hacia prosa oscura y detallada, y el autor señala que las cuantizaciones IQ4/NL/Q4 amplifican ese matiz, lo que permite generar relatos coherentes con el género sin reentrenar.
- Generación de tramas y subtramas para narrativa larga: el contexto de 128k permite volcar un esquema de novela completo y pedir expansión de escenas concretas, manteniendo continuidad de argumento.
- Continuación de escenas en proyectos de escritura: con prompt de sistema instruct, el modelo continúa párrafos y diálogos respetando voz y tono; el autor advierte que puede producir salidas muy largas, por lo que conviene fijar límite de tokens.
- Generación de material para juegos de mesa o módulos de rol: descripciones de personajes, trasfondos y encuentros con tono de terror; el modelo admite permisividad de contenido adulto, útil para escenarios de horror maduro.
- Experimentación en investigación sobre fusiones MoE: el artefacto sirve como caso de estudio de mergekit con seis expertos de 8B y de calibración con imatrix temático, para evaluar impacto en calidad y seguimiento de instrucciones en cuantizaciones bajas.
- Despliegue de chat sin censura en entornos privados: al estar en GGUF con licencia Apache 2.0 y admitir llama.cpp, puede ejecutarse en máquina personal con GPU de consumo para chats conversacionales sin salida al exterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K u otras pruebas; solo indica de forma cualitativa que conserva entre el 50% y el 67% de la capacidad de razonamiento del DeepHermes original y que las cuantizaciones IQ2 son aceptables mientras que IQ3 y superiores son sólidas.

## Requisitos de hardware

- Tamaño de pesos: 36,2B parámetros. En F16 serían aproximadamente 72 GB de VRAM; en Q8_0 unos 38 GB; Q6_K en torno a 30 GB; Q5_K_M cerca de 25 GB; Q4_K_M alrededor de 21 GB; IQ4_XS/IQ4_NL en el orden de 19-20 GB; Q3/IQ3 entre 15 y 17 GB; IQ2 entre 12 y 14 GB; IQ1 por debajo de 10 GB.
- GPU recomendadas para cuantizaciones altas: A100 80GB, H100 80GB o dos RTX 3090/4090 en configuración multi-GPU.
- GPU de consumo: cabe en una RTX 4090/3090 (24 GB) usando Q4_K_M o inferiores; en GPUs de 16 GB con IQ3 o IQ2; en 12 GB solo con IQ2/IQ1, con degradación declarada.
- Opciones de despliegue: llama.cpp y derivados (LM Studio, KoboldCpp), y Ollama/llama-server mediante GGUF; vLLM y TGI no son compatibles con GGUF en su forma estándar sin conversión previa a safetensors.
- El repositorio ocupa 245,8 GB porque contiene todas las cuantizaciones publicadas; solo hay que descargar el archivo GGUF elegido.
- Latencia y throughput: no disponible. El autor advierte que el modelo tiende a generaciones muy largas con alta temperatura, lo que penaliza el rendimiento práctico en tokens por segundo percibidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-HORROR-R1-Uncensored-36B-GGUF | 36,2B (48B reales en 6x8B) | 128k | Apache 2.0 | Escritura creativa, terror, roleplay sin censura, GGUF imatrix | Hugging Face, autor Shshdu |
| DavidAU/L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-Hermes-R1-Uncensored-36B | 36,2B (48B reales) | 128k | Apache 2.0 | Igual, sin el imatrix de terror | Hugging Face, autor DavidAU |
| NousResearch/DeepHermes-3-Llama-3-8B-Preview | 8B | No disponible | No disponible | Razonamiento activable sobre Llama 3 8B | Hugging Face |
| Grand Horror 16B (DavidAU) | 16B | No disponible | No disponible | Horror creativo; base del imatrix de este modelo | Hugging Face, autor DavidAU |

## Limitaciones y advertencias

- Contenido explícito: la model card marca NSFW, terror gráfico, lenguaje sobrante y ausencia de censura; no es apto para despliegue público abierto sin moderación.
- Alucinación: modelo fusionado sin benchmarks publicados; puede generar hechos inexistentes, especialmente al extender textos largos.
- Solo inglés: el autor declara únicamente idioma en; no hay garantía de calidad en castellano.
- Comportamiento errático: el autor lo describe como "diamante en bruto", con generaciones extremadamente largas y necesidad de temperaturas altas (1,2+, 2,2+); a temperatures bajas el resultado se degrada.
- Dependencia de system prompt: el razonamiento solo se activa con system prompts específicos; sin ellos el modelo funciona como instruct más limitado.
- Plantilla obligatoria: requiere la plantilla Llama 3 Instruct; usar otra plantilla degrada el seguimiento de instrucciones.
- Cuantización: por debajo de Q4 los estilos cambian; IQ2 es el límite de calidad aceptable y el imatrix de horror se difumina en cuantizaciones altas.
- Licencia: Apache 2.0 heredada de la base Declarada, pero la ascendencia incluye modelos derivados de Llama 3.1, por lo que conviene revisar la cadena de licencias antes de uso comercial; no se aporta análisis legal en la model card.
- Repositorio recién creado (mismo día) con 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad ni mantenimiento.
- Consumo de disco: 245,8 GB de repo; el tamaño por archivo GGUF según cuantización es alto para equipos modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shshdu/L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-HORROR-R1-Uncensored-36B-GGUF
- Modelo base: https://huggingface.co/DavidAU/L3.1-MOE-6X8B-Dark-Reasoning-Dantes-Peak-Hermes-R1-Uncensored-36B
- Perfil del autor de la base: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelo de referencia DeepHermes (técnica de razonamiento): https://huggingface.co/NousResearch/DeepHermes-3-Llama-3-8B-Preview
- Página de soporte y FAQs de DavidAU: https://huggingface.co/DavidAU/support
