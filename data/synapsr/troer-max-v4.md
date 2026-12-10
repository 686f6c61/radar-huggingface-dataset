# Synapsr/troer-max-v4

## Resumen

Troer Max v0.4 (etiquetado internamente como v0.4.2) es un adaptador de traducción automática para bretón (incluyendo las variantes gwenedeg/vannetais y el estándar peurunvan) y gallo, en ambos sentidos respecto al francés. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas celtas y de Bretaña, y se distribuye como un adaptador PEFT (LoRA/QLoRA) sobre el modelo base `google/translategemma-12b-it`, de la familia Gemma 3.

El modelo resuelve un problema muy concreto y tradicionalmente mal cubierto: la traducción de calidad entre francés y las lenguas regionales de Bretaña. Los traductores comerciales (Google Translate, DeepL) no cubren el gallo y ofrecen un rendimiento limitado en bretón, mientras que los modelos abiertos multilingües masivos (MADLAD-400, NLLB-200, M2M-100) apenas han visto suficientes datos de estas lenguas de bajos recursos. Troer Max v0.4 aborda esto mediante ajuste fino supervisado sobre un modelo base de 12 000 millones de parámetros, con un paquete de solo 589 MB (0,6 GB de repositorio) gracias a que únicamente se distribuyen los pesos del adaptador.

