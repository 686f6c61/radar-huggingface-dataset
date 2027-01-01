# obuntu-os/obuntu-actor-lite-GGUF

## Resumen

OSMund Actor Lite (publicado bajo el identificador `obuntu-os/obuntu-actor-lite-GGUF`) es un modelo de tipo "actor" para automatizacion de escritorio que opera un entorno Linux mediante identificadores semanticos de arbol de accesibilidad AT-SPI2 y CDP de navegador, devolviendo una unica accion JSON compacta por paso. Lo desarrolla el proyecto OSmund (anteriormente Obuntu, de ahi que los nombres de fichero conserven la denominacion antigua). No utiliza codificador de vision ni requiere GPU: trabaja exclusivamente sobre arboles de accesibilidad, lo que lo hace apto para portatiles y equipos con poca RAM.

Esta construido a partir de `Qwen/Qwen3-0.6B` podado para ingles, con unos 540 millones de parametros totales y un vocabulario de aproximadamente 97.000 tokens. Se distribuye en formato GGUF cuantizado, con un peso de referencia de 332 MiB en `Q4_K_M`, y declara 0 MB de VRAM en CPU. El interes actual radica en que propone una alternativa de bajo coste a los agentes de computer-use multimodales, sustituyendo la percepcion visual por la semantica de accesibilidad del sistema operativo.

El modelo forma parte de una publicacion de codigo y datos abiertos: el repositorio `osmund-os/obuntu-ai` contiene recetas y codigo, y el dataset `osmund-os/obuntu-intents-v1` recoge los datos sinteticos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de `Qwen/Qwen3-0.6B`, podado a ingles); detalles internos de capas y atencion no disponibles |
| Parametros totales | 540.147.712 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se menciona explicitamente `Q4_K_M` (332 MiB); no se detallan otros niveles |
| Idiomas soportados | ingles (`en`), vocabulario podado a ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del `Qwen/Qwen3-0.6B` de Qwen, con el vocabulario reducido y restringido a ingles (aproximadamente 97.000 tokens). Su tarea es emitir, por cada paso de interaccion, un unico JSON compacto que referencia elementos por identificador semantico del arbol de accesibilidad (`b1`, `e4`, `t2`, segun los ejemplos de la model card) o invoca acciones de configuracion del sistema operativo, en lugar de predecir coordenadas de pixel. No hay informacion disponible sobre numero de capas, tipos de atencion, longitud de contexto ni si se aplicaron tecnicas como decodificacion especulativa.

En cuanto a datos, la model card cita el dataset sintetico `osmund-os/obuntu-intents-v1` como fuente de entrenamiento, junto con las recetas del repositorio `osmund-os/obuntu-ai`. No se indican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El autor declara una evaluacion propia sobre 84 elementos publicos de arbol de accesibilidad con 100,0 % de acierto y 0 JSON no parseables, en ejecucion solo CPU y con 0 MB de VRAM.

## Capacidades

- Emision de una accion JSON compacta por paso sobre entornos de escritorio Linux.
- Operacion mediante identificadores semanticos de AT-SPI2 y CDP (navegador), con ejemplos `b1` (boton), `e4` (campo de entrada) y `t2` (texto).
- Ejecucion de acciones de configuracion del sistema operativo.
- Funcionamiento sin codificador de vision y sin GPU, en modo CPU-only.
- Conversacional en el sentido de que procesa instrucciones e historial de pasos, segun los tags del Hub (`conversational`).
- Idioma: ingles.
- No se documenta soporte de tool calling generico, razonamiento multi-paso autonomo, codigo, matematicas, vision ni audio; sus capacidades se limitan al dominio de actuacion sobre escritorio descrito.

## Casos de uso

