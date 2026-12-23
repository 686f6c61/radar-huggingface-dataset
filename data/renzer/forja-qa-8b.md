# renzer/forja-qa-8b

## Resumen

forja-qa-8b es un modelo de vision-lenguaje (VLM) especializado en QA automatizado de aplicaciones web dentro de un navegador real. Lo publica el usuario renzer en Hugging Face como un fine-tune de mPLUG/GUI-Owl-1.5-8B-Instruct, un modelo de 8.000 millones de parametros construido sobre la arquitectura Qwen3-VL. Su tarea concreta es recibir una captura de pantalla junto con el paso de prueba en curso y devolver una unica linea de JSON con la siguiente accion (click, type, scroll, drag, wait, press) o un veredicto `pass`/`fail` razonado.

El problema que resuelve es doble. El modelo base es competente ejecutando interacciones sobre interfaces, pero casi nunca detecta defectos visuales (en las pruebas del autor solo detecto 1 de 149 defectos inyectados). forja-qa-8b conserva la capacidad de interaccion y anade deteccion de defectos de maquetacion y contenido (texto solapado o cortado, imagenes rotas, placeholders tipo `Lorem ipsum`, claves i18n sin traducir, valores `undefined`/`NaN`, caracteres corruptos) sin generar falsos positivos en paginas limpias.

Es relevante ahora porque propone un formato de salida estrictamente estructurado y un protocolo de prompt reproducible, lo que facilita integrarlo en pipelines de QA end-to-end con un runner que controle el navegador. Se distribuye en safetensors bf16 (~17 GB) y en GGUF Q8_0 (~8,7 GB) con su proyector de vision para llama.cpp, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (fine-tune de mPLUG/GUI-Owl-1.5-8B-Instruct), con adaptadores LoRA segun las etiquetas del repo |
| Parametros totales | 8B (según la model card; el recuento del Hub no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors) y GGUF Q8_0, con proyector de vision para llama.cpp |
| Idiomas soportados | Ingles y portugues (idiomas de los pasos de prueba); las etiquetas del Hub listan en y pt, aunque las tags incluyen tambien ar |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

Otros datos del repositorio: pipeline `image-text-to-text`, libreria `transformers`, tamano del repo 27,4 GB, entrada de una captura de pantalla (probada a 1280x800) mas texto, y salida de una linea de JSON.

## Arquitectura y entrenamiento

El modelo parte de GUI-Owl-1.5-8B-Instruct, que emplea la arquitectura Qwen3-VL, y se ajusta mediante fine-tuning (las etiquetas del repo mencionan LoRA) para una tarea de salida estructurada: dado un screenshot y el texto del paso de prueba, emitir exactamente una linea de JSON con las claves `thought` y `action`, mas los campos propios de cada accion (`point`, `text`, `key`, `dy`, `from`, `to`, `secs`). Las coordenadas se expresan como enteros en una escala 0-1000 relativa a la imagen.

El prompt de sistema entrenado es fijo y define el rol de tester de QA, la lista de acciones permitidas y la regla de responder `pass` solo cuando todo el paso queda demostrado en pantalla. En cada turno el usuario envia la captura, el registro de acciones ya ejecutadas en el paso y unos "hechos medidos" en texto libre (errores de consola o de red, o la cadena `no console or network error`). No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card incluye una referencia a arXiv (2602.16855) en las etiquetas del Hub, pero no se describe su contenido en la informacion disponible.

## Capacidades

