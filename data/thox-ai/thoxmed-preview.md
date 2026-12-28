# Thox-ai/ThoxMed-Preview

## Resumen

ThoxMed-Preview es una ficha de modelo publicada por Thox-ai el 24 de diciembre de 2026 como vista previa de ingenieria (*engineering preview*) de ThoxMed, un asistente de literatura medica e investigacion integrado en el entorno de escritorio ThoxOS para los perfiles ThoxMD y ThoxPhD. El modelo se construye como un ajuste fino (LoRA, segun la referencia al paper arXiv:2106.09685) sobre el modelo base google/medgemma-2-E4B-it, de Google, con arquitectura multimodal de tipo Gemma y un tamano de aproximadamente 4.000 millones de parametros segun la nomenclatura E4B del base.

La relevancia principal de esta publicacion NO reside en la disponibilidad de pesos, sino en el informe de resultados experimentales. La pagina no ofrece endpoint de inferencia, pesos descargables ni modelo en placa: el repositorio ocupa 0,0 GB y el tag `no-weights` confirma que es una publicacion de documentacion. Lo que si se publica es una comparacion medida entre el modelo base y tres adaptadores (v1 y v2 en BF16) sobre conjuntos de preguntas de metodos de investigacion y medicina, con resultados modestos y conclusiones explicitas del propio autor sobre la falta de mejora clara frente al base.

