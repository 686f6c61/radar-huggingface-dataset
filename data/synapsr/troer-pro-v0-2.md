# Synapsr/troer-pro-v0.2

## Resumen

Troer Pro v0.2 es un adaptador LoRA de traducción automática para bretón y galó, en ambas direcciones con el francés. Lo desarrolla Synapsr y se publica bajo licencia Apache 2.0. El modelo se construye sobre `google/madlad400-3b-mt`, un transformer encoder-decoder de tipo T5 con 3.000 millones de parámetros, y añade un adaptador PEFT entrenado específicamente para el par lingüístico bretón-francés y galó-francés. El paquete de pesos ocupa unos 0,4 GB, lo que refleja que solo se distribuyen los pesos del adaptador, no el modelo base completo.

El problema que aborda es la baja cobertura de las lenguas celtas y minoritarias en los sistemas de traducción comerciales. Ni DeepL ni NLLB-200 cubren el bretón, y herramientas como Google Translate no ofrecen galó. Troer Pro v0.2 se presenta como una alternativa open weights que cubre variedades dialectales concretas (peurunvan estándar, KLT oral, gwenedeg o vannetais, y galó de Alta Bretaña), con métricas declaradas por el autor sobre conjuntos de evaluación sin fuga de datos.

La relevancia actual reside en dos factores: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el formato de adaptador LoRA reduce el coste de despliegue frente a un ajuste completo del modelo de 3B. El autor declara una puntuación chrF++ global de 50,02 en su suite interna BrezhBench v1 y de 40,31 en el benchmark internacional BOUQuET de Meta y Mozilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (base google/madlad400-3b-mt) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones en el modelo base; el adaptador LoRA se distribuye aparte (repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Bretón (peurunvan, KLT oral, gwenedeg/vannetais) y galó, con francés como lengua puente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es MADLAD-400 3B, un transformer encoder-decoder con arquitectura T5 entrenado por Google sobre datos multilingües a gran escala. Sobre él, Synapsr entrena un adaptador LoRA que especializa el modelo en la traducción entre bretón, galó y francés. El adaptador se distribuye como artefacto PEFT independiente, de modo que en inferencia hay que cargar primero el modelo base y después aplicar los pesos LoRA.

Según la model card, el adaptador se entrena sobre un corpus propio denominado Mega-Corpus v6, de 590.449 filas, con un control de fuga de datos (LeakageFirewall) que verifica que ninguna frase de los conjuntos de evaluación aparece en el entrenamiento. La evaluación se realiza sobre dos conjuntos: BrezhBench v1, una suite auditada de 48 ítems repartidos en 6 pistas (40 de bretón y 8 de galó), y un subconjunto determinista de 200 frases del benchmark BOUQuET de Meta y Mozilla, estratificado en 8 dominios. No se detalla en la información disponible la composición exacta del corpus, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción automática bretón-francés en ambas direcciones, incluyendo la variedad estándar peurunvan.
- Traducción de la variedad gwenedeg (vannetais), con menor rendimiento declarado que el estándar.
- Traducción de galó (lengua de oïl de Alta Bretaña) hacia y desde francés.
- Manejo de mutaciones consonánticas y sintaxis bretona, con una puntuación declarada de fidelidad gramatical simbólica del 99,17 %.
- Traducción de terminología y topónimos, con chrF++ declarado de 65,76 en esa pista.
- Cobertura de registros orales y de radio en la variedad KLT.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio; el pipeline declarado es exclusivamente de traducción.

## Casos de uso

- Traducción de documentación administrativa y pública al bretón: el modelo puede integrarse en flujos de publicación de contenido institucional en peurunvan, la variedad con mejor rendimiento declarado (chrF++ 63,2), para digitalizar servicios públicos en Bretaña.
- Localización de sitios web y aplicaciones al bretón y al galó: al ser un adaptador LoRA sobre un modelo de 3B con licencia Apache 2.0, se puede desplegar en infraestructura propia y traducir cadenas de interfaz y contenido editorial sin depender de APIs comerciales que no cubren estas lenguas.
- Subtitulado y transcripción de medios audiovisuales en bretón: la pista de registro oral y radio KLT, aunque con rendimiento más bajo (chrF++ 35,91), permite abordar la traducción de entrevistas y programas de radio hacia francés para archivo y accesibilidad.
- Preservación y estudio del galó: el modelo cubre el galó de Alta Bretaña (chrF++ 35,83), una lengua sin soporte en Google Translate, DeepL o NLLB-200, lo que lo hace útil para proyectos de documentación lingüística y corpus académicos.
- Traducción de contenido comunitario y redes sociales: el benchmark BOUQuET incluye dominios de conversación, publicaciones sociales y comentarios, por lo que el modelo está evaluado en registros informales además de los formales.
- Investigación en traducción de lenguas de bajos recursos: el adaptador sirve como punto de partida reproducible (Apache 2.0, formato PEFT) para experimentos de ajuste fino adicional sobre variedades dialectales o para comparativas académicas con modelos mayores.
- Atención al ciudadano bilingüe: integrado en un chatbot o formulario, puede traducir consultas en bretón al francés para que las gestione personal que no domina la lengua, con la ventaja de que el modelo corre en local y no envía datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre BrezhBench v1, suite de 48 ítems:

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 ítems) | 50,02 |
| BLEU global (48 ítems) | 27,21 |
| Fidelidad gramatical simbolica | 99,17 |
| chrF++ solo breton (40 ítems) | 52,60 |
| chrF++ peurunvan (estandar) | 63,20 |
| chrF++ mutaciones y sintaxis | 72,41 |
| chrF++ oral radio / KLT | 35,91 |
| chrF++ gwenedeg (vannetais) | 27,80 |
| chrF++ terminologia y toponimos | 65,76 |
| chrF++ galo (Alta Bretana) | 35,83 |

