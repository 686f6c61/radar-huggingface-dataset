# Synapsr/troer-max-v0.4

## Resumen

Troer Max v0.4 es un adaptador de traducción automática especializado en bretón (incluyendo las variantes gwenedeg y vannetais, así como el estándar peurunvan) y galo, en ambas direcciones respecto al francés. Lo desarrolla Synapsr, un proyecto independiente centrado en tecnologías del lenguaje para lenguas celtas, y se distribuye como un adaptador PEFT (LoRA/QLoRA) sobre el modelo base google/translategemma-12b-it. La versión etiquetada como v0.4.2 se mantiene publicada por motivos de reproducibilidad, aunque el propio autor la marca como legacy y recomienda versiones posteriores (v0.5, Pro v0.2 y Mini v0.2).

El modelo aborda un problema concreto: la baja cobertura y calidad de los traductores comerciales y de los modelos abiertos generalistas para el bretón y, especialmente, para el galo, una lengua de oïl de Alta Bretaña habitualmente ausente en los sistemas de traducción. Frente a soluciones como Google Translate, DeepL o MADLAD-400, el adaptador se entrena específicamente para preservar mutaciones consonánticas, sintaxis y terminología del bretón, además de cubrir el galo.

La relevancia actual radica en que combina un modelo base de 12 000 millones de parámetros con un adaptador ligero (el paquete completo ocupa unos 589 MB), lo que permite desplegar traducción de alta calidad para lenguas de bajos recursos sin reentrenar el modelo completo. El contexto, el número de parámetros activos y los detalles de entrenamiento no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre google/translategemma-12b-it (transformer decoder-only, familia Gemma 3) |
| Parametros totales | 12 000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | br (bretón: peurunvan, gwenedeg/vannetais, KLT), gallo (gallo), fr (francés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |
| Tamano del repositorio | 0,6 GB (paquete de 589 MB segun la model card) |
| Pipeline | translation |
| Modelo base | google/translategemma-12b-it |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA/QLoRA, segun las etiquetas de la model card) aplicado sobre google/translategemma-12b-it, un transformer decoder-only de la familia Gemma 3 con 12 000 millones de parámetros y orientado a traducción. El adaptador modifica los pesos del modelo base sin reentrenarlo por completo, lo que reduce el coste de entrenamiento y el tamano del artefacto distribuido (589 MB). No se especifican en la informacion disponible el rango del adaptador, las capas objetivo, el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO.

