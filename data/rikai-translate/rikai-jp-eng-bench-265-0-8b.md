# rikai-translate/rikai-jp-eng-Bench-265-0.8B

## Resumen

rikai-jp-eng-Bench-265-0.8B es un modelo de traduccion bidireccional japones-ingles de 793 millones de parametros, desarrollado por rikai-translate como un ajuste fino (finetune) del modelo cyberagent/CAT-Translate-0.8b. Resuelve un problema concreto: la traduccion ja↔en de alta calidad en entornos totalmente offline y con requisitos de memoria muy bajos, algo relevante para dispositivos con recursos limitados, aplicaciones privadas que no pueden enviar texto a la nube y despliegues embebidos.

El modelo se distribuye en cuatro formatos (safetensors en fp16 de unos 1,5 GB, MLX 8-bit de 812 MB, MLX 4-bit de 434 MB y GGUF Q8_0/Q4_K_M de 845/528 MB), lo que permite ejecutarlo en llama.cpp, MLX y transformers. Su relevancia actual viene de que, con una ventana de contexto de 0,8B parametros, obtiene en la bateria de 26 dominios de referencia humana (1.550 items) puntuaciones de CometKiwi de 0,8384 y MetricX-24-QE de 2,85, superando al modelo base CAT-Translate-0.8B (0,8304 y 3,29) y quedando cerca de CAT-Translate-1.4B pese a ser casi la mitad de grande.

La licencia MIT y la disponibilidad de cuantizaciones para hardware de consumo lo sitúan como candidato para pipelines de traduccion local, subtitulado, atencion al cliente bilingue y procesamiento de documentos en lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LLaMA) con prefix-LM para la tarea de traduccion |
| Parametros totales | 793.048.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (safetensors), MLX 8-bit affine (group size 64), MLX 4-bit affine (group size 64), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de cyberagent/CAT-Translate-0.8b y hereda su arquitectura de tipo LLaMA con una variante de prefix-LM para traducir de forma mas controlada que un modelo generativo estandar. Segun la model card, se decodifica con una mascara de prefijo (prefix mask) durante la generacion, lo que ayuda a mantener la alineacion entre el texto origen y la salida. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La model card indica que el sistema de evaluacion se diseño como una bateria de 26 dominios con referencias humanas (1.550 items, 820 ja→en y 730 en→ja) y un conjunto ciego de 500 items (350 ja→en, 150 en→ja). Tambien se menciona que los datos de entrenamiento se filtraron contra estas pruebas con shingles de 12 caracteres para evitar fuga de datos. Ademas, se añade una evaluacion con un juez LLM (Claude Sonnet 5.5) que puntua cada traduccion de 0 a 100 en dos pasadas con lotes reordenados. No se especifica si ese juez LLM se uso solo para evaluacion o tambien como señal de entrenamiento.

## Capacidades

- Traduccion bidirectional japones↔ingles con un unico modelo.
- Generacion de texto con instrucciones en formato conversacional, compatible con endpoints y text-generation-inference.
- Ejecucion totalmente offline: no requiere API ni conexion a internet una vez descargados los pesos.
- Soporte nativo en transformers, llama.cpp y MLX (Apple Silicon).
- Funcionamiento en modo prefix-LM para traduccion mas determinista que un modelo generativo libre.
- Capacidades multilingues limitadas a ja y en; no se documentan otros idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion offline en dispositivos: el modelo cabe en 528 MB en GGUF Q4_K_M, por lo que se puede integrar en aplicaciones de escritorio o moviles que traduzcan texto sin salir del dispositivo, manteniendo la privacidad del contenido.
- Subtitulado y doblaje localizado: su soporte bidireccional ja↔en permite traducir guiones y subtitulos en ambos sentidos, con la posibilidad de usar MLX 8-bit en Mac para procesar lotes en local.
- Atencion al cliente bilingue: el modelo se puede usar en un chatbot que traduzca consultas de japones a ingles para el sistema backend y viceversa, reduciendo dependencia de APIs externas.
- Procesamiento de documentos empresariales: para empresas con documentacion interna en japones e ingles, el modelo puede traducir informes, correos y contratos en lotes mediante llama.cpp con cuantizacion Q8_0 y baja huella de memoria.
- Traduccion en pipelines de CI/CD: al distribuirse en safetensors y con libreria transformers, se puede integrar en scripts automatizados que traduzcan mensajes de commit, changelogs o comentarios de codigo entre ambos idiomas.
- Edicion y revision de contenido: el modelo puede generar borradores de traduccion para que un revisor humano los corrija, usando la version fp16 si se dispone de GPU y priorizando calidad sobre latencia.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes. Se comparan metricas de la bateria de 26 dominios (1.550 items) y del conjunto ciego de 500 items. Todas las direcciones y metricas aparecen tal como se publican.

