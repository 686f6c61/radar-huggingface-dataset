# StarpowerTechnology/SuperWVY-103B-Zero-1.6M

## Resumen

SuperWVY-103B-Zero-1.6M es un modelo de lenguaje pequeno publicado por StarpowerTechnology en el Hub de Hugging Face (27 de diciembre de 2026) cuyo propósito es conversar y generar escenas de three.js siguiendo el estilo WVY World Art. Su rasgo diferencial es que no ha sido entrenado con descenso de gradiente: sus pesos se calculan a partir de reglas escritas manualmente, tal como declara el autor. Es, por tanto, un constructor de escenas 3D determinista con forma de LM que corre en una pestaña de navegador.

El repositorio declara 4.451.388 parámetros de pesos totales según los metadatos del Hub y comprende 26.684 palabras y frases reconocibles, de las cuales 9.100 disparan acciones. La arquitectura se organiza en 8 capas (más la capa de entrada) con un total de 6.259 bloques almacenados repartidos en 26 vecindarios. Su interés práctico no es el rendimiento generalista, sino demostrar que un generador de escenas 3D controlado por lenguaje natural puede funcionar sin entrenamiento y con una huella mínima.

El modelo está orientado a un dominio muy cerrado: composición de escenas con personas, el coche WVY, 64 materiales y unas 100 categorías de objetos, lugares, cielo y clima. Todo el contenido está en inglés y el modelo solo reconoce palabras del vocabulario declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red con 8 capas de bloques almacenados y capa de entrada; diseño disperso ("sparse") con 6.259 bloques en 26 vecindarios |
| Parametros totales | 4.451.388 segun metadatos del Hub; 1.600.000 pesos vivos segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors; libreria pytorch |
| Vocabulario | 26.684 palabras y frases (9.100 con accion asociada) |
| Tag de entrenamiento | "not-trained" (pesos calculados por reglas) |
| Tamano del repositorio | 0,0 GB en el Hub |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card describe un sistema de 8 capas más una capa de entrada, cada una con una función explícita: la capa de entrada convierte palabras en representación semántica; la capa 0 marca posiciones importantes; la capa 1 resuelve posición y vínculo color/material con la palabra siguiente; la capa 2 actúa de memoria de líneas y fragmentos de código; las capas 3 y 4 asignan palabras a objetos; la capa 5 revisa el mensaje y la escena previa; las capas 6 y 7 reiteran esa revisión y fijan atribuciones de color y material; y la capa 8 emite los votos finales. No hay datos sobre tipo de atención, mecanismo de mezcla ni normalizaciones, por lo que no se puede clasificar como transformer estándar ni como MoE.

No se ha publicado información sobre tokens de entrenamiento, composición del dataset, RLHF o DPO; de hecho, el autor afirma explícitamente que el modelo no está entrenado y que "cada peso se calculó a partir de reglas escritas" basadas en el estilo WVY World Art. La innovación declarada es doble: la resolución determinista de vínculos entre adjetivos y sustantivos ("words stick to things") y la capacidad de mantener estado de conversación para responder preguntas como qué se acaba de generar o de qué material está hecho el coche. No se menciona decodificación especulativa, atención lineal ni compresión de contexto.

## Capacidades

- Generación de escenas three.js en lenguaje natural: la salida es código de escena 3D, no texto libre genérico.
- Conexión semántica de atributos: colores y materiales se asignan al objeto correcto dentro de una frase con varios objetos.
- Mezcla de elementos en una única escena: personas (de una hasta diez), el coche WVY, edificios, clima y objetos de WVY World Art.
- Control de cámara y fotografía: lente, apertura, contraste, número de luces, dirección de la luz, ángulo de cámara y estados de ánimo como "lonely".
- Memoria de conversación: responde preguntas sobre la escena generada en el turno anterior y admite modificaciones ("make the car chrome").
- Catálogo de objetos: unas 100 categorías entre edificios, árboles, flores y plantas, aves y objetos pequenos, con un máximo de tres por escena junto a personas y coche.
- Catálogo de materiales: 64 materiales (mármol negro, jade, cromo, damasco de acero, titanio caliente, opalo de fuego, lava, plasma, etc.) aplicables a personas, ropa, coche, edificios y suelo.
- Lugares, cielo y clima: nueve lugares (playa, desierto, luna, club, salón de mármol, estudio limpio, etc.) y múltiples condiciones de cielo y clima.
- Capacidades no soportadas: no hay tool calling, ni razonamiento multi-paso arbitrario, ni visión, ni audio, ni modo de pensamiento.

## Casos de uso

