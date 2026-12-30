# Pradip33/DoteliMT-small-int8

## Resumen

DoteliMT-small-int8 es un modelo de traduccion automatica neuronal derivado de SMaLL-100 (`alirezamsh/small100`), un modelo multilingue destilado, afinado especificamente para traducir desde ingles (`en`) y nepalí (`ne`) hacia doteli (`dty`), una lengua de bajos recursos hablada en el extremo occidental de Nepal. Lo publica el usuario Pradip33 en Hugging Face el 29 de diciembre de 2026 y se distribuye ya exportado a CTranslate2 con cuantizacion int8, con un peso de unos 339 MB y un repositorio de 0,3 GB.

Su relevancia es practica y de nicho: las herramientas de traduccion convencionales apenas cubren el doteli, de modo que un modelo afinado y ligero que pueda ejecutarse en CPU sin GPU abre la puerta a borradores de traduccion, investigacion linguistica y prototipos de aplicaciones locales para esa comunidad. El autor lo presenta explicitamente como un paso experimental, no como un sistema de calidad de produccion.

La principal peculiaridad tecnica es que SMaLL-100 no dispone de token de idioma para el doteli, por lo que el tokenizador usa el token de nepalí (`tgt_lang='ne'`) como marcador de idioma destino mientras el modelo ha sido afinado para generar salida en doteli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder, modelo base SMaLL-100 (destilado de M2M-100) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso trunca la entrada a `max_length=128` y limita la decodificacion a 128 tokens |
| Tipos de cuantizacion | int8 (cuantizacion CTranslate2) |
| Idiomas soportados | en, ne (origen); dty (destino) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, ~339 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SMaLL-100, un transformer encoder-decoder multilingue destilado que emplea tokens de idioma para controlar el par de traduccion. Sobre esa base se realizo un ajuste fino supervisado para la direccion `en → dty` y `ne → dty`, manteniendo el tokenizador con `tgt_lang='ne'` porque el vocabulario de SMaLL-100 no incluye un token especifico para el doteli.

El autor indica que los datos de ajuste fino estan verificados por hablantes nativos y revisados, pero no se detalla el numero de pares de frases, la composicion del corpus ni si hubo etapas adicionales de alineamiento o destilacion. Tampoco se menciona decodificacion especulativa ni tecnicas de atencion lineal. La evaluacion se realizo sobre un conjunto reservado de 200 frases con la metrica chrF.

## Capacidades

- Traduccion de texto desde ingles hacia doteli.
- Traduccion de texto desde nepalí hacia doteli.
- Procesamiento linea a linea: el ejemplo de uso divide la entrada por saltos de linea y traduce cada linea de forma independiente.
- Decodificacion por haz (`beam_size=4` en el codigo de referencia).
- Ejecucion en CPU con cuantizacion int8 mediante CTranslate2.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta una direccion inversa (`dty → en` o `dty → ne`); el modelo esta orientado exclusivamente hacia el doteli como destino.

## Casos de uso

- Borrador de traduccion para revisores: un traductor humana o humano revisa la salida en doteli antes de publicarla. El modelo sirve como punto de partida rapido para frases cortas y de uso comun.
- Prototipos de aplicaciones locales sin GPU: al estar cuantizado a int8 y pesar 339 MB, puede embeberse en servicios en CPU con presupuesto de memoria muy bajo.
- Investigacion linguistica: generacion de hipotesis y corpus candidatos en doteli a partir de textos en nepalí o ingles, para su posterior validacion por hablantes nativos.
- Localizacion de interfaces y avisos breves: traduccion de cadenas cortas de software, menus o notificaciones, siempre con revision posterior.
- Herramientas educativas: apoyo a lecciones y materiales de alfabetizacion en doteli, tratando siempre la salida como sugerencia sujeta a correccion.
- Preservacion linguistica: produccion preliminar de material en doteli para archivo y comparacion dialectal, combinada con anotacion humana.
- Traduccion de lineas independientes en pipelines de documentos: el formato linea a linea encaja con subtitulos, listados o registros donde no hay dependencia de contexto entre lineas.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre 200 frases reservadas:

| Modelo | chrF |
|---|---|
| DoteliMT-small-int8 (este modelo) | 55.8 |
| Baseline | 48.4 |

Mejora de +7,4 puntos de chrF sobre la linea base en el mismo conjunto de 200 frases. El autor advierte que la muestra es pequena y que los resultados deben tomarse como indicativos; chrF no mide fluidez, adecuacion ni correccion dialectal. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generales, ni se identifica en detalle en que consiste la linea base.

## Requisitos de hardware

- Inferencia en CPU: es el escenario objetivo; el ejemplo oficial usa `device="cpu"` y `compute_type="int8"`.
- VRAM estimada: no aplica en la configuracion de CPU; si se despliega en GPU, el peso int8 de unos 339 MB cabe con holgura en practicamente cualquier GPU, aunque no se publican cifras de memoria total.
- GPU recomendadas: no disponible (el modelo no exige GPU); cualquier GPU de consumo como una RTX 3060 o una RTX 4090 es mas que suficiente si se opta por aceleracion.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano de 0,3 GB del repositorio.
- Opciones de despliegue: CTranslate2 (libreria oficial del artefacto); el modelo base `alirezamsh/small100` puede servir como ruta alternativa en transformers si se dispusiera de pesos en ese formato, lo que no ofrece este repositorio. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato y tamano | Calidad reportada | Licencia | Notas |
|---|---|---|---|---|---|
| DoteliMT-small-int8 | en, ne → dty | CTranslate2 int8, 339 MB | chrF 55,8 en 200 frases | MIT | Afinado especifico para doteli |
| alirezamsh/small100 (base) | 100 idiomas | no disponible en esta informacion | no disponible | MIT | Sin cobertura dedicada de doteli; no usa token `dty` |
| Baseline del autor | en, ne → dty | no disponible | chrF 48,4 | no disponible | No se especifica que modelo es |
| Otros modelos de traduccion a doteli | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas en la informacion disponible |

## Limitaciones y advertencias

- La salida puede ser incorrecta, poco natural o parcialmente en nepalí en lugar de doteli, especialmente en modismos, nombres propios, numeros y vocabulario especializado.
- Aunque los datos de ajuste estan revisados por hablantes nativos, el modelo sigue cometiendo errores de traduccion.
- La evaluacion con 200 frases es demasiado pequena para extraer conclusiones firmes de calidad.
- Uso previsto experimental y de investigacion; no debe usarse sin revision en textos medicos, legales, oficiales, educativos u otros de alto riesgo.
- No hay token de idioma doteli en SMaLL-100: el marcador de idioma destino es el de nepalí, lo que puede inducir mezcla con la variedad nepalíestandar.
- La longitud de entrada del ejemplo se trunca a 128 tokens, por lo que textos largos pueden perder informacion.
- No se documenta la direccion inversa ni el rendimiento por dominio, registro o dialecto.
- Licencia MIT, heredada del modelo base, permite uso comercial; el autor no impone restricciones adicionales conocidas.
- No se publican mediciones de latencia, throughput ni requisitos de memoria mas alla del tamano del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Pradip33/DoteliMT-small-int8
- Modelo base SMaLL-100: https://huggingface.co/alirezamsh/small100
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
