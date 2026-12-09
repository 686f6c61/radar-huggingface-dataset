# olaverse/YellowMIST-Glide-1.0-EU

## Resumen

YellowMIST-Glide-1.0-EU es un modelo de prediccion de siguiente palabra y autocompletado disenado especificamente para teclados y campos de texto en dispositivos. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura concreto; esta variante cubre el grupo latn-europe con 120 idiomas. Su proposito es cubrir lenguas que los teclados de movil suelen atender mal, ofreciendo sugerencias de texto de baja latencia directamente en el dispositivo.

Tecnicamente es un decoder estilo GPT-2 de 8 capas, dimension 320, 5 cabezas de atencion y una longitud de contexto de 512 tokens, con un total de 15.160.640 parametros. Se distribuye en formato ONNX (int8 y fp32) y un checkpoint PyTorch, con un tokenizador BPE a nivel de byte de 16.384 tokens. Su tamano int8 ronda los 20 MB y produce sugerencias en torno a 20 ms, lo que lo hace apto para ejecucion en CPU sin GPU.

Su relevancia actual radica en que aborda un nicho poco cubierto por los grandes modelos generativos: el autocompletado ultraligero, multilingue y on-device para lenguas minoritarias y regionales de Europa. El repositorio indica que el modelo se ha trasladado a `olaverse/YellowMIST-Glide-1.0` (carpeta `EU/`), manteniendose esta version por compatibilidad con versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer), 8 capas, d=320, 5 cabezas |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch |
| Idiomas soportados | 120 idiomas del grupo latn-europe (als, ang, arb, arg, ast, azj, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, diq, dsb, ekk, ell, eml, eng, epo, eus, ext, fao, fin, fit, fkv, fra, fro, frp, frr, fry, fur, gag, gla, gle, glg, glv, gmh, gos, gsw, hrv, hsb, hun, ido, ile, ina, isl, ita, kiu, kmr, krl, ksh, lad, lat, lij, lim, lit, lld, lmo, ltg, ltz, lvs, mlt, mwl, nap, nds, nld, nno, nob, non, nov, oci, olo, pcd, pfl, pms, pol, por, rmc, rmn, rmy, roh, rom, ron, rup, rus, scn, sco, sgs, slk, slv, sma, sme, smj, smn, sms, spa, srd, srp, stq, swe, swg, szl, tat, tly, tuk, tur, vec, vep, vls, vol, vro, wln, xal, zea) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`next.pt`), tokenizer.json (BPE byte-level) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo GPT-2 con 8 capas, dimension de modelo 320, 5 cabezas de atencion y contexto de 512 tokens. El tokenizador es un BPE a nivel de byte con 16.384 tokens, lo que permite cubrir alfabetos y caracteres de las 120 lenguas del grupo sin problemas de vocabulario fuera de rango. La inferencia se realiza sobre ONNX Runtime en CPU, con un grafo optimizado para ejecucion en dispositivo.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta un proceso de calibracion por idioma (`calibration.json`) que ajusta el umbral de sugerencia, y la libreria `yellowmist` anade una busqueda en haz sobre los fragmentos que completan la palabra a medio escribir, un fallback a listas de palabras y bigramas (`bigram/<label>.tsv.gz`) y un parametro de "eagerness" (0-1) para controlar cuantas sugerencias se muestran. El modelo se puede afinar sobre texto propio mediante un cuaderno de fine-tuning publicado en el repositorio de GitHub.

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto en 120 idiomas del grupo latn-europe.
- Completado de palabras a medio escribir mediante busqueda en haz sobre los fragmentos del tokenizador.
- Generacion de texto corto condicionada por un token de idioma (`language_token`) que se antepone al prompt.
- Funcionamiento on-device sin GPU, con inferencia en CPU mediante ONNX Runtime.
- Soporte de ejecucion desde Python, JavaScript/Node y linea de comandos a traves de la libreria `yellowmist`.
- Fallback a listas de palabras y bigramas por idioma cuando el modelo no alcanza el umbral de confianza.
- Ajuste de "eagerness" y calibracion por idioma para controlar la agresividad de las sugerencias.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados moviles multilingues: el modelo puede generar sugerencias de siguiente palabra en tiempo real (unos 20 ms por sugerencia) en lenguas europeas minoritarias que los teclados comerciales suelen ignorar, ejecutandose en el propio dispositivo sin enviar texto a la nube.
- Autocompletado en campos de texto de aplicaciones: integrable mediante ONNX Runtime en apps de escritorio o moviles para completar frases cortas mientras el usuario escribe, con un peso de unos 20 MB en int8.
- Procesamiento de texto en navegador: al distribuirse como ONNX int8, puede ejecutarse en el cliente mediante ONNX Runtime Web para sugerencias de escritura en formularios y buscadores.
- Correccion y expansion de abreviaturas: la busqueda en haz sobre fragmentos permite completar palabras parciales, util en interfaces de entrada con teclados fisicos o predictivos.
- Sistemas de accesibilidad: para usuarios con dificultades motoras, las sugerencias calibradas por idioma reducen las pulsaciones necesarias (la model card reporta ahorros de hasta el 14,9% en sueco con la configuracion calibrada).
- Investigacion en PLN de bajos recursos: sirve como modelo base ligero para experimentar con prediccion de texto en lenguas regionales europeas y para afinar sobre corpus propios con el cuaderno de fine-tuning.
- Filtrado y priorizacion de entrada en asistentes: puede actuar como capa previa de sugerencia en cajas de busqueda o chat, complementando a modelos mayores sin coste de infraestructura.

