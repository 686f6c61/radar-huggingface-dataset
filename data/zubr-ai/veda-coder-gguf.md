# Zubr-AI/Veda-Coder-GGUF

## Resumen

Veda-Coder-GGUF es la coleccion de builds cuantizados en formato GGUF del modelo Zubr-AI/Veda-Coder, un modelo autoregresivo de tipo GPT-2 con tokenizacion a nivel de byte (vocabulario de 256 entradas UTF-8) y 10.991.616 parametros, desarrollado por Zubr-AI. Su proposito es el autocompletado de codigo en HTML, CSS, JavaScript, TypeScript y tareas de CLI de macOS, con enfasis en ejecucion local inmediata sobre CPU y dispositivos de borde.

La relevancia de esta publicacion reside en su tamano: con 11 millones de parametros y builds que van de 7,35 MB (Q3_K_M) a 22,3 MB (F16), el modelo puede cargarse en memoria en cualquier maquina y ofrece latencia de milisegundos, algo inviable para modelos de autocompletado de mayor escala. El autor lo presenta como un lanzamiento experimental construido desde cero, orientado a sugerencias sintacticas rapidas mas que a razonamiento complejo.

Los builds se disenan para combinarse con Vocabulary-Constrained Token Generation (VCTG) y Hierarchical Semantic Groups, mecanismos que restringen el espacio de decodificacion para mantener estructura de codigo valida y evitar derivas de caracteres sueltos. La licencia es Apache-2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) con tokenizacion byte-level, vocabulario de 256 bytes UTF-8 |
| Parametros totales | 10.991.616 (aproximadamente 11 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | no disponible (el modelo opera sobre bytes UTF-8 y etiquetas de lenguaje: `<js>`, `<html>`, `<css>`, `<ts>`, `<sh>`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base Zubr-AI/Veda-Coder en el Hub) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2, un transformer decoder-only con atencion causal, adaptado a un tokenizador byte-level de 256 entradas, de modo que cada token corresponde a un byte UTF-8. Esta decision elimina el vocabulario de subpalabras y reduce la matriz de embeddings a 256 x d_model, lo que explica el reducido numero de parametros (10.991.616) y permite manejar cualquier secuencia de bytes sin tokens fuera de vocabulario.

El prompt esperado por el modelo tiene un formato concreto: un byte nulo inicial (`\x00`), seguido de una etiqueta de lenguaje (`<js>`, `<html>`, `<css>`, `<ts>` o `<sh>`) y el prefijo de codigo a completar. Sobre esa base, la decodificacion se combina con Vocabulary-Constrained Token Generation (VCTG) y Hierarchical Semantic Groups, que restringen los tokens candidatos en cada paso para preservar la validez sintactica y evitar caracteres espurios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Autocompletado de codigo en HTML, CSS, JavaScript y TypeScript, con etiquetas de lenguaje especificas para cada uno.
- Generacion de comandos y fragmentos para CLI de macOS mediante la etiqueta `<sh>`.
- Sugerencias sintacticas de corto alcance: cierre de bloques, continuacion de expresiones, nombres de propiedades y estructuras repetitivas.
- Decodificacion restringida por vocabulario (VCTG) con grupos semanticos jerarquicos para mantener estructura valida.
- Ejecucion en CPU y dispositivos de borde sin GPU, con pesos de 7,35 a 22,3 MB.
- Integracion con llama.cpp, Ollama y llama-cpp-python mediante ficheros GGUF estandar.
- No dispone de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido (etiquetas think).

## Casos de uso

- Autocompletado en editores ligeros: el modelo se invoca con el prefijo de codigo y devuelve continuaciones de hasta 48 tokens; su tamano permite cargarlo en el proceso del editor y responder en milisegundos sin salir de la maquina.
- Asistencia en snippets de front-end: con la etiqueta `<html>` o `<css>` se generan cierres de etiquetas, reglas de estilo y propiedades habituales, util como complemento de plantillas en herramientas de documentacion interna.
- Generacion de comandos de shell en macOS: usando `<sh>` y un prefijo como `git ` o `find `, el modelo completa la sintaxis de la orden; al ejecutarse en local no requiere enviar el contexto a servicios externos.
- Extension de VS Code o plugin de editor para entornos sin GPU: al pesar entre 7 y 22 MB y funcionar con llama.cpp, puede distribuirse dentro del propio plugin y ejecutarse en portatiles o en contenedores de CI sin acelerador.
- Prototipado de pipelines de code completion: sirve como linea base reproducible para medir latencia, throughput y tasa de aceptacion antes de migrar a modelos de mayor tamano, gracias a su licencia Apache-2.0 y a su huella minima.
- Filtrado y validacion sintactica en herramientas de formateo: combinado con VCTG, el modelo puede puntuar continuaciones candidatas y descartar las que rompen la estructura del bloque de codigo.
- Pruebas de investigacion sobre decodificacion restringida: su vocabulario de 256 bytes y sus 11 M de parametros lo convierten en un banco de pruebas barato para experimentar con VCTG y grupos semanticos jerarquicos en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU la huella de pesos es de 7,35 MB (Q3_K_M), 8,39 MB (Q4_K_M), 9,08 MB (Q5_K_M), 11,4 MB (Q6_K), 12,2 MB (Q8_0) y 22,3 MB (F16), mas la memoria de la cache KV segun la longitud de contexto, que no esta documentada.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion en CPU y dispositivos de borde.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, iGPU) y tambien en Raspberry Pi o telefonos, dado el tamano de pesos inferior a 25 MB.
- Opciones de despliegue: llama.cpp (`llama cli -hf Zubr-AI/Veda-Coder-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/Zubr-AI/Veda-Coder-GGUF:Q4_K_M`) y llama-cpp-python (`Llama.from_pretrained`). Los tags del repositorio incluyen `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; el autor indica ejecucion local instantanea en CPU, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veda-Coder-GGUF | 10.991.616 | no disponible | Autocompletado byte-level HTML/CSS/JS/TS/sh con VCTG | Apache-2.0 | GGUF en Hugging Face |
| Zubr-AI/Veda-Coder | 11 M | no disponible | Modelo base del que derivan estos GGUF | Apache-2.0 | Hugging Face (formato original) |
| Alternativas de autocompletado de codigo de ~10 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que es un lanzamiento experimental construido desde cero: ofrece sugerencias sintacticas rapidas pero puede fallar en logica compleja de varios pasos.
- El modelo opera unicamente sobre el formato de prompt documentado (byte nulo inicial mas etiqueta de lenguaje); usarlo sin ese prefijo puede degradar la calidad de las continuaciones.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre la composicion de los datos, por lo que no pueden evaluarse sesgos conocidos.
- La tokenizacion byte-level y el tamano reducido implican una ventana de contexto limitada en la practica; el valor exacto no esta documentado.
- El riesgo de alucinacion existe en forma de codigo sintacticamente plausible pero incorrecto, especialmente en APIs y funciones no presentes en los datos de entrenamiento.
- No se ha documentado soporte multilingue ni de idiomas distintos del codigo fuente; los tags de idioma del Hub figuran como no disponibles.
- La licencia Apache-2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias sobre la calidad del codigo generado.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento en produccion.
- No se recomienda su uso en tareas de razonamiento, generacion de aplicaciones completas ni agentes autonomos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zubr-AI/Veda-Coder-GGUF
- Modelo base: https://huggingface.co/Zubr-AI/Veda-Coder
