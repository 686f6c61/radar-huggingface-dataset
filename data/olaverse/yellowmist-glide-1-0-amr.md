# olaverse/YellowMIST-Glide-1.0-AMR

## Resumen

YellowMIST-Glide-1.0-AMR es un modelo de prediccion de siguiente palabra (autocompletado) disenado especificamente para teclados y cajas de texto en dispositivos, desarrollado por Olaverse Labs. Forma parte de la familia YellowMIST Glide, donde cada variante cubre una region o grupo de escrituras; esta version concreta, con sufijo AMR, cubre el grupo latino de Americas con 42 idiomas, muchos de ellos infrarrepresentados en los teclados de movil comerciales (nahuatl, quechua, guarani, aymara, toki pona, etc.).

El modelo es un transformer decoder de estilo GPT-2 muy compacto: 8 capas, dimension oculta de 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens. Con aproximadamente 15,16 millones de parametros y un peso de unos 20 MB en formato int8 ONNX, esta pensado para ejecutarse en CPU en el propio dispositivo, con una latencia declarada de unos 20 ms por sugerencia.

Su relevancia radica en el enfoque: en lugar de un modelo generativo generalista, ofrece una herramienta de autocompletado ligera, multilingue y calibrada por idioma, con licencia Apache 2.0 y un ecosistema de libreria (Python, JavaScript y CLI) que gestiona la descarga, la seleccion de region y el ajuste de agresividad de las sugerencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch en `next.pt` |
| Idiomas soportados | 42 idiomas del grupo latino de Americas (agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`next.pt`), tokenizer JSON (BPE byte-level, 16.384 tokens) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de tipo GPT-2 con normalizacion pre-LN, 8 capas, dimension de modelo 320 y 5 cabezas de atencion, lo que da una dimension por cabeza de 64. El vocabulario es de 16.384 tokens con tokenizer BPE byte-level. El modelo consume una secuencia que empieza por un token de idioma (por ejemplo `eng_Latn`) seguido del texto ya tecleado, y produce logits sobre el vocabulario en la ultima posicion para predecir el siguiente token.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que la libreria `yellowmist` complementa al modelo con una busqueda beam para completar palabras a medio escribir, un fallback a listas de palabras y bigramas (`bigram/<label>.tsv.gz`) y ajustes de calibracion por idioma (`calibration.json`). Tambien se ofrece un notebook de fine-tuning para continuar el preentrenamiento o ajustar el modelo a textos propios.

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto para teclados y cajas de entrada.
- Finalizacion de palabras a medio escribir mediante beam search sobre los fragmentos que las componen (implementado en la libreria, no en el modelo).
- Generacion de texto autoregresiva basica a nivel de token (pipeline `text-generation`).
- Soporte multilingue para 42 idiomas del grupo latino de Americas, con token de idioma explicito en el prompt.
- Ejecucion en dispositivo (on-device) con ONNX Runtime en CPU.
- Ajuste de "eagerness" (0-1) para controlar cuantas sugerencias se muestran, con valor calibrado por idioma.
- Fallback a lista de palabras y bigramas cuando el modelo no alcanza confianza suficiente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Teclados de movil para lenguas indigenas americanas: el modelo ofrece autocompletado en idiomas como nahuatl, quechua, guarani o aymara, donde los teclados comerciales no suelen tener soporte; su tamano de 20 MB int8 permite empaquetarlo en la app sin coste significativo de almacenamiento.
- Cajas de texto en aplicaciones web o de escritorio: integrado via la libreria JavaScript `yellowmist`, sugiere continuaciones mientras el usuario escribe, con un coste de ~20 ms por sugerencia que no penaliza la experiencia de tecleo.
- Herramientas de accesibilidad: para usuarios con dificultades motoras, el autocompletado reduce pulsaciones (la model card reporta ahorros de hasta el 25,3 % en navajo y 8,6 % en quiche con la configuracion calibrada).
- Procesamiento de texto en entornos sin conectividad: al ejecutarse en CPU con ONNX Runtime, funciona en dispositivos sin red ni GPU, util en aplicaciones de campo, educativas o de documentacion linguistica.
- Investigacion linguistica y preservacion de lenguas: el modelo y su harness YellowMIST-Bench permiten medir y comparar la calidad de autocompletado en idiomas de bajos recursos, y el notebook de fine-tuning permite adaptarlo a corpus propios.
- Prototipado rapido de funciones de autocompletado: la CLI `yellowmist suggest` y la API Python permiten validar la calidad de sugerencias por idioma antes de integrar en produccion.
- Sistemas de dictado o entrada asistida: como capa de prediccion sobre texto transcrito, puede proponer la siguiente palabra en flujos de escritura asistida.

## Benchmarks y rendimiento

