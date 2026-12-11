# Synapsr/troer-max-v5

## Resumen

Troer Max v5 (identificado en la model card como v0.5.0) es un adaptador LoRA/QLoRA de traducción automática especializado en bretón (incluyendo las variantes gwenedeg/vannetais y el estándar peurunvan) y galó, en ambas direcciones con el francés. Lo desarrolla Synapsr, un proyecto independiente centrado en tecnologías lingüísticas para lenguas celtas y minorizadas, y se construye sobre el modelo base google/translategemma-12b-it, un transformer de 12 mil millones de parámetros derivado de la familia Gemma 3 de Google.

El modelo resuelve un problema concreto: la cobertura muy limitada de las herramientas de traducción comerciales y de la mayoría de modelos abiertos para el bretón y, especialmente, para el galó, una lengua de oïl hablada en la Alta Bretaña que prácticamente ningún sistema de traducción neuronal soporta. El adaptador ajusta el modelo base mediante PEFT para mejorar la fidelidad gramatical, las mutaciones consonánticas bretonas, la terminología y los topónimos, así como la traducción entre dialectos.

Es relevante ahora porque se publica como pesos abiertos bajo licencia Gemma, ocupa solo 1,1 GB (al ser un adaptador sobre el modelo base), y declara resultados en dos suites de evaluación: una propia (BrezhBench v1) y el benchmark internacional Meta/Mozilla BOUQuET, lo que permite compararlo con herramientas institucionales como el Portail Numérique OPAB, Google Translate, Apertium o MADLAD-400.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 12B en el modelo base; el adaptador LoRA se distribuye aparte (repo de 1,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | Bretón (peurunvan, gwenedeg/vannetais, KLT), galó y francés |
| Licencia | Gemma (licencia de uso de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base google/translategemma-12b-it |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA/QLoRA) montado sobre google/translategemma-12b-it, un transformer decoder-only de 12B parámetros de la familia Gemma 3 especializado en traducción. El adaptador modifica los pesos del base para orientarlo a la traducción bretón/galó-francés sin necesidad de reentrenar el modelo completo, lo que reduce drásticamente el coste de entrenamiento y el tamano del artefacto distribuido (1,1 GB frente a los aproximadamente 24 GB del base en precisión completa).

Según la model card, el entrenamiento se apoya en un corpus propietario denominado Mega-Corpus v6 (590.449 filas), con un mecanismo de auditoría de fuga (`LeakageFirewall`) que verifica la ausencia de solapamiento entre entrenamiento y los conjuntos de evaluación. El autor declara el uso de una variante de decodificación o runtime llamada TEaR-v2, así como un pipeline de evaluación propio (BrezhBench v1) con seis pistas dialectales y cero fugas. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Traducción automática bretón-francés y francés-bretón, incluyendo el estándar peurunvan y las variantes gwenedeg/vannetais y KLT.
- Traducción galó-francés y francés-galó, una combinación con cobertura muy escasa en el ecosistema.
- Manejo de mutaciones consonánticas y sintaxis bretona (pista específica con chrF++ de 81,29 en BrezhBench).
- Fidelidad terminológica y de topónimos (chrF++ de 78,31 en la pista correspondiente).
- Traducción de registros orales y radiofónicos (pista Oral Radio/KLT con chrF++ de 54,93).
- Traducción multidominio: conversación, instrucciones, redes sociales, narrativa, reflexión y comentarios (validado en BOUQuET).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación administrativa y textos institucionales bretón-francés: el modelo mantiene terminología y topónimos con alta fidelidad (chrF++ 78,31 en esa pista), lo que lo hace adecuado para señalización, formularios y comunicaciones públicas en Bretaña.
- Localización de contenidos web y redes sociales al bretón: la evaluación en BOUQuET cubre dominios de conversación, posts y comentarios, por lo que el adaptador está calibrado para registros informales y publicaciones cortas.
- Subtitulado y transcripción de medios audiovisuales en bretón oral: la pista Oral Radio/KLT (chrF++ 54,93) indica un rendimiento razonable en registro hablado, útil para archivos de radio y televisión en bretón.
- Preservación y digitalización del galó: al ser uno de los pocos sistemas con soporte declarado de galó (chrF++ 38,4 en la pista específica), sirve para proyectos de documentación lingüística y traducción de patrimonio oral de la Alta Bretaña.
- Apoyo a la enseñanza del bretón: traducción con control de variantes dialectales (peurunvan frente a gwenedeg) para materiales didácticos y comparación de formas estándar y dialectales.
- Investigación en traducción de lenguas de bajos recursos: el adaptador, junto con BrezhBench v1 y la auditoría de fugas, proporciona una base reproducible para experimentos de MT en lenguas celtas con licencia abierta.
- Integración en pipelines de traducción asisistida para traductores profesionales: al ejecutarse sobre el base de 12B con licencia Gemma, puede desplegarse en infraestructura propia sin depender de APIs comerciales que no cubren estas lenguas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`):

BrezhBench v1 (48 items, 6 pistas, sin fuga de datos):

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 items) | 59,42 |
| BLEU global | 39,73 |
| Fidelidad gramatical simbólica | 99,64 |
| chrF++ bretón (40 items) | 63,30 |
| chrF++ peurunvan (estándar) | 69,21 |
| chrF++ mutaciones y sintaxis | 81,29 |
| chrF++ oral/radio (KLT) | 54,93 |
| chrF++ gwenedeg/vannetais | 35,97 |
| chrF++ terminología y topónimos | 78,31 |
| chrF++ galó (Alta Bretaña) | 38,40 |

Meta/Mozilla BOUQuET (bre_Latn ↔ fra_Latn, test-200, 8 dominios, 0 % solapamiento con entrenamiento):

| Metrica | Valor |
|---|---|
| chrF++ global (200) | 44,86 |
| BLEU global (200) | 22,07 |
| chrF++ BR → FR | 47,03 |
| chrF++ FR → BR | 42,54 |

Comparativa declarada por el autor en BrezhBench v1 (chrF++ global sobre 48 items):

| Solucion | Global 48 | Bretón 40 | BR → FR | FR → BR | Galó |
|---|---:|---:|---:|---:|---:|
| Troer Max v0.4 (Peak) | 63,73 | 68,74 | 72,4 | 67,1 | 36,4 |
| Troer Max v0.5 (Peak) | 59,42 | 63,30 | 59,0 | 65,2 | 38,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | 54,8 | 65,4 | N/A |
| Google Translate | 50,09 | 57,30 | 45,7 | 62,4 | N/A |
| Troer Pro v0.2 (3B, Apache-2.0) | 50,02 | 52,60 | 46,0 | 55,5 | 35,8 |
| Troer Mini v0.2 (484M, MIT) | 48,44 | 52,46 | 67,4 | 45,7 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | 69,6 | — | N/A |
| TranslateGemma-12B base | 30,02 | 30,31 | 32,6 | 29,3 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | 29,7 | 25,2 | N/A |
| Apertium | 12,63 | 14,71 | 39,6 | — | N/A |

## Requisitos de hardware

- El adaptador ocupa 1,1 GB, pero requiere cargar el modelo base google/translategemma-12b-it (aproximadamente 24 GB en bf16/fp16).
- VRAM estimada en bf16: en torno a 24-26 GB para pesos e inferencia básica; con cuantización de 8 bits, aproximadamente 13-15 GB; en 4 bits, aproximadamente 8-9 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en bf16 con concurrencia; RTX 4090 (24 GB) puede ejecutar el base en bf16 de forma ajustada o en 8/4 bits con holgura.
- Cabe en GPU de consumo con cuantización: RTX 4090, RTX 3090 (24 GB) en 8 bits o 4 bits; tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) solo en 4 bits.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA sobre el base; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF (no documentado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Max v0.5 (este modelo) | 12B (base) + LoRA | No disponible | MT bretón/galó ↔ francés | Gemma | Pesos abiertos en HF |
| Troer Pro v0.2 | 3B (T5) | No disponible | MT bretón/galó ↔ francés | Apache-2.0 | Pesos abiertos en HF |
| Troer Mini v0.2 | 484M | No disponible | MT bretón/galó ↔ francés (CPU/móvil) | MIT | Pesos abiertos en HF |
| TranslateGemma-12B base | 12B | No disponible | MT multilingüe general | Gemma | Pesos abiertos en HF |
| Google MADLAD-400 3B | 3B | No disponible | MT multilingüe (sin galó) | Apache-2.0 (según versión) | Pesos abiertos |
| Portail OPAB / Google Translate | Propietario | No disponible | MT institucional/comercial | Propietaria | Solo API/servicio |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación independiente publicada en la información disponible.
- Rendimiento notablemente inferior en gwenedeg/vannetais (chrF++ 35,97) y en galó (38,40) frente al bretón estándar, por lo que la calidad en esas variantes es limitada.
- El modelo es un adaptador: requiere descargar y cargar el base de 12B, lo que condiciona los requisitos de hardware y el coste de despliegue.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de un despliegue en producción.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar formas léxicas o topónimos en segmentos poco representados, especialmente en galó y en registros orales.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse un contexto largo para documentos extensos.
- El conjunto de evaluación BrezhBench v1 es reducido (48 items), lo que limita la significación estadística de las métricas por pista dialectal.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; el uso previsto es exclusivamente traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v5
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Dataset de evaluación BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor en Hugging Face: https://huggingface.co/Synapsr
