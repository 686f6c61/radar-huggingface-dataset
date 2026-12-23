# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF es una distribucion cuantizada en formato GGUF de un ajuste fino del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario verycoololiver. El ajuste se ha realizado mediante destilacion sobre trazas de razonamiento y programacion agentica procedentes de Claude Fable 5.1 Max, con el objetivo de mejorar el rendimiento en tareas de codigo, depuracion y flujos de agentes locales.

El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text) e incluye los proyectores de vision mmproj en el propio repositorio. El autor ha fusionado una LoRA de 416 proyecciones lineales en 52 capas sobre los pesos BF16 del base antes de cuantizar, y ofrece seis niveles de cuantizacion calibrados con imatrix, desde IQ3_M (11,94 GiB) hasta Q8_0 (27,58 GiB), pensados para su uso directo en llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que permite ejecutar localmente un modelo de aproximadamente 27,85 mil millones de parametros con capacidades de programacion agentica y vision, sin necesidad de aplicar la LoRA en tiempo de carga, y con soporte de control de profundidad de razonamiento mediante el parametro reasoning_effort.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con 52 capas y 416 proyecciones lineales segun la model card; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens segun los ejemplos de la model card (64K-131K); el contexto nativo del base no se detalla |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix); mmproj en Q8_0 y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf), con proyectores mmproj separados |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo transformer con 52 capas y aproximadamente 27,85B de parametros. Sobre el se ha aplicado una LoRA (verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA) que actualiza 416 proyecciones lineales; el autor reporta una fusion en FP32 sobre los pesos BF16 del base con una diferencia media absoluta de 6,45e-06 y maxima de 0,0002, sin valores NaN ni Inf.

El ajuste se ha destilado a partir de dos conjuntos de datos: MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x y DSFFGFG456/fable-5-coding-and-debugging-traces, orientados a trazas de razonamiento y a trazas de programacion y depuracion. Segun la model card, la perdida en trazas de codigo de Fable 5.1 en held-out baja de 0,6053 a 0,3619 (-40,2%), el pass@1 combinado de EvalPlus sube de 87,5% a 89,6% (43/48), se alcanza un 100% de cierre limpio de razonamiento con etiquetas think y las trazas de razonamiento son un 13,1% mas cortas. El ajuste solo modifica el backbone de texto, por lo que la capacidad de vision y video del modelo base se mantiene intacta mediante los ficheros mmproj incluidos. No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles, con profundidad de razonamiento configurable mediante el parametro reasoning_effort (valores low, medium, high y xhigh).
- Programacion y depuracion: el ajuste esta orientado a tareas de codigo, con trazas de razonamiento mas cortas y mayor tasa de exito en ejecucion segun EvalPlus.
- Uso como agente de programacion local: compatible con OpenCode, Cline y Roo Code a traves de un endpoint compatible con OpenAI servido por llama-server.
- Capacidades multimodales de vision y video heredadas del modelo base, mediante los proyectores mmproj (Q8_0 o BF16).
- Conversacion multiturno con plantilla de chat Jinja.
- Cierre estructurado del razonamiento con etiquetas think (el autor reporta un 100% de cierre limpio en sus evaluaciones).
- Compatibilidad con decodificacion especulativa si se empareja con el drafter dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf de Meta, con una mejora reportada de 2-3x en la velocidad de decodificacion.
- Soporte de tool calling: no se detalla explicitamente en la informacion disponible, aunque la integracion con agentes de programacion sugiere compatibilidad con endpoints OpenAI.

## Casos de uso

