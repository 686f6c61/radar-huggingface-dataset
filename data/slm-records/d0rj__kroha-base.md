# SLM-Records/d0rj__Kroha-base

## Resumen

Kroha-base es un modelo de lenguaje de tipo base publicado por el usuario SLM-Records en el Hub de Hugging Face (repositorio `SLM-Records/d0rj__Kroha-base`), con 71.685.904 parametros totales segun los metadatos del Hub y un tamano de repositorio de 0,3 GB. Se distribuye con pesos en safetensors y codigo personalizado bajo el identificador de arquitectura `kroha_routed_norm`, y combina en sus etiquetas mixture-of-experts, gated-deltanet, recurrent y looped, lo que sugiere un diseno hibrido de estado recurrente con enrutado y normalizacion propios.

El modelo esta orientado a la generacion de texto y a un perfil multilingue inusualmente amplio: 36 codigos de idioma declarados, que cubren ingles, ruso y un conjunto extenso de lenguas de la Federacion Rusa y de Asia Central (tartaro, bashkirio, kazajo, ucraniano, uzbeco, belaruso, kirguis, chuvasio, sajá, tuvano, udmurto, mari, komi, karelia, entre otras). El entrenamiento declara el uso de corpus como HPLT 3.0, FineWeb-2, FineWeb-Edu, FineMath, Dolma3 Dolmino Mix, DCLM, Ultra-FineWeb-L3, UltraData-Code y UltraData-Math, lo que indica una mezcla de web filtrada, matematicas y codigo.

Es relevante ahora porque representa un caso de modelo pequeno (del orden de 70 millones de parametros) con vocacion multilingue de baja difusion y arquitectura recurrente experimental, un nicho poco cubierto por los lanzamientos comerciales. La ficha publica del modelo no incluye resultados verificados de benchmarks, autorias detalladas ni especificaciones de contexto, por lo que buena parte de los datos tecnicos debe tratarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrente con enrutado y normalizacion propios (`kroha_routed_norm`); etiquetas: mixture-of-experts, gated-deltanet, recurrent, looped |
| Parametros totales | 71.685.904 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion declarada se ejecuto a 2K) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se declara GGUF ni otras variantes) |
| Idiomas soportados | 36: en, ru, tt, ba, kk, uk, uz, be, ky, alt, atv, bxr, ce, cv, kbd, kca, kjh, koi, kpv, krc, krl, kum, lez, lud, mdf, mhr, mns, mrj, myv, nog, olo, sah, tyv, udm, vep, xal |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio apunta a un modelo hibrido: combina atencion lineal de tipo gated DeltaNet, componentes recurrentes y capas repetidas en bucle (looped), con un mecanismo de mezcla de expertos y una variante propia de normalizacion denominada `kroha_routed_norm`. Requiere codigo personalizado (`custom_code`), de modo que la carga del modelo depende de los archivos incluidos en el repositorio y no de una implementacion estandar de transformers. El numero de parametros activos, el numero de expertos, la profundidad y los detalles de las capas looped no estan disponibles en la informacion proporcionada.

