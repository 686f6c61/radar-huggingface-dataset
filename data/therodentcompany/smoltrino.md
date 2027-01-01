# therodentcompany/smoltrino

## Resumen

smoltrino es una version comprimida mediante poda (pruning) de Neutrino-2, un modelo de lenguaje de arquitectura mixture-of-experts desarrollado por Fermion Research. El modelo lo publica therodentcompany, un equipo independiente que no esta afiliado ni respaldado por Fermion Research, y se distribuye bajo la licencia Fermion Community License 1.1. El objetivo es reducir el espacio en disco y la memoria necesaria para inferencia manteniendo un rendimiento cercano al modelo original.

El modelo parte de los pesos de Neutrino-2 (4,80 GB) y los reduce a 3,77 GB mediante la eliminacion del 34,4 % de las unidades de expertos (685 de 3.072 expertos eliminados por completo) y del 15,5 % de las unidades internas de los expertos supervivientes. No hay reentrenamiento: los pesos que se conservan son identicos bit a bit a los originales. El resultado son 18,65B parametros con 17,67B activos, con una densidad de inteligencia reportada de 21,6 puntos por GB frente a los 17,3 de Neutrino-2.

La relevancia practica de smoltrino es que solo funciona con el motor de inferencia propio del autor, smolcore, y no es compatible con llama.cpp, transformers ni el motor de Fermion. Sus benchmarks, ejecutados en subconjuntos fijos propios, muestran una media del 81,6 % frente al 82,8 % de Neutrino-2, con una perdida estadisticamente significativa en MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (derivada de Neutrino-2, podada) |
| Parametros totales | 18,65B |
| Parametros activos | 17,67B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario ncut3) |
| Idiomas soportados | no disponible (se evaluo MGSM en 11 idiomas) |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | ncut3 (propietario) + smolcore_side.pt (rotaciones y niveles numericos) |

## Arquitectura y entrenamiento

smoltrino hereda la arquitectura mixture-of-experts de Neutrino-2, que a su vez deriva de Inkling-2-Mini de Thinking Machines Lab (licencia Apache 2.0). La intervencion sobre el modelo consiste en una poda estructurada: se eliminan 685 de los 3.072 expertos completos (34,4 %) y se recorta el 15,5 % de las unidades dentro de los expertos que sobreviven. Segun el autor, no se realizo ningun proceso de reentrenamiento ni ajuste fino posterior a la poda; los pesos restantes son exactamente los de Neutrino-2.

El modelo requiere el fichero auxiliar `smolcore_side.pt`, que contiene rotaciones y niveles numericos extraidos de Neutrino-2 con software de Fermion y que smolcore necesita para decodificar los pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de fases de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones tecnicas de atencion o decodificacion especulativa mas alla del propio formato comprimido y del motor smolcore.

## Capacidades

- Generacion de texto en modo conversacional, con soporte de contexto largo segun los datos de memoria reportados (4,72 GB de pico escribiendo chats cortos en smolcore 0.4.0).
- Razonamiento de multiples pasos, incluido un modo de pensamiento que el autor evalua con hasta 30.000 tokens de "thinking".
- Generacion y evaluacion de codigo: 89,0 % en HumanEval+ (100 preguntas) y 92,0 % en el modelo original.
- Matematicas: 95,0 % en MATH-500 (100 preguntas), 94,6 % con 500 preguntas, y 95,9 % en GSM8K.
- Tool calling y function calling: 93,5 % en BFCL (200 preguntas), 343 aciertos de 400 en una prueba ampliada de llamadas a herramientas.
- Comprension lectora multi-parrafo: 68,45 % en MuSiQue (2.000 preguntas), con capacidad de rechazar respuestas no presentes en el texto.
- Multilingue: evaluado en MGSM con 11 idiomas, con un 89,3 %.
- Seguimiento de instrucciones: 91,5 % en IFEval (541 preguntas).
- Compatible con clientes OpenAI a traves del servidor local que expone smolcore en el puerto 8000.

## Casos de uso

- Asistentes locales en equipos de desarrollo: smoltrino se ejecuta en una GPU de consumo con unos 6 GB de memoria libre (estimacion del autor) y alcanza 139,4 tokens por segundo sostenidos en una RTX 5070, lo que permite desplegar un asistente conversacional en estacion de trabajo sin servidor dedicado.
- Automatizacion de llamadas a herramientas: con un 93,5 % en BFCL (200 preguntas) y 343/400 en la prueba ampliada, el modelo es adecuado para pipelines de agentes que invocan APIs, aunque con una perdida de 17 aciertos frente a Neutrino-2 en la prueba grande.
- Analisis de documentos con preguntas y respuestas: el resultado de 68,45 % en MuSiQue (2.000 preguntas) indica que puede responder preguntas que requieren sintetizar varios parrafos y rechazar preguntas sin respuesta en el texto, util en revision documental interna.
- Generacion de codigo asistida en entornos con memoria limitada: con 89,0 % en HumanEval+ puede integrarse en editores o scripts de generacion de codigo donde 4,72 GB de pico de memoria es un requisito duro.
- Prototipado de investigacion sobre poda y compresion: al conservar los pesos originales bit a bit y documentar las cifras de eliminacion de expertos, sirve como referencia reproducible para estudios de pruning en arquitecturas MoE.
- Evaluacion de motores de inferencia: el fichero solo se abre con smolcore, por lo que es un caso de prueba para medir el rendimiento de ese motor (2.019 tokens de prompt en 0,63 s con smolcore 0.5.0).
- Tareas de matematicas y razonamiento en idiomas distintos del ingles: con 89,3 % en MGSM en 11 idiomas puede emplearse en tutoria o resolucion de problemas escolares multilingues, siempre que no se exija el maximo de precision (Neutrino-2 obtiene 90,0 %).

## Benchmarks y rendimiento

Resultados publicados por el autor en subconjuntos fijos propios, ejecutados en el motor de Fermion (0.3.24) sobre el fichero original con las partes eliminadas desactivadas. No son comparables con puntuaciones publicadas de los benchmarks estandar.

| Benchmark | Preguntas | smoltrino (3,77 GB) | Neutrino-2 (4,80 GB) |
|---|---|---|---|
| MMLU-Pro | 300 | 79,3 | 78,7 |
| Global-MMLU | 240 | 75,8 | 75,4 |
| IFEval | 150 | 93,3 | 92,7 |
| TriviaQA | 150 | 45,3 | 46,0 |
| MATH-500 | 100 | 95,0 | 98,0 |
| HumanEval+ | 100 | 89,0 | 92,0 |
| BFCL | 200 | 93,5 | 96,5 |
| Media | — | 81,6 | 82,8 |
| Puntos por GB | — | 21,6 | 17,3 |

Pruebas ampliadas (30 de diciembre, hasta 30.000 tokens de pensamiento):

| Benchmark | Preguntas | smoltrino | Neutrino-2 |
|---|---|---|---|
| MMLU-Pro | 1.500 | 75,5 | 78,5 |
| MATH-500 | 500 | 94,6 | 95,8 |
| IFEval | 541 | 91,5 | 90,8 |
| MGSM (11 idiomas) | 2.750 | 89,3 | 90,0 |
| GSM8K | 1.319 | 95,9 | 95,9 |
| GPQA-Diamond (dos ordenes) | 396 | 66,7 | 67,7 |
| MuSiQue (lectura) | 2.000 | 68,45 | 68,40 |
| Conjunto agregado de pruebas pequenas | 1.685 | 1.387 aciertos | 1.412 aciertos |

La diferencia en MMLU-Pro con 1.500 preguntas se reporta como significativa (108 respuestas perdidas y 63 ganadas, p = 0,0007). En el agregado de 1.685 preguntas la diferencia es de 1,5 puntos (p = 0,046, conteo no planificado de antemano).

