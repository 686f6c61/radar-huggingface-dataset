# proofbird/gector-bert-pt-br

## Resumen

`gector-bert-pt-br` es un modelo de correccion gramatical (GEC, *grammatical error correction*) para portugues de Brasil desarrollado por Proofbird, el equipo detras de la aplicacion de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo convierte en una pieza disenada explicitamente para inferencia *on-device*, sin GPU ni claves de API.

El modelo no reescribe ni parafrasea el texto: para cada token predice una etiqueta de edicion (mantener, borrar, reemplazar, anadir, cambiar mayusculas, cambiar la forma verbal, restaurar un acento) y aplica las ediciones de forma iterativa, reetiquetando la frase hasta cinco veces. Esta restriccion lo hace predecible y auditable, algo relevante cuando el modelo corre en la maquina del usuario y se publica para que cualquiera pueda inspeccionar que se ejecuta localmente.

La version actual es la 2.1.2 (run `2026-12-09-1028`), con pesos de aproximadamente 1,3 GB en el repositorio y licencia Apache 2.0. El autor ha anunciado un reentrenamiento para corregir confusiones de palabras funcionales (cuantificadores, demostrativos, posesivos, contracciones `no/na`, `do/da`, `há/a`, `é/e`) y palabras duplicadas al inicio de frase, que la version actual no cubre bien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau base) con cabeza de etiquetado de ediciones GECToR y cabeza de deteccion de errores |
| Parametros totales | no disponible (modelo base BERT base, ~110 M; el total exacto con cabezas no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export publicado en ONNX fp32) |
| Idiomas soportados | portugues (variante de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32); repositorio de 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (`neuralmind/bert-base-portuguese-cased`, licencia MIT) sobre el que se montan dos cabezas, una de etiquetado con 1 004 etiquetas de edicion y otra de deteccion de errores. En inferencia, cada token recibe una etiqueta de edicion, las ediciones se aplican, la frase resultante se vuelve a etiquetar y el proceso se repite hasta cinco iteraciones. El modelo solo propone ediciones locales; nunca parafrasea ni reordena el contenido.

El entrenamiento es exclusivamente sintetico, con 3 250 000 frases de tres fuentes: 1 500 000 frases de Wikipedia en portugues (`wikimedia/wikipedia`, `20231101.pt`), filtrando solo articulos cuyo uso y ortografia los marcan como brasilenos; 1 500 000 frases de discursos de pleno de la Camara de Diputados de Brasil (datos abiertos, 2015 a finales de 2024), que aportan primera y segunda persona, preguntas, argumentacion y frases largas; y 250 000 frases de Tatoeba, brasilenas o sin marca. La receta de noviembre de 2026 (version 2) incorpora un segundo corpus oral junto a Wikipedia y pares de entrenamiento dirigidos, con mayoritariamente un error por frase. No se documentan fases de RLHF ni DPO.

## Capacidades

- Correccion de concordancia sujeto-verbo en presente y pasado, incluido sujeto nominal (`As crianças brinca` → `brincam`, `Os alunos terminou a prova` → `terminaram`).
- Correccion de la persona del verbo (`Nós vai` → `vamos`).
- Concordancia de genero y numero en articulos, adjetivos y participios (`As três finalistas foram anunciados` → `anunciadas`).
- Correccion de genero del articulo (`um casa` → `uma casa`).
- Resolucion de contracciones (`de o` → `do`, `em a` → `na`).
- Correccion de crase (`Vou a praia` → `à praia`).
- Restauracion de acentos y diacriticos (`esta cansada` → `está cansada`, `Voce` → `Você`).
- Plural de sustantivos en `-ão` (`informaçãos` → `informações`).
- Eliminacion de palabras duplicadas (`Me passa o o sal` → `o sal`).
- Capitalizacion al inicio de frase.
- Deteccion de un unico error en frases de 40 palabras o mas con la misma tasa que en frases cortas.
- Salida estructurada de sugerencias con posicion de caracter (`start`, `length`), texto original y reemplazo, apta para subrayar y ofrecer la correccion en un editor.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo.

## Casos de uso

