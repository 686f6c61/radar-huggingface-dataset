# TLGI-Company/vereda-ia-avancada-gemma-4-E4B-texto

## Resumen

VEREDA IA Avançada es una copia renombrada, byte a byte, del paquete LiteRT-LM de Gemma 4 E4B instruido (it) al que se le han retirado las partes de audio y vision, publicado por TLGI-Company como archivo de descarga para su aplicacion Vereda en Android. No es un modelo entrenado ni cuantizado por TLGI-Company: el trabajo de reempaquetado corresponde a robinkrystufek (punto de partida: `robinkrystufek/gemma-4-E4B-it-qat-text-only-mtp-litertlm`, revision `21f5259c`), y los pesos de texto son los originales de Google DeepMind.

El modelo resuelve el problema de ejecutar un LLM de razonamiento en el dispositivo sin conexion, reduciendo el paquete a la parte de texto (un unico archivo `.litertlm` de 3.150.102.528 bytes, unos 3,2 GB) y conservando el "drafter" MTP (multi-token prediction) para decodificacion especulativa. Es relevante porque demuestra la viabilidad de distribuir Gemma 4 E4B en moviles con licencia Apache 2.0, sin dependencia de red y con copia verificable por SHA-256.

El objetivo de esta ficha es evaluar el artefacto como pieza de despliegue: formato, trazabilidad, licencias y encaje de hardware, mas que como nuevo modelo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (variante E4B) con cabeza MTP para decodificacion especulativa; empaquetado en LiteRT-LM (texto unicamente) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4B efectivos, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre del origen indica QAT; no se especifica el esquema numerico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos Gemma 4 y paquete oficial); metodo de reempaquetado Forge-E4B-p bajo MIT |
| Formato de pesos | `.litertlm` (`vereda-ia-avancada-gemma-4-E4B-texto.litertlm`, 3.150.102.528 bytes) |

Datos adicionales del artefacto: SHA-256 `8a9f67c07c43a9fb16945dbae90a92e9a35e5b3bfef50686ddc42a3c8094b759`, tamano del repositorio 3,2 GB, biblioteca `litert-lm`, pipeline `text-generation`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El artefacto es una derivacion del modelo oficial `litert-community/gemma-4-E4B-it-litert-lm` (revision `f254b5ba`), a su vez paquete LiteRT-LM de `google/gemma-4-E4B-it`. La modificacion consiste en eliminar los modulos de audio e imagen y conservar solo el subgrafo de texto, sin reentrenamiento, sin nueva cuantizacion y sin cambios en los pesos de texto. Se mantiene el drafter MTP, lo que habilita decodificacion especulativa en el runtime.

La model card no documenta arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otro ajuste posterior. Tampoco describe innovaciones concretas de atencion o de capas. Todo lo relativo a entrenamiento debe consultarse en la ficha del modelo original de Google DeepMind.

## Capacidades

- Generacion de texto en local y sin conexion sobre Android mediante el runtime LiteRT-LM.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 E4B instruido (sin cifras disponibles en la informacion proporcionada).
- Decodificacion especulativa via drafter MTP incluido en el paquete, orientada a reducir latencia en dispositivo.
- Capacidades multilingues: no disponible el listado de idiomas; la model card del autor esta redactada en portugues e ingles, pero no certifica el soporte de esos idiomas por el modelo.
- Sin vision ni audio: esas modalidades se han retirado explicitamente.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.
- Etiquetas think o modo de razonamiento explicito: no documentado en la informacion proporcionada.

## Casos de uso

- Integracion en la aplicacion Vereda (TLGI-Company): primer caso de uso real y documentado; el archivo es el paquete que la app descarga para funcionar offline en movil.
- Asistente conversacional sin conexion: el miniaplicativo puede servir para dictado guiado, resumen de notas o consultas sobre documentos locales, al no depender de servidor ni de red.
- Privacidad en dispositivo: proceso datos sensibles (notas personales, transcripciones, borradores) sin salir del terminal, siempre que el runtime del movil lo soporte con memoria suficiente.
- Generacion de texto en kioscos o terminales industriales: despliegues Android fijos con conectividad intermitente, usando el paquete como motor de chatbots internos o generacion de respuestas guiadas.
- Prototipado de aplicaciones LiteRT-LM: sirve como artefacto de referencia para validar el runtime en Android antes de embarcar un modelo mayor.
- Base para evaluaciones comparativas en dispositivo: la trazabilidad SHA-256 y el origen documentado permiten reproducir resultados frente al paquete oficial con vision y audio.
- Educacion e investigacion sobre reempaquetado: ejemplo verificable de eliminacion de modalidades sin tocar pesos, util para estudiar reduccion de huella en dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o tokens por segundo en la model card ni en los metadatos consultados.

