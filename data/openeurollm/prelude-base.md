# openeurollm/prelude-base

## Resumen

Prelude 9B base es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, una iniciativa cofinanciada por la Union Europea cuyo objetivo es construir una familia de modelos fundacionales plenamente abiertos y con fuerte cobertura de lenguas europeas. Este checkpoint es el primero de la familia y sigue de cerca la arquitectura de Qwen 3, con aproximadamente 9.093 millones de parametros en formato safetensors. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se ha entrenado en el supercomputador Leonardo (CINECA) sobre hasta 10 billones de tokens, con una mezcla de 35 lenguas dominada por el ingles (80 % del datamix incluye ingles, matematicas y codigo; el 20 % restante corresponde al resto de idiomas europeos). Incorpora un tokenizador propio SentencePiece BPE de 262.000 entradas disenado para tokenizar de forma eficiente todas las lenguas oficiales de la UE. Su relevancia actual radica en que es uno de los pocos modelos abiertos de escala 9B con cobertura explicita de lenguas minoritarias europeas (euskera, gallego, catalan, maltes, islandes, irlandes, etc.) y con publicacion completa de datos, checkpoints intermedios, configuracion de entrenamiento y resultados de evaluacion.

La extension de contexto se entrena desde 4.000 hasta 256.000 tokens, lo que lo situa en la franja alta de ventanas de contexto para su tamano. Al ser un modelo base (no instruct), su uso directo es como punto de partida para fine-tuning o para tareas de continuacion de texto; existe una variante instruct en desarrollo segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, siguiendo la arquitectura de Qwen 3 |
| Parametros totales | 9.093.567.488 (aproximadamente 9,1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado para extension de 4.000 a 256.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | 35 lenguas: albanes, euskera, bosnio, bulgaro, catalan, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, gallego, aleman, griego, hungaro, islandes, irlandes, italiano, leton, lituano, macedonio, maltes, noruego, polaco, portugues, rumano, serbio, eslovaco, esloveno, espanol, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que replica la arquitectura de Qwen 3, sin mezcla de expertos. Se entreno en el supercomputador Leonardo (CINECA) sobre hasta 10 billones de tokens, con un datamix compuesto por DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980.000 millones), Multysint/MT (811.000 millones), FinePDFs-edu (284.000 millones), Starcoder (277.000 millones), Olmo-mix (86.000 millones), MegaMath (37.000 millones) y FineMath (11.000 millones). El 80 % del mix corresponde a ingles, matematicas y codigo, y el 20 % restante a las otras 34 lenguas europeas; predominan datos web, aunque tambien hay PDFs extraidos, wiki, ciencia y datos traducidos automaticamente del proyecto MultiSynt.

El entrenamiento se realizo de forma abierta, con registro publico de curvas de perdida, throughput y demas metricas en Weights & Biases, y con checkpoints intermedios publicados (pre-anneal y post-anneal). El modelo usa un tokenizador propio SentencePiece BPE de 262.000 entradas, optimizado para las lenguas oficiales de la UE y otras lenguas europeas; existe una variante de 131.000 entradas para estudios de leyes de escala. La fase de decaimiento (annealing) amplia la ventana de contexto desde 4.000 hasta 256.000 tokens. No se documenta en la informacion disponible el uso de RLHF o DPO; al tratarse de un modelo base, no cabe esperar alineamiento por preferencias.

## Capacidades

- Generacion de texto y continuacion de texto en 35 lenguas europeas, con especial cobertura de lenguas de bajos recursos (euskera, gallego, catalan, maltes, islandes, irlandes, etc.).
- Razonamiento y conocimiento general adquiridos de un corpus de hasta 10 billones de tokens con presencia de datos cientificos, wiki y PDFs.
- Codigo: entrenado con Starcoder (277.000 millones de tokens) y datos de codigo dentro del 80 % del mix, por lo que puede completar y generar codigo, aunque sin ajuste instruct.
- Matematicas: incluye MegaMath (37.000 millones) y FineMath (11.000 millones) en el datamix.
- Ventana de contexto larga: hasta 256.000 tokens tras la fase de extension, adecuada para documentos extensos y conversaciones multi-turno largas.
- Capacidad multilingue cruzada: el tokenizador de 262.000 entradas reduce el coste de tokenizacion en lenguas no inglesas.
- No dispone de tool calling ni function calling nativo en el checkpoint base; estas capacidades requeririan fine-tuning instruct o posteriores variantes.
- No dispone de modo thinking, vision ni audio: es un modelo solo texto.
- No es un modelo de agentes ni de razonamiento multi-paso por si mismo; su uso como agente requiere ajuste adicional.

