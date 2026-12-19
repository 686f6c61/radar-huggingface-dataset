# scannenai-fixtures/scan-fixtures

## Resumen

`scannenai-fixtures/scan-fixtures` no es un modelo de IA, sino un repositorio de ficheros de prueba creado por el proyecto scannenAI, un escáner de seguridad para repositorios de modelos. La model card del autor indica explicitamente que "no hay ningun modelo real aqui" y que los ficheros estan disenados para que las herramientas de analisis de seguridad tengan material que detectar.

El repositorio incluye ficheros que contienen un pickle que invoca `os.getpid` al cargarse, de forma deliberada, para comprobar que los escaneres son capaces de identificar codigo potencialmente peligroso en artefactos de modelos. El tamano del repo es de 0.0 GB y no se ha publicado informacion sobre arquitectura, parametros, contexto ni capacidades.

Su relevancia es unicamente como fixture de pruebas para validacion de pipelines de seguridad en el ecosistema Hugging Face, no como modelo utilizable en produccion ni en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y pickle (ficheros de prueba) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene ningun modelo entrenado ni arquitectura de red neuronal. Segun la model card, se trata de un conjunto de ficheros de test automatizados para scannenAI, un escaner de seguridad de repositorios de modelos. Algunos ficheros incluyen un pickle que llama a `os.getpid` al cargarse, con el proposito explicito de que los escaneres detecten esa llamada; el autor aclara que no hace nada mas.

No hay datos de entrenamiento, tokens procesados, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas que reportar.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- Su unica funcion es servir como fixture de pruebas para escaneres de seguridad que analizan repositorios de modelos (deteccion de pickles con llamadas a funciones del sistema, verificacion de formatos safetensors, etc.).

## Casos de uso

- Pruebas de regresion de escaneres de seguridad: el repositorio se usa para verificar que un escaner detecta correctamente un pickle con una llamada a `os.getpid` embebida, garantizando que la heuristica de deteccion de codigo ejecutable en artefactos de modelos funciona.
- Validacion de pipelines CI/CD de seguridad: integrar este repo como caso de prueba en un pipeline que analiza repositorios de Hugging Face antes de su despliegue, comprobando que el escaner marca el repositorio como sospechoso.
- Desarrollo de reglas de deteccion: servir de muestra etiquetada para calibrar falsos positivos y falsos negativos en reglas que inspeccionan pickles dentro de ficheros de modelos.
- Formacion de equipos de seguridad: usar el repositorio como ejemplo didactico de como se ve un artefacto de modelo manipulado con codigo ejecutable.
- Benchmarking de herramientas de analisis: comparar el comportamiento de distintas herramientas (por ejemplo, `picklescan` o escaneres propietarios) frente a un caso conocido con una llamada a `os.getpid`.
- Verificacion de cumplimiento en auditorias: demostrar en una auditoria interna que el pipeline de escaneo detecta pickles con llamadas a funciones del sistema en repositorios de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene ningun modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay modelo que ejecutar.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama, TGI no son relevantes).
- Latencia y throughput: no aplica.

El unico requisito practico es un entorno capaz de cargar pickles de forma controlada (por ejemplo, en un sandbox) si se quiere reproducir la llamada a `os.getpid` que menciona la model card.

## Comparativa con modelos similares

No disponible. No existe una categoria de "modelos" comparable: se trata de un repositorio de fixtures de prueba, no de un modelo de IA. Como referencia cualitativa, su proposito se solapa con conjuntos de pruebas de escaneres como los que acompanan a `picklescan` o `modelscan`, pero no se dispone de datos comparativos en la informacion proporcionada.

| Aspecto | scan-fixtures | Modelo de IA tipico |
|---|---|---|
| Proposito | Fixture de pruebas de seguridad | Inferencia de tareas |
| Parametros | no disponible | variable |
| Contexto | no disponible | variable |
| Licencia | MIT | variable |
| Disponibilidad | publico en HF | variable |

## Limitaciones y advertencias

- No es un modelo real: no debe usarse para inferencia, generacion ni ninguna tarea de IA.
- Contiene pickles con una llamada a `os.getpid` disenada para ser detectada; cargar esos ficheros fuera de un entorno controlado no es recomendable, aunque el autor afirma que la llamada no hace nada mas.
- La model card advierte explicitamente de que el contenido es material de prueba para escaneres, no un modelo funcional.
- Licencia MIT: permite uso comercial y modificacion, pero el contenido no tiene valor como modelo.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no aplica.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scannenai-fixtures/scan-fixtures
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
