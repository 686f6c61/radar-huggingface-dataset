# Synapsr/troer-max-v5

## Resumen

Troer Max v5 es un adaptador de traducción automática para bretón (incluyendo la variante vannetés o gwenedeg) y gallo, en ambos sentidos con el francés. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas celtas y de Bretaña, y se distribuye como adaptador PEFT (LoRA/QLoRA) sobre el modelo base google/translategemma-12b-it, de la familia Gemma 3. Resuelve un problema concreto: la cobertura muy limitada o nula que los traductores comerciales y los modelos multilingües generales ofrecen para el bretón y, especialmente, para el gallo y las variantes dialectales.

La versión v5.0.0 se presenta como la release de producción recomendada de la familia Troer. El paquete pesa aproximadamente 1,1 GB y se ejecuta con PEFT y Transformers, con soporte declarado para el runtime TEaR-v2. El modelo declara resultados propios sobre dos conjuntos de evaluación: una suite interna auditada (BrezhBench v1, 48 ítems y 6 pistas dialectales) y el benchmark externo Meta/Mozilla BOUQuET en el par bre_Latn ↔ fra_Latn.

Es relevante ahora porque combina un modelo base grande y multilingüe con un ajuste fino específico y auditado contra fuga de datos, algo poco habitual en lenguas de bajos recursos. La licencia es la de Gemma, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre transformer decoder-only google/translategemma-12b-it (familia Gemma 3) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 12B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; el ajuste se entrenó con QLoRA y el adaptador se distribuye en safetensors |
| Idiomas soportados | Bretón (peurunvan, KLT y gwenedeg/vannetés) y gallo, en ambos sentidos con francés |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en Transformers |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un adaptador de bajo rango (LoRA/QLoRA) que se carga sobre google/translategemma-12b-it. El modelo base es un transformer decoder-only de 12 000 millones de parámetros orientado a traducción, de la familia Gemma 3. El adaptador modifica los pesos del base para especializarlo en el par bretón/gallo ↔ francés, manteniendo el resto de capacidades del modelo original.

El autor declara el uso de un corpus propio, Mega-Corpus v6, con 590 449 filas, y una auditoría de fuga de datos (LeakageFirewall) sobre la totalidad del corpus frente a los conjuntos de evaluación. Las evaluaciones se presentan como libres de solapamiento con el entrenamiento (0 % de overlap declarado). No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El runtime declarado es TEaR-v2, junto con PEFT y Transformers.

## Capacidades

- Traducción automática bidireccional bretón ↔ francés y gallo ↔ francés.
- Cobertura de variantes dialectales del bretón: peurunvan (estándar), KLT (oral/radio) y gwenedeg (vannetés).
- Manejo declarado de mutaciones consonánticas y sintaxis del bretón, con una puntuación de fidelidad gramatical simbólica de 99,64 en la suite interna.
- Traducción de terminología y topónimos (pista específica de la suite BrezhBench).
- Capacidades heredadas del modelo base TranslateGemma-12B (traducción multilingüe general), aunque el ajuste está orientado al par bretón/gallo-francés.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación administrativa y pública al bretón: el adaptador permite traducir textos institucionales francés → bretón con cobertura de terminología y topónimos, útil para oficinas públicas de Bretaña que necesitan versiones bilingües.
- Localización de contenidos web y aplicaciones: integración en pipelines de traducción para generar versiones en bretón estándar (peurunvan) de sitios y aplicaciones, con la ventaja de ejecutarse en local sin depender de APIs comerciales que no cubren el idioma.
- Subtitulado y transcripción de medios en bretón oral: la pista KLT/oral-radio del benchmark sugiere utilidad para traducir contenido radiofónico o audiovisual en bretón hacia francés.
- Preservación y normalización dialectal: traducción de textos en gwenedeg (vannetés) o gallo, variedades que los traductores comerciales no soportan, para proyectos de documentación lingüística y archivo.
- Investigación en lenguas de bajos recursos: servir como referencia reproducible (adaptador abierto con evaluación auditada) para experimentos de ajuste fino y comparación de metodologías en lenguas celtas.
- Traducción asistida para hablantes y estudiantes: herramienta de apoyo en la enseñanza del bretón y el gallo, con salida en francés o en bretón estándar para revisión humana.
- Publicación de contenido cultural y editorial: traducción de artículos, literatura divulgativa o material museístico entre francés y bretón/gallo con control local del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Suite interna BrezhBench v1 (48 ítems, 6 pistas, sin fuga declarada):

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 ítems) | 59,42 |
| BLEU global | 39,73 |
| Fidelidad gramatical simbólica | 99,64 |
| chrF++ solo bretón (40 ítems) | 63,30 |
| chrF++ peurunvan (estándar) | 69,21 |
| chrF++ mutaciones y sintaxis | 81,29 |
| chrF++ oral/radio (KLT) | 54,93 |
| chrF++ vannetés (gwenedeg) | 35,97 |
| chrF++ terminología y topónimos | 78,31 |
| chrF++ gallo (Alta Bretaña) | 38,40 |