La model card publica resultados de YellowMIST-Bench (next track) sobre texto tecleado, midiendo el porcentaje de pulsaciones ahorradas con Tab. Se comparan tres configuraciones: por defecto (cutoff fijo 0,4), calibrada (ajustes de `calibration.json`) y baseline de bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Precision calibrada | Ahorro bigram | Texto de test |
|---|---|---|---|---|---|
| hat_Latn | 1,8 % | 3,2 % | 51,7 % | 1,8 % | no disponible |
| pap_Latn | 5,2 % | 7,0 % | 58,4 % | 3,3 % | no disponible |
| kal_Latn | 1,3 % | 2,4 % | 49,3 % | 3,0 % | no disponible |
| gug_Latn | 4,6 % | 7,1 % | 37,7 % | 3,2 % | no disponible |
| yua_Latn | 3,2 % | 6,8 % | 47,9 % | 4,3 % | no disponible |
| tlh_Latn | 2,3 % | 6,4 % | 41,5 % | 4,0 % | no disponible |
| ayr_Latn | 0,7 % | 2,7 % | 23,9 % | 1,8 % | muestra pequena (11 parrafos) |
| lfn_Latn | 1,1 % | 2,0 % | 32,4 % | 1,0 % | no disponible |
| quc_Latn | 4,4 % | 8,6 % | 55,8 % | 5,7 % | web (GlotCC) |
| gcf_Latn | 0,1 % | 0,1 % | 100,0 % | 0,7 % | no disponible |
| arn_Latn | 0,4 % | 1,7 % | 20,4 % | 0,9 % | no disponible |
| qub_Latn | 0,7 % | 5,7 % | 26,8 % | 4,1 % | web (GlotCC) |
| avk_Latn | 0,4 % | 3,6 % | 40,4 % | 2,5 % | Wikipedia |
| emp_Latn | 0,3 % | 3,4 % | 27,9 % | 1,6 % | web (GlotCC) |
| quy_Latn | 0,4 % | 0,6 % | 56,5 % | 0,6 % | no disponible |
| dak_Latn | 0,8 % | 3,4 % | 30,3 % | 2,6 % | web (GlotCC) |
| nah_Latn | 0,5 % | 2,2 % | 23,8 % | 1,4 % | muestra pequena (9 parrafos) |
| jam_Latn | 0,2 % | 2,1 % | 26,9 % | 1,3 % | Wikipedia |
| nav_Latn | 19,8 % | 25,3 % | 62,8 % | 13,3 % | Wikipedia |
| jbo_Latn | 2,2 % | 2,8 % | 62,5 % | 1,6 % | muestra pequena (16 parrafos) |
| quz_Latn | 0,6 % | 1,6 % | 17,2 % | 1,0 % | no disponible |
| tok_Latn | 2,0 % | no disponible (dato truncado) | no disponible | no disponible | no disponible |

La tabla en la model card aparece truncada en el ultimo idioma listado; el resto de idiomas del grupo no muestra resultados en la informacion disponible. No se publican resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) porque el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso tipico; se ejecuta en CPU. En GPU, el modelo int8 (~20 MB) ocupa una fraccion minima de memoria, practicamente despreciable.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sin problema, pero no aporta ventaja practica frente a CPU para este tamano.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (CPU, recomendado), libreria `yellowmist` (Python, JavaScript, CLI), integracion directa con `onnxruntime` y `tokenizers`. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~20 ms por sugerencia en CPU segun la model card, con el modelo int8 ONNX.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede contrastar con:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| YellowMIST-Glide-1.0-AMR | ~15,2 M | 512 | Autocompletado on-device, 42 idiomas latinos de Americas | Apache 2.0 |
| Teclados comerciales (Gboard, SwiftKey) | no disponible | no disponible | Autocompletado propietario, cobertura limitada en lenguas de bajos recursos | propietaria |
| Modelos GPT-2 pequenos | ~124 M | 1024 | Generacion de texto generalista | variable |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en prediccion de siguiente palabra; no es adecuado para generacion de texto largo, razonamiento, codigo ni matematicas.
- Ventana de contexto limitada a 512 tokens, suficiente para autocompletado pero no para documentos largos.
- La cobertura por idioma es desigual: los ahorros de pulsaciones varian entre el 0,1 % (gcf_Latn) y el 25,3 % (nav_Latn), y varios idiomas tienen muestras de evaluacion muy pequenas (9-16 parrafos), lo que limita la fiabilidad de las cifras.
- Riesgo de sugerencias incorrectas o poco naturales en idiomas con pocos datos; la libreria mitiga esto con umbrales de confianza y fallback a bigramas.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus web y Wikipedia de lenguas de bajos recursos puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- El rendimiento depende del uso conjunto con la libreria `yellowmist` (beam search, calibracion, fallback); usar el modelo ONNX en crudo ofrece una calidad inferior.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe emplearse en pipelines de ese tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-AMR
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