- Automatizacion de pruebas de escritorio en CI: el modelo puede emitir acciones sobre controles identificados por AT-SPI2 para recorrer formularios o flujos de una aplicacion GTK/Qt sin necesidad de un entorno grafico acelerado ni GPU.
- Asistentes de accesibilidad para usuarios con movilidad reducida: al operar sobre el arbol de accesibilidad en lugar de coordenadas, mapea instrucciones en ingles a elementos semanticos (botones, campos, menus) en equipos modestos.
- Agentes de navegador sobre CDP en portatiles sin GPU: la integracion con el protocolo Chrome DevTools permite automatizar tareas de rellenado y navegacion en maquinas de 8 GB de RAM.
- Prototipado de agentes de computer-use en entornos de investigacion con restricciones de memoria: 332 MiB en `Q4_K_M` permite ejecutar el modelo junto con el stack AT-SPI2 en portatiles de gama baja.
- Orquestacion de configuracion del sistema: aplicar cambios de ajustes del sistema operativo mediante acciones declarativas generadas por el modelo, utiles en scripts de aprovisionamiento de escritorios Linux.
- Despliegue embebido en imagenes de escritorio o live USB: el tamano reducido y la ausencia de dependencias de GPU facilitan incluirlo como componente de un escritorio automatizado.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Elementos publicos de arbol de accesibilidad (`n=84`) | 100,0 % de acierto | Solo CPU, 0 MB VRAM |
| Salidas JSON no parseables | 0 | Solo CPU, 0 MB VRAM |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible, ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada: 0 MB; el modelo esta disenado para ejecucion en CPU.
- Tamano en disco: 332 MiB para la cuantizacion `Q4_K_M` (repositorio de 0,3 GB).
- GPU recomendadas: no aplica; no requiere GPU dedicada. Es ejecutable en CPU de portatiles de gama baja.
- Cabe en GPU consumer y en CPU: si, al ser CPU-only; tambien podria cargarse en cualquier iGPU o GPU con llama.cpp, aunque no es el caso de uso declarado.
- Opciones de despliegue: llama.cpp y, por extension del formato GGUF, servidores compatibles con GGUF; la model card solo cita llama.cpp y la etiqueta de compatibilidad con endpoints del Hub. No se mencionan vLLM, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles; el unico dato de eficiencia publicado es 0 MB de VRAM y 0 JSON no parseables en la evaluacion de 84 elementos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de computer-use en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de encuadre:

| Modelo | Base | Parametros | Contexto | Percepcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OSMund Actor Lite (GGUF) | Qwen3-0.6B podado a ingles | 540 M | no disponible | Arbol de accesibilidad (AT-SPI2/CDP) | Apache-2.0 | Hugging Face + repo `osmund-os/obuntu-ai` |
| Modelos de computer-use multimodales | no disponible | no disponible | no disponible | Visual (captura de pantalla) | no disponible | no disponible |

La diferencia estructural principal frente a los agentes de computer-use basados en vision es la ausencia de codificador visual y de requisito de GPU, a cambio de depender de que el entorno exponga un arbol de accesibilidad utilizable.

## Limitaciones y advertencias

- Idioma: solo ingles; las instrucciones en castellano u otros idiomas no estan cubiertas y el vocabulario esta podado a ingles.
- Ambito reducido: no es un modelo de proposito general; no se documentan capacidades de generacion libre, codigo, matematicas, vision ni tool calling fuera del dominio de actuacion sobre escritorio.
- Dependencia del arbol de accesibilidad: si la aplicacion objetivo no expone correctamente AT-SPI2 o CDP, el modelo no dispone de otra via de percepcion.
- Evaluacion muy pequena: el unico resultado publicado se basa en 84 elementos publicos de arbol de accesibilidad; no hay evaluacion en entornos reales extensos ni en tareas de varios pasos.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de error fuera del conjunto de 84 elementos; el modelo puede emitir identificadores de elementos inexistentes, por lo que conviene validar la accion antes de ejecutarla.
- Longitud de contexto no disponible: se desconoce cuantos pasos o cuanta historia de interaccion puede manejar.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; el modelo base `Qwen/Qwen3-0.6B` tambien es Apache-2.0.
- Nomenclatura: el proyecto cambio de nombre de Obuntu a OSmund; los identificadores de repositorio mantienen el nombre antiguo, lo que puede generar confusion al buscar actualizaciones.
- Adopcion muy baja en el momento de la consulta (199 descargas, 0 likes), sin evidencia externa independiente que respalde los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-actor-lite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/osmund-os/obuntu-intents-v1
- Repositorio de codigo y recetas: https://github.com/osmund-os/obuntu-ai
- Web del proyecto: https://osmund.uk