- Correccion ortografica y gramatical en editores de texto y procesadores de documentos: el modelo devuelve posiciones de caracter y reemplazos, de modo que el editor puede subrayar el error y ofrecer la sustitucion sin reescribir el parrafo del usuario.
- Asistentes de escritura en el navegador o en aplicaciones de escritorio: al ejecutarse en ONNX sobre CPU, puede integrarse en una extension o app local sin enviar el texto a un servidor, lo que preserva la privacidad del contenido.
- Revision de correos y comunicaciones profesionales en portugues de Brasil: detecta concordancias, crases y acentos en textos de registro formal antes del envio.
- Preprocesado de corpus y datos de entrenamiento: normalizacion de acentos, contracciones y concordancia en textos brasilenos recopilados de fuentes diversas antes de alimentar otros pipelines de NLP.
- Correccion en entornos educativos: retroalimentacion inmediata sobre errores gramaticales frecuentes en redacciones de estudiantes, con la ventaja de que las sugerencias son ediciones locales y explicables, no reescrituras opacas.
- Herramientas de accesibilidad y dictado: limpieza de transcripciones de voz en portugues brasileno (el corpus de discursos parlamentarios aporta registro oral) para eliminar duplicados y corregir concordancias.
- Filtrado de calidad en plataformas de contenido generado por usuarios: marcado automatico de frases con errores evidentes antes de la moderacion o publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de conjuntos de evaluacion de GEC (por ejemplo, CoNLL-2014 o similar adaptado al portugues).

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX fp32 y esta disenado explicitamente para ejecutarse en CPU, sin GPU.
- VRAM estimada: no disponible; al ejecutarse en CPU no requiere VRAM, y en memoria RAM el modelo base BERT (~110 M de parametros) mas las cabezas ocupa del orden de varios cientos de MB en fp32.
- GPU recomendadas: no aplica; el autor no documenta despliegue en GPU. Cualquier GPU consumer (por ejemplo, RTX 4090) podria ejecutar el grafo ONNX, pero no es el objetivo del modelo.
- Cabe en GPU consumer: si, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con tokenizador via `tokenizers` y descarga con `huggingface_hub`. El repositorio incluye `quickstart.py` y un notebook de Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de correccion gramatical para portugues con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El autor reconoce que la version 2.1.2 falla en confusiones de palabras funcionales no vistas en entrenamiento: cuantificadores, demostrativos o posesivos que no concuerdan con su sustantivo, preposiciones unidas al articulo equivocado (`no/na`, `do/da`, `pelo/pela`, `ao/à`, `num/numa`), `há` escrito por `a` y `é` escrito por `e`.
- Tambien maneja peor de lo deseable una palabra escrita dos veces al inicio de frase (`O o`).
- Entrenamiento exclusivamente sintetico: los errores reales de los usuarios pueden distribuirse de forma distinta a los errores inyectados, lo que limita la generalizacion a texto no visto.
- Esta escrito para portugues de Brasil: deja intacta la ortografia y el uso de portugues europeo (`facto`, `equipa`, `autocarro`, `está a trabalhar`) en lugar de corregirlos, por lo que no es adecuado como corrector para pt-PT.
- Solo propone ediciones locales; no reescribe, parafrasea ni reordena, de modo que no corrige problemas de estilo, estructura o coherencia discursiva.
- Riesgo de falsos positivos en nombres propios repetidos (el modelo preserva `Wagga Wagga`) y en usos brasilenos que podrian parecer errores a un corrector generico.
- No es un modelo generativo: no soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base BERTimbau tiene licencia MIT, que debe respetarse en la redistribucion.
- El autor ha anunciado un reentrenamiento; conviene fijar la revision (`revision="v2.1.2"`) para reproducibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-br
- Version fijada v2.1.2: https://huggingface.co/proofbird/gector-bert-pt-br/tree/v2.1.2
- Aplicacion Proofbird: https://proofbird.app
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia en portugues: https://huggingface.co/datasets/wikimedia/wikipedia
- Datos abiertos de la Camara de Diputados de Brasil: https://dadosabertos.camara.leg.br
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.ipynb