- Revision visual de paginas sin interaccion: texto solapado o cortado, imagenes rotas o ausentes, imagenes deformadas, elementos inclinados o fuera de sitio, botones vacios, tipografias desproporcionadas, texto de relleno (`Lorem ipsum`), plantillas sin renderizar (`{{ title }}`), claves i18n sin traducir (`home.hero.title`), valores `undefined`/`NaN`, caracteres corruptos (`Ã©`) y texto en el idioma equivocado.
- Ejecucion de pasos funcionales: abrir menus, rellenar formularios, alternar ajustes, seleccionar asientos, comparar ofertas con comisiones y operar tablas de administracion.
- Acciones soportadas en la salida JSON: `click`, `type` (sustituye el contenido del campo), `press` (teclas como Enter), `scroll` (desplazamiento vertical con `dy`), `drag` (arrastrar entre dos puntos, util para sliders, reordenacion y lienzos), `wait` (1-10 segundos), `pass` y `fail` con justificacion textual.
- Veredicto razonado: cuando responde `fail`, indica que se esperaba y que muestra la pantalla; cuando responde `pass`, cita los textos que demuestran que el paso completo funciono.
- Integracion con agentes de navegador: el modelo decide paso a paso y se reinyecta el historial de acciones en cada turno, lo que permite flujos multi-paso.
- Multilingue en los pasos de prueba: ingles y portugues.
- No se documentan capacidades de tool calling generico, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Revision visual automatizada en CI/CD: tras desplegar una build en staging, un runner captura las paginas clave a 1280x800 y envia al modelo el paso "sin hacer clic, confirma que la pantalla no tiene defectos visuales". El JSON de salida (`pass`/`fail` con motivo) se convierte en un gate del pipeline; en las pruebas del autor, el modelo detecto 103 de 149 defectos inyectados en 209 paginas reales.
- Pruebas de regresion visual entre versiones: comparar capturas de la misma pagina antes y despues de un cambio y usar el modelo para describir el defecto concreto (texto cortado, imagen deformada, elemento desplazado), aprovechando que la salida `fail` incluye la justificacion en texto libre.
- Deteccion de errores de internacionalizacion: el modelo reconoce claves i18n sin traducir (`home.hero.title`), texto en el idioma equivocado y caracteres corruptos (`Ã©`), lo que permite validar locales en aplicaciones con ingles y portugues sin escribir aserciones especificas por cadena.
- Pruebas funcionales end-to-end con navegador: el runner envia el paso, el modelo devuelve `click`, `type` o `scroll` con coordenadas 0-1000, el runner ejecuta la accion, adjunta la nueva captura y el registro de acciones, y repite hasta obtener `pass` o `fail`. En el examen largo del autor (383 pasos puntuados) acerto 270 frente a 188 del modelo base.
- Validacion de formularios y ajustes: alternar switches, elegir opciones y rellenar campos, con verificacion de que el estado resultante es el esperado; en la familia "settings" paso de 18/49 (base) a 34/51.
- Comparacion de ofertas con precios y comisiones: el modelo lee tablas y tarifas de producto y comprueba totales; es la familia donde el modelo base ya rendia mejor (60/107) y el fine-tune mejora a 68/109.
- Revision de paginas limpias sin falsos positivos: el modelo pasa 56 de 60 paginas limpias en el examen de paginas reales, lo que permite usarlo como verificador de "todo correcto" en lugar de solo como detector de fallos.
- Seleccion de asientos y flujos con canvas o sliders: la accion `drag` con puntos de origen y destino permite manipular controles que no responden a clic simple.

## Benchmarks y rendimiento

Todos los examenes del autor usan casos no vistos en entrenamiento (sitios y paginas separados).

Paginas web reales, captura unica (209 paginas de 25 sitios publicos: 149 con un defecto inyectado y 60 limpias):

| Modelo | Defectos detectados | Paginas limpias aprobadas | Correctas |
|---|---:|---:|---:|
| GUI-Owl-1.5-8B-Instruct (base) | 1 / 149 | 58 / 60 | 59 / 209 |
| forja-qa-8b | 103 / 149 | 56 / 60 | 159 / 209 |

Precision cuando responde `fail`: 96% (103 de 107).

Examen visual (122 paginas):

| Modelo | Defectos detectados | Paginas limpias aprobadas |
|---|---:|---:|
| GUI-Owl-1.5-8B-Instruct (base) | 4 / 68 | 42 / 54 |
| forja-qa-8b | 51 / 68 | 48 / 54 |

Ejecuciones completas de navegador (multi-paso, el modelo conduce el navegador):

| Examen | Base | forja-qa-8b |
|---|---:|---:|
| 44 casos en sitios publicos + 34 casos de laboratorio (125 pasos) | 86 / 125 | 98 / 125 |
| Examen largo: 233 casos (383 pasos puntuados) | 188 / 386 | 270 / 383 |

Examen largo desglosado por familia:

| Familia | Base | forja-qa-8b |
|---|---:|---:|
| Defectos visuales | 30 / 71 | 65 / 71 |
| Defectos de maquetacion | 11 / 25 | 23 / 25 |
| Paginas completas | 16 / 52 | 30 / 52 |
| Ajustes (switches, opciones) | 18 / 49 | 34 / 51 |
| Ofertas con precios y comisiones | 60 / 107 | 68 / 109 |
| Reserva de asientos | 18 / 33 | 19 / 33 |
| Sitios demo (tiendas, bancos) | 10 / 16 | 11 / 16 |

Cambios globales en el examen largo: defectos no detectados de 94 a 33, acciones repetidas inutiles de 23 a 9, y falsas alarmas o acciones incorrectas de 13 a 25.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica ~17 GB en bf16 (safetensors) y ~8,7 GB en GGUF Q8_0. No se han publicado cifras de cuantizaciones menores (Q4, Q5) ni de consumo de VRAM en tiempo de ejecucion con vision.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, bf16 requiere GPU de 24 GB o mas (por ejemplo, una RTX 4090 o una A5000) para caber con margen; Q8_0 puede caber en GPU de 12-16 GB, sin datos publicados que lo confirmen.
- Cabe en GPU de consumo: si, en Q8_0 sobre GPU de gama alta de consumo, segun el tamano de pesos; no hay mediciones publicadas.
- Opciones de despliegue: `transformers` (pipeline `image-text-to-text`) y llama.cpp con el GGUF Q8_0 y su proyector de vision. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen de paginas reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forja-qa-8b | 8B | no disponible | 159 / 209 correctas; 103/149 defectos detectados | MIT | safetensors y GGUF en Hugging Face |
| GUI-Owl-1.5-8B-Instruct (modelo base) | 8B | no disponible | 59 / 209 correctas; 1/149 defectos detectados | no disponible en la informacion | Hugging Face (mPLUG) |
| Qwen3-VL (familia base de la arquitectura) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otros agentes de GUI o VLMs comparables. En el examen largo de navegador, la mejora sobre el modelo base es de 270 frente a 188 pasos acertados de 383.

## Limitaciones y advertencias

- Falsas alarmas y acciones incorrectas: es la principal debilidad conocida. En el examen largo pasaron de 13 a 25, es decir, el modelo tiende a marcar defectos donde no los hay o a elegir una accion equivocada.
- Familias con poca mejora: reserva de asientos (19/33 frente a 18/33), sitios demo (11/16 frente a 10/16) y ofertas con comisiones (68/109 frente a 60/107) apenas mejoran respecto al base.
- Alcance de idioma: los pasos de prueba estan entrenados en ingles y portugues; no hay evidencia de rendimiento en castellano ni en otros idiomas, pese a que las etiquetas del Hub incluyan `ar`.
- Protocolo de prompt rigido: el modelo fue entrenado con un prompt de sistema exacto y un formato de usuario concreto; desviarse de ese formato puede degradar la salida. Las coordenadas se esperan en escala 0-1000 y la salida debe ser una sola linea de JSON.
- Dependencia del runner: el modelo no navega por si mismo; necesita un runner que ejecute las acciones, capture pantallas y aporte los "hechos medidos" (errores de consola y de red). Sin esa informacion, su capacidad de diagnostico se reduce.
- Riesgo de alucinacion en la justificacion: el campo `text` de `pass`/`fail` es texto libre generado por el modelo; conviene validarlo contra el DOM o el estado real antes de usarlo como evidencia automatica.
- Restricciones de licencia: MIT, igual que el modelo base, por lo que permite uso comercial con atribucion; no obstante, la licencia del modelo base no aparece detallada en la informacion proporcionada y conviene verificarla en su repositorio.
- Datos sin verificar: el recuento de parametros del Hub no esta verificado y la model card no detalla contexto, datos de entrenamiento ni cuantizaciones distintas de Q8_0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renzer/forja-qa-8b
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-8B-Instruct
- Referencia arXiv citada en las etiquetas del Hub: 2602.16855 (no se incluye URL en la informacion disponible)
- Recursos del repositorio citados en la model card: `assets/demo.gif`, `assets/demo.mp4`, `assets/results.png` (rutas relativas dentro de https://huggingface.co/renzer/forja-qa-8b)
