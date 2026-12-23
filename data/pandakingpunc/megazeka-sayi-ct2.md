# pandakingpunc/megazeka-sayi-ct2

## Resumen

Megazeka-Sayı v4.0 CT2 es la version convertida a CTranslate2 en cuantizacion int8 del modelo `pandakingpunc/megazeka-sayi-byt5-tr-itn`, un modelo de normalizacion inversa de texto (ITN) para turco desarrollado por Mustafa Karatüm. Su funcion es convertir numeros escritos en palabras tal y como los produce un sistema ASR (reconocimiento automatico del habla) a su representacion numerica segun las reglas ortograficas de la TDK, por ejemplo `yüzde kırk iki virgül beş` a `%42,5`. No modifica palabras ni expresiones que no son numeros.

El modelo se construye sobre `google/byt5-base` (arquitectura ByT5, basada en bytes UTF-8 sin tokenizador) y se afina mediante LoRA (`r=64`, `alpha=128`, `all-linear`) sobre 242.293 pares de entrenamiento. Esta version CT2 elimina la dependencia de PyTorch y permite inferencia rapida en CPU con pesos int8 de 583,3 MB.

Es relevante porque resuelve un paso concreto y frecuente en pipelines de ASR en turco con un modelo pequeno, determinista y desplegable en CPU, con una tasa de acierto del 96,45 % en el conjunto ciego `gercek4` y del 96,25 % en `challenge4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (transformer encoder-decoder byte-level sobre `google/byt5-base`) |
| Parametros totales | no disponible (pesos int8 de 583,3 MB; base ByT5-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-NC-SA 4.0 (la revision v3.0 se mantiene en MIT) |
| Formato de pesos | CTranslate2 (`model.bin`, `shared_vocabulary.json`, `config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-base`, un transformer encoder-decoder que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Cada byte se representa como un caracter y la secuencia fuente termina con `</s>`. Sobre esa base se aplico un adaptador LoRA con rango 64, alpha 128 y `all-linear`, entrenado con 242.293 pares de frases en turco (etiqueta `v4.0` del modelo `pandakingpunc/megazeka-sayi-byt5-tr-itn`). El adaptador se fusiono con PEFT `merge_and_unload` en FP32 y posteriormente se convirtio a int8 con CTranslate2 mediante el script `araclar/sayi_ct2.py`.

La innovacion principal es el diseno de la tarea: el modelo no reescribe texto libre, sino que aplica una transformacion restringida (solo numeros) protegida por un filtro de seguridad en Python que limita los cambios a palabras numericas. La equivalencia con la version PyTorch se verifico sobre 910 frases: 906/910 (99,56 %) de coincidencia exacta con la salida protegida de PyTorch en CUDA bf16, y 890/910 (97,80 %) de acierto frente al objetivo en ambos motores. Las 4 diferencias incluyen 2 variantes ortograficas aceptadas, 1 caso en que CT2 es mas correcto y 1 desviacion por cuantizacion int8.

## Capacidades

- Normalizacion inversa de texto (ITN) en turco: convierte numeros escritos en palabras a cifras segun las reglas de la TDK.
- Manejo de porcentajes, decimales, horas y fechas: `yüzde kırk iki virgül beş` a `%42,5`; `saat sekiz buçukta` a `saat 8.30'da`.
- Preservacion de palabras y expresiones no numericas: no altera frases como `elmayı yedi`, `dört dörtlük` u `ona söyledim`.
- Gestion de repeticiones conversacionales: `saat sekiz saat sekiz buçukta` se convierte correctamente.
- Procesamiento byte-level sin tokenizador adicional (ByT5).
- Inferencia en CPU sin PyTorch mediante CTranslate2.
- Integracion con el filtro de seguridad de Python que restringe los cambios a numeros.

## Casos de uso

- Postprocesado de transcripciones ASR en turco: el modelo se situa al final del pipeline de reconocimiento de voz para convertir las cifras dictadas en palabras a formato numerico antes de almacenar o mostrar el texto.
- Aplicacion de escritorio de asistente: el proyecto Megazeka-Asistan usa directamente este repositorio para normalizar la salida del ASR en tiempo real en CPU.
- Normalizacion de informes financieros dictados: frases como `yüzde kırk iki virgül beş` se convierten a `%42,5`, util para actas de reunion o notas de voz de analisis.
- Procesamiento de transcripciones de llamadas o atencion al cliente: convierte horas, cantidades y porcentajes mencionados de viva voz a un formato consistente para analitica posterior.
- Enriquecimiento de corpus de habla (Common Voice u otros): permite generar versiones normalizadas de transcripciones para entrenar o evaluar otros sistemas.
- Despliegue en entornos sin GPU: con 583,3 MB y latencia de 149,2 ms por frase en lote (grup=32) en CPU, es adecuado para servidores modestos o dispositivos de escritorio.
- Evaluacion y comparacion de modelos ITN: el dataset `megazeka-sayi-tr-itn-pairs` y los conjuntos ciegos `gercek4` y `challenge4` sirven como referencia reproducible.