## Requisitos de hardware

- Tamano en disco: 3.150.102.528 bytes (aprox. 3,2 GB) para el archivo `.litertlm`; el repositorio completo ocupa 3,2 GB, por lo que hay que contar con espacio libre adicional para la descarga y su descompresion en el dispositivo.
- VRAM/memoria RAM: no disponible de forma explicita. Con 4B de parametros efectivos y el drafter MTP, un movil del segmento alto (8-12 GB de RAM) es el entorno esperado por el uso declarado; no se garantiza su ejecucion en gama media-baja.
- GPU de escritorio: el formato LiteRT-LM esta pensado para Android y los aceleradores LiteRT (GPU/NPU del dispositivo); no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime LiteRT-LM (Android). No hay indicios de que el paquete sea utilizable directamente con vLLM, llama.cpp, Ollama, TGI ni transformers; para esos backends habria que partir del modelo base `google/gemma-4-E4B-it`.
- Latencia y throughput: no disponibles; dependen del SoC y del uso del drafter MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| TLGI-Company/vereda-ia-avancada-gemma-4-E4B-texto | no disponible (derivado de E4B) | no disponible | `.litertlm` texto | Apache 2.0 (+ MIT del metodo) | Android, on-device |
| robinkrystufek/gemma-4-E4B-it-qat-text-only-mtp-litertlm | no disponible | no disponible | `.litertlm` | segun su model card | Android, on-device |
| litert-community/gemma-4-E4B-it-litert-lm | no disponible | no disponible | `.litertlm` (con vision y audio) | Apache 2.0 | Android, on-device |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (original) | Apache 2.0 | Servidor/GPU o conversión |

En rendimiento no hay comparativa cuantitativa disponible: el artefacto es byte a byte identico al de robinkrystufek, por lo que cualquier diferencia observada frente al paquete oficial con modalidades se limitaria a tamaño y consumo de memoria, no a la calidad del texto.

## Limitaciones y advertencias

- Redistribucion no oficial: la model card declara explicitamente que no esta afiliada ni respaldada por Google. Para produccion conviene partir del paquete oficial `litert-community/gemma-4-E4B-it-litert-lm`.
- Sin valor añadido tecnico: es un renombrado; la trazabilidad y el credito del reempaquetado corresponden a robinkrystufek (revision `21f5259c`). Un fallo en el runtime no puede atribuirse al modelo base.
- Sin modalidades de audio ni vision: cualquier caso de uso que las requiera queda descartado de raiz.
- Riesgo de alucinacion: la propia model card advierte de que el modelo puede cometer errores y hay que verificar lo que escribe.
- Sesgos: no disponibles; deben consultarse en la documentacion del modelo original de Google DeepMind.
- Idiomas y contexto: no se documenta la ventana de contexto ni el listado de idiomas, asi que no se puede garantizar comportamiento en lenguas distintas del ingles sin pruebas.
- Licencia: aunque se declara Apache 2.0 sobre los pesos, conviene revisar `LICENSE`, `NOTICE` y `LICENSE-Forge-E4B-p-MIT.txt` del repositorio, porque el artefacto mezcla material de terceros con credito MIT.
- Ficha con escaso soporte: 0 descargas y 0 likes en la consulta, sin resultados divulgados. No es un modelo maduro ni auditado por terceros.
- Integridad: comprobar el archivo con `sha256sum -c SHA256SUMS` antes de empaquetarlo en la aplicacion, ya que no hay firma adicional del reempaquetado.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/TLGI-Company/vereda-ia-avancada-gemma-4-E4B-texto
- Origen del reempaquetado: https://huggingface.co/robinkrystufek/gemma-4-E4B-it-qat-text-only-mtp-litertlm
- Paquete oficial LiteRT-LM (revision `f254b5ba`): https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Paper, blog o demo oficial: no disponibles en la informacion proporcionada.
