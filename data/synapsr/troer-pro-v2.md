# Synapsr/troer-pro-v2

## Resumen

Troer Pro v2 es un adaptador de traducción automática para bretón (incluida la variante gwenedeg o vannetais) y gallo hacia y desde francés, desarrollado por Synapsr. Se distribuye como un adaptador PEFT (LoRA) sobre el modelo base google/madlad400-3b-mt, un encoder-decoder T5 de 3.000 millones de parámetros, y se publica bajo licencia Apache 2.0 con un paquete de pesos de aproximadamente 0,4 GB. La versión etiquetada es v2.0.0, presentada por el autor como la release de producción recomendada de la familia Troer.

El modelo aborda un nicho con poca cobertura comercial: la traducción entre francés y las lenguas regionales de Bretaña, incluyendo la variante dialectal vannetais y el gallo de Alta Bretaña, que herramientas como DeepL o NLLB-200 no soportan. Frente al modelo base MADLAD-400 3B sin ajustar, el autor declara mejoras sustanciales en chrF++ sobre el conjunto de evaluación BrezhBench v1 (50,02 global frente a 26,73 del base).

La relevancia actual reside en que combina licencia permisiva (Apache 2.0), un tamaño manejable para despliegue en GPU de consumo y cobertura de dialectos que las soluciones propietarias ignoran. No obstante, los resultados proceden de conjuntos de evaluación pequeños (48 y 200 frases) y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5 (base google/madlad400-3b-mt) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Bretón (peurunvan, gwenedeg/vannetais), gallo y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/madlad400-3b-mt |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | translation |
| Biblioteca | peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre google/madlad400-3b-mt, un transformer encoder-decoder de la familia T5 con 3.000 millones de parámetros. MADLAD-400 fue preentrenado de forma multilingüe sobre datos web masivos; el ajuste fino con LoRA especializa ese conocimiento hacia el par bretón-francés y gallo-francés sin modificar los pesos originales del modelo base. El paquete distribuido contiene únicamente los pesos del adaptador (0,4 GB), por lo que la inferencia requiere descargar el modelo base completo.

El autor menciona un corpus de entrenamiento denominado Mega-Corpus v6, con 590.449 filas, y afirma haber aplicado un filtro de fuga de datos (LeakageFirewall) para garantizar que los conjuntos de evaluación no solapen con el entrenamiento. No se detalla en la información disponible la composición exacta del corpus, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención más allá de las propias del modelo base T5.

## Capacidades

- Traducción automática bidireccional entre bretón y francés, y entre gallo y francés.
- Cobertura de la ortografía estándar peurunvan y de la variante dialectal gwenedeg (vannetais).
- Manejo de mutaciones consonánticas y sintaxis del bretón, con una puntuación declarada de fidelidad gramatical simbólica del 99,17.
- Traducción de terminología y topónimos (chrF++ de 65,76 en esa categoría según el autor).
- Procesamiento de registros orales y radiofónicos en la variante KLT, aunque con rendimiento notablemente inferior (chrF++ de 35,91).
- Traducción de textos del dominio cotidiano, conversacional, instructivo y de redes sociales, según la evaluación sobre BOUQuET.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Localización de sitios web institucionales bilingües: traducción de contenido administrativo y cultural del francés al bretón estándar (peurunvan), donde el modelo alcanza su mejor chrF++ declarado (63,2).
- Traducción de documentación y señalética para colectividades bretonas: el soporte de terminología y topónimos (chrF++ de 65,76) lo hace adecuado para nombres de lugares y vocabulario especializado.
- Preservación y accesibilidad de patrimonio oral: transcripción y traducción de entrevistas radiofónicas en KLT, asumiendo una calidad menor (chrF++ de 35,91) que requiere revisión humana.
- Atención al ciudadano en bretón: integración en formularios o chatbots que traduzcan consultas en francés a bretón y viceversa, con el modelo desplegado en local para evitar dependencias de servicios en la nube que no cubren la lengua.
- Traducción de contenido para redes sociales y comunidades locales: el modelo rinde de forma razonable en dominios conversacionales y de comentarios según la evaluación BOUQuET.
- Investigación lingüística sobre el gallo: única opción open source declarada con cobertura de gallo (chrF++ de 35,83), útil para estudios comparativos y para generar corpus paralelos preliminares.
- Despliegue en infraestructura propia: al ser un adaptador sobre un T5 de 3B con licencia Apache 2.0, puede ejecutarse en servidores con una sola GPU para pipelines de traducción por lotes sin coste por token.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Conjunto BrezhBench v1 (48 ítems, 6 pistas):

