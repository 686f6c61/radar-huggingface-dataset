# Y7-Labs/hakili-french-handwriting

## Resumen

Hakili French handwriting es un paquete de dos checkpoints LSTM de Tesseract publicados por Y7 Labs, derivados del modelo frances float de tessdata_best mediante entrenamiento supervisado de continuacion. No es un modelo de lenguaje ni un transformer: es un reconocedor OCR especializado en lineas manuscritas en frances historico, empaquetado en el formato nativo de Tesseract (`traineddata`). El objetivo es mejorar la transcripcion de lineas de manuscritos frente al modelo base frances, que parte de un CER del 67,65 % en el conjunto de evaluacion reservado.

El entrenamiento se realizo sobre CATMuS Modern (CC BY 4.0), con 570 lineas de entrenamiento procedentes de ocho signaturas y 268 lineas reservadas de otras cuatro signaturas. Se publican dos variantes: `clean-adapt`, entrenada sin aumento de datos, y `augmented-adapt`, con aumento controlado de desenfoque y contraste. Ambas reducen el CER a aproximadamente el 46-47 % en lineas originales, lo que supone una mejora sustancial pero todavia lejos de un uso productivo sin revision humana.

La relevancia del paquete es acotada y experimental: el propio autor advierte que una sola ejecucion de entrenamiento por variante y cuatro manuscritos reservados no permiten establecer robustez general, y que el subconjunto no valida el rendimiento en manuscritos burkineses ni en paginas completas. El repositorio tiene 0 GB declarados y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red LSTM de Tesseract (reconocedor de lineas, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de linea, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos nativos de Tesseract, no safetensors/GGUF) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | `traineddata` de Tesseract (checkpoints LSTM), con `SHA256SUMS` para verificacion |

## Arquitectura y entrenamiento

Cada checkpoint es un modelo LSTM de reconocimiento de lineas de Tesseract, adaptado por continuacion del entrenamiento supervisado a partir del modelo frances float de tessdata_best (commit `e12c65a915945e4c28e237a9b52bc4a8f39a0cec`). No hay arquitectura transformer, atencion ni decodificacion especulativa: el pipeline es el clasico de Tesseract, con segmentacion de lineas previa y reconocimiento sobre recortes de linea (`--psm 13` en los ejemplos de la model card).

Los datos de entrenamiento son 570 lineas preparadas de CATMuS Modern provenientes de ocho signaturas, con 268 lineas reservadas de cuatro signaturas distintas para evaluacion. Las fuentes son HTRomance Modern (BnF: 4 S 3789 (2), Français 8204, Français 15148, RESERVE 8-YA3-27 (4,52), RESERVE QB 370 (2) ft 4), CREMMA-MSS-18 (BAnQ: P1,S3,SS2,P118 y P1,S3,SS2,P150) y LectAuRep (Archives nationales de France: MC/RE/XLVIII/22). 66 transcripciones distintas no pudieron codificarse en ninguna de las dos variantes. La variante `augmented-adapt` incorpora aumento controlado de desenfoque y contraste, y la evaluacion degradada reproduce exactamente esos mismos ajustes, lo que conviene tener en cuenta al interpretar la mejora.

## Capacidades

- Reconocimiento OCR de lineas manuscritas en frances historico sobre recortes de linea previamente segmentados.
- Dos variantes seleccionables: `clean-adapt` (sin aumento) y `augmented-adapt` (con aumento de desenfoque y contraste).
- Integracion directa en el ecosistema Tesseract mediante `--tessdata-dir` y `-l clean-adapt` o `-l augmented-adapt`.
- Verificacion de integridad de los ficheros con `sha256sum -c SHA256SUMS`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No soporta vision mas alla del reconocimiento de linea, ni audio, ni generacion de texto libre.
- No reconstruye layout de documento, tablas ni orden de lectura.
- Alfabeto heredado del modelo base: no puede codificar `^`, `⟦` ni `⟧`.

## Casos de uso