En cuanto a datos, las etiquetas enumeran un conjunto amplio de fuentes: web filtrada de alta calidad (FineWeb-Edu, FineWeb-2, FineWeb2-HQ, Ultra-FineWeb-L3, DCLM baseline, dolma3_dolmino_mix-100B-1025, FinePDFs-Edu), matematicas (FineMath, UltraData-Math), codigo (UltraData-Code, codeparrot-clean-train), enciclopedico (Wikipedia), corpus ruso y de ciencias sociales (ru_science, cultura_ru_edu, SNeG-data-1.0, FineDNA), corpus multilingue (HPLT 3.0) y colecciones de lenguas minoritarias del Volga y Siberia (mari, khakas, chuvash). Las etiquetas tambien referencian cuatro identificadores de arXiv. No se declara el numero total de tokens de entrenamiento, la composicion porcentual por idioma ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; la etiqueta `base-model` sugiere que no existe un post-entrenamiento conversacional.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion, orientada a casos de uso de modelo base sin instrucciones.
- Cobertura multilingue de 36 idiomas, con enfasis en ingles, ruso y lenguas regionales de Russia y Asia Central.
- Corpus de preentrenamiento con presencia explicita de datos de codigo (UltraData-Code, codeparrot) y de matematicas (FineMath, UltraData-Math), lo que sugiere capacidad basica en esas areas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es base, sin adaptacion declarada para agentes).
- Modo de razonamiento explicito (etiquetas think): no se menciona en la informacion disponible.
- Capacidades de vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Experimentacion en arquitecturas recurrentes y hibridas: el modelo es un banco de pruebas util para investigadores que quieran comparar atencion tipo gated DeltaNet con capas looped y mezcla de expertos en un tamano manejable de 71,7 millones de parametros, desplegable en una sola GPU.
- Lenguas de bajos recursos del Volga y Siberia: al declarar 30 codigos de idiomas minoritarios (mari, chuvasio, sajá, tuvano, udmurto, komi, carelio, entre otros) sobre corpus especificos como khakas-monolingual-corpus o chuvash_mono, puede emplearse como punto de partida para tareas de continuacion de texto, normalizacion ortografica o generacion asistida en esas lenguas.
- Base para fine-tuning por dominio: al ser un modelo base con licencia CC-BY-4.0 y pesos en safetensors, es candidato a ajuste supervisado en tareas especificas en ruso o ingles (clasificacion, extraccion, resumen) con costes de computo bajos.
- Generacion de codigo en entornos con recursos limitados: el uso de codeparrot y UltraData-Code en el preentrenamiento permite evaluar el modelo como asistente de autocompletado muy ligero en despliegues locales sobre CPU o GPU de gama media, siempre que se valide empiricamente la calidad.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el subtipo declarado indican potencial para dialogo inicial, aunque al ser un modelo base requerira ajuste por instrucciones antes de usarse en atencion al cliente (no dispone de tool calling declarado).
- Investigacion en eficiencia de memoria: una arquitectura recurrente con 71,7 millones de parametros permite estudiar el compromiso entre longitud de contexto, memoria y rendimiento sin necesidad de infraestructura de varios nodos.
- Evaluacion multimodal de evaluadores: el autor publica una bateria coherente de evaluacion (el fichero `evaluation.json`) sobre tareas de conocimiento y sentido comun, util como referencia para comparar modelos pequenos multilingues bajo el mismo protocolo.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor y no estan verificados (`verified: false`). La fuente indicada es "Kroha matched 50-task evaluation, vLLM BF16, 2K". No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, MMLU directo, etc.) en la informacion disponible.

| Tarea | Metrica | Resultado |
|---|---|---|
| arc_challenge (0-shot) | acc_norm | 22,61 % (0,2261) |
| arc_easy (0-shot) | acc_norm | 36,83 % (0,3683) |
| arithmark3 (0-shot) | acc_norm | 33,80 % (0,338) |
| balanced_copa (0-shot) | acc | 52,70 % (0,527) |
| blimp (0-shot) | acc | 74,42 % (0,7442) |
| boolq (0-shot) | acc | 60,55 % (0,6055) |
| commonsense_qa (0-shot) | acc | 20,64 % (0,2064) |
| hellaswag (0-shot) | acc_norm | 29,45 % (0,2945) |
| lambada_openai (0-shot) | acc | 25,93 % (0,2593) |
| mmlu_continuation (0-shot) | acc | 24,67 % (0,2467) |
| openbookqa (0-shot) | acc_norm | 26,00 % (0,26) |
| piqa (0-shot) | acc_norm | 55,55 % (0,5555) |
| sciq (0-shot) | acc_norm | 60,00 % (0,6) |

