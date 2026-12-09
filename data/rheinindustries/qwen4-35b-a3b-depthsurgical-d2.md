# RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2

## Resumen

Qwen4-35B-A3B-DepthSurgical-D2 es un adaptador PEFT de tipo LoRA desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador no es un modelo autonomo: requiere cargarse junto al base y anade unicamente 9,34 millones de parametros entrenables (0,027 % del total), empaquetados en un repositorio de 18 MB.

El objetivo del adaptador es doble: correccion gramatical multilingue (GEC) en 12 lenguas europeas y traduccion entre 66 pares de idiomas del mismo conjunto. Su interes tecnico reside en la estrategia de entrenamiento "depth-surgical": en lugar de aplicar LoRA a todas las capas, solo se adaptan dos bandas concretas del modelo base identificadas como picos de gradiente, las capas QSA intermedias {11, 15, 19, 23} y el bloque de expertos compartidos y routers tardios {28..39}. Segun el autor, esta seleccion permite superar a un LoRA estandar de 21,7 millones de parametros con menos de la mitad de parametros entrenables.

La relevancia actual del adaptador es que demuestra que el ajuste fino selectivo por profundidad puede ser mas eficiente en parametros que el ajuste completo, manteniendo un 97,5 % de retencion en capacidades generales (100 % en matematicas) segun los datos declarados. Esta pensado para despliegues de produccion en entornos europeos multilingues donde el coste de almacenamiento y el olvido catastrofico son factores criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 9,34 M entrenables (adaptador); base 35 B |
| Parametros activos | 3 B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; compatible con NVFP4 mediante merge quirurgico |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts y atencion QSA (Qwen Sparse Attention). La innovacion del adaptador es la seleccion quirurgica de capas: se entrenan dos bandas identificadas como picos de gradiente, las capas QSA intermedias {11, 15, 19, 23} con rango 16 y learning rate 1,5e-4, y el bloque tardio de expertos compartidos y routers {28..39} con rango 16 en los expertos compartidos y learning rate 2e-5 en los routers. En total, 80 tensores adaptados que viven en BF16 puro.

El entrenamiento utilizo exclusivamente los splits publicos de train de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (licencia CC BY-SA 4.0), con 4.000 ejemplos emparejados, 250 pasos y batch de 16, todo en BF16. No se menciona el uso de RLHF ni DPO. El autor documenta un procedimiento de merge quirurgico sobre el checkpoint cuantizado RadixArk/Qwen4-35B-A3B-NVFP4 con 0 % de error de cuantizacion, lo que permite desplegar el adaptador sobre pesos NVFP4 sin perdida adicional.

## Capacidades

- Correccion gramatical y de estilo (GEC) en 12 lenguas europeas, con metrica Edit F0.5 y control explicito de sobreedicion.
- Traduccion automatica entre 66 pares de idiomas europeos (EN↔X y combinaciones cruzadas).
- Generacion de texto general heredada del modelo base Qwen4-35B-A3B.
- Razonamiento matematico preservado al 100 % segun la retencion declarada.
- Capacidades multilingues limitadas al conjunto europeo de 12 idiomas (no se declaran otras lenguas).
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en un pipeline de revision de textos en checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano, con una tasa de sobreedicion del 6,67 % declarada, lo que reduce las modificaciones innecesarias en textos ya correctos.
- Traduccion automatica en entornos europeos: con 66 pares de idiomas y un chrF++ de 61,81, es adecuado para traduccion interna de documentacion, correos y contenido web entre lenguas de la UE.
- Localizacion de productos multilingues: el modelo permite unificar la correccion y la traduccion en un unico adaptador de 18 MB, simplificando el despliegue frente a mantener dos modelos especializados.
- Preprocesado de datos para entrenamiento: puede usarse para normalizar y limpiar corpus multilingues antes de alimentar otros modelos, gracias a su bajo coste de parametros y su capacidad de ejecutarse sobre el base cuantizado en NVFP4.
- Asistencia a traductores humanos: el adaptador puede generar una primera version corregida y traducida que el revisor humano edita, aprovechando el control de sobreedicion para no alterar el estilo del autor.
- Despliegue en hardware de consumo: al ocupar solo 18 MB y poder fusionarse con pesos NVFP4, el adaptador es viable en GPUs consumer de gama alta (por ejemplo, RTX 5090) para inferencia local de tareas GEC y MT europeas.
- Moderacion y normalizacion de contenido generado por usuarios: util para corregir texto introducido por usuarios en foros o formularios en las 12 lenguas soportadas antes de almacenarlo o analizarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de los datasets publicos:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Correccion gramatical 12 lenguas | EuroGEC-Real-12L (test) | Edit F0.5 | 0,7176 |
| Correccion gramatical 12 lenguas | EuroGEC-Real-12L (test) | Clean Over-Edit Rate | 0,0667 |
| Traduccion 66 pares | EuroMT-Clean-12L (test) | chrF++ | 61,81 |

