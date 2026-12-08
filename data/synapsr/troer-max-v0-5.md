# Synapsr/troer-max-v0.5

## Resumen

Troer Max v0.5 es un adaptador PEFT (LoRA/QLoRA) para traducción automática entre bretón, sus dialectos (gwenedeg/vannetais) y galó, por un lado, y francés por el otro. Lo desarrolla Synapsr, un proyecto centrado en lenguas celtas y minorizadas, y se publica como la versión de producción recomendada de la familia Troer. El modelo no es un modelo completo desde cero: se construye sobre `google/translategemma-12b-it`, un transformer de 12 000 millones de parámetros de la familia Gemma 3, al que se le aplica un ajuste fino con LoRA para especializarlo en el par lingüístico bretón/galó-francés.

El problema que aborda es la baja cobertura de las herramientas comerciales y de los modelos multilingües generalistas en bretón y galó: DeepL y NLLB-200 no cubren estas lenguas, y alternativas como MADLAD-400 o TranslateGemma en modo zero-shot obtienen chrF++ muy bajos en este dominio. Troer Max v0.5 busca cubrir ese hueco con pesos abiertos, soporte de dialectos (peurunvan estándar, KLT oral, gwenedeg) y evaluación auditable sin fuga de datos.

La relevancia actual radica en que es una de las primeras publicaciones abiertas que reporta métricas desglosadas por dialecto y por dominio sobre un benchmark internacional como BOUQuET, además de un conjunto propio (BrezhBench v1) con control de leakage. El paquete pesa 1176 MB y se distribuye como adaptador sobre el modelo base de 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador PEFT LoRA/QLoRA |
| Parametros totales | 12B (modelo base `google/translategemma-12b-it`); el adaptador es un subconjunto LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del runtime del modelo base) |
| Idiomas soportados | br (bretón: peurunvan, KLT oral, gwenedeg/vannetais), gallo, fr (francés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors/GGUF segun runtime |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/QLoRA (librería `peft`) montado sobre `google/translategemma-12b-it`, un transformer decoder-only de 12B parámetros de la familia Gemma 3 especializado en traducción. La model card etiqueta el adaptador con `tear` y menciona un runtime "TEaR-v2", lo que sugiere una capa de decodificación o post-proceso específica del proyecto, aunque no se detalla su funcionamiento interno en la información disponible.

En cuanto a datos, la model card referencia un corpus propio denominado `Mega-Corpus v6` con 590 449 filas, sobre el que se ejecuta un control de fuga (`LeakageFirewall`) para garantizar que los conjuntos de evaluación no solapan con el entrenamiento. No se especifica el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF/DPO; el ajuste parece ser supervisado (SFT) sobre pares de traducción. La innovación destacable es la evaluación multi-dialecto auditable y el desglose por tracks (mutaciones y sintaxis, terminología y topónimos, radio oral/KLT, gwenedeg, gallo).

## Capacidades

- Traducción automática bidireccional bretón ↔ francés, con soporte de las variedades peurunvan (estándar), KLT oral y gwenedeg/vannetais.
- Traducción galó ↔ francés (galó de Alta Bretaña).
- Manejo de mutaciones y sintaxis bretona (track específico con chrF++ 81,29).
- Traducción de terminología y topónimos (chrF++ 78,31 en ese track).
- Traducción de registros orales/radio (chrF++ 54,93 en KLT).
- Fidelidad gramatical simbólica alta (99,64 en la métrica `symbolic_score` del autor).
- Capacidades heredadas del modelo base Gemma 3 (generación de texto, instrucciones), aunque el adaptador está orientado a traducción.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Traducción de documentación administrativa y pública: el modelo puede traducir textos institucionales bretón-francés con buena fidelidad en terminología y topónimos (track con chrF++ 78,31), adecuado para portales públicos y señalética.
- Localización de medios de comunicación: para radios y prensa en bretón oral/KLT, el track específico (chrF++ 54,93) permite borradores de subtítulos y transcripciones traducidas que luego revisa un humano.
- Traducción de contenido educativo: materiales escolares en peurunvan estándar, donde el modelo obtiene su mejor rendimiento (chrF++ 69,21), útil para editoriales y plataformas de aprendizaje.
- Preservación y digitalización de patrimonio oral: traducción de grabaciones transcritas en gwenedeg (chrF++ 35,97) como primera pasada para archivos lingüísticos, con revisión humana dado el menor rendimiento dialectal.
- Atención al ciudadano en bretón: integración en chatbots o formularios bilingües para administraciones de Bretaña, traduciendo consultas y respuestas entre br y fr.
- Traducción de galó para señalética y comunicación local: con chrF++ 38,4 en galó, sirve para borradores y textos de baja criticidad en Alta Bretaña.
- Investigación lingüística: generación de pares de traducción de referencia y evaluación comparativa de sistemas, gracias a los benchmarks auditables publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`).

BrezhBench v1 (48 ítems, 6 tracks, sin fuga):

| Metrica | Valor |
|---|---:|
| chrF++ global (48 items) | 59,42 |
| BLEU global (48 items) | 39,73 |
| Fidelidad gramatical simbolica | 99,64 |
| chrF++ Breton solo (40 items) | 63,30 |
| chrF++ Peurunvan (estandar) | 69,21 |
| chrF++ Mutaciones y sintaxis | 81,29 |
| chrF++ Radio oral / KLT | 54,93 |
| chrF++ Vannetais (gwenedeg) | 35,97 |
| chrF++ Terminologia y toponimos | 78,31 |
| chrF++ Gallo (Alta Bretana) | 38,40 |

Meta/Mozilla BOUQuET (bre_Latn ↔ fra_Latn, test-200, 8 dominios, 0 % solapamiento):

| Metrica | Valor |
|---|---:|
| chrF++ global (200) | 44,86 |
| BLEU global (200) | 22,07 |
| chrF++ BR → FR | 47,03 |
| chrF++ FR → BR | 42,54 |

Comparativa del autor en BrezhBench v1 (48 ítems):

| Solucion | Global 48 (chrF++) | Breton 40 | BR → FR | FR → BR | Gallo |
|---|---:|---:|---:|---:|---:|
| Troer Max v0.4 (Peak) | 63,73 | 68,74 | 72,4 | 67,1 | 36,4 |
| Troer Max v0.5 (Peak) | 59,42 | 63,30 | 59,0 | 65,2 | 38,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | 54,8 | 65,4 | N/A |
| Google Translate | 50,09 | 57,30 | 45,7 | 62,4 | N/A |
| Troer Pro v0.2 (3B) | 50,02 | 52,60 | 46,0 | 55,5 | 35,8 |
| Troer Mini v0.2 (484M) | 48,44 | 52,46 | 67,4 | 45,7 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | 69,6 | — | N/A |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 32,6 | 29,3 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | 29,7 | 25,2 | N/A |
| Apertium | 12,63 | 14,71 | 39,6 | — | N/A |
| DeepL / NLLB-200 | N/A | N/A | — | — | N/A |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 1176 MB, pero la inferencia requiere cargar el modelo base de 12B. En FP16 se necesitan aproximadamente 24 GB de VRAM; en cuantización de 8 bits, unos 13-14 GB; en 4 bits, unos 8-9 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o 8 bits; RTX 3090/4080 para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090/4080 con cuantización 8 o 4 bits; en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super) solo con cuantización 4 bits.
- Opciones de despliegue: Transformers + PEFT (runtime oficial mencionado), vLLM, TGI y llama.cpp/Ollama si se convierte el modelo base fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BrezhBench 48, chrF++) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Troer Max v0.5 | 12B (LoRA) | no disponible | 59,42 | gemma | Pesos abiertos (HF) |
| TranslateGemma-12B base | 12B | no disponible | 30,02 | gemma | Pesos abiertos (HF) |
| Troer Pro v0.2 | 3B (T5) | no disponible | 50,02 | Apache-2.0 | Pesos abiertos (HF) |
| Troer Mini v0.2 | 484M | no disponible | 48,44 | MIT | Pesos abiertos (HF) |
| Portail OPAB (ed. 2026) | no disponible | no disponible | 54,29 | propietaria | Servicio web |
| Google Translate | no disponible | no disponible | 50,09 | propietaria | API/cloud |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); no hay validación independiente publicada.
- El rendimiento en gwenedeg/vannetais (chrF++ 35,97) y en galó (38,4) es notablemente inferior al de peurunvan estándar (69,21), por lo que estos dialectos requieren revisión humana.
- La traducción oral/radio (KLT) obtiene chrF++ 54,93, inferior al texto estándar; puede fallar con transcripciones ruidosas.
- Riesgo de alucinación y de omisión en frases largas o con terminología muy específica, propio de modelos generativos; conviene validar en dominios críticos.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución; no es una licencia permisiva tipo Apache o MIT.
- El modelo depende del modelo base `google/translategemma-12b-it`, con sus propias limitaciones de contexto y de idiomas.
- Solo cubre br/fr y gallo/fr; no es un modelo multilingüe general.
- El tamaño del paquete (1176 MB) corresponde al adaptador; el despliegue real requiere recursos del modelo base de 12B.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/troer-max-v0.5
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Dataset BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluación citado en la model card: `eval/benchmark_competitors_48.json` y `eval/benchmark_bouquet_200.json` (dentro del repo del modelo)
- Portal OPAB (referencia comparativa): https://niverel.brezhoneg.bzh
