# Synapsr/troer-max-v3

## Resumen

Troer Max v3 es un adaptador PEFT (LoRA/QLoRA) sobre el modelo base `google/translategemma-12b-it`, desarrollado por Synapsr para traducción automática entre bretón (incluyendo la variedad gwenedeg/vannetais), galó y francés. Resuelve un nicho especialmente desatendido por los sistemas comerciales: la traducción de lenguas celtas minoritarias de Bretaña, un par de idiomas que Google Translate, DeepL o NLLB-200 no cubren o cubren de forma deficiente. El modelo se distribuye como adaptador de 589 MB sobre un transformer de 12.000 millones de parámetros, lo que permite ajustar el comportamiento del modelo base sin necesidad de reentrenar ni redistribuir los pesos completos.

La relevancia del modelo radica en su enfoque de evaluación auditable: el autor publica resultados sobre un conjunto propio (BrezhBench v1) con supuesta ausencia de filtración de datos de entrenamiento, e incluye métricas por dialecto (peurunvan, gwenedeg, galó) y por fenómeno lingüístico (mutaciones consonánticas, sintaxis, terminología). Esto lo hace útil como referencia para investigadores que trabajan con lenguas de bajos recursos y quieren comparar contra sistemas propietarios.

No obstante, conviene señalar que esta versión está marcada por el propio autor como legacy/archivada, y que recomienda versiones posteriores (v0.5, pro-v0.2, mini-v0.2). Los datos de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador PEFT LoRA/QLoRA |
| Parametros totales | 12.000 millones (modelo base `google/translategemma-12b-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el adaptador no especifica cuantizaciones publicadas) |
| Idiomas soportados | bretón (br), gwenedeg/vannetais, galó (gallo), francés (fr) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 0,6 GB (589 MB) |
| Libreria | peft |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA/QLoRA) montado sobre `google/translategemma-12b-it`, un transformer decoder-only de la familia Gemma 3 especializado en traducción. El adaptador no modifica los pesos base: se aplica en tiempo de inferencia sobre el modelo de 12B, lo que reduce el coste de almacenamiento (589 MB frente a decenas de GB del modelo completo) y permite combinar el conocimiento multilingüe del base con el ajuste específico para bretón y galó.

El autor menciona el uso de un corpus propio denominado "Mega-Corpus v6" (590.449 filas según la model card) y una auditoría de filtración ("LeakageFirewall") para garantizar que los conjuntos de evaluación no solapan con el entrenamiento. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO. La model card cita variantes dialectales (peurunvan estándar, gwenedeg, KLT oral) y un conjunto de evaluación propio, BrezhBench v1, con 48 ítems en 6 pistas.

## Capacidades

- Traducción automática bidireccional bretón ↔ francés (BR→FR y FR→BR).
- Traducción de la variedad gwenedeg/vannetais y del galó (Haute-Bretagne) hacia y desde francés.
- Manejo de fenómenos morfológicos del bretón: mutaciones consonánticas y sintaxis (chrF++ de 81,52 en la pista específica).
- Traducción de terminología y topónimos (chrF++ de 73,57 en esa pista).
- Cobertura de registro oral/radio en la norma KLT (chrF++ de 62,86).
- Capacidad multilingüe heredada del modelo base Gemma 3 (no evaluada en esta ficha).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación administrativa bretona: el adaptador puede convertir textos institucionales (formularios, avisos) del bretón al francés y viceversa, con especial rendimiento en la pista de terminología y topónimos (chrF++ 73,57), útil para oficinas públicas de Bretaña.
- Localización de contenidos web y medios digitales: traducción de artículos y notas de prensa en bretón estándar (peurunvan) al francés, donde el modelo alcanza chrF++ 71,66, adecuado para redacciones que publican en ambas lenguas.
- Subtitulado y transcripción de radio en bretón KLT: la pista de registro oral/radio (chrF++ 62,86) sugiere utilidad para traducir entrevistas y programas de radio, aunque con revisión humana por la variabilidad oral.
- Preservación y estudio del galó: al ser uno de los pocos sistemas que cubre galó (chrF++ 41,38), sirve para digitalizar y traducir corpus de Haute-Bretagne, un caso de uso académico y patrimonial.
- Investigación en lenguas de bajos recursos: el adaptador y su suite BrezhBench permiten reproducir experimentos de ajuste LoRA sobre Gemma 3 para pares lingüísticos minoritarios, con métricas por dialecto y por fenómeno gramatical.
- Traducción asistida para hablantes de gwenedeg: aunque el rendimiento es menor (chrF++ 42,54), el modelo puede emplearse como borrador en herramientas CAT para traductores de la variedad vannetais, con postedición humana.
- Integración en pipelines de traducción con `peft` + Transformers o vLLM: al ser un adaptador ligero, puede servirse junto al modelo base en infraestructura existente sin duplicar almacenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 ítems, 6 pistas, supuestamente sin filtración). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 ítems) | 61,91 |
| BLEU global (6 pistas, 48 ítems) | 40,95 |
| Fidelidad gramatical simbólica | 99,16 |
| chrF++ solo bretón (40 ítems) | 65,68 |
| chrF++ peurunvan (estándar) | 71,66 |
| chrF++ mutaciones y sintaxis | 81,52 |
| chrF++ oral/radio (KLT) | 62,86 |
| chrF++ gwenedeg/vannetais | 42,54 |
| chrF++ terminología y topónimos | 73,57 |
| chrF++ galó (Haute-Bretagne) | 41,38 |

La model card incluye además una comparativa del autor contra sistemas como Portail OPAB, Google Translate, Apertium, MADLAD-400 3B y TranslateGemma-12B base, pero esos datos corresponden a otras versiones (v0.4, v0.5, pro, mini) y no a esta v3, por lo que no se reproducen aquí como resultados de este modelo.

## Requisitos de hardware

- El adaptador ocupa 589 MB, pero requiere cargar el modelo base `google/translategemma-12b-it` (12B parámetros) para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 24 GB; en cuantización de 8 bits, en torno a 12-14 GB; en 4 bits, alrededor de 7-9 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) si se cuantiza el modelo base; en FP16 completo requiere GPU profesional.
- Opciones de despliegue: PEFT + Transformers (según la model card), vLLM (citado en los badges), llama.cpp/Ollama solo si se convierte el modelo base a GGUF y se fusiona el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | chrF++ global (BrezhBench 48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Max v3 (este) | 12B (adaptador) | BR, gwenedeg, galó ↔ FR | 61,91 | gemma | Hugging Face |
| Google MADLAD-400 3B | 3B | BR↔FR, sin galó | 26,73 (según autor) | Apache 2.0 (MADLAD) | Hugging Face |
| lgrobol/m2m100_418M_br_fr | 418M | solo BR→FR | 30,08 (según autor) | no disponible | Hugging Face |
| TranslateGemma-12B base | 12B | multilingüe, zero-shot BR | 30,02 (según autor) | gemma | Hugging Face |
| Apertium (reglas) | N/A | solo BR→FR | 12,63 (según autor) | open source | Apertium |

Los valores de los competidores proceden de la comparativa del propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.

## Limitaciones y advertencias

- Versión legacy/archivada: el autor recomienda migrar a troer-max-v0.5, troer-pro-v0.2 o troer-mini-v0.2 para mejor precisión y compatibilidad.
- Benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación independiente publicada en la información disponible.
- Rendimiento notablemente inferior en gwenedeg (chrF++ 42,54) y galó (chrF++ 41,38) frente al bretón estándar (71,66); no apto para producción sin revisión humana en esas variedades.
- Riesgo de alucinación inherente a los modelos generativos de traducción, especialmente en terminología especializada y textos largos.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; revisar antes de desplegar.
- Longitud de contexto no documentada en la información disponible; puede limitar la traducción de documentos extensos sin segmentación.
- El adaptador requiere el modelo base `google/translategemma-12b-it`, lo que condiciona el despliegue (no es autónomo).
- Sesgos lingüísticos posibles hacia la norma peurunvan y el registro escrito, con menor cobertura de variantes orales y dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v3
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Versión recomendada v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Versión pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Versión mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Perfil del autor: https://huggingface.co/Synapsr
- Dataset BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Modelo M2M-100 bretón-francés: https://huggingface.co/lgrobol/m2m100_418M_br_fr
