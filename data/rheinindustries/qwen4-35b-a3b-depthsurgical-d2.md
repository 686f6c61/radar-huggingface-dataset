# RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2

## Resumen

Qwen4-35B-A3B-DepthSurgical-D2 es un adaptador PEFT de tipo LoRA desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B lo indica). El adaptador esta especializado en correccion gramatical y de errores (GEC) y traduccion automatica multilingue en el entorno europeo, y se enmarca en un estudio de colocacion de adaptadores por profundidad de capas que el autor publica como "depth-surgical".

La innovacion principal no reside en el modelo base sino en la estrategia de entrenamiento: en lugar de aplicar LoRA a todas las capas, el adaptador entrena unicamente dos bandas de capas identificadas como picos de gradiente. Con solo 9,34 millones de parametros entrenables (el 0,027% del total del modelo base) y un peso de 18 MB, el autor reporta que supera a un LoRA estandar de profundidad completa de 21,7 millones de parametros en la metrica F0.5 de EuroGEC, manteniendo ademas un 97,5% de retencion en capacidades generales.

Es relevante para desarrolladores porque demuestra que es posible obtener adaptaciones de alta calidad para tareas especificas con un coste de almacenamiento y computo minimo, y porque el adaptador puede fusionarse sobre una version cuantizada NVFP4 del modelo base sin error de cuantizacion adicional, lo que lo hace viable en hardware de consumo como una RTX 5090. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base; 9,34M entrenables en el adaptador |
| Parametros activos | ~3B en el modelo base (MoE, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenamiento y pesos); compatible con NVFP4 (fusion sin error reportado) |
| Idiomas soportados | 10 idiomas europeos (dataset EuroGEC-Real-12L / EuroMT-Clean-12L); lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 18 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts que combina atencion QSA (Query-Share Attention, segun la nomenclatura del autor) y modulos DeltaNet, con expertos compartidos y enrutadores (routers) en las capas finales. El adaptador congela el modelo base y entrena dos bandas concretas: las capas QSA de rango medio {11, 15, 19, 23} con r=16 y learning rate 1,5e-4, y las capas tardias {28..39} correspondientes a expertos compartidos y routers con r=16 en los expertos compartidos y learning rate 2e-5 en los routers.

El entrenamiento se realizo exclusivamente sobre los splits publicos de entrenamiento de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (licencia CC BY-SA 4.0), con 4.000 ejemplos emparejados, 250 pasos y batch de 16, en precision BF16 pura. No se menciona el uso de RLHF ni DPO. La innovacion tecnica destacable es la seleccion de capas por picos de gradiente (depth-surgical), que reduce el numero de parametros entrenables en un orden de magnitud frente a un LoRA de profundidad completa sin sacrificar rendimiento en la tarea objetivo.

## Capacidades

- Correccion gramatical y de errores (GEC) en 10 idiomas europeos, con metrica F0.5 de 0,5735 en el split publico de 4.000 filas.
- Traduccion automatica multilingue (MT): puntuacion global de 61,82 y 72,66 en el par EN↔X.
- Razonamiento matematico preservado al 100% segun la retencion reportada por el autor.
- Capacidades generales del modelo base Qwen4-35B-A3B conservadas al 97,5% (retencion medida sobre benchmarks del autor).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado de forma independiente en el adaptador.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no evaluadas especificamente en el adaptador.
- Compatibilidad con cuantizacion NVFP4 para despliegue en GPUs de consumo (RTX 5090) mediante script de fusion quirurgica.
- No se reportan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en pipelines de revision de textos en diez idiomas europeos, reduciendo la tasa de errores ortograficos (OE) del 36% del modelo base al 8% con un coste de almacenamiento de 18 MB.
- Traduccion automatica de documentacion tecnica: con una puntuacion EN↔X de 72,66, es adecuado para traducir manuales y articulos entre ingles y lenguas europeas manteniendo el resto de capacidades del modelo base intactas.
- Localizacion de interfaces y contenido web: al preservar el 97,5% de retencion general, el mismo modelo puede atender tanto la traduccion como tareas de generacion de texto en el mismo despliegue, simplificando la infraestructura.
- Despliegue en hardware de consumo: la fusion sin error sobre NVFP4 permite ejecutar el modelo base cuantizado con el adaptador en una RTX 5090, habilitando prototipos y demos locales sin GPUs de datacenter.
- Investigacion sobre eficiencia de PEFT: el adaptador sirve como referencia reproducible para estudiar la colocacion de LoRA por profundidad, con codigo y benchmarks publicos en el repositorio de GitHub del autor.
- Sistemas de atencion al cliente multilingue: la mejora en correccion y traduccion reduce errores en respuestas automaticas en entornos con varios idiomas europeos, aunque la ventana de contexto del modelo base no esta documentada en esta ficha.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un split publico emparejado de 4.000 filas, en BF16 puro:

