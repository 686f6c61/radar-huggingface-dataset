# olaverse/YellowMIST-Glide-1.0-AP

## Resumen

YellowMIST-Glide-1.0-AP es un modelo de prediccion de la siguiente palabra y autocompletado de texto disenado especificamente para teclados y cajas de texto en dispositivos, desarrollado por Olaverse Labs. Forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura concreto; esta variante cubre el grupo latn-asia-pacific con 111 idiomas. Con aproximadamente 15 millones de parametros y unos 20 MB en formato int8 ONNX, el modelo esta pensado para ejecutarse en el propio dispositivo (movil, tableta, navegador) con una latencia de unos 20 ms por sugerencia.

El modelo aborda un problema concreto: los teclados de telefonos suelen ofrecer un autocompletado deficiente para lenguas de Asia-Pacífico que usan escritura latina. YellowMIST Glide intenta cubrir ese hueco con un modelo pequeno, multilingue y ligero que se ejecuta en CPU mediante ONNX Runtime. La arquitectura es un decoder estilo GPT-2 con 8 capas, dimension 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens.

Es relevante ahora porque demuestra que un modelo de 15M de parametros puede aportar valor real en tareas de autocompletado en dispositivo, sin depender de la nube ni de GPUs, y con una licencia Apache 2.0 que permite uso comercial. El repositorio indica que el modelo se ha movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `AP/`) y que la mayoria de idiomas usan ya la version 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer) |
| Parametros totales | 15.160.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX), checkpoint PyTorch fp32 |
| Idiomas soportados | 111 idiomas del grupo latn-asia-pacific (ace, ami, ape, asm, ban, bbc, bcl, ben, bew, bgp, bis, bjn, bru, bts, btx, cbk, ceb, cfm, cha, chk, cmn, cnh, ctd, dtp, eng, fij, fil, gil, gom, guj, hak, haw, hif, hil, hin, hmo, hmr, hnj, hui, iba, ilo, ind, ium, jav, jpn, jra, kaa, kac, kan, kha, kos, kpg, krj, lus, mad, mah, mak, mal, mar, meo, meu, min, mjw, mni, mps, mri, mui, mww, nan, nia, njo, npi, nrm, ory, pag, pam, pan, pau, pck, pon, ppk, rar, raw, rhg, rug, san, smo, sun, szy, tah, tam, tay, tcz, tel, tet, ton, tpi, trv, tsg, tuc, uig, urd, uzn, vap, vie, war, yap, zha, zom, zsm, zyb) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch checkpoint (`next.pt`), tokenizer JSON |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de estilo GPT-2 con 8 capas, dimension de modelo de 320, 5 cabezas de atencion y una longitud de contexto de 512 tokens. El vocabulario es de 16.384 tokens con tokenizer byte-level BPE. El modelo se condiciona mediante un token de idioma (`language_token`) que se antepone al texto introducido, lo que permite cubrir 111 lenguas con un unico conjunto de pesos. La salida es una distribucion sobre el vocabulario en la ultima posicion, de la que se toma la siguiente palabra o fragmento.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que la libreria `yellowmist` complementa al modelo con busqueda por haz sobre los fragmentos que completan la palabra a medio escribir, una lista de palabras de respaldo (`bigram/<label>.tsv.gz`) y ajustes de calibracion por idioma (`calibration.json`). Tambien se ofrece un notebook de fine-tuning para continuar el preentrenamiento y ajustar el modelo con texto propio.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en 111 idiomas de Asia-Pacífico con escritura latina.
- Generacion de texto autoregresiva basica a nivel de palabra o fragmento.
- Condicionamiento por idioma mediante token explicito (`ind_Latn`, `vie_Latn`, etc.).
- Finalizacion de palabras a medio escribir mediante beam search sobre los fragmentos del tokenizer.
- Modo de sugerencia con umbral de confianza (`eagerness` de 0 a 1) para mostrar mas o menos sugerencias.
- Fallback a lista de palabras y bigramas cuando el modelo no alcanza confianza suficiente.
- Ejecucion en dispositivo con ONNX Runtime en CPU.
- No dispone de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados moviles en lenguas de Asia-Pacífico: integracion en el teclado del sistema para sugerir la siguiente palabra mientras el usuario escribe, con un modelo de ~20 MB int8 y ~20 ms por sugerencia que cabe en el presupuesto de latencia de un teclado.
- Autocompletado en cajas de texto de aplicaciones web: mediante la libreria `yellowmist` en JavaScript, el modelo se ejecuta en el navegador con ONNX Runtime y ofrece sugerencias sin enviar el texto a un servidor.
- Procesamiento de texto en local para privacidad: al ejecutarse en el dispositivo, el texto tecleado no sale del terminal, lo que resulta adecuado para aplicaciones sensibles.
- Soporte a lenguas minoritarias: permite ofrecer autocompletado en idiomas como `haw`, `mri`, `ceb` o `bew` que los teclados comerciales suelen desatender.
- Preprocesado y ayuda a la escritura en herramientas de edicion: sugerencias de continuacion en editores ligeros o campos de busqueda con contexto corto (512 tokens).
- Base para fine-tuning en dominios concretos: el notebook de ajuste permite adaptar el modelo a vocabulario especializado (medico, legal, jerga local) manteniendo el despliegue en dispositivo.
- Prototipado de funciones de autocompletado en aplicaciones CLI: la libreria ofrece un comando `yellowmist suggest` para probar sugerencias desde terminal.