La relevancia actual del modelo es doble: por un lado, demuestra que un adaptador pequeño sobre un modelo grande puede superar a sistemas especializados y a traductores comerciales en una lengua de bajos recursos; por otro, el autor lo marca explícitamente como versión legacy, recomendando migrar a Troer Max v0.5, Troer Pro v0.2 (Apache 2.0) o Troer Mini v0.2 (MIT) para nuevos despliegues.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador PEFT LoRA/QLoRA |
| Parámetros totales | 12 000 millones (modelo base); adaptador de 589 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | bretón (br), gwenedeg/vannetais, peurunvan, gallo; francés (fr) |
| Licencia | Gemma (licencia de uso de Google para la familia Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base `google/translategemma-12b-it` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA/QLoRA montado sobre `google/translategemma-12b-it`, un modelo de traducción de la familia Gemma 3 con arquitectura transformer decoder-only de 12 000 millones de parámetros. El adaptador modifica un subconjunto reducido de pesos del modelo base, lo que explica que el paquete ocupe solo 589 MB frente a los aproximadamente 24 GB en precisión bf16 del modelo completo. La librería declarada es `peft`, y el pipeline es `translation`.

El entrenamiento se orienta específicamente a pares bretón-francés y gallo-francés, con cobertura de variantes dialectales (peurunvan estándar, gwenedeg/vannetais, KLT oral) y de fenómenos gramaticales críticos como las mutaciones consonánticas del bretón. La model card menciona evaluación con fuga de datos controlada (zero leakage) sobre un conjunto auditado de 48 ítems y seis pistas (BrezhBench v1) y sobre el split de test de BOUQuET. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO; el autor cita un "Mega-Corpus v6" para otros modelos de la familia, pero no se especifica para esta versión.

## Capacidades

- Traducción automática bretón-francés en ambos sentidos, incluyendo el estándar peurunvan.
- Traducción de variantes dialectales: gwenedeg/vannetais y registro oral KLT.
- Traducción gallo-francés (lengua de oïl de Alta Bretaña), con menor calidad que el bretón según los propios benchmarks.
- Manejo de mutaciones consonánticas y sintaxis bretona, con una puntuación declarada de fidelidad gramatical simbólica del 99,52 %.
- Traducción de terminología y topónimos (chrF++ de 76,53 en esa pista).
- Capacidades multilingües limitadas a los pares declarados (br/fr y gallo/fr); no se documenta soporte de otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación administrativa y pública: el modelo puede traducir textos oficiales francés-bretón para portales institucionales, con especial utilidad en terminología y topónimos, donde obtiene chrF++ de 76,53.
- Localización de señalética y materiales educativos: adecuado para traducir contenidos escolares y cartelería al bretón estándar (peurunvan), la variante con mejor rendimiento declarado (chrF++ 76,5).
- Subtitulado y transcripción de medios audiovisuales en bretón oral: la pista de radio oral/KLT (chrF++ 58,31) lo hace viable para preproducción y revisión humana de subtítulos.
- Preservación y digitalización de patrimonio lingüístico: traducción de corpus históricos y textos dialectales, incluyendo gwenedeg, aunque con calidad inferior (chrF++ 53,94) que requiere revisión.
- Traducción de contenido web y redes sociales: integrable en pipelines de publicación multilingüe para medios locales bretones, traduciendo artículos del francés al bretón y viceversa.
- Investigación lingüística comparada: como baseline reproducible para estudiar fenómenos de mutación y sintaxis celta, gracias a la suite BrezhBench v1 auditada y sin fuga de datos.
- Traducción de correspondencia y atención ciudadana: para oficinas públicas que atienden en bretón, con revisión humana dado el riesgo de error en registros formales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`):

| Benchmark | Métrica | Valor |
|---|---|---|
| BrezhBench v1 (48 ítems, 6 pistas) | chrF++ global | 63,73 |
| BrezhBench v1 | BLEU global | 44,91 |
| BrezhBench v1 | Fidelidad gramatical simbólica | 99,52 |
| BrezhBench v1 (solo bretón, 40 ítems) | chrF++ | 68,74 |
| BrezhBench v1 (peurunvan) | chrF++ | 76,50 |
| BrezhBench v1 (mutaciones y sintaxis) | chrF++ | 78,11 |
| BrezhBench v1 (radio oral / KLT) | chrF++ | 58,31 |
| BrezhBench v1 (vannetais/gwenedeg) | chrF++ | 53,94 |
| BrezhBench v1 (terminología y topónimos) | chrF++ | 76,53 |
| BrezhBench v1 (gallo) | chrF++ | 36,35 |
| BOUQuET (test-200, 8 dominios) | chrF++ global | 43,20 |
| BOUQuET | BLEU global | 21,13 |
| BOUQuET | chrF++ BR→FR | 45,38 |
| BOUQuET | chrF++ FR→BR | 40,83 |

Comparativa declarada por el autor en la misma suite BrezhBench v1 de 48 ítems:

| Solución | chrF++ global | Bretón 40 | Gallo |
|---|---:|---:|---:|
| Troer Max v0.4 | 63,73 | 68,74 | 36,4 |
| Portail OPAB (2026) | 54,29 | 62,11 | N/A |
| Google Translate | 50,09 | 57,30 | N/A |
| Troer Pro v0.2 (3B) | 50,02 | 52,60 | 35,8 |
| Troer Mini v0.2 (484M) | 48,44 | 52,46 | 26,5 |
| M2M-100 418M | 30,08 | 31,61 | N/A |
| TranslateGemma-12B base | 30,02 | 30,31 | 28,4 |
| MADLAD-400 3B | 26,73 | 26,65 | N/A |
| Apertium | 12,63 | 14,71 | N/A |

## Requisitos de hardware

- El adaptador ocupa 589 MB, pero requiere cargar el modelo base `google/translategemma-12b-it` (unos 24 GB en bf16, unos 12 GB en cuantización de 8 bits y unos 7-8 GB en 4 bits).
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o dos RTX 4090 en paralelo. Para una sola RTX 4090 (24 GB) es necesario cuantizar el modelo base.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) con cuantización de 8 o 4 bits; en tarjetas de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantización agresiva y posible degradación de calidad.
- Despliegue: la model card declara compatibilidad con PEFT, Transformers y vLLM. También es viable con llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ BrezhBench 48 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Troer Max v0.4 | 12B (adaptador) | no disponible | 63,73 | Gemma | Hugging Face, legacy |
| Troer Max v0.5 | 12B (adaptador) | no disponible | 59,42 | Gemma | Hugging Face, recomendado |
| Troer Pro v0.2 | 3B (T5, PEFT) | no disponible | 50,02 | Apache 2.0 | Hugging Face |
| Troer Mini v0.2 | 484M | no disponible | 48,44 | MIT | Hugging Face |
| Google Translate | propietario | N/A | 50,09 | propietaria | API de pago |
| MADLAD-400 3B | 3B | no disponible | 26,73 | Apache 2.0 | Hugging Face |

Troer Max v0.4 obtiene la mejor puntuación global declarada de la familia, pero su licencia Gemma es más restrictiva que las de Troer Pro (Apache 2.0) y Troer Mini (MIT), lo que puede condicionar el uso comercial.

## Limitaciones y advertencias

- Versión legacy: el propio autor recomienda migrar a Troer Max v0.5, Troer Pro v0.2 o Troer Mini v0.2 para nuevos proyectos.
- El gallo es claramente el punto débil: chrF++ de 36,35 frente a 68,74 en bretón, lo que desaconseja su uso en producción sin revisión humana intensiva.
- El vannetais/gwenedeg también rinde por debajo del estándar (53,94 frente a 76,5), por lo que la cobertura dialectal es desigual.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`); conviene tratarlos con cautela.
- Riesgo de alucinación y de invención de terminología en textos largos o dominios especializados no vistos durante el entrenamiento.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de desplegar en producto.
- Solo cubre bretón/gallo y francés; no es un modelo multilingüe general.
- No se documenta la longitud de contexto efectiva, lo que limita la planificación de despliegues con documentos largos.
- Requiere cargar un modelo base de 12B, con el coste de memoria y latencia asociado, a pesar del pequeño tamaño del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v4
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Organización Synapsr: https://huggingface.co/Synapsr
- Dataset BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Portal OPAB: https://niverel.brezhoneg.bzh
