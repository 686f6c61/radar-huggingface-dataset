# Plus-Ten/Ling-3.2-flash-EXL3-2.9bpw

## Resumen

Ling-3.2-flash-EXL3-2.9bpw es una cuantizacion EXL3 del modelo inclusionAI/Ling-3.2-flash, publicada por el usuario Plus-Ten. Se trata de un modelo de arquitectura híbrida denominada "bailing_hybrid" con mezcla de expertos (MoE), pensado para tareas multimodales de imagen-texto a texto y conversacionales. El checkpoint original en FP8 ocupa 575 GB; esta version lo reduce a 211,8 GB en 75 ficheros mediante cuantizacion de precision mixta a 2,91 bits por peso sobre todas las matrices cuantizadas (2,85 bits sobre los expertos enrutados).

La relevancia de esta publicacion radica en que permite ejecutar un modelo de aproximadamente 105.800 millones de parametros totales en hardware mucho mas modesto que el requerido por el checkpoint FP8 original, con una perdida de calidad medida y documentada: una divergencia KL de 0,0324 respecto al FP8 en los tokens que el propio modelo genera, con una coincidencia top-1 del 93,70 %. La cuantizacion se realizo con el cuantizador de exllamav3 1.7.1 (codebook `mul1`) y conserva intactos los componentes sensibles como embeddings, router, normas, torre de vision y la capa MTP para decodificacion especulativa.

El modelo base esta publicado bajo licencia MIT y esta orientado a generacion de texto, razonamiento, llamadas a herramientas y procesamiento de imagenes. Esta ficha describe la version cuantizada, cuyas capacidades heredan las del modelo original pero con las particularidades de precision descritas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido "bailing_hybrid" con MoE (KDA + MLA en atencion) |
| Parametros totales | 105.821.815.856 (aprox. 105,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, precision mixta a 2,91 bits por peso (2,848 en expertos enrutados; 4,327 en atencion; 4 en capa MTP; 6 en experto compartido y lm_head; 5 en MLP denso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tensores EXL3 `.trellis`, `.suh`, `.svh`, `.mul1`) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura hibrida que combina atencion KDA (63 capas) y MLA (9 capas), con capas de mezcla de expertos en las capas 4 a 71 y un MLP denso en las capas 0 a 3. Incluye un experto compartido, una torre de vision para entrada de imagenes y una capa MTP (layer 72) que actua como drafter para decodificacion especulativa. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y las fases de alineacion (RLHF/DPO) del modelo original no estan disponibles en la informacion proporcionada.

La cuantizacion se realizo a partir del checkpoint oficial FP8 (bloques de 128 x 128, 575 GB) con el cuantizador de exllamav3 1.7.1. El proceso de calibracion uso 640 filas de 2.048 tokens (1,31 millones de tokens) en la plantilla de chat propia de Ling, incluyendo sesiones de chat y de llamadas a herramientas generadas por el propio modelo, texto plano y filas estandar de exllamav3. Se calcularon matrices de Hessian sobre el flujo cuantizado del modelo capa a capa, se aplico una transformacion de entrada (`suh`) por capa MoE y por grupo de entradas compartidas, y se asignaron anchos de bits por capa midiendo el error de salida (grupos de 9 capas devueltos a FP8 y redistribucion de bits al mismo tamano). Se fijo un minimo de 2 bits en gate/up y 3 bits en down, sin ninguna capa a 2/2.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo torre de vision conservada intacta.
- Llamadas a herramientas (tool calling / function calling), con sesiones de calibracion especificas para este caso.
- Razonamiento multi-paso y modo de pensamiento (el modelo base soporta thinking on y off segun la model card).
- Decodificacion especulativa funcional gracias a la capa MTP incluida a 4 bits.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo y escritura tecnica (evaluadas en la medicion de KL).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, productos) gracias a su torre de vision y a la conservacion del contexto conversacional en la cuantizacion.
- Asistente de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores; la model card reporta una KL de 0,0397 sobre codigo fuente, lo que indica baja degradacion en este dominio.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando entrada visual y texto.
- Agentes autonomos multi-paso: la capa MTP a 4 bits permite decodificacion especulativa, acelerando bucles de razonamiento y llamadas a herramientas.
- Generacion de documentacion tecnica: la KL medida sobre escritura tecnica (0,0507) es baja, adecuada para redaccion asistida de manuales y guias.
- Prototipado e investigacion en hardware limitado: al reducir el checkpoint de 575 GB a 211,8 GB, permite experimentar con un MoE de 105,8 mil millones de parametros en entornos con menos VRAM que el FP8 original.
- Asistente multimodal de escritorio: combinacion de vision y conversacion para tareas de accesibilidad o asistencia en pantalla.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si se documenta la fidelidad de la cuantizacion respecto al checkpoint FP8 original:

| Sesiones | Tokens del asistente | KL media | KL mediana | Coincidencia top-1 | Perplejidad FP8 → EXL3 |
|---|---:|---:|---:|---:|---:|
| Chat | 47.495 | 0,0323 | 0,0045 | 93,72 % | 2,060 → 2,076 |
| Llamadas a herramientas | 1.890 | 0,0353 | 0,0124 | 93,07 % | 2,551 → 2,553 |
| Todos los tokens del asistente | 49.385 | 0,0324 | 0,0047 | 93,70 % | 2,077 → 2,093 |

Como referencia sobre texto que el modelo no genero: codigo fuente KL 0,0397 (top-1 94,97 %), escritura tecnica KL 0,0507 (top-1 95,25 %), prosa literaria KL 0,1573 (top-1 85,29 %).

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 211,8 GB en 75 ficheros safetensors; se requiere espacio en disco equivalente mas margen para el indice y ficheros auxiliares.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos, se necesita un entorno con al menos ~212 GB de memoria agregada (multi-GPU o GPU con memoria unificada) para cargar el modelo completo.
- GPU recomendadas: no disponible en la informacion proporcionada; por volumen de pesos, configuraciones multi-GPU de clase A100/H100 son las plausibles, pero no se confirma.
- Cabe en GPU de consumo: no, el tamano de pesos (211,8 GB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: exllamav3 (formato de tensores 1.7.1); la model card indica que la carga en exllamav3 no ha sido probada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Plus-Ten/Ling-3.2-flash-EXL3-2.9bpw | ~105,8 mil millones | no disponible | EXL3 safetensors (211,8 GB) | MIT | Cuantizacion 2,91 bpw del FP8 |
| inclusionAI/Ling-3.2-flash (FP8) | ~105,8 mil millones | no disponible | FP8 (575 GB) | MIT | Checkpoint original, referencia de calidad |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,0324 y coincidencia top-1 del 93,70 % frente al FP8; en prosa literaria la KL sube a 0,1573 y la coincidencia top-1 baja al 85,29 %, por lo que la generacion creativa es el dominio mas afectado.
- La carga en exllamav3 no ha sido probada por el autor; los tensores estan en formato 1.7.1 y pueden requerir verificacion previa.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas.
- La licencia MIT del modelo base se mantiene, lo que permite uso comercial, pero conviene verificar las condiciones del checkpoint original y de exllamav3.
- El modelo tiene muy pocas descargas y likes en el momento de la ficha, lo que indica poca validacion comunitaria.
- El pipeline image-text-to-text requiere conservar los ficheros de procesador y tokenizer originales incluidos en el repositorio.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Plus-Ten/Ling-3.2-flash-EXL3-2.9bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Organizacion inclusionAI: https://huggingface.co/inclusionAI
- Cuantizador exllamav3: https://github.com/turboderp-org/exllamav3
