# stefanj0/rail-narrator-math-e4b

## Resumen

rail-narrator-math-e4b es un adaptador LoRA (r16, alpha 32, solo decodificador de texto) sobre el modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario stefanj0. Su proposito es convertir notacion matematica impresa en frases que un narrador pueda leer en voz alta: recibe el recorte de una pagina como imagen, la capa de texto garabateada del PDF y el contexto circundante, y devuelve oraciones planas sin simbolos ni LaTeX que un motor de sintesis de voz pueda pronunciar.

Forma parte del proyecto rail-narrator, un lector de documentos de codigo abierto que lee PDFs en voz alta, matematicas incluidas. El adaptador anade 34.881.536 parametros entrenables y deja intacta la torre de vision, de modo que el proyector multimodal original sigue siendo valido. Se distribuye bajo licencia Apache-2.0 y pesa 0,1 GB en el repositorio, con versiones GGUF (Q8_0 y Q4_K_M) publicadas aparte.

El modelo resuelve un problema concreto de accesibilidad: la capa de texto de la mayoria de PDFs academicos corrompe las formulas, y un lector de pantalla convencional las convierte en ruido ininteligible. Este LoRA reduce la tasa de lectura erronea del 22-27 % al 8-10 % sobre 300 pasajes retenidos de 30 papers de arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre decodificador de texto de Gemma-4-E4B-it; torre de vision congelada |
| Parametros totales | no disponible (adaptador: 34.881.536 parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (publicados en repositorio aparte); el adaptador en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF para las versiones fusionadas |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado unicamente al decodificador de texto del modelo base google/gemma-4-E4B-it, con revision `ee0ef6023621cff504d758262d4e04895a5af4a2`. La torre de vision no se modifica, por lo que el proyector multimodal original se reutiliza tal cual. El entrenamiento empleo aproximadamente 30.000 pasajes extraidos de 220 papers de arXiv con licencias CC0, CC BY o CC BY-SA, exportados con las herramientas del propio proyecto rail-narrator. Las respuestas objetivo fueron generadas por DeepSeek como modelo profesor; el dataset no se ha publicado.

La innovacion principal es el formato de peticion fijo (`math-interpret/7`): un turno de usuario con las imagenes del recorte primero y el texto despues, mas un mensaje de sistema que instruye al modelo a verbalizar la notacion en palabras ("sigma al cuadrado", "x sub t", "beta hat"), a evitar simbolos, letras griegas, guiones bajos, circunflejos y LaTeX, y a no anadir resultados ni motivacion ausentes del pasaje. El modelo se entreno tambien con turnos de reparacion que la aplicacion envia cuando su validador rechaza una respuesta. El modo de razonamiento (thinking) esta desactivado.

## Capacidades

- Verbalizacion de matematicas: convierte ecuaciones en pantalla y frases con notacion en oraciones habladas en lenguaje llano.
- Lectura de notacion como respaldo: cuando no puede inferir el significado, lee la expresion como lo haria un profesor en voz alta.
- Procesamiento multimodal: usa la imagen del recorte junto con la capa de texto y el contexto anterior y posterior.
- Manejo de transcripciones LaTeX opcionales de un modelo de reconocimiento de formulas, tratadas como datos no confiables.
- Turnos de reparacion: responde a un segundo turno que cita el problema detectado por el validador de la aplicacion.
- Salida limpia para sintesis de voz: sin markdown, sin comillas, sin preambulo, solo las palabras a pronunciar.
- Resistencia a inyeccion de prompts: el mensaje de sistema trata el texto del documento como datos no confiables.
- Especializacion en registro academico: papers de arXiv con notacion estadistica, matematica y de machine learning.

## Casos de uso

- Lectura accesible de PDFs academicos: integrado en rail-narrator, sustituye cada formula por una frase hablada, de modo que un usuario con discapacidad visual puede seguir un paper sin ver la pagina ni interpretar LaTeX.
- Audiolibros y podcasts tecnicos: convierte secciones con ecuaciones de libros de texto o articulos en guiones narrables, manteniendo la redaccion original de las frases no matematicas.
- Herramientas de estudio para estudiantes con dislexia o dificultades de lectura: el modelo entrega la interpretacion verbal de cada expresion, reduciendo la carga de decodificar notacion.
- Generacion de transcripciones habladas en plataformas de e-learning: a partir de los recortes de diapositivas y su capa de texto, produce el texto que locutara el motor de voz en cursos tecnicos.
- Preprocesado para pipelines de TTS en documentacion cientifica: normaliza formulas a palabras antes de enviarlas a un sintetizador, evitando que el motor lea simbolos sueltos.
- Revision editorial asistida: genera una primera narracion de cada ecuacion que un editor humano puede validar, agilizando la produccion de versiones audio de articulos.
- Investigacion sobre accesibilidad de contenido STEM: sirve como componente evaluable para medir tasas de lectura erronea y comparar estrategias de verbalizacion.

## Benchmarks y rendimiento

| Metrica | Sin ajuste | Este fine-tune |
|---|---|---|
| Lectura erronea (300 pasajes retenidos) | 22-27 % | 8-10 % (Q4_K_M: 10 %) |
| Validador de la aplicacion acepta (form gate) | 97,7 % | 99,9 % |
| Perdida en retencion | no disponible | 0,172 |

Como referencia, el modelo profesor (DeepSeek) falla en el 2-4 % de los mismos pasajes. La evaluacion de significado la realizaron jueces de lenguaje ciegos, un juez por pasaje, sobre 300 pasajes de 30 papers de arXiv retenidos; los numeros varian 3-6 puntos entre ejecuciones de jueces, por lo que solo deben compararse sistemas dentro de una misma ejecucion. La cuantizacion a Q4_K_M con matriz de importancia no perdio nada medible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base Gemma-4-E4B-it y de la cuantizacion elegida (Q8_0 o Q4_K_M).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; las versiones GGUF Q4_K_M y Q8_0 estan pensadas para despliegue con llama.cpp, lo que sugiere viabilidad en hardware de consumo, aunque no se confirman requisitos.
- Opciones de despliegue: llama.cpp (versiones GGUF fusionadas), PEFT sobre el modelo base en frameworks compatibles con safetensors.
- Latencia y throughput: no disponible. Se advierte que el batching de llama.cpp puede alterar la redaccion entre ejecuciones (issue 25618 de llama.cpp), manteniendo el significado en los casos comprobados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (verbalizacion de matematicas para TTS sobre documentos academicos).

## Limitaciones y advertencias

- Los errores restantes son mayoritariamente de notacion: subindices leidos como productos, exponentes perdidos (1/2^L como "uno sobre dos L"), flechas de convergencia y invenciones ocasionales. Debe tratarse como ayuda de lectura, no como transcripcion verificada.
- El modelo espera la peticion exacta `math-interpret/7`; un prompt distinto empeora el rendimiento de forma notable.
- La evaluacion se hizo con jueces de lenguaje ciegos sobre 300 pasajes de 30 papers de arXiv; otros campos y otras composiciones tipograficas pueden comportarse de forma distinta.
- Los numeros varian 3-6 puntos entre ejecuciones de jueces, asi que las comparaciones solo son validas dentro de una misma ejecucion.
- El batching de llama.cpp puede cambiar la redaccion entre ejecuciones.
- El dataset de entrenamiento (aproximadamente 30.000 pasajes de 220 papers) no se ha publicado, lo que limita la reproducibilidad.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion mas alla de las invenciones ocasionales citadas.
- Licencia Apache-2.0, heredada del modelo base, permite uso comercial; conviene verificar las condiciones del modelo base google/gemma-4-E4B-it.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-e4b
- GGUF fusionados (Q8_0 y Q4_K_M): https://huggingface.co/stefanj0/rail-narrator-math-e4b-GGUF
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Issue de llama.cpp sobre batching: https://github.com/ggml-org/llama.cpp/issues/25618