| Modelo | 26d CometKiwi ↑ | 26d MetricX-24-QE ↓ | 26d MetricX-24 ↓ | 26d BLEU ↑ | 26d chrF++ ↑ | Blind 500 CometKiwi ↑ | Blind 500 MetricX-24-QE ↑ | Blind 500 en→ja MetricX-24-QE ↑ |
|---|---|---|---|---|---|---|---|---|
| rikai jp<->eng Bench 265 0.8B | 0.8384 | 2.85 | 3.34 | 22.02 | 36.88 | 0.8020 | 0.8586 | 0.8436 |
| rikai jp<->eng Bench 265 1.4B | 0.8425 | 2.75 | 3.16 | 23.88 | 38.33 | 0.8081 | 0.8684 | 0.8475 |
| CAT-0.8B | 0.8304 | 3.29 | 3.83 | 21.13 | 35.62 | 0.7944 | 0.8391 | 0.8101 |
| CAT-1.4B | 0.8353 | 3.04 | 3.51 | 19.41 | 35.32 | 0.7992 | 0.8493 | 0.8279 |
| CAT-3.3B-β | 0.8420 | 2.89 | 3.31 | 23.14 | 38.06 | 0.8064 | 0.8562 | 0.8286 |
| CAT-3.3B | 0.8430 | 2.76 | 3.14 | 23.22 | 38.31 | 0.8046 | 0.8604 | 0.8428 |
| CAT-7B | 0.8430 | 2.78 | 3.14 | 26.07 | 40.17 | 0.8061 | 0.8663 | 0.8503 |

Evaluacion con juez LLM (Claude Sonnet 5.5) sobre 500 items ciegos, puntuacion de 0 a 100:

| Modelo | Puntuacion | Traducciones con error critico |
|---|---|---|
| rikai jp<->eng Bench 265 0.8B | 60.3 | 6.2% |
| rikai jp<->eng Bench 265 1.4B | 66.9 | 3.8% |
| CAT-0.8B | 58.5 | 7.4% |
| CAT-1.4B | 60.6 | 7.8% |
| LFM2-350M-ENJP-MT | 51.8 | 13.2% |
| LFM2.5-1.2B-JP | 50.6 | 17.2% |
| TinySwallow-1.5B | 52.0 | 15.6% |
| Gemma-2-2B-jpn | 52.2 | 19.6% |

La model card señala que el modelo iguala o supera a CAT-Translate-1.4B en la mayoria de metricas automaticas con 1,8 veces su velocidad de decodificacion, y que obtiene las mejores puntuaciones en relacion a su tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16 (safetensors); 845 MB en GGUF Q8_0; 528 MB en GGUF Q4_K_M; 812 MB en MLX 8-bit; 434 MB en MLX 4-bit.
- GPU recomendadas: cualquier GPU con 2 GB de VRAM o mas puede ejecutar la version fp16; las versiones cuantizadas (GGUF Q4_K_M, MLX 4-bit) funcionan en GPU de consumo como RTX 3060, RTX 4060 o inferiores, y en Apple Silicon con MLX.
- Cabe en consumer GPU: si, incluso en GPUs integradas y en memoria unificada de Mac.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF Q8_0/Q4_K_M), MLX (Apple Silicon), text-generation-inference (endpoints compatibles).
- Latencia y throughput: no se publican valores concretos; la model card solo indica que la decodificacion es 1,8 veces mas rapida que CAT-Translate-1.4B en su configuracion de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Puntuacion LLM judge (0-100) |
|---|---|---|---|---|---|
| rikai-jp-eng-Bench-265-0.8B | 0,8B | no disponible | MIT | safetensors, GGUF, MLX | 60,3 |
| CAT-Translate-0.8B | 0,8B | no disponible | no disponible | safetensors, GGUF | 58,5 |
| CAT-Translate-1.4B | 1,4B | no disponible | no disponible | safetensors, GGUF | 60,6 |
| LFM2-350M-ENJP-MT | 0,35B | no disponible | no disponible | no disponible | 51,8 |
| Gemma-2-2B-jpn | 2B | no disponible | no disponible | no disponible | 52,2 |

## Limitaciones y advertencias

- Solo cubre japones e ingles; no traduce otros idiomas ni se documenta comportamiento multilingue fuera de ese par.
- Los resultados con juez LLM muestran un 6,2% de traducciones con error critico en el conjunto ciego de 500 items, lo que exige revision humana en contenidos sensibles.
- No se documenta la longitud de contexto soportada, por lo que el comportamiento en documentos muy largos es incierto.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base cyberagent/CAT-Translate-0.8b, que no se detallan en la informacion proporcionada.
- Las cuantizaciones de 4 bits (MLX 4-bit y GGUF Q4_K_M) reducen el tamano a 434-528 MB, pero no se publican metricas especificas de calidad para esas configuraciones.
- Riesgo de alucinacion en segmentos muy especializados (terminologia medica o legal) no cuantificado en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado como modelo base para flujos que los requieran.

## Enlaces

- Hugging Face: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-0.8B
- Version 1.4B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B
- Version 3.3B alpha: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha
- Resultados por dominio: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-0.8B/blob/main/per_domain_results.md
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-0.8b
- Paper (arXiv 2606.21413): https://arxiv.org/abs/2606.21413