Resultados declarados sobre BOUQuET (Meta/Mozilla, subconjunto de 200 frases, 8 dominios):

| Metrica | Valor |
|---|---|
| chrF++ global (200) | 40,31 |
| BLEU global (200) | 18,99 |
| chrF++ breton a frances | 44,55 |
| chrF++ frances a breton | 35,73 |

Comparativa declarada por el autor en la misma suite BrezhBench v1 de 48 ítems:

| Solucion | chrF++ global 48 | Breton 40 | Galo |
|---|---:|---:|---:|
| Troer Max v0.4 (PEFT 12B) | 63,73 | 68,74 | 36,4 |
| Troer Max v0.5 (48L + TEaR-v2) | 59,42 | 63,30 | 38,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | no disponible |
| Google Translate | 50,09 | 57,30 | no disponible |
| Troer Pro v0.2 (3B) | 50,02 | 52,60 | 35,8 |
| Troer Mini v0.2 (484M) | 48,44 | 52,46 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | no disponible |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | no disponible |
| Apertium (reglas) | 12,63 | 14,71 | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB, pero requiere cargar el modelo base MADLAD-400 3B en memoria para inferencia.
- VRAM estimada: en fp16, el modelo base de 3B necesita aproximadamente 6-7 GB de VRAM; en int8, alrededor de 3-4 GB; en int4, unos 2-3 GB. Estas cifras son estimaciones a partir del tamaño del modelo base, no datos publicados en la model card.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren el modelo en fp16 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas de 6 GB en cuantización de 4 bits. El modelo base es un T5 de 3B, manejable en hardware de gama media.
- Opciones de despliegue: PEFT con Transformers para cargar base y adaptador; vLLM y TGI para servir el modelo fusionado; llama.cpp y Ollama no soportan de forma nativa la arquitectura T5 encoder-decoder con adaptador LoRA de este tipo, por lo que habría que fusionar los pesos y convertirlos a GGUF para usarlos en esas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona 0,04 s por frase para la variante Mini de 484M, pero no publica cifras para la variante Pro de 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ 48 (declarado) | Licencia | Cobertura |
|---|---|---|---|---|---|
| Troer Pro v0.2 | 3B (base) + LoRA | no disponible | 50,02 | Apache 2.0 | br, gwenedeg, galo, fr |
| Troer Mini v0.2 | 484M | no disponible | 48,44 | MIT | br, gwenedeg, galo, fr |
| Google MADLAD-400 3B | 3B | no disponible | 26,73 | Apache 2.0 (segun modelo base) | multilingue, sin galo |
| Google Translate | propietario | no disponible | 50,09 | propietario | br, sin galo |
| lgrobol M2M-100 418M | 418M | no disponible | 30,08 | no disponible | solo br a fr |
| TranslateGemma-12B (base) | 12B | no disponible | 30,02 | no disponible | multilingue, sin ajuste |

La ventaja diferencial de Troer Pro v0.2 frente a MADLAD-400 3B sin ajustar es notable: el adaptador casi duplica el chrF++ declarado sobre el mismo modelo base (50,02 frente a 26,73). Frente a Google Translate, el autor declara una puntuación global ligeramente inferior (50,02 frente a 50,09) pero con cobertura de galó, que el servicio comercial no ofrece. Frente a la variante Mini de 484M, la Pro obtiene una mejora moderada en global (50,02 frente a 48,44) a cambio de un modelo base seis veces mayor.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; conviene tratarlos como indicativos hasta que exista una evaluación independiente.
- El rendimiento en gwenedeg (chrF++ 27,80) y en galó (35,83) es sustancialmente inferior al del bretón estándar (63,20), lo que limita su uso en producción para esas variedades sin revisión humana.
- La pista de registro oral y radio KLT obtiene 35,91 de chrF++, por lo que la traducción de audio transcrito o lenguaje informal es menos fiable.
- La dirección francés a bretón rinde peor que la inversa (35,73 frente a 44,55 en BOUQuET), un desequilibrio a tener en cuenta al diseñar flujos bidireccionales.
- No hay información sobre sesgos lingüísticos, de género o culturales del adaptador; al ser un modelo entrenado sobre un corpus propio, puede reproducir sesgos presentes en las fuentes.
- Riesgo de alucinación en terminología especializada y nombres propios fuera del corpus de entrenamiento, pese a la puntuación declarada de 65,76 en esa pista.
- La longitud de contexto no está documentada; para documentos largos habrá que segmentar y traducir por fragmentos.
- El paquete distribuido es solo el adaptador: el despliegue exige descargar y cargar el modelo base MADLAD-400 3B, lo que añade complejidad y peso frente a un modelo autónomo.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y las condiciones de los corpus de entrenamiento antes de un uso comercial a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-pro-v0.2
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Organización Synapsr en Hugging Face: https://huggingface.co/Synapsr
- Benchmark BOUQuET (Meta/Mozilla): https://huggingface.co/datasets/facebook/bouquet
- Repositorio de evaluación citado en la model card: `eval/benchmark_competitors_48.json` y `eval/benchmark_bouquet_200.json` (dentro del repositorio del modelo)
- Portal Numérico OPAB (referencia comparativa): https://niverel.brezhoneg.bzh