## Casos de uso

- Fine-tuning para lenguas europeas de bajos recursos: el modelo sirve como base para ajuste supervisado en euskera, gallego, catalan, maltes o islandes, aprovechando que su tokenizador y su datamix incluyen estas lenguas de forma explicita, algo poco habitual en modelos de 9B.
- Modelo base para investigacion en leyes de escala: al publicarse checkpoints intermedios, configuracion de entrenamiento y curvas de perdida, es adecuado para reproducir experimentos de scaling y estudiar el efecto del annealing y del datamix.
- Generacion aumentada por recuperacion (RAG) sobre documentacion multilingue: con 256.000 tokens de contexto puede ingerir manuales, normativa europea o expedientes completos y responder con fragmentos generados, previo ajuste instruct.
- Continuacion y asistencia de redaccion en lenguas minoritarias: util para autocompletar, parafrasear o redactar borradores en lenguas donde los modelos comerciales rinden peor, mediante prompting o fine-tuning ligero.
- Generacion de codigo como base para un modelo especializado: partiendo de los 277.000 millones de tokens de Starcoder en su entrenamiento, se puede afinar para autocompletado o generacion de tests en un dominio concreto.
- Investigacion sobre sesgos y representacion linguistica: al ser plenamente abierto (datos, pesos y logs), permite auditar como se distribuye el conocimiento entre las 35 lenguas y medir sesgos por idioma.
- Despliegue en infraestructura europea con requisitos de soberania: la licencia Apache 2.0 y el origen comunitario lo hacen apto para administraciones y empresas que necesitan control total sobre el modelo y los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a dashboards de evaluacion (prelude-evaluations), al dataset de puntuaciones (prelude-base-eval-scores) y a la visualizacion de evaluaciones en el sitio de OpenEuroLLM, pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18-19 GB solo para pesos, mas KV cache; en la practica se recomienda al menos 24 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits: alrededor de 5-6 GB, aunque no se confirman cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: al ser un transformer denso compatible con la arquitectura Qwen 3 y pesos safetensors, es desplegable con vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF; no se confirman integraciones oficiales en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenEuroLLM Prelude 9B base | 9,1B denso | Hasta 256k | Apache 2.0 | 35 lenguas europeas, datos y logs abiertos, tokenizador propio de 262k |
| Qwen 3 8B | Aproximadamente 8B denso | 128k (variante base) | Apache 2.0 | Arquitectura de referencia; menor cobertura explicita de lenguas minoritarias europeas |
| Llama 3.1 8B | 8B denso | 128k | Llama 3.1 Community License | Buena cobertura multilingue, pero licencia con restricciones y sin datos de entrenamiento abiertos |
| Gemma 2 9B | 9B denso | 8k | Gemma Terms of Use | Contexto corto y licencia con condiciones; menor cobertura de lenguas minoritarias |

Las cifras de rendimiento comparado no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni esta alineado con preferencias humanas; requiere fine-tuning o prompting cuidadoso para tareas de asistente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; al no haber pasado por RLHF/DPO, no hay mitigacion por alineamiento.
- El datamix esta dominado por ingles (80 % con matematicas y codigo), por lo que el rendimiento en las otras 34 lenguas sera previsiblemente inferior y desigual entre idiomas.
- Sesgos presentes en los corpus web (DCLM, Nemotron-CC, HPLT) y en datos traducidos automaticamente (MultiSynt), que pueden introducir artefactos de traduccion y sesgos culturales.
- Aunque se entrena para 256.000 tokens de contexto, el rendimiento efectivo en ventanas muy largas no esta documentado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario es responsable del cumplimiento normativo (por ejemplo, RGPD) en sus aplicaciones.
- El repositorio ocupa 9.622 GB, lo que incluye checkpoints intermedios y artefactos; la descarga completa no es practica para la mayoria de usuarios.
- No dispone de tool calling, vision, audio ni modo thinking; no debe evaluarse como modelo agentico sin ajuste previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento del progreso OpenEuroLLM: https://huggingface.co/spaces/openeurollm/oellm_progress
- Codigo y logs de entrenamiento: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de Weights & Biases: https://wandb.ai/openeurollm-project/baby_9b_dense
- Catalogo de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-catalogue/
- Coleccion de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/tree/main/baby
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizacion de datos: https://openeurollm.eu/prelude/data/collection
- Dashboards de evaluacion: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluacion: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Herramienta de evaluacion: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualizacion de evaluaciones: https://openeurollm.eu/prelude/evals/base