Comparativa interna declarada en la model card (split publico emparejado de 4.000 filas, BF16 puro):

| Arm | Capas entrenadas | Parametros | EuroGEC F0.5 (10L) | OE (10L) | MT all | MT EN↔X | Retencion (Math) | Ret NLL |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A0 (base) | ninguna | 0,00 M | 0,3757 | 36,0 % | 61,91 | 69,90 | 75,0 % (70 %) | 1,653 |
| D1 | QSA intermedias {11,15,19,23} | 1,55 M | 0,5506 | 6,0 % | 61,62 | 73,37 | 92,5 % (100 %) | 0,937 |
| D2 (este) | QSA intermedias + expertos/routers tardios | 9,34 M | 0,5735 | 8,0 % | 61,82 | 72,66 | 97,5 % (100 %) | 0,882 |
| D3 | QSA tempranas + expertos tempranos | 8,56 M | 0,5478 | 10,0 % | 59,96 | 67,55 | 92,5 % (70 %) | 1,033 |

## Requisitos de hardware

- El adaptador pesa 18 MB en safetensors; el coste real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base en BF16: no disponible en la informacion proporcionada; para un MoE de 35 B con 3 B activos se requiere tipicamente hardware de clase A100/H100 o multi-GPU consumer.
- GPU recomendadas: el autor menciona explicitamente RTX 5090 para el merge NVFP4; tambien son adecuadas A100, H100 y H200 para el base en BF16.
- Cabe en GPU consumer solo en cuantizaciones agresivas (NVFP4 u otras de 4 bits) y con suficiente VRAM; no se aportan cifras exactas.
- Opciones de despliegue: PEFT sobre transformers; merge quirurgico documentado en `scripts/fast_rtx5090/surgical_nvfp4_merge.py` sobre RadixArk/Qwen4-35B-A3B-NVFP4. No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-DepthSurgical-D2 | 9,34 M adaptador / 35 B base | no disponible | LoRA quirurgico por profundidad | Apache 2.0 |
| Qwen4-35B-A3B-MidQSA-D1 (mismo autor) | 1,55 M adaptador / 35 B base | no disponible | LoRA solo en QSA intermedias | Apache 2.0 |
| Qwen4-35B-A3B-EuroPolyglot-LoRA (P2) | no disponible | no disponible | LoRA full-depth de produccion | Apache 2.0 |
| Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE (P1) | no disponible | no disponible | LoRA con QSA y expertos compartidos | Apache 2.0 |

No se dispone de comparativas con adaptadores GEC/MT de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados (`verified: false` en el model-index); deben tomarse como cifras del autor.
- El adaptador no es autonomo: requiere el modelo base Qwen4-35B-A3B y no funciona de forma aislada.
- La cobertura linguistica esta limitada a 12 lenguas europeas; no se declaran capacidades fuera de ese conjunto.
- La tasa de sobreedicion del 8 % en el split de 10 lenguas y del 6,67 % en el de 12 lenguas implica que el modelo puede modificar texto ya correcto; conviene revisar en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el entrenamiento se limita a 4.000 ejemplos, lo que puede limitar la robustez en dominios especializados.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse.
- La licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas de los datos.
- No se aportan datos de latencia, throughput ni contexto maximo, lo que dificulta planificar despliegues de produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Adaptador D1: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MidQSA-D1
- Adaptador de produccion P2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Adaptador de produccion P1: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Checkpoint NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