- Agente de programacion local en el IDE: conectando llama-server a Cline, Roo Code u OpenCode mediante un endpoint OpenAI compatible en http://127.0.0.1:8080/v1, el modelo puede editar ficheros, ejecutar refactorizaciones multi-archivo y depurar errores con reasoning_effort en high o xhigh para tareas complejas.
- Depuracion de codigo en pipelines de desarrollo: gracias al ajuste sobre trazas de programacion y depuracion y a las trazas de razonamiento mas cortas (-13,1%), el modelo es adecuado para analizar errores, proponer parches y explicar causas raiz con menor consumo de tokens.
- Asistente de revision de codigo con contexto largo: con ventanas de 64K a 131K tokens y cuantizacion de cache (-ctk q4_1 -ctv q4_1), puede revisar repositorios o ficheros extensos en una sola pasada dentro de 24 GB de VRAM.
- Analisis de capturas de pantalla y documentacion tecnica: los proyectores mmproj permiten pasar imagenes al modelo para interpretar diagramas, interfaces o fragmentos de codigo en capturas, util en tareas de soporte tecnico.
- Entornos con hardware limitado: las variantes IQ3_M (11,94 GiB) e IQ4_XS (14,17 GiB) permiten ejecutar el modelo en equipos de 16 GB de VRAM o Macs Apple Silicon de 16 GB, habilitando asistentes de codigo locales sin conexion.
- Despliegue en Ollama o LM Studio para uso individual: con una sola linea (ollama run hf.co/...:Q4_K_M) o busqueda directa en LM Studio, se obtiene un asistente de programacion y razonamiento listo para usar sin configurar servidores.
- Generacion de codigo con razonamiento controlado: el parametro reasoning_effort permite ajustar el coste computacional, usando medium para ediciones rapidas y xhigh para tareas de depuracion complejas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor en la model card, comparando el ajuste con el modelo base:

| Metrica | Base | Ajuste Fable 5.1 | Variacion |
|---|---|---|---|
| Perdida en trazas de codigo Fable 5.1 (held-out) | 0,6053 | 0,3619 | -40,2% |
| EvalPlus pass@1 combinado (ejecucion) | 87,5% | 89,6% (43/48) | +2,1 puntos |
| Cierre limpio de razonamiento (etiquetas think) | no disponible | 100% | no disponible |
| Longitud de trazas de razonamiento | no disponible | no disponible | -13,1% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ3_M 11,94 GiB; IQ4_XS 14,17 GiB; Q4_K_M 15,77 GiB; Q5_K_M 18,45 GiB; Q6_K 21,30 GiB; Q8_0 27,58 GiB. Los proyectores mmproj anaden 1,91 GiB (Q8_0) o 3,59 GiB (BF16) si se usa vision.
- GPU recomendadas: Q4_K_M como opcion por defecto para GPUs de 24 GB (por ejemplo RTX 4090); IQ4_XS e IQ3_M para GPUs de 16 GB; Q6_K y Q8_0 para GPUs de 32 GB o superiores (A100, H100) o Macs de 48 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o 24 GB con las cuantizaciones IQ3_M, IQ4_XS o Q4_K_M; el autor indica que Q4_K_M ha sido probado en Macs de 24-32 GB.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli con --jinja -ngl 99), Ollama (ollama run hf.co/...), LM Studio (busqueda directa del repositorio) y cualquier cliente compatible con la API OpenAI.
- Contexto largo: para mantener contextos de 64K-131K dentro de 24 GB de VRAM, la model card recomienda -ctk q4_1 -ctv q4_1 --cache-type-k-swa f16 --cache-type-v-swa f16.
- Latencia y throughput: no se publican cifras concretas; el autor menciona una mejora de 2-3x en la velocidad de decodificacion al emparejar el modelo con el drafter dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa no esta disponible. Como referencia interna del propio repositorio, el autor ofrece una variante alternativa con adaptador LoRA de 200 MB (verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF) y los pesos PEFT (verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA), ademas del modelo base meta-models/Muse-Glimmer-1.5-30B.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Al ser un ajuste por destilacion de trazas de un modelo propietario (Claude Fable 5.1), existen dudas sobre las condiciones de uso de los datos de destilacion; la licencia declarada del repositorio es Apache-2.0, pero conviene revisar las politicas del modelo base y de los datasets empleados antes de un uso comercial.
- Riesgo de alucinacion en codigo y razonamiento: no se han publicado evaluaciones independientes; los datos de EvalPlus (89,6%) son reportados por el autor y no verificados.
- La model card advierte de un problema de compatibilidad de la plantilla Jinja en LM Studio (error "Failed to parse Jinja template" por el uso de sameas); requiere editar manualmente tres lineas de la plantilla.
- El repositorio ocupa 123,2 GB en total por incluir todas las cuantizaciones; es necesario descargar solo el fichero deseado.
- El contexto maximo practico depende de la VRAM disponible; con cuantizaciones bajas y contexto largo puede degradarse la calidad.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El modelo base y los datasets asociados pertenecen a terceros; la trazabilidad completa del entrenamiento no esta documentada (numero de tokens, composicion exacta, uso de RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Variante con adaptador LoRA GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Pesos PEFT de la LoRA: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de trazas de codigo: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