Los resultados son compatibles con un modelo base de 71,7 millones de parametros evaluado en modalidad de continuacion sin ajuste por instrucciones: presenta valores proximos al azar en tareas de conocimiento (arc_challenge, commonsense_qa, hellaswag) y cifras algo por encima en tareas linguisticas como blimp o sciq. El autor declara una bateria de 50 tareas, pero en la informacion proporcionada solo se han incluido las 13 anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,15 GB para los pesos (71,7 millones de parametros a 2 bytes) mas cache de estado recurrente y activaciones; el repositorio ocupa 0,3 GB en total. En la practica cabe en cualquier GPU moderna.
- VRAM en FP32: alrededor de 0,3 GB para pesos. En cuantizacion de 8 bits se situaria en el orden de 0,07-0,1 GB, y en 4 bits por debajo de 0,08 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: el modelo es lo suficientemente pequeno para ejecutarse en RTX 3060, RTX 4070, RTX 4090, A100 o H100 sin problemas de capacidad; no se han declarado requisitos minimos oficiales.
- Cabe en GPU de consumo sin despeinarse y en CPU moderna con 1-2 GB de RAM disponible.
- Opciones de despliegue: la evaluacion del autor se realizo con vLLM en BF16, lo que confirma compatibilidad con ese motor (previa carga del codigo personalizado). El repositorio usa transformers con `custom_code`, por lo que llama.cpp, Ollama o TGI no estan declarados como soportados y requeririan conversiones y adaptaciones. Dado que la arquitectura no es un transformer estandar, las conversiones a GGUF no estan disponibles.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos publicados suficientes para construir una comparativa cuantitativa fiable. Los modelos comparables en la categoria de "modelo base muy pequeno con foco en lenguas de Rusia y Asia Central" serian familias como los modelos rusos de tamano reducido (por ejemplo, variantes ligeras de ruGPT o de la familia ruadapt) o modelos pequenos multilingues (por ejemplo, variantes de 70-200 millones de parametros de SmolLM o Qwen), pero no se han incluido datos de sus parametros, contexto, rendimiento ni licencia en la informacion proporcionada. Por tanto:

| Modelo | Parametros | Contexto | Idioma | Licencia | Datos disponibles |
|---|---|---|---|---|---|
| Kroha-base | 71,7 M | no disponible | 36 idiomas (en, ru y lenguas regionales) | CC-BY-4.0 | evaluacion de 50 tareas parcial |
| Alternativas de modelos pequenos multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas en lenguas de Rusia y Asia Central | no disponible | no disponible | no disponible | no disponible | no disponible |

Se recomienda recalcular la comparativa con datos oficiales de las alternativas antes de utilizar el modelo como referencia.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no se ha realizado RLHF, DPO ni instruction tuning segun la informacion disponible, por lo que su comportamiento en modo conversacional sera limitado y poco predecible.
- Riesgo de alucinacion: como todo modelo de lenguaje de su escala, no dispone de mecanismos de verificacion factual y puede generar contenido plausible pero incorrecto, especialmente en lenguas de bajos recursos.
- Sesgos: los corpus web y enciclopedicos utilizados (FineWeb, Wikipedia, HPLT) arrastran sesgos culturales, geograficos y linguisticos no auditados en la model card.
- Longitud de contexto: no declarada, aunque la evaluacion se realizo a 2K tokens; no se debe asumir soporte mucho mayor sin verificacion.
- Cobertura idiomatica desigual: las 36 lenguas declaradas no implican calidad uniforme; las lenguas con corpus pequenos (mari, chuvasio, khakas, sajá) tendran menor calidad de generacion.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion al autor y no otorga garantia sobre el origen de los datos de entrenamiento ni sobre derechos de terceros en los corpus.
- Dependencia de codigo personalizado: la carga requiere los archivos `custom_code` del repositorio, lo que limita el soporte en herramientas estandar (llama.cpp, Ollama) y aumenta el riesgo de incompatibilidades al actualizar transformers.
- Evaluaciones no verificadas: todos los resultados de benchmark estan marcados como `verified: false` y proceden del propio autor, sin reproducibilidad independiente.
- Repositorio con muy pocas descargas y me gusta: 0 descargas y 0 me gusta en la fecha de la ficha, lo que implica ausencia de validacion comunitaria y trazabilidad limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SLM-Records/d0rj__Kroha-base
- Fichero de evaluacion declarado: https://huggingface.co/d0rj/Kroha-base/blob/main/evaluation.json
- Referencia arXiv 2412.06464: https://arxiv.org/abs/2412.06464
- Referencia arXiv 2410.20672: https://arxiv.org/abs/2410.20672
- Referencia arXiv 2603.15031: https://arxiv.org/abs/2603.15031
- Referencia arXiv 2610.02185: https://arxiv.org/abs/2610.02185
- Dataset HPLT 3.0: https://huggingface.co/datasets/HPLT/HPLT3.0
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Dolma3 Dolmino Mix: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset DCLM baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset codeparrot-clean-train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
