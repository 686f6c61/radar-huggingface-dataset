# Slomin/LFM3-1.7B-Potato-Ternary

## Resumen

LFM3-1.7B-Potato-Ternary es una cuantizacion ternaria (aproximadamente 1,58 bits por peso) del modelo LFM3-1.7B de Liquid AI, publicada por el usuario Slomin el 21 de diciembre de 2026. El punto de partida es Triolet-1.7B de LISNlab, una version ternaria del original, sobre la que se ha realizado un ajuste adicional por destilacion para mejorar el uso de herramientas (tool calling) y el polaco. El resultado se empaqueta en un unico fichero GGUF de 497 MB (474 MiB), con un promedio de 2,29 bits por peso incluyendo los embeddings, frente a los 3,47 GB del modelo completo en 16 bits.

El modelo mantiene la arquitectura Liquid Foundation Model (LFM3) del original, con 1.728.801.600 parametros, y anade capacidades de vision mediante un fichero `mmproj` cuantizado a 8 bits de 203 MB (194 MiB), derivado de LFM3-VL-2B. Su relevancia radica en que permite ejecutar un modelo de 1,7B con capacidad de vision, tool calling y razonamiento en entornos de borde y moviles con stock de llama.cpp (build b12887 o posterior), reduciendo el peso a una fraccion del original.