El mensaje tecnico de la ficha es un caso de estudio sobre evaluacion honesta de adaptadores LoRA en dominio clinico: el adaptador v2 iguala al base en el conjunto nuevo (14/16) y mejora en el conjunto original (19/23 frente a 18/23), pero el autor advierte que la mejora de valor en tareas no familiares queda sin resolver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Gemma (modelo base MedGemma 2 E4B; el base es multimodal segun el identificador) |
| Parametros totales | ~4.000 millones (inferido de la nomenclatura "E4B" del base; no publicado de forma explicita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las pruebas publicadas se realizaron en BF16; la libreria litert-lm sugiere despliegue cuantizado, pero no se documentan formatos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Other: Health AI Developer Foundations (HAI-DEF) de Google |
| Formato de pesos | No disponible: no se publican pesos ni adaptador descargable (tag `no-weights`) |

## Arquitectura y entrenamiento

El adaptador se entreno sobre google/medgemma-2-E4B-it mediante ajuste fino con la tecnica descrita en arXiv:2106.09685 (LoRA). La v1 utilizo 548 dialogos sinteticos y 757 respuestas supervisadas. La v2, mas pequena, se entreno con 130 conversaciones sinteticas que contienen 138 respuestas supervisadas (incluidas ocho de seguimiento), construidas a partir de 60 ejemplos originales y 70 nuevos. Los ejemplos solicitan explicaciones, comparaciones, identificacion de evidencia ausente y motivos para rechazar una peticion. El autor declara que ningun registro de paciente entro en el entrenamiento.

La evaluacion se realizo con decodificacion codiciosa (*greedy decoding*) y un maximo de 192 tokens nuevos, con lotes de hasta seis preguntas en GPU. Se congelaron 16 preguntas escritas por separado, sobre diseno de estudios, vocabulario medico, evidencia y limites de investigacion. Los resultados se miden por coincidencia de palabras clave, y el autor advierte explicitamente de que una coincidencia de palabras clave no determina la exactitud medica. La v2 mostro un cambio de comportamiento relevante: un revisor automatico detecto referencias alucinadas (no aportadas en la pregunta) en 7 de las 16 respuestas brutas de v2 BF16, un problema que el base con instrucciones revisadas tambien presenta. El lanzador de escritorio ahora pide explicaciones generales sin citas y valida las referencias entre corchetes antes de mostrarlas.

## Capacidades

- Generacion de texto en ingles orientada a literatura medica y metodologia de investigacion.
- Comparacion de metodologias entre estudios (por ejemplo, cribado independiente frente a cribado solo por titulos).
- Identificacion de evidencia ausente en un fragmento y emision de rechazos justificados.
- Respuestas con etiquetas de fuente cuando el host proporciona extractos etiquetados (A, B).
- Modo de chat con preguntas editables y seguimiento (ocho respuestas de seguimiento en el conjunto de entrenamiento v2).
- Mecanismo del host para retener respuestas cuando una afirmacion no esta respaldada por la cita.
- Entrada multimodal y soporte de tool calling: no documentados en esta publicacion (el adaptador es solo de texto y la evaluacion se realizo en modo texto).

## Casos de uso

- Comparacion metodologica entre estudios: dado un identificador de estudio y extractos publicados, el modelo redacta una comparacion con etiqueta de fuente junto a cada afirmacion, y el revisor verifica contra los extractos en la misma conversacion. Adecuado porque el diseno del host obliga a que cada afirmacion tenga respaldo local.
- Revision de diseno de estudio: el investigador formula preguntas sobre diseno, ventana de observacion y denominadores; el modelo responde y el host retiene las respuestas sin soporte en el fragmento. Util para cribar antes de leer el articulo completo.
- Explicacion de vocabulario medico para perfiles no clinicos (ThoxPhD): el modelo explica conceptos de metodos y medicina a nivel general, sin citas, con validacion de referencias antes de mostrar.
- Triage de preguntas de investigacion: el modelo indica cuando falta evidencia o cuando la peticion debe rechazarse, lo que permite al revisor reformular la pregunta en lugar de obtener una respuesta inventada.
- Formulacion previa de preguntas: el host expande un articulo seleccionado en una pregunta editable que el revisor puede ajustar antes de enviar, lo que reduce el riesgo de respuestas a preguntas mal planteadas.
- Asistencia offline en escritorio medico: al ser un adaptador de aproximadamente 4.000 millones de parametros sobre un base compacto, es viable ejecutarlo en estaciones de trabajo modestas o en servidores x86-64 privados (el propio autor ejecuto las pruebas en un servidor x86-64 privado) sin salida a la nube.
- Estudio de evaluacion de adaptadores: para investigadores que quieran reproducir la metodologia de evaluacion (conjuntos congelados, coincidencia de palabras clave, revision humana de referencias) sobre modelos medicos de tamano similar.

## Benchmarks y rendimiento

Todos los datos proceden de las pruebas del autor (coincidencia de palabras clave; conjunto original de 23 preguntas y conjunto nuevo de 16 preguntas).

| Build | Instrucciones | Metodos (15) | Medicina (8) | Original (23) | Nuevo (16) |
|---|---|---|---|---|---|
| Base BF16 | Originales | 10 | 6 | 16 | 13 |
| ThoxMed v1 BF16 | Originales | 4 | 6 | 10 | 6 |
| Base BF16 | Revisadas | 10 | 8 | 18 | 14 |
| ThoxMed v1 BF16 | Revisadas | 5 | 6 | 11 | 7 |
| ThoxMed v2 BF16 | Revisadas | 12 | 7 | 19 | 14 |

Conclusiones que el propio autor destaca:

- v2 frente a base con las mismas instrucciones revisadas: +2 en metodos y -1 en medicina; empate en el conjunto nuevo (14/16). El valor del adaptador en tareas no familiares queda sin resolver.
- En 7 de las 16 respuestas brutas de v2 BF16 se detectaron referencias no aportadas por la pregunta, igual que en el base con instrucciones revisadas.
- El adaptador v1 degradaba el rendimiento respecto al base en todas las configuraciones (por ejemplo, 4/15 frente a 10/15 en metodos con instrucciones originales).
- Los resultados dependen del batching: lotes distintos produjeron respuestas distintas con totales iguales.
- Ningun clinico reviso los resultados. Las pruebas de CPU para v2 estaban pendientes en el momento de publicar.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Para un base de ~4.000 millones de parametros, las estimaciones habituales son de ~8 GB en BF16, ~4-5 GB en 8 bits y ~2,5-3 GB en 4 bits; son estimaciones generales del tamano, no datos del autor.
- GPU recomendadas: no disponibles. Las pruebas BF16 del autor se ejecutaron en GPU con lotes de hasta seis preguntas; la identidad de la GPU no se especifica.
- Cabe en GPU de consumo: probable con cuantizacion de 8 o 4 bits en GPUs de 8 GB o mas, pero no verificado en la documentacion.
- Opciones de despliegue: la libreria declarada es LiteRT-LM (`litert-lm`), orientada a inferencia local en dispositivos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y en cualquier caso no existen pesos para desplegar.
- Latencia y throughput: no disponibles. Se ejecuto en un servidor x86-64 privado, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMed-Preview (adaptador sobre MedGemma 2 E4B) | ~4B (base) | No disponible | v2 BF16 / revisadas: 19/23 y 14/16 | HAI-DEF (base) | No: pesos privados (`no-weights`) |
| google/medgemma-2-E4B-it (base) | ~4B | No disponible | Base BF16 / revisadas: 18/23 y 14/16 | HAI-DEF | Si, en Hugging Face |
| google/medgemma-2-E4B-it + instrucciones revisadas (sin adaptador) | ~4B | No disponible | 18/23 y 14/16 | HAI-DEF | Si |

No se dispone de datos para comparar con otros modelos medicos de tamano similar (por ejemplo, familias tipo MedGemma o adaptadores medicos sobre modelos de 3-8B) en esta informacion.

## Limitaciones y advertencias

- No se publican pesos: no es posible inferir con este modelo ni descargarlo. La ficha da cifras que provienen de conjuntos muy pequenos (23 y 16 preguntas) medidos por coincidencia de palabras clave.
- Las instrucciones revisadas del base sin adaptador igualan a v2 en el conjunto nuevo (14/16) y superan a v2 en medicina. No hay evidencia de que el adaptador aporte valor en tareas no familiares.
- Alucinacion de referencias documentada: 7 de 16 respuestas brutas de v2 BF16 incluyeron referencias no aportadas en la pregunta; el base con instrucciones revisadas presenta el mismo problema.
- El modelo no siguio instrucciones embebidas en el texto fuente en una prueba concreta y fallo una conversion de tiempo; un rechazo valido y una respuesta que repetia una instruccion embebida se confundieron con la metrica de palabras clave.
- La v1 del adaptador degradaba el rendimiento del base de forma consistente; conviene tomarla como leccion, no como version recomendada.
- Sesgos conocidos no documentados. No hay revision clinica de los resultados.
- Idioma: solo ingles; no se documentan capacidades multilingues.
- Licencia: el modelo base es Health AI Developer Foundations (HAI-DEF) de Google, con terminos propios. El uso comercial y clinico esta sujeto a esos terminos y no se ha evaluado en la publicacion. El adaptador y el modelo son privados.
- No hay endpoint de inferencia; las sesiones grabadas muestran la aplicacion ThoxOS en un servidor x86-64 privado y ninguna ejecucion en el dispositivo del visitante.
- Las pruebas de CPU para la version v2 estaban pendientes en el momento de la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMed-Preview
- Pagina del modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Anuncio de publicacion (RELEASE.md): presente en el repositorio del modelo
- Research desk: https://www.thox.ai/thoxmd#experience
- ThoxMD (explorar dos fuentes): https://www.thox.ai/thoxmd#thoxmed
- ThoxMD generico: https://www.thox.ai/thoxmd
- Video de recorrido de escritorio (35 s): https://huggingface.co/Thox-ai/ThoxMed-Preview/resolve/main/assets/thoxmed.mp4
- Subtitulos del video: assets/thoxmed.vtt
- Resultados v1: assets/results.csv
- Comparacion y conteos por seccion v2: assets/v2-bf16.csv
- Limites de uso: NOTICE.md
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Publicacion de ejemplo (PIONEER 6): https://doi.org/10.1056/NEJMoa1901118
