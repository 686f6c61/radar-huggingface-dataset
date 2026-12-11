# Synapsr/troer-pro-v2

## Resumen

Troer Pro v0.2 es un adaptador LoRA (PEFT) para traducción automática entre bretón (incluyendo las variantes gwenedeg/vannetais y el estándar peurunvan) y gallo, en ambos sentidos respecto al francés. Lo desarrolla Synapsr y se construye sobre el modelo base google/madlad400-3b-mt, un encoder-decoder T5 de 3B parámetros con licencia Apache 2.0. El paquete de pesos del adaptador ocupa unos 0,4 GB, lo que permite desplegarlo sobre el modelo base sin duplicar los 3B parámetros completos.

El modelo aborda un problema concreto: la cobertura muy limitada de las lenguas minoritarias de Bretaña en los sistemas de traducción comerciales. Según la model card, DeepL y NLLB-200 no soportan bretón, y Google Translate no cubre el gallo. Troer Pro v0.2 se presenta como una alternativa de pesos abiertos, con licencia Apache 2.0 y ejecución local, que además cubre el gallo y la variante vannetais, ausentes en la mayoría de herramientas.

La relevancia actual reside en su rendimiento declarado frente a herramientas establecidas en bretón: en la suite BrezhBench v1 obtiene un chrF++ global de 50,02, por encima de Google Translate (50,09 en la comparativa del autor, prácticamente empatado) y muy por encima del modelo base MADLAD-400 3B sin ajustar (26,73). Es, por tanto, un ejemplo de ajuste fino eficiente de un modelo multilingüe grande para un dominio lingüístico de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5 (MADLAD-400 3B) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA se distribuye aparte (repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del runtime sobre el modelo base) |
| Idiomas soportados | Bretón (peurunvan, gwenedeg/vannetais), gallo y francés (br, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar google/madlad400-3b-mt |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/madlad400-3b-mt, un transformer encoder-decoder de la familia T5 con 3B parámetros, preentrenado de forma multilingüe sobre aproximadamente 400 idiomas. El adaptador modifica los pesos del modelo base para especializarlo en el par bretón/gallo-francés, sin reentrenar la totalidad de los 3B parámetros. La model card menciona el uso de un corpus propio denominado Mega-Corpus v6, con 590.449 filas, y un mecanismo de auditoría de fuga de datos (LeakageFirewall) que verifica que las frases de evaluación no aparezcan en el conjunto de entrenamiento.

No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí destaca la evaluación con fuga cero sobre las suites BrezhBench v1 y BOUQuET, y menciona variantes posteriores (Troer Max v0.4 y v0.5) con configuraciones de 48 capas y TEaR-v2, pero esos detalles corresponden a otros modelos de la familia, no a esta versión v0.2.

## Capacidades

- Traducción automática bidireccional bretón-francés y gallo-francés.
- Cobertura de variantes dialectales del bretón: peurunvan (estándar), gwenedeg/vannetais y registro oral/radio (KLT).
- Manejo de mutaciones consonánticas y sintaxis del bretón, con una puntuación declarada de fidelidad gramatical simbólica del 99,17 %.
- Traducción de terminología especializada y topónimos.
- Traducción de texto en ocho dominios reales según la evaluación BOUQuET: conversación, instrucciones, redes sociales, web, narración, reflexión y comentarios.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción de documentación oficial y administrativa al bretón: el modelo cubre el estándar peurunvan con chrF++ de 63,2, adecuado para producir borradores que un revisor humano valide antes de su publicación.
- Localización de sitios web y aplicaciones al bretón y al gallo: al ejecutarse en local sobre un modelo de 3B, permite procesar grandes volúmenes de cadenas sin enviar contenido a servicios en la nube.
- Subtitulado y transcripción de radio en bretón oral: la pista de evaluación "Oral Radio / KLT" (chrF++ 35,91) indica que puede asistir en la traducción de registros orales, aunque con calidad inferior a la del texto estándar.
- Preservación y estudio del gallo: es una de las pocas opciones abiertas con cobertura de gallo (chrF++ 35,83), útil para proyectos de documentación lingüística de la Haute-Bretagne.
- Traducción de contenido comunitario y redes sociales: la evaluación BOUQuET incluye dominios de conversación y comentarios, por lo que encaja en moderación o adaptación de contenido generado por usuarios.
- Investigación en traducción de lenguas de bajos recursos: al ser un adaptador LoRA Apache 2.0 sobre un modelo base abierto, sirve como punto de partida reproducible para experimentos de ajuste fino y comparación de metodologías.
- Integración en herramientas de escritura para hablantes de bretón: el tamaño de 3B permite desplegarlo en una GPU de consumo y ofrecer traducción asistida en tiempo casi real dentro de un editor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en la suite BrezhBench v1, con 48 ítems y seis pistas:

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 ítems) | 50,02 |
| BLEU global (6 pistas, 48 ítems) | 27,21 |
| Fidelidad gramatical simbólica | 99,17 |
| chrF++ solo bretón (40 ítems) | 52,60 |
| chrF++ peurunvan (estándar) | 63,20 |
| chrF++ mutaciones y sintaxis | 72,41 |
| chrF++ oral/radio (KLT) | 35,91 |
| chrF++ vannetais (gwenedeg) | 27,80 |
| chrF++ terminología y topónimos | 65,76 |
| chrF++ gallo (Haute-Bretagne) | 35,83 |