## Benchmarks y rendimiento

| Conjunto | v3.0 | v4.0 (CT2 int8) |
|---|---:|---:|
| `challenge4` (160 frases, ciego) | 83,12 % | 96,25 % (154/160) |
| `gercek4` (169 frases, ciego, Common Voice) | 95,27 % | 96,45 % (163/169) |
| Tasa de conversion erronea en `challenge4` | 19,1 % | 4,3 % |
| Equivalencia con PyTorch (910 frases) | no aplica | 906/910 (99,56 %) |
| Acierto frente al objetivo (910 frases) | no aplica | 890/910 (97,80 %) |

Rendimiento en CPU (int8): carga de ~859 ms, 149,2 ms por frase en lote (grup=32) y 483,1 ms por frase en modo individual.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion en CPU; pesos int8 de 583,3 MB).
- GPU recomendadas: no disponible (el modelo esta optimizado para CPU; CTranslate2 admite GPU pero no se reportan datos).
- Cabe en GPU consumer: no aplica para el uso previsto en CPU; en GPU requeriria muy poca memoria.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator` con `device="cpu"`, `compute_type="int8"`); tambien existe una version GGUF (`pandakingpunc/megazeka-sayi-byt5-tr-itn-GGUF`) y el modelo base en PyTorch (`pandakingpunc/megazeka-sayi-byt5-tr-itn`).
- Latencia y throughput: ~859 ms de carga, 149,2 ms por frase en lote (grup=32) y 483,1 ms por frase individual en CPU int8.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Formato | Uso |
|---|---|---|---|---|---|---|
| Megazeka-Sayı v4.0 CT2 (este) | ByT5-base | no disponible | no disponible | CC BY-NC-SA 4.0 | CTranslate2 int8 | ITN turco en CPU |
| Megazeka-Sayı v4.0 LoRA | ByT5-base | no disponible | no disponible | CC BY-NC-SA 4.0 | PyTorch / PEFT | ITN turco en GPU |
| Megazeka-Sayı v3.0 | ByT5-base | no disponible | no disponible | MIT | no disponible | ITN turco (version anterior) |
| Google ByT5-base | ByT5 | ~580 M (aprox.) | no disponible | Apache-2.0 | PyTorch / safetensors | Tareas genericas byte-level |

No se dispone de datos de otros modelos ITN turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, requiere atribucion y compartir bajo la misma licencia. La revision v3.0 conserva la licencia MIT.
- Restringido al idioma turco; no se ha validado para otros idiomas.
- El modelo esta disenado para ITN y no como generador de texto general; su uso fuera de esa tarea no esta respaldado.
- La cuantizacion int8 introduce una pequena desviacion: en la verificacion de equivalencia se detecto un caso (`bu yüzden geç kaldım` a `bu 100'den geç kaldım`) atribuido a la cuantizacion.
- La salida debe ir acompanada del filtro de seguridad en Python para garantizar que solo se modifican palabras numericas.
- Riesgo de alucinacion en entradas fuera de dominio: frases con numeros ambiguos o no vistos en entrenamiento pueden producir conversiones incorrectas.
- No se han publicado datos sobre sesgos, contexto maximo ni comportamiento en frases muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-sayi-ct2
- Modelo base LoRA: https://huggingface.co/pandakingpunc/megazeka-sayi-byt5-tr-itn
- Version GGUF: https://huggingface.co/pandakingpunc/megazeka-sayi-byt5-tr-itn-GGUF
- Dataset de pares ITN: https://huggingface.co/datasets/pandakingpunc/megazeka-sayi-tr-itn-pairs
- Repositorio Megazeka-Asistan: https://github.com/pandakingpunc/megazeka-asistan
- Repositorio Megazeka-Sayı: https://github.com/pandakingpunc/megazeka-sayi
- Script de conversion CT2: https://github.com/pandakingpunc/megazeka-asistan/blob/main/araclar/sayi_ct2.py
- Informe de equivalencia: https://github.com/pandakingpunc/megazeka-asistan/blob/main/reports/sayi-ct2-esdegerlik.md
- Codigo de inferencia y filtro: https://github.com/pandakingpunc/megazeka-asistan/tree/main/megazeka_asistan/sayi
- Sitio de la familia Megazeka: https://pandakingpunc.github.io/megazeka-site/
- ORCID del autor: https://orcid.org/0009-0006-7053-2872