La licencia es la LFM Open License v1.0, que restringe el uso comercial a entidades con menos de 10 millones de dolares de ingresos anuales. El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, y se actualizo el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3), transformer con kernels de convolucion corta y compuertas de atencion; variante ternaria |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (~1,58 bits/peso, 2,29 bits/peso promedio incluyendo embeddings); vision en 8 bits (Q8_0) |
| Idiomas soportados | Ingles (en), polaco (pl), frances (fr) |
| Licencia | LFM Open License v1.0 (licencia "other", con limitacion de uso comercial para entidades < 10M USD de ingresos anuales) |
| Formato de pesos | GGUF (modelo principal 497 MB / 474 MiB; vision mmproj 203 MB / 194 MiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI, descrita en la model card como un modelo "liquid" con kernels de convolucion corta, compuertas de atencion y pesos en norma y escalas que fueron reentrenados durante el proceso de destilacion. La cuantizacion es ternaria, con un promedio de 2,29 bits por peso incluyendo los embeddings, lo que reduce el modelo de 3,47 GB en 16 bits a 497 MB. El fichero de vision cuantiza el proyector de LFM3-VL-2B a 8 bits y lo reentrena para este modelo.

El entrenamiento parte de Triolet-1.7B de LISNlab, a su vez derivado de LFM3-1.7B. Sobre esa base se reentrenaron por destilacion desde LFM3-1.7B las escalas, los pesos de normalizacion, los kernels de convolucion corta, las compuertas de atencion y una pequena proporcion de los codigos ternarios. Ademas, se ajusto el modelo para tool calling y para escribir en polaco. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el chat template y el formato de tool-call son los de LFM3, y que el modo de pensamiento se activa mediante la variable `enable_thinking` del template.

## Capacidades

- Generacion de texto y conversacion (pipeline `conversational`, `image-text-to-text`).
- Razonamiento con modo de pensamiento activable (`enable_thinking` en el chat template).
- Tool calling y function calling, con un formato compatible con el de LFM3.
- Capacidades de vision: clasificacion imagen-texto mediante el fichero `mmproj` (pictogramas, documentos, graficos y texto en fotos).
- Capacidades multilingues: ingles, polaco y frances.
- Razonamiento matematico (evaluado en GSM8K).
- Instrucciones y seguimiento de formato (evaluado en IFEval).
- Adecuado para despliegue en borde y moviles (`edge`, `mobile`, `potato-pocket` en tags).
- Compatible con endpoints de llama.cpp.

## Casos de uso

- Asistente de automatizacion del hogar: el modelo obtiene un 85,2 % en el test de Home Assistant assist-mini (196 tareas de tool calls), lo que lo hace apto para control domotico en local con llamadas a funciones.
- Control por voz o texto de dispositivos en movil: al caber en 497 MB, puede ejecutarse en telefono o dispositivo Raspberry Pi con llama.cpp y responder a ordenes que requieran invocar herramientas.
- Procesamiento de documentos en el borde con vision: el fichero mmproj de 203 MB permite responder preguntas sobre documentos escaneados (DocVQA ANLS 71,3 % en modo sin pensamiento) en dispositivos sin GPU dedicada.
- Generacion y analisis de codigo ligero en IDE local: soporta tool calling y puede integrarse en extensiones que invoquen funciones del editor; el contexto y la calidad de codigo son los de LFM3-1.7B cuantizado.
- Atencion al cliente multilingue en contextos con recursos limitados: el modelo soporta ingles, polaco y frances y sigue instrucciones con IFEval de 64,7 % en modo sin pensamiento, adecuado para respuestas guiadas por plantillas.
- Analitica de graficos y tablas en dispositivos de bajo consumo: ChartQA con 44,0 % de precision relajada en modo sin pensamiento y 54,5 % con pensamiento, util para extraer datos de capturas de pantalla en aplicaciones moviles.
- Inferencia local con privacidad de datos: el modelo corre en llama.cpp sin servicio externo, ideal para casos que requieren procesar informacion sensible que no debe salir del dispositivo.
- Prototipado rapido de agentes: el 93,8 % de coincidencia en la decision llamar o responder frente al modelo completo (753 solicitudes de herramienta) lo hace viable para prototipos de agentes multi-paso en recursos limitados.

## Benchmarks y rendimiento

Resultados de texto (una ejecucion por test; "Modelo completo" es LFM3-1.7B en 16 bits; "Triolet" es Triolet-1.7B):

| Test | Este modelo | Triolet-1.7B | Modelo completo |
|---|---|---|---|
| Home Assistant, assist-mini (196 tareas, tool calls) | 85,2 % | 0,5 % | 93,9 % |
| Solicitudes de herramienta (753): misma decision llamar/responder | 93,8 % | 23,9 % | no disponible |
| IFEval (541), sin pensamiento | 64,7 % | 68,8 % | 70,2 % |
| IFEval (270), con pensamiento | 59,6 % | 65,2 % | 65,6 % |
| GSM8K (500), sin pensamiento | 78,6 % | 79,0 % | 85,6 % |
| GSM8K (250), con pensamiento | 84,0 % | 85,2 % | 88,0 % |
| MMLU-Pro (250), con pensamiento | 32,8 % | 36,4 % | 54,8 % |
| Belebele, 7 idiomas (700) | 54,0 % | 51,6 % | 51,6 % |
| Belebele, polaco (900) | 43,3 % | 35,6 % | 40,8 % |
| LLMzSzL, examenes de polaco (1.000) | 26,8 % | 21,4 % | 26,2 % |
| MultiBLiMP, pares de gramatica polaca (3.272) | 80,6 % | 70,9 % | 79,9 % |

Resultados de vision (1.800 preguntas en ingles, una ejecucion, hasta 1.024 tokens de imagen por foto, medido con una copia de 6 bits del fichero de vision; "Modelo completo" es LFM3-VL-2B en 16 bits):

| Test | Este modelo sin pensar | Modelo completo sin pensar | Este modelo con pensar | Modelo completo con pensar |
|---|---|---|---|---|
| POPE (600): objeto en la foto | 84,3 % | 87,7 % | 83,7 % | 87,3 % |
| DocVQA (400): documentos, ANLS | 71,3 % | 91,5 % | 70,3 % | 95,3 % |
| TextVQA (400): texto en fotos | 57,5 % | 76,9 % | 54,8 % | 78,8 % |
| ChartQA (400): graficos, accuracy relajada | 44,0 % | 68,2 % | 54,5 % | 75,8 % |

Divergencia KL con respecto a las probabilidades del siguiente token del modelo completo (menor es mejor):

| Test | Este modelo | Triolet-1.7B |
|---|---|---|
| Conversaciones: chat, codigo, domotica, multilingue, web, escritura | 0,277 | 0,326 |
| Texto de Wikipedia (wikitext-2) | 0,348 | 0,354 |
| Tool calls | 0,156 | 0,333 |

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero principal ocupa 497 MB (474 MiB) y el de vision 203 MB (194 MiB); en la practica, con los buffers de ejecucion de llama.cpp, cabe por debajo de 1 GB de RAM o VRAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB disponibles es suficiente; no se requiere H100, A100 ni RTX 4090. La model card no indica GPUs especificas, solo que funciona con llama.cpp en borde y movil.
- Cabe en GPU de consumo (RTX 3060, RTX 4070, GTX 1650, integradas con >= 8 GB de RAM compartida) y en telefonos de gama alta.
- Despliegue: llama.cpp build b12887 o posterior; con vision, llama.cpp b13186 (probado) con `--mmproj` y `--image-max-tokens 1024 --jinja`. Otros runners GGUF no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo proporciona los comandos de ejecucion: `llama-server -m LFM3-1.7B-Potato-Ternary.gguf --jinja` y, con imagenes, anadiendo `--mmproj mmproj-LFM3-1.7B-Potato-Ternary-Q8_0.gguf --image-max-tokens 1024`.
- Parametros de muestreo recomendados: temperatura 0,1; top-p 1,0; top-k 50; min-p 0; penalizacion de repeticion 1,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Vision | Comentario |
|---|---|---|---|---|---|---|
| LFM3-1.7B-Potato-Ternary (este) | 1,7B | no disponible | Ternaria ~1,58 bits (2,29 bits/peso) | LFM Open License v1.0 | Si (mmproj Q8_0) | 497 MB, tool calling afinado |
| Triolet-1.7B (LISNlab) | 1,7B | no disponible | Ternaria | LFM Open License v1.0 (heredada) | no disponible | Base de este modelo; peor en tool calls y polaco |
| LFM3-1.7B (Liquid AI) | 1,7B | no disponible | 16 bits por defecto | LFM Open License v1.0 | No en texto; LFM3-VL-2B aparte | Modelo completo en 16 bits, 3,47 GB sin vision |
| LFM3-VL-2B (Liquid AI) | 2B | no disponible | 16 bits | LFM Open License v1.0 | Si | Modelo de vision de referencia, 16 bits |

Datos comparativos de rendimiento (MMLU-Pro con pensamiento): este modelo 32,8 %, Triolet 36,4 %, LFM3-1.7B completo 54,8 %. En tool calls domoticos: este modelo 85,2 %, Triolet 0,5 %, completo 93,9 %.

## Limitaciones y advertencias

- Sesgos: no se detallan sesgos concretos en la informacion disponible; al ser un modelo pequeno cuantizado, es esperable un sesgo hacia datos de ingles y polaco, sin datos cuantitativos.
- Alucinacion: la cuantizacion ternaria degrada la fidelidad respecto al modelo completo; la MMLU-Pro cae de 54,8 % a 32,8 % y DocVQA de 91,5 % a 71,3 %. El riesgo de alucinacion es mayor en tareas de razonamiento y documentos.
- Limitaciones de idioma: solo ingles, polaco y frances. Los resultados en polaco mejoran respecto a Triolet pero siguen siendo bajos en examenes (LLMzSzL 26,8 %), y el mejor rendimiento se obtiene en ingles.
- Limitaciones de contexto: la model card no publica la longitud de contexto; no se puede asumir ventana larga.
- Restriccion de licencia: LFM Open License v1.0 limita el uso comercial a entidades con menos de 10 millones de dolares de ingresos anuales. Uso comercial por encima de ese umbral requiere licencia adicional.
- Caveat de produccion: el modelo es una modificacion de terceros (no oficial de Liquid AI); los nombres "LFM" y "Liquid" solo describen el origen. La model card recuerda que esta version modifica escalas, pesos de normalizacion, kernels y codigos ternarios.
- El fichero de vision se cuantizo a 8 bits y el proyector se reentreno para este modelo; el rendimiento de vision cae respecto a LFM3-VL-2B (ChartQA 44-54 % frente a 68-75 %).
- Los benchmarks se ejecutaron una sola vez por test, por lo que la varianza no esta cuantificada.
- Solo se ha probado con llama.cpp de forma documentada; no hay garantia en otros motores GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Slomin/LFM3-1.7B-Potato-Ternary
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base Triolet-1.7B (LISN): https://huggingface.co/LISNlab/Triolet-1.7B
- Modelo de vision de origen: LiquidAI/LFM3-VL-2B (referenciado como base de vision)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: fichero `LICENSE` dentro del repositorio
- Aviso de modificacion: fichero `NOTICE` dentro del repositorio
- Banner del modelo: https://huggingface.co/Slomin/LFM3-1.7B-Potato-Ternary/resolve/main/LFM3-1.7B-Potato-Ternary-header.jpg
