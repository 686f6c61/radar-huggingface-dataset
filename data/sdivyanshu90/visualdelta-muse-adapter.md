# sdivyanshu90/visualdelta-muse-adapter

## Resumen

VisualDelta es un adaptador LoRA de rango 16 entrenado sobre el modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models) para una tarea muy concreta: interpretar mapas de proceso dirigidos representados como diagramas de dos filas alineadas. El adaptador no genera texto libre, sino que clasifica el conector entre dos nodos vecinos como forward, reverse, bidirectional o missing, a partir de un recorte raster de la imagen rotado o reflejado al orden de lectura. El autor es sdivyanshu90 y el adaptador se publica con licencia Apache 2.0.

El adaptador se entrenó para la White Circle Halo Competition y resuelve un problema de vision-lenguaje muy acotado: dado un mapa de proceso dibujado, reconstruir el grafo dirigido subyacente y permitir que un verificador de pruebas (proof checker) valide rutas propuestas contra el grafo original. La innovacion no esta en el modelo base sino en el pipeline: el adaptador solo etiqueta conectores, el codigo construye el grafo, elimina la puerta obligatoria y busca una ruta, y el verificador comprueba cada paso.

El adaptador tiene un tamano de repositorio de 0,2 GB, lo que corresponde a los pesos LoRA en safetensors (no a los 30B del modelo base). Se entrenó con 768 ejemplos generados y 744 pasos de optimizacion en una sola GPU H200, con semilla 73. Es un experimento de investigacion reproducible, no un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Muse-Glimmer-30B |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base es de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre la torre de vision y la atencion del lenguaje del modelo base Muse-Glimmer-30B (commit 1297fd7d). El entrenamiento se realizo con la herramienta Halo 1.3.1, semilla 73, sobre 768 ejemplos generados del dataset sdivyanshu90/visualdelta-muse-cases, durante 744 pasos de optimizacion en una unica GPU H200. La entrada al modelo son unicamente la imagen (un recorte raster entre nodos vecinos, rotado o reflejado al orden de lectura) y el prompt; la clasificacion compara los cuatro posibles siguientes tokens correspondientes a las etiquetas forward, reverse, bidirectional y missing.

La innovacion tecnica es el pipeline completo: el adaptador etiqueta conectores, el codigo construye un grafo dirigido a partir de esas etiquetas, elimina la puerta obligatoria y busca una ruta; el verificador de pruebas contrasta cada paso de la ruta propuesta contra el grafo del dibujo original. Una respuesta negativa requiere un conjunto alcanzable cerrado. El modelo no incluye detector de nodos: los centros de nodo los proporciona el usuario sobre un mapa de dos filas alineadas.

## Capacidades

- Clasificacion de conectores en mapas de proceso dirigidos: forward, reverse, bidirectional o missing.
- Reconstruccion de grafos dirigidos a partir de etiquetas de conectores y centros de nodo proporcionados por el usuario.
- Busqueda de rutas sobre el grafo construido, con eliminacion de la puerta obligatoria.
- Verificacion de pruebas (proof checking) de rutas propuestas contra el grafo del dibujo original.
- Razonamiento visual acotado: interpretacion de recortes raster rotados o reflejados al orden de lectura.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documentan capacidades multilingues ni modo thinking.
- No dispone de detector de nodos ni de vision general fuera de la tarea de conectores.

## Casos de uso

- Validacion de diagramas de proceso en documentacion tecnica: el adaptador etiqueta los conectores de un mapa de dos filas y el codigo reconstruye el grafo para comprobar que la ruta documentada es alcanzable segun el dibujo.
- Verificacion de flujos en auditorias de procesos: dado un diagrama escaneado y los centros de nodo, se reconstruye el grafo dirigido y se comprueba que una ruta propuesta por un auditor es valida contra el dibujo original.
- Investigacion en vision-lenguaje para grafos: el adaptador sirve como componente de un pipeline reproducible (Halo 1.3.1) para experimentar con clasificacion de conectores en diagramas sinteticos.
- Generacion de datos de entrenamiento para tareas de grafos: el pipeline etiqueta conectores y construye grafos que pueden usarse como etiquetas para entrenar detectores de nodos o modelos de grafos.
- Pruebas de concepto en competiciones y benchmarks de razonamiento visual: el adaptador y su verificador permiten evaluar rutas con pruebas formales sobre diagramas de dos filas.
- Analisis de mapas de proceso en entornos controlados: cuando el diagrama cumple el formato de dos filas alineadas y el usuario aporta los centros de nodo, el adaptador clasifica conectores con un verificador que descarta respuestas sin prueba valida.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador VisualDelta |
|---|---|---|
| Respuestas con prueba valida (96 diagramas sinteticos retenidos) | 35 | 89 |
| Respuestas con prueba valida tras regla de banda en blanco | 36 | 94 |

Los resultados se midieron sobre 96 diagramas sinteticos retenidos. La prueba de banda en blanco permite descartar un enlace continuo antes de construir el grafo. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; requiere cargar el modelo base Muse-Glimmer-30B para inferencia.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; un modelo de 30B en precision completa requiere del orden de 60 GB, y en cuantizacion de 8 bits alrededor de 30 GB, aunque estos valores no estan confirmados para este modelo.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia se requiere una GPU con VRAM suficiente para el modelo base de 30B (A100 80 GB, H100, o consumer de gama alta con cuantizacion).
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para clasificacion de conectores en mapas de proceso dirigidos).

## Limitaciones y advertencias

- El modelo no incluye detector de nodos: el usuario debe proporcionar los centros de nodo sobre un mapa de dos filas alineadas.
- No ha sido evaluado en diagramas fotografiados ni en flowcharts de produccion; solo en diagramas sinteticos retenidos.
- El adaptador clasifica conectores, no genera texto libre ni rutas por si mismo; el pipeline de codigo y el verificador son necesarios.
- Riesgo de alucinacion en la clasificacion de conectores fuera del dominio sintetico entrenado.
- No se documentan sesgos conocidos ni cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Muse-Glimmer-30B puede tener sus propias restricciones que deben verificarse.
- Es un experimento de investigacion para una competicion, no un componente listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/visualdelta-muse-adapter
- Demo interactiva: https://huggingface.co/spaces/sdivyanshu90/visualdelta-muse-halo
- Codigo: https://github.com/sdivyanshu90/halo/tree/visualdelta-muse/projects/posttraining
- Dataset: https://huggingface.co/datasets/sdivyanshu90/visualdelta-muse-cases
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Version anterior del adaptador: https://huggingface.co/sdivyanshu90/visualdelta-muse-adapter/tree/535dad268dc8262e75bc08405e9448483aec7a35
