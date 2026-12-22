# saigokhale-masint/ar8f-html-css-js-v1

## Resumen

ar8f-html-css-js-v1 es un checkpoint de investigacion derivado del modelo base ar8f (`ar8f-sft-60b-step2170`), un modelo de arquitectura Mixture-of-Experts con exportacion ScalarXLM y objetivo de entrenamiento `next_token`. Lo desarrolla el usuario saigokhale-masint y esta especializado en tareas cortas de edicion web: un elemento HTML, una regla CSS o una funcion JavaScript, con respuestas verificadas en un entorno sandbox (headless Chrome). El repositorio ocupa 1,9 GB y se distribuye en formato safetensors acompanado de un `config.yaml`.

El modelo no es un modelo generalista: es un "one-token student" afinado para responder con una unica unidad de salida (una regla CSS, un elemento HTML, una funcion JS) a partir de una pagina de contexto y una pregunta. Su relevancia es experimental: demuestra mejoras sustanciales frente al modelo de etapa 1 en tareas web de un solo paso (HTML de 4 a 40 tareas resueltas sobre 100, CSS de 0 a 25, JS de 0 a 9), lo que lo convierte en una referencia para estudiar el afinado de modelos pequenos en dominios de codigo estructurado.

La licencia es `other` (no se especifica el texto completo en la model card) y los idiomas soportados no estan declarados. Su uso practico esta limitado a entornos de investigacion con ScalarXLM, ya que no carga en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (ScalarXLM, objetivo `next_token`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo se describe como "one-token student") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en CPU (usado en la evaluacion); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors + `config.yaml` (exportacion ScalarXLM) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts exportado en formato ScalarXLM, con objetivo de entrenamiento `next_token`. Se carga exclusivamente en ScalarXLM desde el commit 5494642 en adelante (comando `xlm all`), y no es compatible con `transformers`. La model card no detalla el numero de expertos, la dimension del modelo ni la longitud de contexto.

El entrenamiento parte del checkpoint base ar8f (`ar8f-sft-60b-step2170`) y utiliza 25.809 filas generadas por codigo (sin respuestas de profesor) mas filas de sft-v1 (un 20 % de los tokens), en una sola pasada de 761 pasos con learning rate 1e-4, schedule coseno y perdida calculada solo sobre los tokens del asistente. Los datos provienen de WebSight v0.1 (CC-BY-4.0) para HTML (4.000 ediciones cortas, 2.439 filas de elemento y 1.000 de pagina completa), CSS (4.961 de restaurar regla, 3.945 de cambiar propiedad y 2.485 de hojas completas) y JS (2.985 funciones con nombre de plantillas de widgets y 9 scripts de pagina); ademas se usan 3.985 commits de CommitPackFT JavaScript con licencias permisivas (827 de DOM y 3.158 generales). Cada fila de CSS y JS se verifico en headless Chrome, y se descartaron las filas cercanas a paginas del conjunto de test.

## Capacidades

- Edicion de un elemento HTML: corregir atributos, restaurar elementos, corregir etiquetas, anadir elementos y etiquetar campos.
- Edicion de una regla CSS: restaurar una regla o cambiar una propiedad concreta.
- Generacion de funciones JavaScript con nombre a partir de plantillas de widgets y scripts de pagina.
- Respuestas de un solo paso en formato de bloque (`html`, `css` o `js`) segun la regla indicada en el prompt.
- Verificacion en sandbox (headless Chrome) de las salidas de CSS y JS durante el entrenamiento.
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).

## Casos de uso