- Transcripcion asistida de lineas de manuscritos franceses historicos: el modelo procesa recortes de linea con `--psm 13` y sirve como primera pasada para investigadores que revisan manualmente la salida; el CER de ~46 % implica que la revision humana sigue siendo obligatoria.
- Prototipado de pipelines HTR en Tesseract: permite comparar rapidamente el modelo base frances con las variantes adaptadas dentro de un flujo ya existente, sin cambiar de motor ni de formato de pesos.
- Experimentacion academica en adaptacion de dominio: el paquete documenta el proceso de continuacion de entrenamiento sobre CATMuS Modern y enlaza los scripts de reproduccion, lo que facilita replicar o variar el experimento.
- Evaluacion comparativa de aumento de datos: las dos variantes permiten medir el efecto del aumento de desenfoque y contraste en un corpus reservado concreto.
- Preprocesado de corpus para busqueda y indexacion: las transcripciones, aun con errores, pueden alimentar indices de texto aproximado sobre fondos de archivo digitalizados.
- Docencia y formacion en HTR: sirve como ejemplo reproducible de adaptacion de un modelo Tesseract existente con un dataset publico y licencias trazadas.
- Verificacion de integridad en despliegues: el `SHA256SUMS` incluido permite validar los `traineddata` antes de incorporarlos a un pipeline de produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto reservado (268 lineas de cuatro signaturas):

| Modelo | CER original | WER original | CER degradado | WER degradado |
|---|---:|---:|---:|---:|
| Frances base | 67,65 % | 106,31 % | 67,32 % | 106,71 % |
| Clean adaptation | 46,78 % | 91,80 % | 45,58 % | 92,89 % |
| Augmented adaptation | 47,32 % | 89,62 % | 44,94 % | 90,13 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB y los pesos LSTM de Tesseract son ligeros, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible; Tesseract puede ejecutarse en CPU y no requiere GPU para inferencia.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se especifican modelos concretos.
- Opciones de despliegue: Tesseract CLI (`tesseract line.png stdout --tessdata-dir /path/to/weights -l clean-adapt --psm 13`) o cualquier wrapper de Tesseract (pytesseract, tesserocr). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Rendimiento publicado |
|---|---|---|---|---|---|
| Hakili French handwriting (clean-adapt) | LSTM Tesseract | fr | Apache 2.0 | no aplica | CER 46,78 % original / 45,58 % degradado |
| Hakili French handwriting (augmented-adapt) | LSTM Tesseract | fr | Apache 2.0 | no aplica | CER 47,32 % original / 44,94 % degradado |
| Tesseract tessdata_best frances (base) | LSTM Tesseract | fr | Apache 2.0 | no aplica | CER 67,65 % original / 67,32 % degradado |
| Alternativas HTR (Kraken, Transkribus, TrOCR) | diverso | multiple | variable | no aplica | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Rendimiento absoluto bajo: CER cercano al 46-47 % en lineas reservadas, insuficiente para transcripcion automatica sin revision humana.
- Una sola ejecucion de entrenamiento por variante y solo cuatro manuscritos reservados: no se establece robustez general.
- La evaluacion degradada reproduce los mismos ajustes de desenfoque y contraste usados en el aumento, lo que puede sobreestimar la ganancia en condiciones reales distintas.
- El subconjunto es de frances historico y no valida el rendimiento en manuscritos burkineses ni en paginas completas.
- Solo funciona sobre lineas segmentadas: no reconstruye layout, tablas ni orden de lectura.
- Alfabeto limitado: no codifica `^`, `⟦` ni `⟧`; 66 transcripciones no pudieron codificarse en ninguna variante.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el reconocedor puede producir transcripciones incorrectas con alta confianza.
- Licencia Apache 2.0 para los pesos modificados; los corpus de origen (BnF Gallica, BAnQ, Archives nationales) tienen condiciones propias y las reproducciones y anotaciones quedan fuera de la release.
- El paquete no incluye imagenes ni anotaciones del corpus; solo pesos, documentacion y puntuaciones agregadas.
- Uso comercial tecnicamente permitido por Apache 2.0, pero la calidad actual desaconseja su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Y7-Labs/hakili-french-handwriting
- Scripts de investigacion y reproduccion: https://github.com/Y7-Labs/hakili
- Modelo base tessdata_best: https://github.com/tesseract-ocr/tessdata_best/tree/e12c65a915945e4c28e237a9b52bc4a8f39a0cec
- Dataset CATMuS Modern: https://huggingface.co/datasets/CATMuS/modern/tree/a23ea5136db7512c1d9ef08698aac8335c3e3be0
- HTRomance Modern: https://github.com/HTRomance-Project/modern-roman-languages
- CREMMA-MSS-18: https://github.com/HTR-United/CREMMA-MSS-18
- LectAuRep: https://github.com/HTR-United/lectaurep-repertoires
- Condiciones de uso de Gallica (BnF): https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica
