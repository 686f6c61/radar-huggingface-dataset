# Synapsr/troer-max-v0.3

## Resumen

Troer Max v0.3 es un adaptador PEFT (LoRA/QLoRA) sobre el modelo base `google/translategemma-12b-it`, desarrollado por Synapsr para traducción automática entre bretón (en sus variantes peurunvan, KLT y gwenedeg/vannetais) y gallo, en ambos sentidos con el francés. El modelo resuelve un problema de nicho pero crítico: la práctica ausencia de herramientas de traducción de calidad para lenguas celtas y galorrománicas de Bretaña, que los sistemas comerciales (Google Translate, DeepL) y la mayoría de los modelos abiertos no cubren o cubren con calidad muy baja.

La relevancia del modelo radica en su enfoque de evaluación auditable: el autor publica resultados sobre un conjunto propio (BrezhBench v1) con seis pistas dialectales y verificación de fuga de datos, además de comparativas frente a OPAB, Google Translate, Apertium, MADLAD-400 y el propio TranslateGemma-12B en modo zero-shot. El adaptador ocupa unos 589 MB y se distribuye como pesos PEFT sobre un backbone de 12B parámetros, lo que permite ajustar el comportamiento del modelo base sin replicar los pesos completos.

Esta versión (v3.0.1) está marcada por el autor como legacy/archivada; las versiones recomendadas actualmente son troer-max-v0.5, troer-pro-v0.2 y troer-mini-v0.2. Aun así, se mantiene publicada por reproducibilidad. La licencia es Gemma, heredada del modelo base, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador PEFT LoRA/QLoRA |
| Parametros totales | 12B en el modelo base; adaptador de ~589 MB (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador PEFT se aplica sobre el base; cuantizacion del base no especificada) |
| Idiomas soportados | bretón (peurunvan, KLT, gwenedeg/vannetais) y gallo, con francés |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT), libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA/QLoRA, segun los tags) montado sobre `google/translategemma-12b-it`, un modelo de traduccion derivado de la familia Gemma 3. No se publica en la informacion disponible el rango del adaptador, el numero de tokens de entrenamiento ni la composicion exacta del corpus, aunque el autor menciona un "Mega-Corpus v6" de 590.449 filas en el contexto de la verificacion de fuga de datos (LeakageFirewall) de las evaluaciones. Tampoco se detalla si hubo RLHF o DPO especifico para el adaptador.

La innovacion destacable no esta en la arquitectura sino en el protocolo de evaluacion: el autor introduce BrezhBench v1, una suite de 48 items (40 de breton y 8 de gallo) repartida en seis pistas dialectales (peurunvan, mutaciones y sintaxis, radio oral/KLT, gwenedeg, terminologia y toponimos, gallo) con auditoria de fuga cero, y complementa con el benchmark internacional BOUQuET de Meta/Mozilla sobre un subconjunto estratificado de 200 frases en ocho dominios. El entrenamiento se orienta especificamente a las mutaciones consonantiles del breton y a la variacion dialectal, aspectos que los traductores genericos suelen fallar.

## Capacidades

- Traduccion automatica bretón-frances y frances-breton en ambas direcciones, incluyendo variantes dialectales (peurunvan estandar, KLT, gwenedeg/vannetais).
- Traduccion gallo-frances y frances-gallo (variedad de Alta Bretaña).
- Manejo de mutaciones consonantiles y sintaxis bretona, con una puntuacion de fidelidad gramatical simbolica de 99,16 segun el autor.
- Traduccion de terminologia especializada y toponimos (chrF++ de 73,57 en esa pista).
- Procesamiento de registros orales y radiofonicos en KLT (chrF++ de 62,86).
- Al ser un adaptador sobre un modelo de traduccion instruction-tuned, hereda la capacidad de seguir instrucciones de traduccion, aunque no se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.
- Capacidades multilingues limitadas a los pares br/fr y gallo/fr; no se declaran otros idiomas.

## Casos de uso

- Traduccion de documentacion administrativa y civica al bretón: el modelo puede traducir textos oficiales franceses a peurunvan estandar con buena fidelidad gramatical (chrF++ de 71,66 en la pista peurunvan), adecuado para organismos publicos bretones que necesitan versiones en lengua regional.
- Localizacion de contenidos web y redes sociales: con chrF++ de 61,91 global en el suite de seis pistas, es util para traducir posts y textos breves donde la fluidez dialectal importa mas que la literalidad.
- Subtitulado y transcripcion de radio en KLT: la pista de radio oral obtiene 62,86 chrF++, lo que lo hace apto para procesar transcripciones de emisiones en bretón KLT hacia frances.
- Preservacion y difusion del gallo: al ser uno de los pocos modelos abiertos que cubre gallo (chrF++ de 41,38), sirve para proyectos de documentacion y ensenanza de esta lengua.
- Traduccion de patrimonio y toponimia: con 73,57 chrF++ en terminologia y toponimos, es adecuado para senalizacion, museos y materiales turisticos que requieren nombres propios correctos.
- Investigacion en traduccion de lenguas de bajos recursos: el adaptador y su protocolo de evaluacion (BrezhBench, BOUQuET) sirven como referencia reproducible para estudiar transferencia desde modelos grandes a lenguas minorizadas.
- Normalizacion dialectal: permite convertir texto en gwenedeg a peurunvan o comparar variantes, util en edicion y corpus linguisticos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 items, 6 pistas, fuga cero). No verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 items) | 61,91 |
| BLEU global (6 pistas, 48 items) | 40,95 |
| Fidelidad gramatical simbolica | 99,16 |
| chrF++ solo bretón (40 items) | 65,68 |
| chrF++ peurunvan (estandar) | 71,66 |
| chrF++ mutaciones y sintaxis | 81,52 |
| chrF++ radio oral / KLT | 62,86 |
| chrF++ gwenedeg (vannetais) | 42,54 |
| chrF++ terminologia y toponimos | 73,57 |
| chrF++ gallo (Alta Bretaña) | 41,38 |