| Arm | Capas entrenadas | Parametros | EuroGEC F0.5 ↑ | OE ↓ | MT All ↑ | MT EN↔X ↑ | Retencion ↑ (Math) | Ret NLL ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A0 (base) | ninguna | 0,00M | 0,3757 | 36,0% | 61,91 | 69,90 | 75,0% (70%) | 1,653 |
| D1 | Mid-QSA {11,15,19,23} | 1,55M | 0,5506 | 6,0% | 61,62 | 73,37 | 92,5% (100%) | 0,937 |
| D2 (este adaptador) | Mid-QSA + Late-Shared/Router | 9,34M | 0,5735 | 8,0% | 61,82 | 72,66 | 97,5% (100%) | 0,882 |
| D3 | Early-QSA + Early-Shared | 8,56M | 0,5478 | 10,0% | 59,96 | 67,55 | 92,5% (70%) | 1,033 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas del estudio del autor.

## Requisitos de hardware

- El adaptador en si ocupa 18 MB en safetensors; el requisito real lo determina el modelo base Qwen4-35B-A3B.
- Inferencia en BF16 del modelo base de 35B requiere aproximadamente 70 GB de VRAM, lo que exige GPUs de datacenter como A100 80GB o H100 80GB.
- Con cuantizacion NVFP4 (soportada por el autor mediante script de fusion), el modelo puede ejecutarse en una RTX 5090, segun el propio repositorio de scripts.
- Opciones de despliegue: al ser un adaptador PEFT, es compatible con frameworks que soportan LoRA sobre el modelo base (vLLM, TGI, transformers + PEFT); no se confirma soporte en llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DepthSurgical-D2 | 9,34M entrenables (base 35B) | no disponible | LoRA depth-surgical para GEC/MT | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MidQSA-D1 | 1,55M entrenables (base 35B) | no disponible | LoRA solo en QSA de rango medio | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EuroPolyglot-LoRA (P2) | no disponible | no disponible | LoRA de produccion para multilingue | Apache 2.0 | Hugging Face |
| LoRA estandar de profundidad completa (A6, referencia del autor) | 21,7M entrenables | no disponible | LoRA en todas las capas | no aplica | referencia interna |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en GEC y traduccion sobre diez idiomas europeos; su rendimiento fuera de ese dominio depende del modelo base y no se ha evaluado de forma independiente.
- Los benchmarks reportados proceden del propio autor y de un split publico de 4.000 filas; no hay validacion por terceros.
- La retencion general del 97,5% se mide con las metricas internas del autor, no con benchmarks estandar como MMLU o GSM8K.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no lo mitiga y puede amplificarlo en dominios alejados de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos europeos, puede presentar sesgos linguisticos y culturales de esas fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que conviene revisar si se redistribuyen datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La longitud de contexto y la lista exacta de idiomas no estan disponibles; conviene verificar ambas antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Adaptador D1: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MidQSA-D1
- Adaptador EuroPolyglot-LoRA (P2): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Adaptador EuroPolyglot-QSA-Shared-PLE (P1): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Modelo base cuantizado NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