- Generacion de una regla CSS aislada para un componente: el modelo recibe la hoja de estilos y una pregunta puntual ("Reply with one CSS rule in a css block, and nothing else") y devuelve la regla, util para prototipado rapido de estilos en pipelines de diseno.
- Correccion de atributos HTML en plantillas: dado un fragmento de pagina y una instruccion de fix-attribute, el modelo restaura el elemento con el atributo correcto; adecuado como paso de saneado en generadores de HTML.
- Restauracion de una regla CSS eliminada: con la hoja completa como contexto, el modelo reconstruye la regla que falta, aplicable a tareas de reparacion de estilos en editores web.
- Generacion de funciones JavaScript de widget: el modelo escribe una funcion con nombre a partir de la plantilla del widget, util para completar librerias de componentes pequenos.
- Investigacion sobre afinado de modelos pequenos: el checkpoint sirve como referencia reproducible para estudiar el efecto del SFT sin respuestas de profesor en tareas web de un solo paso.
- Evaluacion automatizada de agentes de edicion web: el formato de prompt (pagina en bloque `html`, `Question:` y regla de respuesta) permite integrarlo en harnesses de evaluacion con verificacion en headless Chrome.
- Generacion de hojas de estilo completas: con el prompt adecuado puede producir un stylesheet completo, aunque la model card senala que el modelo tiende a devolver mas de una regla CSS en una respuesta.

## Benchmarks y rendimiento

Resultados sobre 300 tareas de test `web-tasks-v0.2` (`web2k`), 5 intentos por tarea, sin profesor, con int8 en CPU, temperatura 0,7, `XLM_LOOP_STOP=64:8` y 256 tokens por respuesta:

| Categoria | Resueltas, modelo etapa 1 | Resueltas, este modelo |
|---|---|---|
| HTML (100 tareas) | 4 | 40 |
| CSS (100 tareas) | 0 | 25 |
| JS (100 tareas) | 0 | 9 |

Sobre 2.000 tareas del split de entrenamiento de `web2k` (nunca vistas en entrenamiento), 5 intentos cada una: 532 resueltas en solitario (27 %), con HTML 289/667, CSS 158/667 y JS 85/666; 470 de las 532 se resolvieron al primer intento.

Perdida de validacion al final del entrenamiento: HTML corto 0,087 (desde 1,58), CSS 0,225, JS 0,365, HTML de pagina completa 0,895 y sft-v1 0,462.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,9 GB, por lo que en int8 el modelo cabe holgadamente en GPU de consumo, aunque no se publican cifras de VRAM.
- GPU recomendadas: no disponibles. La evaluacion publicada se realizo en CPU con cuantizacion int8.
- Cabe en GPU de consumo: si, segun el tamano del repositorio (1,9 GB) y el uso de int8, aunque no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente ScalarXLM (commit 5494642 o posterior, comando `xlm all`). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de comparacion documentado es el modelo de etapa 1 del mismo linaje (`ar8f-sft-60b-step2170`), frente al cual este checkpoint mejora de 4 a 40 tareas HTML resueltas, de 0 a 25 en CSS y de 0 a 9 en JS sobre 100 tareas por categoria.

## Limitaciones y advertencias

- Puntos debiles declarados: pestanas JS, comprobaciones de formularios y temporizadores; centrado en CSS y reglas `@media` para pantallas estrechas.
- Errores frecuentes: devolver mas de una regla CSS en una respuesta y generar JavaScript que busca elementos inexistentes en la pagina.
- Es un checkpoint de investigacion, no un modelo de produccion: solo 7 descargas y 0 likes en el momento de la consulta.
- Compatibilidad restringida: requiere ScalarXLM desde el commit 5494642; no carga en `transformers` ni en los motores de inferencia habituales.
- Licencia `other`: no se detalla el texto de la licencia, por lo que el uso comercial no esta claro y debe verificarse antes de cualquier despliegue.
- Idiomas no declarados; el entrenamiento se basa en datasets en ingles (WebSight y CommitPackFT).
- Riesgo de alucinacion en referencias a elementos DOM inexistentes, segun los errores observados en la model card.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/saigokhale-masint/ar8f-html-css-js-v1
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset CommitPackFT: https://huggingface.co/datasets/bigcode/commitpackft
- ScalarXLM (commit 5494642): no disponible como enlace directo en la informacion proporcionada