Benchmark externo Meta/Mozilla BOUQuET (bre_Latn ↔ fra_Latn, test-200, 8 dominios, sin solapamiento declarado):

| Metrica | Valor |
|---|---|
| chrF++ global (200) | 44,86 |
| BLEU global (200) | 22,07 |
| chrF++ BR → FR | 47,03 |
| chrF++ FR → BR | 42,54 |

Comparativa declarada por el autor en la misma suite BrezhBench v1 de 48 ítems:

| Solucion | Global 48 (chrF++) | Breton 40 | BR → FR | FR → BR | Gallo |
|---|---:|---:|---:|---:|---:|
| Troer Max v4 (Peak) | 63,73 | 68,74 | 72,4 | 67,1 | 36,4 |
| Troer Max v5 (Peak) | 59,42 | 63,30 | 59,0 | 65,2 | 38,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | 54,8 | 65,4 | N/A |
| Google Translate | 50,09 | 57,30 | 45,7 | 62,4 | N/A |
| Troer Pro v2 (3B) | 50,02 | 52,60 | 46,0 | 55,5 | 35,8 |
| Troer Mini v2 (484M) | 48,44 | 52,46 | 67,4 | 45,7 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | 69,6 | — | N/A |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 32,6 | 29,3 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | 29,7 | 25,2 | N/A |
| Apertium (reglas) | 12,63 | 14,71 | 39,6 | — | N/A |

## Requisitos de hardware

- El adaptador pesa aproximadamente 1,1 GB, pero la inferencia requiere cargar el modelo base TranslateGemma-12B completo.
- VRAM estimada para el modelo base en precisión completa (bf16): en torno a 24 GB solo para pesos, más memoria para el contexto y el adaptador; en cuantización de 8 bits, aproximadamente 12-14 GB, y en 4 bits, aproximadamente 7-9 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en precisión completa y mayor throughput; RTX 4090 (24 GB) para bf16 ajustado o cuantización de 8 bits; RTX 3090/4080 y similares con cuantización de 4 bits.
- Cabe en GPU de consumo con cuantización (4 u 8 bits) en tarjetas de 12-24 GB, con margen limitado en las de 12 GB.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador), vLLM con soporte de adaptadores LoRA, y llama.cpp/Ollama si se dispone de una conversión GGUF del modelo base fusionado con el adaptador (no documentada en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ global 48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Max v5 | 12B (base) + adaptador | No disponible | 59,42 | Gemma | Hugging Face (adaptador PEFT) |
| Troer Pro v2 | 3B (T5) | No disponible | 50,02 | Apache-2.0 | Hugging Face |
| Troer Mini v2 | 484M | No disponible | 48,44 | MIT | Hugging Face |
| Google Translate | Propietario | No disponible | 50,09 | Propietaria | API de pago |
| MADLAD-400 3B | 3B | No disponible | 26,73 | Abierta (MADLAD) | Hugging Face |

Troer Max v5 obtiene la mejor puntuación global declarada frente a los traductores comerciales y los modelos multilingües abiertos evaluados, a costa de un mayor requisito de cómputo (base de 12B) y de una licencia Gemma más restrictiva que las alternativas Apache-2.0 o MIT de la propia familia Troer.

## Limitaciones y advertencias

- Los resultados de los benchmarks están declarados por el autor y marcados como no verificados; no se han validado de forma independiente.
- El rendimiento es notablemente inferior en gallo (chrF++ 38,40) y en vannetés (35,97) que en bretón estándar (69,21), lo que refleja menor cobertura de datos en esas variedades.
- La licencia Gemma impone restricciones y obligaciones específicas para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- El adaptador no funciona de forma autónoma: requiere el modelo base google/translategemma-12b-it, con el coste de cómputo asociado a un modelo de 12B.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en terminología muy especializada o en textos con nombres propios poco frecuentes.
- El ajuste está restringido al par bretón/gallo ↔ francés; no debe esperarse calidad equivalente en otras combinaciones de idiomas.
- No se documentan sesgos específicos ni límites de longitud de contexto en la información disponible.
- El repo registra cero descargas y cero likes en el momento de la consulta, por lo que no existe aún validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v5
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Perfil del autor: https://huggingface.co/Synapsr
- Dataset de evaluación externo: https://huggingface.co/datasets/facebook/bouquet
- Repositorio de evaluación del autor (referenciado en la model card): eval/benchmark_competitors_48.json y eval/benchmark_bouquet_200.json dentro del propio repositorio del modelo
- Portal OPAB (referencia comparativa): https://niverel.brezhoneg.bzh