Comparativa del autor frente a otras soluciones en el mismo suite de 48 items (chrF++ global / bretón 40):

| Solucion | Global 48 | Breton 40 |
|---|---:|---:|
| Synapsr Troer Max v0.4 (referencia posterior) | 63,73 | 68,74 |
| Synapsr Troer Max v0.5 (referencia posterior) | 59,42 | 63,30 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 |
| Google Translate | 50,09 | 57,30 |
| Synapsr Troer Pro v0.2 (3B) | 50,02 | 52,60 |
| Synapsr Troer Mini v0.2 (484M) | 48,44 | 52,46 |
| lgrobol M2M-100 418M | 30,08 | 31,61 |
| TranslateGemma-12B base (zero-shot) | 30,02 | 30,31 |
| Google MADLAD-400 3B | 26,73 | 26,65 |
| Apertium (reglas) | 12,63 | 14,71 |

No se proporcionan en la informacion disponible resultados de esta version v0.3 sobre el benchmark BOUQuET; la tabla BOUQuET de la model card corresponde a versiones posteriores y aparece truncada.

## Requisitos de hardware

- El adaptador pesa ~589 MB, pero requiere cargar el modelo base `google/translategemma-12b-it` (12B parametros), por lo que la VRAM dominante es la del base.
- Inferencia en fp16/bf16 del base 12B: aproximadamente 24 GB de VRAM, lo que requiere A100 40GB, H100, L40S o similar.
- Con cuantizacion de 8 bits: ~12-14 GB, viable en RTX 4090 (24 GB) y A6000.
- Con cuantizacion de 4 bits: ~7-8 GB, posible en RTX 3090/4090, RTX 4080 y GPUs consumer de 12 GB o mas con margen limitado.
- Despliegue: PEFT + Transformers, vLLM (segun los badges de la model card), y potencialmente llama.cpp/Ollama si se fusionan y convierten los pesos, aunque no se documenta en la informacion disponible.
- No se publican datos de latencia ni throughput para esta version.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | chrF++ global (48) | Licencia |
|---|---|---:|---:|---|
| Troer Max v0.3 (este) | 12B + LoRA | br/gwenedeg/gallo <-> fr | 61,91 | Gemma |
| Troer Pro v0.2 | 3B (T5, PEFT) | br <-> fr | 50,02 | Apache 2.0 |
| Troer Mini v0.2 | 484M | br <-> fr | 48,44 | MIT |
| TranslateGemma-12B base | 12B | multilingue general | 30,02 | Gemma |
| Google MADLAD-400 3B | 3B | multilingue, sin gallo | 26,73 | Apache 2.0 (MADLAD) |

Troer Max v0.3 supera a sus alternativas abiertas en el suite del autor, pero las versiones posteriores (v0.4 y v0.5) lo superan y estan recomendadas por el propio autor. Troer Pro y Troer Mini ofrecen licencias mas permisivas (Apache 2.0 y MIT) a costa de menor calidad y, en el caso de Mini, menor cobertura dialectal.

## Limitaciones y advertencias

- Version legacy/archivada: el autor recomienda usar troer-max-v0.5, troer-pro-v0.2 o troer-mini-v0.2 en su lugar; esta version se mantiene solo por reproducibilidad.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); el suite BrezhBench es propio y de solo 48 items, lo que limita la significacion estadistica.
- Rendimiento notablemente inferior en gwenedeg (42,54 chrF++) y gallo (41,38) frente a peurunvan (71,66), lo que refleja menor cobertura de datos en esas variedades.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion heredadas del modelo base; no es una licencia de codigo abierto permisiva.
- Riesgo de alucinacion y de traduccion literal en textos muy especializados o con terminologia no vista; la fidelidad gramatical alta no garantiza correccion semantica.
- Cobertura limitada a br/fr y gallo/fr; no debe usarse para otros pares linguisticos.
- Requiere cargar un base de 12B, lo que encarece el despliegue frente a alternativas de 3B o 484M.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de los suites citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v0.3
- Arbol de la release v3.0.1: https://huggingface.co/Synapsr/troer-max-v0.3/tree/v3.0.1
- Version recomendada Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Version recomendada Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Version recomendada Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Dataset BOUQuET de Meta/Mozilla: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
- Portail Numerique OPAB: https://niverel.brezhoneg.bzh