Evaluación externa en Meta/Mozilla BOUQuET (bre_Latn ↔ fra_Latn, subconjunto de 200 frases, ocho dominios, sin solapamiento con entrenamiento):

| Metrica | Valor |
|---|---|
| chrF++ global (200) | 40,31 |
| BLEU global (200) | 18,99 |
| chrF++ BR → FR | 44,55 |
| chrF++ FR → BR | 35,73 |

Comparativa del autor en BrezhBench v1 (chrF++ global sobre 48 ítems):

| Solucion | Global 48 | Breton 40 | Gallo |
|---|---:|---:|---:|
| Synapsr Troer Max v0.4 | 63,73 | 68,74 | 36,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | N/A |
| Google Translate | 50,09 | 57,30 | N/A |
| Synapsr Troer Pro v0.2 (este modelo) | 50,02 | 52,60 | 35,8 |
| Synapsr Troer Mini v0.2 (484M) | 48,44 | 52,46 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | N/A |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | N/A |
| Apertium | 12,63 | 14,71 | N/A |

## Requisitos de hardware

- El adaptador ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base MADLAD-400 3B completo.
- En precisión fp16, el modelo base necesita aproximadamente 6 GB de VRAM, más el espacio para activaciones y caché; en cuantización de 8 bits baja a unos 3-4 GB y en 4 bits a unos 2 GB, aunque estas cifras son estimaciones y no aparecen en la información proporcionada.
- Cabe en GPUs de consumo como la RTX 3060 de 12 GB, la RTX 4070 o la RTX 4090; para despliegues de mayor volumen se recomienda A100 o H100.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, y runtimes de inferencia compatibles con modelos T5 (por ejemplo TGI o vLLM); llama.cpp y Ollama no están confirmados para este adaptador en la información disponible.
- No se publican datos de latencia ni de throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | chrF++ global (BrezhBench 48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Pro v0.2 | 3B (LoRA) | br, gwenedeg, gallo ↔ fr | 50,02 | Apache 2.0 | Pesos abiertos en HF |
| Troer Mini v0.2 | 484M | br, gallo ↔ fr | 48,44 | MIT | Pesos abiertos en HF |
| Google MADLAD-400 3B (base) | 3B | multilingüe, sin gallo | 26,73 | Apache 2.0 | Pesos abiertos |
| lgrobol M2M-100 418M | 418M | solo BR → FR | 30,08 | Abierta | Pesos abiertos en HF |
| Google Translate | No disponible | br, sin gallo | 50,09 | Propietaria | Solo API en la nube |

Frente a su modelo base, el ajuste LoRA multiplica por casi dos el chrF++ en bretón. Frente a Google Translate queda prácticamente empatado en la métrica global, pero añade gallo, variantes dialectales y ejecución local. Troer Mini v0.2 es la alternativa ligera de la misma familia para CPU o móvil, con menor cobertura del gallo.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; conviene tratarlos con cautela hasta que exista una evaluación independiente.
- El rendimiento en vannetais (chrF++ 27,8) y en gallo (35,83) es notablemente inferior al del bretón estándar (63,2), por lo que estos registros requieren revisión humana.
- El registro oral y radio (35,91) también presenta una calidad claramente inferior al texto escrito estándar.
- Riesgo de alucinación y de traducciones gramaticalmente plausibles pero semánticamente incorrectas, especialmente en terminología muy específica o en frases ambiguas.
- El modelo solo cubre bretón, gallo y francés; no debe esperarse calidad en otros pares lingüísticos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el adaptador depende del modelo base MADLAD-400 3B, cuya licencia también debe respetarse.
- No se documentan sesgos específicos ni limitaciones de longitud de contexto en la información disponible.
- La fecha de creación del repositorio (2026) y el bajo número de descargas (20) sugieren un proyecto reciente y poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-pro-v2
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Dataset de evaluación BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluación citado en la model card: eval/benchmark_competitors_48.json y eval/benchmark_bouquet_200.json (dentro del repositorio del modelo)
- Portal OPAB (herramienta comparada): https://niverel.brezhoneg.bzh
- Adaptador M2M-100 comparado: https://huggingface.co/lgrobol/m2m100_418M_br_fr