La model card menciona que la evaluacion se realizo sobre un conjunto auditado sin fuga de datos (zero leakage) y que las versiones posteriores incorporan mejoras como "48L + TEaR-v2", lo que sugiere un pipeline de entrenamiento iterativo con control de contaminacion. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica bilingue bretón-francés y francés-bretón, incluyendo el estándar peurunvan, la variante gwenedeg/vannetais y el bretón oral de radio (KLT).
- Traduccion de galo (lengua de oïl de Alta Bretaña) hacia y desde el francés.
- Preservacion de fidelidad gramatical simbolica: la model card reporta una puntuacion de 99,52 en "Symbolic Grammar Fidelity", orientada a mantener mutaciones y estructuras sintacticas.
- Manejo de terminologia y toponimia especifica (puntuacion chrF++ de 76,53 en esa pista).
- Traduccion en ambas direcciones (BR→FR y FR→BR) con rendimiento asimetrico segun los benchmarks.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion administrativa y civica: el adaptador puede traducir textos oficiales del francés al bretón preservando terminologia y toponimia, gracias a su entrenamiento especifico en esas pistas (chrF++ 76,53).
- Localizacion de sitios web y aplicaciones al bretón y al galo: al cubrir el estándar peurunvan y variantes dialectales, permite generar versiones regionalizadas de contenido digital para Bretaña.
- Subtitulado y transcripcion de medios audiovisuales: la pista de bretón oral de radio (KLT) con chrF++ 58,31 lo hace util para contenido hablado, aunque con menor precision que el texto estandar.
- Preservacion y difusion del patrimonio linguistico: traduccion de corpus literarios, inscripciones y material etnografico al francés y viceversa, contribuyendo a la documentacion de lenguas minorizadas.
- Investigacion en traduccion automatica de bajos recursos: sirve como referencia reproducible (version legacy archivada) para comparar adaptadores PEFT sobre modelos grandes en lenguas celtas.
- Traduccion asistida para hablantes de galo: al ser una de las pocas soluciones que cubre el galo (chrF++ 36,35), cubre un nicho desatendido por traductores comerciales como DeepL o Google Translate.
- Integracion en pipelines de traduccion con vLLM o Transformers: la model card indica compatibilidad con PEFT, Transformers y vLLM, lo que facilita el despliegue en servicios de traduccion por lotes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`). Evaluacion sobre BrezhBench v1 (48 items, 6 pistas, sin fuga) y BOUQuET test-200.

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 items) | 63,73 |
| BLEU global (48 items) | 44,91 |
| Fidelidad gramatical simbolica | 99,52 |
| chrF++ solo bretón (40 items) | 68,74 |
| chrF++ peurunvan (estandar) | 76,50 |
| chrF++ mutaciones y sintaxis | 78,11 |
| chrF++ bretón oral / KLT | 58,31 |
| chrF++ vannetais (gwenedeg) | 53,94 |
| chrF++ terminologia y toponimos | 76,53 |
| chrF++ galo | 36,35 |
| BOUQuET chrF++ global (200) | 43,20 |
| BOUQuET BLEU global (200) | 21,13 |
| BOUQuET chrF++ BR→FR | 45,38 |
| BOUQuET chrF++ FR→BR | 40,83 |

Comparativa declarada por el autor en la misma suite de 48 items:

| Solucion | chrF++ global | Breton 40 | Gallo |
|---|---:|---:|---:|
| Troer Max v0.4 | 63,73 | 68,74 | 36,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | N/A |
| Google Translate | 50,09 | 57,30 | N/A |
| Troer Pro v0.2 (3B) | 50,02 | 52,60 | 35,8 |
| Troer Mini v0.2 (484M) | 48,44 | 52,46 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | N/A |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | N/A |
| Apertium (reglas) | 12,63 | 14,71 | N/A |

## Requisitos de hardware

- El adaptador pesa 589 MB, pero requiere cargar el modelo base google/translategemma-12b-it (12 000 millones de parametros) para inferencia.
- VRAM estimada para el modelo base: aproximadamente 24 GB en FP16/BF16; unos 12-14 GB en cuantizacion de 8 bits; unos 7-8 GB en 4 bits (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o cuantizacion; RTX 3090/4080 para cuantizacion 8/4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se aplica cuantizacion; en FP16 completo es ajustado en 24 GB.
- Opciones de despliegue: PEFT + Transformers, vLLM (segun la model card), llama.cpp/Ollama solo si se genera una version GGUF del modelo fusionado (no confirmado).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ global (48) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Troer Max v0.4 | 12B (base) + adaptador | no disponible | 63,73 | gemma | Hugging Face (legacy) |
| Troer Max v0.5 | 12B (base) + adaptador | no disponible | 59,42 | gemma | Hugging Face |
| Troer Pro v0.2 | 3B (MADLAD-400) | no disponible | 50,02 | Apache 2.0 | Hugging Face |
| Troer Mini v0.2 | 484M | no disponible | 48,44 | MIT | Hugging Face |
| Google Translate | propietario | no disponible | 50,09 | propietaria | API cloud |
| TranslateGemma-12B base | 12B | no disponible | 30,02 | gemma | Hugging Face |

## Limitaciones y advertencias

- Version marcada como legacy/archivada por el autor: se mantiene solo por reproducibilidad; para uso en produccion se recomienda v0.5, Pro v0.2 o Mini v0.2.
- Los resultados de benchmarks no estan verificados (`verified: false`) y proceden del propio autor; deben interpretarse con cautela.
- Rendimiento notablemente inferior en galo (chrF++ 36,35) y en vannetais (53,94) frente al bretón estandar (76,50), lo que limita su uso en esas variantes.
- Asimetria direccional: BR→FR (45,38 en BOUQuET) supera a FR→BR (40,83).
- Riesgo de alucinacion y de omision en textos largos o dominios especializados no representados en el entrenamiento; no se documentan medidas de mitigacion.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar en produccion.
- Cobertura linguistica limitada a bretón, galo y francés; no es un modelo multilingue general.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de las suites citadas.
- Requiere cargar un modelo base de 12B, lo que eleva los requisitos de memoria muy por encima del tamano del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v0.4
- Version v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Version Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Version Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Dataset BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluacion (referenciado en la model card): eval/benchmark_competitors_48.json