## Benchmarks y rendimiento

Los datos disponibles corresponden a YellowMIST-Bench (next track) sobre texto mecanografiado, midiendo el porcentaje de pulsaciones ahorradas con la tecla Tab. La columna "calibrated" usa los ajustes de `calibration.json`; "right" es el porcentaje de sugerencias correctas; "bigram" es la linea base de lista de palabras mas bigramas.

| Idioma | default saved | calibrated saved | calibrated right | bigram saved | Uso |
|---|---|---|---|---|---|
| vie_Latn | 1,6% | 2,3% | 53,5% | 0,5% | glide + fallback bigram |
| ind_Latn | 2,2% | 5,1% | 45,8% | 3,6% | glide + fallback bigram |
| zsm_Latn | 2,9% | 6,4% | 53,3% | 4,5% | glide + fallback bigram |
| fil_Latn | 2,6% | 5,0% | 57,7% | 2,2% | glide + fallback bigram |
| uzn_Latn | 9,9% | 19,7% | 53,3% | 8,1% | glide + fallback bigram |
| jav_Latn | 4,0% | 4,0% | 52,1% | 1,5% | solo glide |
| ceb_Latn | 3,6% | 5,6% | 57,5% | 2,1% | glide + fallback bigram |
| bew_Latn | 0,5% | 0,7% | 45,2% | 0,8% | glide + fallback bigram |
| sun_Latn | 1,8% | 4,8% | 40,5% | 3,0% | glide + fallback bigram |
| hin_Latn | 2,5% | 3,7% | 54,3% | 1,8% | glide + fallback bigram |
| mww_Latn | 4,4% | 5,9% | 53,3% | 0,9% | glide + fallback bigram |
| mri_Latn | 1,4% | 2,4% | 38,1% | 0,5% | glide + fallback bigram |
| haw_Latn | 2,4% | 4,4% | 51,0% | 1,3% | glide + fallback bigram |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza del modelo, orientado a autocompletado y no a razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo int8 ocupa unos 20 MB en memoria y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de movil, tableta o navegador.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y tambien en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` en Python, JavaScript o CLI, y checkpoint PyTorch (`next.pt`) para fine-tuning.
- Latencia estimada: unos 20 ms por sugerencia en dispositivo segun la model card.
- Throughput: no disponible de forma explicita; al ser un modelo de 15M de parametros, el throughput es alto incluso en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de autocompletado en la informacion proporcionada. A continuacion se comparan caracteristicas cualitativas con alternativas conocidas de la misma categoria (modelos pequenos de autocompletado en dispositivo), marcando como "no disponible" los datos que no se han podido verificar.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-AP | 15,2M | 512 | 111 (latn-asia-pacific) | Apache 2.0 | ONNX Runtime, CPU |
| Modelos de autocompletado de teclados comerciales | no disponible | no disponible | variable | propietaria | en dispositivo |
| Modelos GPT-2 pequenos (p. ej. distilgpt2) | ~82M | 1024 | principalmente ingles | variable | CPU/GPU |
| Listas de palabras + bigramas | no aplica | no aplica | por idioma | variable | CPU |

La ventaja principal de YellowMIST-Glide-1.0-AP frente a alternativas genericas es su cobertura de 111 idiomas de Asia-Pacífico con un modelo de solo 15M de parametros y licencia permisiva, ademas del fallback integrado a bigramas.

## Limitaciones y advertencias

- Modelo muy pequeno (15M de parametros): no es adecuado para generacion de texto larga, razonamiento, codigo ni matematicas.
- Ventana de contexto limitada a 512 tokens, suficiente para autocompletado pero no para conversaciones o documentos largos.
- Rendimiento desigual entre idiomas: el ahorro de pulsaciones calibrado varia desde el 0,7% en `bew_Latn` hasta el 19,7% en `uzn_Latn`.
- En algunos idiomas el fallback a bigramas rinde mejor que el modelo solo (por ejemplo, `bew_Latn`: 0,8% bigram frente a 0,7% calibrado).
- Riesgo de sugerencias incorrectas: el porcentaje de acierto calibrado se situa entre el 38,1% (`mri_Latn`) y el 57,7% (`fil_Latn`), por lo que el modelo puede proponer continuaciones erroneas.
- Posibles sesgos derivados de los datos de entrenamiento, no documentados en la model card.
- El repositorio esta marcado como movido: las versiones nuevas de la libreria cargan desde `olaverse/YellowMIST-Glide-1.0` y la mayoria de idiomas usan ya la version 1.1, por lo que este repositorio se mantiene solo por compatibilidad.
- No se documentan restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- No dispone de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-AP
- Repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0 (carpeta `AP/`)
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
