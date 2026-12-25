# obuntu-os/obuntu-actor-pointer

## Resumen

Obuntu Actor Pointer (`obuntu-os/obuntu-actor-pointer`) es una red neuronal ligera desarrollada por obuntu-os para la seleccion de objetivos en arboles de accesibilidad dentro de entornos de escritorio. Forma parte de la familia de modelos orientados a "computer use": en lugar de generar texto, el modelo recibe la representacion de un arbol de accesibilidad y devuelve el elemento objetivo sobre el que debe actuar un agente de escritorio.

El modelo se ha entrenado desde cero (from-scratch) y se distribuye como un unico fichero ONNX cuantizado a INT8 de 17,2 MB, disenado para ejecutarse exclusivamente en CPU sin requerir VRAM. Segun la model card, alcanza un 100,0 % de precision top-1 y top-3 sobre un conjunto publico de 84 elementos de arboles de accesibilidad, con una latencia p50 de 35,1 ms y p95 de 98,3 ms en CPU.

Su relevancia radica en que cubre una pieza concreta de los agentes de escritorio (la seleccion de elementos de interfaz) con un coste computacional minimo y licencia MIT, lo que lo hace desplegable en equipos sin GPU. No obstante, la informacion publica disponible es muy escasa: no se detallan arquitectura interna, numero de parametros ni composicion del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para seleccion de punteros sobre arboles de accesibilidad) |
| Parametros totales | no disponible (el fichero INT8 ONNX pesa 17,2 MB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

La model card indica que el modelo se ha entrenado "100 % from scratch", pero no especifica la arquitectura interna (tipo de red, numero de capas, dimensiones de las representaciones ni mecanismo de atencion o pooling). Por la naturaleza de la tarea (seleccion de un elemento dentro de un arbol de accesibilidad), se trata de un modelo de puntuacion de candidatos, aunque el documento no confirma detalles de su diseno.

Tampoco se detallan el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica referencia al entrenamiento es el repositorio de codigo `obuntu-os/obuntu-ai` en GitHub. La cuantizacion a INT8 y la exportacion a ONNX son las innovaciones tecnicas explicitamente documentadas, orientadas a reducir el tamano a 17,2 MB y permitir inferencia solo en CPU.

## Capacidades

- Seleccion de objetivos en arboles de accesibilidad de escritorio: el modelo identifica el elemento de interfaz sobre el que debe actuar un agente.
- Ejecucion exclusiva en CPU: no requiere GPU ni VRAM (0 MB VRAM segun la model card).
- Inferencia de baja latencia: 35,1 ms p50 y 98,3 ms p95 en CPU.
- Soporte de cuantizacion INT8 en formato ONNX.
- Capacidad multilingue: no disponible; solo se declara ingles.
- Tool calling, function calling y razonamiento multi-paso: no disponibles; el modelo no es un modelo de lenguaje generativo.
- Vision, audio y modo de razonamiento (etiquetas think): no disponibles.

## Casos de uso

- Automatizacion de escritorio en equipos sin GPU: un agente de computer use puede invocar el modelo para elegir el boton, campo o enlace correcto del arbol de accesibilidad antes de ejecutar un clic, con 35,1 ms p50 de latencia en CPU.
- Agentes RPA en entornos corporativos restringidos: al no requerir VRAM ni acelerador, el modelo puede desplegarse en portatiles y escritorios virtuales donde no se permite instalar drivers de GPU.
- Asistentes de accesibilidad: el modelo puede ayudar a localizar controles de interfaz para usuarios con movilidad reducida, seleccionando el elemento objetivo a partir del arbol de accesibilidad expuesto por el sistema operativo.
- Testing automatizado de interfaces: en pipelines de QA, el modelo puede resolver que elemento de la UI corresponde a una instruccion de prueba, reduciendo la fragilidad de los selectores basados en coordenadas.
- Navegacion asistida en aplicaciones de escritorio: integrado en un agente, permite encadenar acciones sobre menus, dialogos y formularios eligiendo el elemento correcto en cada paso.
- Prototipado rapido de agentes de computer use: el reducido tamano (17,2 MB) y la licencia MIT facilitan su inclusion en entornos de desarrollo y pruebas sin coste de infraestructura.
- Ejecucion en el borde (edge) o en contenedores ligeros: el modelo puede empaquetarse en imagenes pequenas y ejecutarse en CPU junto al resto del agente.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes:

| Benchmark | Metrica | Resultado |
|---|---|---|
| Elementos publicos de arboles de accesibilidad (n=84) | Precision top-1 | 100,0 % |
| Elementos publicos de arboles de accesibilidad (n=84) | Precision top-3 | 100,0 % |
| Inferencia en CPU | Latencia p50 | 35,1 ms |
| Inferencia en CPU | Latencia p95 | 98,3 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El tamano de la muestra (n=84) es reducido, por lo que la precision del 100 % debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: 0 MB (el modelo esta disenado para ejecutarse solo en CPU).
- GPU recomendadas: no aplica; no requiere GPU.
- Compatibilidad con GPU de consumo: no aplica, aunque podria ejecutarse en cualquier equipo con CPU moderna.
- Tamano en disco: 17,2 MB (fichero ONNX INT8).
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un modelo de lenguaje.
- Latencia estimada: 35,1 ms p50 y 98,3 ms p95 en CPU segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La categoria (redes de seleccion de elementos de interfaz para agentes de computer use) no cuenta con referencias en los datos disponibles, por lo que la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obuntu-actor-pointer | no disponible (17,2 MB INT8) | no disponible | 100,0 % top-1 en n=84; 35,1 ms p50 CPU | MIT | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede seleccionar un elemento incorrecto si el arbol de accesibilidad es ambiguo o incompleto.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; no se especifica la longitud maxima del arbol de accesibilidad que puede procesar.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: la evaluacion se basa en una muestra de 84 elementos, insuficiente para garantizar el rendimiento en interfaces reales diversas; no se documentan la arquitectura ni el proceso de entrenamiento, lo que dificulta la auditoria; el modelo depende de la calidad del arbol de accesibilidad expuesto por el sistema operativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline en Hugging Face, lo que sugiere un proyecto muy reciente o poco adoptado.
- No se proporciona informacion sobre el mantenimiento, versionado ni soporte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-actor-pointer
- Repositorio de codigo de entrenamiento: https://github.com/obuntu-os/obuntu-ai