| Metrica | Valor |
|---|---|
| chrF++ global (48 ítems) | 50,02 |
| BLEU global (48 ítems) | 27,21 |
| Fidelidad gramatical simbólica | 99,17 |
| chrF++ solo bretón (40 ítems) | 52,60 |
| chrF++ peurunvan (estándar) | 63,20 |
| chrF++ mutaciones y sintaxis | 72,41 |
| chrF++ oral/radio (KLT) | 35,91 |
| chrF++ vannetais (gwenedeg) | 27,80 |
| chrF++ terminología y topónimos | 65,76 |
| chrF++ gallo | 35,83 |

Conjunto Meta/Mozilla BOUQuET (bre_Latn ↔ fra_Latn, test-200, 8 dominios):

| Metrica | Valor |
|---|---|
| chrF++ global (200) | 40,31 |
| BLEU global (200) | 18,99 |
| chrF++ BR → FR | 44,55 |
| chrF++ FR → BR | 35,73 |

Comparativa declarada por el autor en BrezhBench v1 (chrF++ global / solo bretón):

| Solución | Global 48 | Bretón 40 |
|---|---|---|
| Synapsr Troer Max v4 | 63,73 | 68,74 |
| Synapsr Troer Max v5 | 59,42 | 63,30 |
| Portail OPAB (2026) | 54,29 | 62,11 |
| Google Translate | 50,09 | 57,30 |
| Troer Pro v2 (este modelo) | 50,02 | 52,60 |
| Troer Mini v2 (484M) | 48,44 | 52,46 |
| lgrobol M2M-100 418M | 30,08 | 31,61 |
| TranslateGemma-12B (base) | 30,02 | 30,31 |
| Google MADLAD-400 3B | 26,73 | 26,65 |
| Apertium | 12,63 | 14,71 |

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero la inferencia requiere cargar el modelo base MADLAD-400 3B completo.
- VRAM estimada: en fp16, aproximadamente 6-7 GB para los pesos del modelo base más memoria para activaciones; en int8, alrededor de 3-4 GB; en int4, en torno a 2 GB.
- Cabe en GPU de consumo: una RTX 3060 de 12 GB o una RTX 4090 de 24 GB pueden ejecutar el modelo en fp16 sin problema.
- GPU profesionales recomendadas para producción: A100, H100 o L4 para mayor throughput en lotes.
- Opciones de despliegue: al ser un adaptador PEFT sobre T5, puede servirse con la librería transformers (cargando base y adaptador), con TGI o con vLLM si se fusiona el adaptador en los pesos; llama.cpp y Ollama requerirían convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ global (BrezhBench 48) | Licencia | Cobertura gallo |
|---|---|---|---|---|---|
| Troer Pro v2 | 3B (LoRA) | No disponible | 50,02 | Apache 2.0 | Sí |
| Google MADLAD-400 3B | 3B | No disponible | 26,73 | Apache 2.0 | No |
| lgrobol M2M-100 418M | 418M | No disponible | 30,08 | No disponible | No |
| Troer Mini v2 | 484M | No disponible | 48,44 | MIT | Sí |
| Google Translate | Propietario | No disponible | 50,09 | Propietario | No |

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor, con conjuntos pequeños (48 y 200 frases) y marcados como no verificados; deben tomarse como indicativos.
- El rendimiento en vannetais (gwenedeg) es bajo (chrF++ de 27,8) y en gallo moderado-bajo (35,83), por lo que la calidad en esas variantes requiere revisión humana.
- El registro oral y radiofónico en KLT obtiene chrF++ de 35,91, claramente inferior al texto estándar.
- No se documentan sesgos específicos, pero al derivar de un modelo preentrenado con datos web masivos puede heredar sesgos de ese corpus.
- Riesgo de alucinación y de traducciones fluentes pero inexactas, especialmente en dominios no representados en el corpus de ajuste.
- La longitud de contexto no está documentada; textos largos pueden requerir segmentación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base MADLAD-400 antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-pro-v2
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Dataset de evaluación BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluación del autor: eval/benchmark_competitors_48.json y eval/benchmark_bouquet_200.json (referenciados en la model card, no enlazados de forma directa en la información disponible)
- Portal OPAB citado como referencia: niverel.brezhoneg.bzh
