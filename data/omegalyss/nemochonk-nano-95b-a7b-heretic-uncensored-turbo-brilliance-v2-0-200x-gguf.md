# omegalyss/NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF es una cuantización GGUF publicada por el usuario omegalyss a partir del modelo Mistral `mistralai/NemoChonk-Nano-95B-A7B-Preview` y de la variante "heretic" de synthetic0x. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones activos por token (la nomenclatura A7B así lo indica), orientado a generación de texto e imagen-texto con soporte de razonamiento, tool calling y agentes.

El modelo incorpora dos capas adicionales de ajuste: una modificación "uncensored/abliterated" que elimina las capas de rechazo del modelo base, y el sistema propietario "Turbo-Brilliance V2.0 200x", que expone al prompt más de 200 modos de instrucción y razonamiento (54 modos instruct, 54 low reasoning, 54 high reasoning y 54 Xhigh reasoning), además de "AI Constructs" especializados (Brainstorm, Coder, Agent, Universal Teacher, entre otros). Su relevancia radica en ofrecer un MoE de gran escala con licencia comunitaria de Mistral y despliegue cuantizado en formato GGUF, lo que permite ejecutarlo en hardware local con un consumo de VRAM muy inferior al del modelo en bfloat16.

La información disponible no detalla la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; el tag del autor indica "mistral5", base Mistral NemoChonk |
| Parámetros totales | 95.192.439.439 (≈95,2 B) |
| Parámetros activos | ≈7 B (según la nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF en múltiples niveles (IQ2_XXS, IQ3_XXS, IQ2_M, MXFP4_MOE, entre otros; la familia se etiqueta como "200x"); técnicas de imatrix y GSQ-RCO (post-tuning tras cuantizar) |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (con cuantizaciones MXFP4 en los expertos del modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, que activa aproximadamente 7.000 millones de parámetros por token sobre un total de 95.192.439.439. Los expertos del modelo original se almacenan en formato MXFP4, razón por la cual el autor señala que la cuantización MXFP4_MOE es la más fiel al rendimiento en bfloat16. Sobre esa base, universalmente se aplicaron modificaciones "abliterated/heretic" que eliminan las capas de rechazo del modelo, y se integró el sistema Turbo-Brilliance V2.0 200x.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o attention linear. La model card indica únicamente que las cuantizaciones GSQ-RCO se post-tunean tras la cuantización y que conservan aproximadamente el 95 % (IQ3_XXS) hasta el 88 % (IQ2_XXS) del rendimiento del modelo en bfloat16. El sistema Turbo-Brilliance se activa mediante prompts o llamadas a la API y no modifica los pesos: expone constructos y modos de razonamiento predefinidos que el modelo interpreta a la hora de responder.

## Capacidades

- Generación de texto y razonamiento en múltiples niveles, con modos explícitos de pensamiento (etiquetas think), low, high y Xhigh reasoning activables desde prompt o API.
- Generación de código y asistencia de programación mediante el constructo "Coder AI Construct".
- Soporte de tool calling / function calling y de agentes, con harness para multi-step reasoning (constructo "Agent AI Construct").
- Uso conversacional multi-turno.
- Capacidades de imagen-texto (pipeline `image-text-to-text`).
- Más de 200 modos de instrucción y razonamiento, distribuidos en 54 modos instruct, 54 low reasoning, 54 high reasoning y 54 Xhigh reasoning.
- Constructos especializados: 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, más constructos específicos comme Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI y Coder AI.
- Escritura creativa, narrativa, ficción, roleplay y escritura de todos los géneros.
- Multilingüe en 50 idiomas.
- Comportamiento sin capas de rechazo (uncensored/abliterated) gracias a la modificación heretic y a la variante NSFW-Uncensored del modelo base.
- Sistema de ayuda interactiva: al escribir "help" en un chat nuevo se muestra la ayuda con sistemas, modos e instrucciones.

## Casos de uso

- Asistencia en programación: el constructo Coder AI y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD, revisión de código o generación de tests en entornos de desarrollo.
- Agentes autónomos y automatización de flujos: con el Agent AI Construct, el modelo ejecuta tareas multi-paso, invoca funciones y coordina herramientas en pipelines de automatización.
- Escritura creativa y narrativa: los modos de razonamiento tinggi y Xhigh, junto a los constructos Brainstorm AI y los modos de escritura de todos los géneros, resultan adecuados para la generación de ficción, guiones y roleplay.
- Atención al cliente conversacional: los modos instruct y low reasoning permiten conversaciones multi-turno con menor latencia, adecuadas para chatbots de soporte.
- Enseñanza y tutorización: el Universal Teacher AI Construct está pensado para explicaciones didácticas y tutorización interactiva en distintos niveles educativos.
- Razonamiento complejo bajo demanda: los modos Xhigh y AGI (21 AGI Constructs) permiten elevar el esfuerzo computacional en tareas de análisis, resolución de problemas o generación de estrategias.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir, resumir o responder preguntas sobre imágenes dentro de conversaciones.
- Despliegue local multilingüe: al estar cuantizado en GGUF y soportar 50 idiomas, puede utilizarse como modelo base en aplicaciones de traducción o asistencia multilingüe en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que las métricas de las cuantizaciones GSQ-RCO se aproximan al 95 % (IQ3_XXS) y al 88 % (IQ2_XXS) del rendimiento en bfloat16, y que MXFP4 ofrece un rendimiento cercano a bfloat16, pero no se aportan valores concretos de MMLU, HumanEval, GSM8K ni de ninguna otra batería.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un MoE con ≈7 B parámetros activos, la variante MXFP4_MOE y las IQ3_XXS ocupan bastante menos que los 95 B totales, pero la VRAM necesaria depende del nivel de cuantización y del tamaño del archivo descargado, que no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se especifica; el modelo base en bfloat16 (≈190 GB) no cabe en GPUs de consumo, pero el formato GGUF cuantizado está orientado a inferencia local con menor VRAM.
- Opciones de despliegue: llama.cpp cumple con el formato GGUF; vLLM, Ollama y TGI no se mencionan en la información disponible, aunque GGUF es compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF | 95,2 B totales / ≈7 B activos | no disponible | sin benchmarks publicados; según el autor, 88-95 % del BF16 en cuantizaciones GSQ-RCO | mistral-5-ecosystem-open-weight-license | Hugging Face (omegalyss) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2 B / ≈7 B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95,2 B / ≈7 B activos | no disponible | no disponible | no disponible | Hugging Face (synthetic0x) |

No se dispone de información adicional sobre modelos comparables de otros proveedores.

## Limitaciones y advertencias

- El modelo está modificado para eliminar las capas de rechazo (abliterated/heretic); puede generar contenido no apto para todos los públicos, y no se recomienda su uso en producción sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no aporta métricas de fiabilidad.
- La longitud de contexto no está documentada en la información disponible.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other": antes de uso comercial es obligatorio revisar los términos del archivo LICENSE.md del repositorio.
- El tamaño del repositorio es de 196,8 GB, por lo que la descarga completa requiere mucho espacio en disco.
- Las cuantizaciones más agresivas (IQ2_XXS) reducen el rendimiento al ≈88 % del modelo en bfloat16, según el propio autor.
- El sistema Turbo-Brilliance (modos, constructos) depende de que el cliente use las convenciones de prompt y API correspondientes; su comportamiento no está respaldado por benchmarks independientes.

## Enlaces

- Hugging Face: https://huggingface.co/omegalyss/NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante heretic de synthetic0x: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Autor original citado en la model card (DavidAU): https://huggingface.co/DavidAU