## Benchmarks y rendimiento

La model card incluye resultados de YellowMIST-Bench (next track) sobre texto tecleado, midiendo el porcentaje de pulsaciones ahorradas con Tab. Se compara la configuracion por defecto (cutoff fijo 0,4), la calibrada (ajustes de `calibration.json`) y una linea base de listas de palabras y bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Acierto calibrado | Ahorro bigrama | Configuracion |
|---|---|---|---|---|---|
| deu_Latn | 0,6% | 1,6% | 39,1% | 1,4% | glide + fallback bigrama |
| spa_Latn | 2,4% | 4,8% | 43,6% | 2,4% | glide + fallback bigrama |
| fra_Latn | 1,2% | 4,6% | 48,1% | 3,3% | glide + fallback bigrama |
| ita_Latn | 1,1% | 1,7% | 50,0% | 1,9% | solo glide |
| por_Latn | 1,4% | 4,1% | 49,2% | 2,9% | glide + fallback bigrama |
| pol_Latn | 2,0% | 4,7% | 49,1% | 3,2% | glide + fallback bigrama |
| nld_Latn | 0,9% | 3,6% | 46,2% | 2,6% | glide + fallback bigrama |
| tur_Latn | 1,0% | 1,4% | 66,7% | 1,5% | solo glide |
| ces_Latn | 0,9% | 2,3% | 54,7% | 3,1% | glide + fallback bigrama |
| swe_Latn | 11,9% | 14,9% | 58,2% | 3,1% | glide + fallback bigrama |
| ron_Latn | 0,5% | 1,9% | 47,4% | 1,5% | glide + fallback bigrama |
| nob_Latn | 1,1% | 3,5% | 62,0% | 2,9% | glide + fallback bigrama |
| hun_Latn | 1,0% | (dato truncado en la informacion disponible) | (dato truncado) | (dato truncado) | (dato truncado) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa aproximadamente 20 MB y el fp32 en torno a 60 MB, por lo que cabe en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no aplica; el diseno es para CPU. En caso de usarse GPU, cualquier tarjeta con soporte ONNX Runtime (RTX 4090, A100, H100) puede ejecutarlo, aunque no aporta ventaja practica.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque el caso de uso previsto es CPU on-device.
- Opciones de despliegue: ONNX Runtime (CPU), libreria `yellowmist` (Python, npm y CLI), y el checkpoint PyTorch `next.pt` mediante `ymkit.next`.
- Latencia y throughput estimados: aproximadamente 20 ms por sugerencia segun la model card; el throughput exacto no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-EU | 15,16 M | 512 tokens | Autocompletado multilingue on-device (120 idiomas latn-europe) | apache-2.0 | Hugging Face (ONNX + PyTorch) |
| YellowMIST-Glide-1.1 | no disponible | no disponible | Version sucesora; la mayoria de idiomas migran a ella | no disponible | Hugging Face (`olaverse/YellowMIST-Glide-1.1`) |
| YellowMIST-Glide-1.0 (repo principal) | no disponible | no disponible | Repositorio consolidado con carpeta `EU/` equivalente | no disponible | Hugging Face (`olaverse/YellowMIST-Glide-1.0`) |

No se dispone de datos de benchmarks comparativos con otros modelos de autocompletado on-device en la informacion proporcionada. Las alternativas mas directas son las propias versiones sucesoras de la familia YellowMIST Glide.

## Limitaciones y advertencias

- Modelo especializado en prediccion de siguiente palabra y autocompletado; no es adecuado para generacion de texto largo, razonamiento, codigo ni matematicas.
- Longitud de contexto limitada a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.
- Cobertura limitada al grupo latn-europe; no soporta alfabetos no latinos ni otras familias linguisticas.
- Riesgo de sugerencias incorrectas o fuera de contexto; la model card mitiga esto con umbrales de calibracion y fallback a bigramas, pero el acierto calibrado se situa entre el 39% y el 67% segun idioma.
- El rendimiento varia notablemente por idioma (desde 0,5% de ahorro en rumano hasta 14,9% en sueco en configuracion calibrada), por lo que la utilidad practica depende de la lengua.
- La model card no documenta sesgos especificos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo linguistico o cultural.
- Licencia apache-2.0 permisiva para uso comercial, pero el modelo se distribuye como repositorio heredado; las versiones nuevas cargan desde `olaverse/YellowMIST-Glide-1.0` y `olaverse/YellowMIST-Glide-1.1`, por lo que conviene verificar la version activa antes de integrar en produccion.
- El repositorio tiene un numero muy bajo de descargas (148) y ningun "like", lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-EU
- Repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Carpeta EU del repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/EU
- Version sucesora: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