- Generación procedimental de escenas 3D en navegador: integrar el modelo en un editor web para que el usuario describa una escena y el sistema emita código three.js ejecutable, con la ventaja de que la inferencia cabe en la pestaña y no requiere GPU.
- Prototispado rápido de escenarios para produccion 3D: artistas y diseñadores pueden pedir variaciones de iluminación, materiales y cámara sin escribir código, usando el control explícito de lente, apertura y ángulo.
- Demostración de arte generativo para interfaces de museo o galerías: gracias al vocabulario cerrado y a la salida determinista, el resultado es reproducible y adecuado para instalaciones donde se exige estabilidad de las escenas.
- Testing de catálogos de materiales y objetos: el modelo permite generar combinaciones controladas de color y material sobre una misma pieza (por ejemplo, cambiar el coche WVY de cromo a opalo) para validar shaders o pipelines de render.
- Docencia sobre modelos sin entrenamiento: sirve como caso de estudio de un sistema "sin entrenamiento" donde los pesos se derivan de reglas escritas, útil para explicar el papel del entrenamiento frente a la programación explícita.
- Generación de assets de marca con estilo WVY: empresas que releasen el estilo WVY World Art pueden generar escenas consistentes (personas, coche, entorno) sin curacion manual de prompts largos.
- Base para agentes de escena muy acotados: la memoria conversacional permitiría encadenar comandos encadenados de tipo "añade un tori gate", "hazlo de jade" con un estado de escena explícito, si bien el alcance queda limitado al dominio declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,45 millones de pesos totales declarados, la huella de memoria resultaría inferior a 20 MB en fp32 y alrededor de 5 MB en fp16, aunque no se detalla el cómputo asociado a los bloques almacenados ni la estructura dispersa.
- GPU recomendadas: el modelo está pensado para ejecutarse en navegador (wvyworld.com), por lo que no requiere GPU dedicada. En caso de inferencia con PyTorch, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) sería sobrada, y también funcionaría en CPU.
- Cabe en GPU consumer: sí, con cualquier GPU con más de 1 GB de VRAM; incluso en dispositivos integrados.
- Opciones de despliegue: PyTorch nativo y la demo web del autor. No se ha anunciado soporte para vLLM, llama.cpp, Ollama ni TGI, ni hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. La model card indica que el modelo corre en una pestaña del navegador, pero no detalla cifras de tiempo de respuesta; el tamano real del repositorio es de 0,0 GB, lo que sugiere un artefacto muy ligero.
- Nota adicional: el tag "not-trained" y la naturaleza de reglas hacen que las métricas habituales de throughput de un LM estándar no apliquen de forma directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperWVY-103B-Zero-1.6M | 4,45 M (4.451.388) | No disponible | Generacion de escenas three.js sin entrenamiento (pesos por reglas) | No disponible | Hugging Face y wvyworld.com |
| SuperWVY-56B-Zero-1M | No disponible (predecesor, ~1 M segun el nombre) | No disponible | Igual enfoque, version anterior | No disponible | No confirmada en la informacion disponible |
| Modelos de generacion de codigo three.js de proposito general | No disponibles | No disponible | LLM generalistas | No disponible | No disponible |

No se dispone de otros modelos comparables en la informacion proporcionada; la mayoria de alternativas que generan three.js son LLM generalistas y no comparten la caracteristica de no estar entrenados. La comparativa cuantitativa entre el modelo y su predecesor SuperWVY-56B-Zero-1M no es posible con los datos disponibles.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no ha sido entrenado: los pesos se derivan de reglas manuales y existe riesgo de que combinaciones no previstas devuelven salidas incorrectas o vacias.
- El vocabulario real es de 9.100 entradas activas de 26.684 reconocidas: 17.584 palabras son reconocidas pero no están conectadas a nada, por lo que el estilo deseado con vocabulario común puede no dar respuesta.
- El dominio está limitado a escenas WVY World Art: personas, coche, 64 materiales, lugares, cielo, clima y unas 100 categorías de objetos; no es un generador de código ni un LM generalista.
- Solo inglés. No hay soporte multilingue y las descripciones en castellano no se interpretarán correctamente.
- Se limita a tres objetos pequeños por escena junto a personas y coche, lo que acota la complejidad de las composiciones.
- La licencia no está declarada en la informacion disponible; antes de su uso comercial debe solicitarse o verificarse al autor, dado que no aparece la licencia en el Hub ni en la model card revisada.
- No hay información publicada sobre bias, alucinación o seguridad en el uso; los comportamientos anómalos, como atribuir un material al objeto equivocado, son probables dada la naturaleza determinista por reglas.
- Las etiquetas think no están mencionadas en la model card ni constan implementadas, por lo que no se debe esperar razonamiento de tipo pensamiento.
- Las cifras de parametros no son consistentes (metadatos del Hub con 4.451.388 frente a la card con 1.600.000 pesos vivos), lo que complica estimar tamaño y amortizar recursos.
- No se dispone de GGUF ni de formatos de cuantizacion estándar; el despliegue queda limitado a PyTorch y a la demo web.
- La fecha de creación (27 de diciembre de 2026) y las 0 descargas/0 likes indican un modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/StarpowerTechnology/SuperWVY-103B-Zero-1.6M
- Demo en navegador: https://wvyworld.com
- Recursos visuales referenciados en la model card: word-map.webp, skills.webp y every-weight.webp dentro del repositorio (rutas relativas: https://huggingface.co/StarpowerTechnology/SuperWVY-103B-Zero-1.6M/tree/main)
- Predecesor mencionado (SuperWVY-56B-Zero-1M): no disponible URL especifica en la informacion proporcionada
- No se han encontrado papers, blogs ni repositorios adicionales en la busqueda web suministrada.
