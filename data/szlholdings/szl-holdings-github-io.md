# SZLHOLDINGS/szl-holdings.github.io

## Resumen

El repositorio `SZLHOLDINGS/szl-holdings.github.io` no es un modelo de inteligencia artificial, sino un puntero espejo (*mirror pointer*) al repositorio de GitHub `szl-holdings/szl-holdings.github.io`. Segun la propia model card, se trata de un stub de descubribilidad y alineacion creado dentro de una "SZL estate alignment pass C", y el autor indica explicitamente que no se han subido pesos ("No weights uploaded").

Por tanto, no existe ningun artefacto de modelo que evaluar: no hay arquitectura, no hay parametros, no hay tokenizador ni ficheros de pesos. El repositorio de Hugging Face funciona unicamente como marcador que redirige al repositorio fuente alojado en GitHub, que el autor declara como fuente de verdad.

Esta ficha se redacta por rigor documental, pero conviene advertir de entrada que la practica totalidad de los campos tecnicos figuran como "no disponible" porque el contenido publicado no describe ningun modelo. Cualquier evaluacion de capacidades, rendimiento o requisitos de hardware es, en este caso, imposible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE; no hay pesos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card indica "No weights uploaded") |

## Arquitectura y entrenamiento

No hay arquitectura que describir. El repositorio no contiene pesos, configuracion de modelo, tokenizador ni artefactos de entrenamiento. La model card lo define como un "discoverability/alignment stub", es decir, un contenedor vacio cuyo unico proposito es apuntar al repositorio de GitHub `szl-holdings/szl-holdings.github.io`, que el autor identifica como fuente de verdad.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. Todo ello debe considerarse no disponible.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay soporte declarado de tool calling ni function calling.
- No hay soporte declarado de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se documenta ninguna capacidad especial (modo thinking, vision, audio).

El unico "contenido" del repositorio es un puntero a un sitio web alojado en GitHub Pages, sin funcionalidad de modelo asociada.

## Casos de uso

- Verificacion de procedencia: un desarrollador puede consultar este repositorio para confirmar que el proyecto SZL mantiene su codigo fuente en GitHub y que el espacio de Hugging Face solo actua como espejo.
- Descubribilidad: sirve como marcador para que busquedas dentro de Hugging Face localicen el proyecto y redirijan al repositorio fuente.
- Auditoria de cadena de custodia: permite comprobar que no se han distribuido pesos a traves de Hugging Face, lo que simplifica el analisis de riesgos de licencia y de suministro.
- Documentacion de gobernanza: util como ejemplo de practica de "stub" para equipos que quieran replicar el patron de mantener la fuente de verdad en GitHub y un puntero en Hugging Face.
- Formacion interna: puede emplearse como caso de estudio sobre como no publicar un modelo (ausencia de licencia, idiomas, pipeline y pesos).
- Monitorizacion de repositorios: util para herramientas que rastrean la aparicion de nuevos repositorios bajo una organizacion y necesitan clasificarlos como no-modelo.

En ningun caso estos usos implican inferencia: no hay modelo que ejecutar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; ninguno de estos motores puede cargar el repositorio porque no contiene artefactos de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No procede una comparativa con modelos de lenguaje, ya que este repositorio no es un modelo. A modo de contexto, se compara con otros tipos de repositorio de Hugging Face:

| Repositorio | Tipo | Pesos | Licencia | Uso previsto |
|---|---|---|---|---|
| SZLHOLDINGS/szl-holdings.github.io | Puntero a GitHub (stub) | No | no disponible | Descubribilidad y alineacion |
| Modelo open source tipico (p. ej. familia Llama, Qwen, Mistral) | Modelo de lenguaje | Si (safetensors, GGUF) | Licencia especifica del autor | Inferencia, fine-tuning, despliegue |
| Repositorio de dataset | Datos | No (datos) | Variable | Entrenamiento y evaluacion |
| Space de demostracion | Aplicacion | Depende | Variable | Demo interactiva |

La comparacion relevante es que un modelo publicable requiere, como minimo, pesos, configuracion, tokenizador, licencia e idiomas declarados; este repositorio no cumple ninguno de esos requisitos.

## Limitaciones y advertencias

- No contiene pesos ni configuracion: es imposible ejecutar inferencia con el.
- La licencia no esta disponible, lo que impide determinar condiciones de uso comercial incluso del propio contenido del repositorio.
- No se declaran idiomas soportados ni pipeline, por lo que las herramientas automaticas de Hugging Face no pueden clasificarlo como modelo.
- El autor advierte de que la fuente de verdad es el repositorio de GitHub; cualquier divergencia entre ambos debe resolverse a favor de GitHub.
- Riesgo de confusion: un consumidor que busque un modelo por el nombre de la organizacion puede descargar el repositorio esperando artefactos que no existen.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no hay modelo subyacente.
- Para produccion: no utilizable como dependencia de IA; solo como referencia documental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-holdings.github.io
- Repositorio fuente en GitHub (segun la model card): https://github.com/szl-holdings/szl-holdings.github.io
- Sitio publicado en GitHub Pages (segun la model card): https://szl-holdings.github.io