Rendimiento en smolcore 0.4.0 sobre una RTX 5070: 139,4 tokens por segundo sostenidos (145,1 en pasos individuales) frente a 138,8 de Neutrino-2 (142,5 en pasos individuales). Memoria pico en chats cortos: 4,72 GB frente a 5,77 GB. Con smolcore 0.5.0 el procesado de 2.019 tokens de prompt baja a 0,63 s (antes 0,98 s) y la generacion a temperatura 0,6 es un 25 % mas rapida.

## Requisitos de hardware

- VRAM estimada: unos 6 GB de memoria libre en la GPU, segun la estimacion del propio autor para ejecutar smolcore.
- Memoria en ejecucion: 4,72 GB de pico escribiendo chats cortos (smolcore 0.4.0, RTX 5070).
- GPU probadas: RTX 5070 y RTX 3080. No hay datos para A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: si, con al menos 6 GB de memoria libre.
- Sistema operativo: Linux obligatorio; Python 3.11 o superior.
- Despliegue: exclusivamente smolcore (propietario). llama.cpp, transformers y el motor de Fermion no pueden abrir el formato ncut3. smolcore expone un servidor compatible con clientes OpenAI en el puerto 8000.
- Throughput: 139,4 tokens por segundo sostenidos en RTX 5070; sin datos de latencia por peticion en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Media en benchmarks del autor | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| smoltrino | 18,65B (17,67B activos) | 3,77 GB | no disponible | 81,6 % (subconjuntos propios) | Fermion Community 1.1 | solo smolcore |
| Neutrino-2 | no disponible | 4,80 GB | no disponible | 82,8 % (subconjuntos propios) | Fermion Community 1.1 | motor de Fermion |
| smoltrino-reader | no disponible | 2,60 GB | no disponible | 67,95 % en MuSiQue; 2 % en MATH | no disponible | solo lectura de texto |

No se dispone de datos de modelos comparables de terceros evaluados con los mismos subconjuntos, por lo que la comparativa se limita a la familia del propio autor.

## Limitaciones y advertencias

- Dependencia total de smolcore: los pesos en formato ncut3 no se pueden cargar en transformers, llama.cpp ni en el motor de Fermion; sin el motor propietario el modelo es inutilizable.
- Perdida medible en MMLU-Pro: 3 puntos con 1.500 preguntas (p = 0,0007), la unica diferencia claramente significativa reportada.
- Degradacion en tool calling: 343/400 frente a 360/400 en la prueba ampliada de llamadas a herramientas.
- Resultados no comparables con los publicados: los benchmarks emplean subconjuntos fijos propios y el autor lo advierte de forma explicita.
- Riesgo de fuga de evaluacion: parte de las preguntas de MATH e IFEval se usaron para comparar recortes previos, y los textos empleados para decidir la poda contienen 108 preguntas adicionales de MMLU-Pro, dos de ellas muy cercanas a preguntas de test.
- Licencia restrictiva: la Fermion Community License 1.1 es gratuita para uso personal, investigacion y educativo, y para organizaciones con menos de 1 millon de dolares de ingresos y financiacion combinados; el uso comercial requiere registro previo con Fermion. Existe la capa Apache 2.0 de Inkling-2-Mini en el NOTICE.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; las cifras de TriviaQA (45,3 %) apuntan a un conocimiento factual moderado.
- Idiomas: la model card no declara una lista oficial de idiomas; solo hay evidencia de evaluacion en 11 idiomas via MGSM.
- Longitud de contexto no documentada: no se publica el limite de ventana, solo el pico de memoria en chats cortos.
- Proyecto con cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.
- El autor declara que smoltrino es trabajo independiente y no cuenta con el respaldo de Fermion Research.

## Enlaces

- Hugging Face: https://huggingface.co/therodentcompany/smoltrino
- Explicacion completa del autor: https://therodentcompany.org/smoltrino/
- Motor de inferencia smolcore: https://github.com/therodentcompany/smolcore
- Variante de lectura: https://huggingface.co/therodentcompany/smoltrino-reader
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia Fermion Community 1.1: LICENSE.md en el repositorio
- Licencia Apache 2.0 de Inkling-2-Mini: LICENSE-APACHE-2.0.txt en el repositorio
- NOTICE del repositorio: NOTICE
