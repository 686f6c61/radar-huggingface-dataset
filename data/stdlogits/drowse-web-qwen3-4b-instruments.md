# stdlogits/drowse-web-qwen3-4b-instruments

## Resumen

`stdlogits/drowse-web-qwen3-4b-instruments` es un paquete de artefactos complementarios, no un checkpoint de modelo en el sentido habitual. Se trata de los "packs" opcionales que la aplicacion web drowse.ai carga junto a su paquete base `stdlogits/drowse-web-qwen3-4b`, orientados a interpretabilidad de modelos: lentes R y S (matrices ajustadas sobre las activaciones del modelo) y unidades (lecturas y contrastes por capa de neuronas y cabezas de atencion).

El modelo subyacente es Qwen3 4B, de arquitectura transformer, sobre el que se han ajustado estas matrices usando el corpus FineWeb-Edu (`sample-10BT`, revision `87f09149`). Los artefactos estan pensados para ejecutarse en navegador mediante WebGPU y se instalan a traves del catalogo de drowse.ai, que fija cada descarga a una revision inmutable y verifica el SHA-256 de cada fichero.

Su relevancia es acotada pero concreta: permite inspeccionar y analizar internamente un modelo de 4B en el navegador, algo poco comun en herramientas de interpretabilidad, que habitualmente requieren entornos Python y acceso directo a los tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (artefactos de interpretabilidad sobre Qwen3 4B; no es un checkpoint de Transformers) |
| Parametros totales | No disponible (heredado del modelo base Qwen3 4B; el repo ocupa 4,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefactos precalculados; no se distribuyen pesos cuantizables) |
| Idiomas soportados | No disponibles |
| Licencia | mixed-artifact-licenses (por componente; ver LICENSES.md) |
| Formato de pesos | safetensors (matrices ajustadas y estadisticas; artefactos de navegador) |

## Arquitectura y entrenamiento

El paquete contiene dos tipos de artefactos. Por un lado, las lentes R y S: ajustes propios de drowse sobre las activaciones del modelo. La lente R se interpreta como "lo que un vector dispone al modelo a decir" y la lente S como "que tokens de entrada parece que el modelo ha leido". Por otro, las unidades: lecturas y contrastes por capa de las neuronas y cabezas de atencion del modelo, enlazadas a esas lentes y a las estadisticas neutrales del paquete base.

Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`). Cada pack incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto con el corpus exacto y su hash. Los paquetes almacenan matrices ajustadas y estadisticas, no texto del corpus. No hay informacion sobre datos de preentrenamiento, RLHF o DPO del modelo subyacente Qwen3 4B en la informacion proporcionada.

## Capacidades

- Interpretabilidad de activaciones: lectura de direcciones vectoriales (lente R) y de dependencias de tokens de entrada (lente S).
- Analisis de neuronas y cabezas de atencion por capa mediante lecturas y contrastes.
- Ejecucion en navegador con WebGPU a traves de drowse.ai.
- Verificacion de integridad: instalacion fijada a revisiones inmutables con comprobacion SHA-256 por fichero.
- No es un modelo generativo: no produce texto, no soporta tool calling ni capacidades multilingues propias.
- No se documentan modos thinking, vision ni audio.

## Casos de uso

- Investigacion de mecanismos interpretables en el navegador: inspeccionar que direcciones de activacion sesgan la salida del modelo y que tokens de entrada parece haber leido, sin montar un entorno Python.
- Docencia y demostraciones de interpretabilidad: mostrar en una aplicacion web como se leen neuronas y cabezas de atencion de un modelo de 4B durante una clase o tutorial.
- Auditoria y depuracion de comportamiento: localizar capas o unidades concretas asociadas a respuestas indeseadas usando las lecturas por capa y los contrastes.
- Analisis reproducible: el manifiesto registra el corpus de ajuste y su hash, lo que permite reproducir o auditar el origen de las matrices.
- Integracion en el catalogo de drowse.ai: cargar las lentes y unidades como extension opcional del paquete base para usuarios que ya ejecutan el modelo en WebGPU.
- Comparacion de intervenciones: aplicar contrastes sobre neuronas y cabezas para estudiar cambios en la disposicion del modelo a emitir ciertos tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,4 GB en disco; no hay datos de VRAM de inferencia porque no se trata de un checkpoint ejecutable en frameworks habituales.
- Al ser artefactos para WebGPU, el cliente debe ser un navegador compatible con WebGPU; no se especifican GPU concretas recomendadas.
- No se indica compatibilidad con A100, H100 ni GPU de consumo especificas.
- Opciones de despliegue: drowse.ai (catalogo de la aplicacion). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | drowse-web-qwen3-4b-instruments | drowse-web-qwen3-4b (paquete base) | Qwen3 4B (checkpoint original) |
|---|---|---|---|
| Tipo | Artefactos de interpretabilidad (lentes y unidades) | Paquete base de drowse | Modelo generativo en pesos |
| Requiere ejecucion en navegador | Si (WebGPU) | Si (WebGPU) | No necesariamente |
| Proposito | Inspeccionar activaciones, neuronas y cabezas | Base sobre la que se cargan las lentes | Generacion de texto y razonamiento |
| Licencia | mixed-artifact-licenses | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Tamano | 4,4 GB (repo) | No disponible | No disponible |

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con libraries estandar de inferencia ni usarse para generar texto directamente.
- Licencia por componente (`mixed-artifact-licenses`): es obligatorio revisar `LICENSES.md` antes de usar comercialmente cualquier artefacto.
- Las lentes se ajustaron sobre un corner de datos concreto (FineWeb-Edu `sample-10BT`); su validez fuera de ese dominio no esta documentada.
- No se publican datos sobre sesgos del modelo base ni sobre riesgo de alucinacion de las interpretaciones derivadas.
- La instalacion debe hacerse via drowse.ai; no se documentan metodos alternativos ni compatibilidad con otros visores.
- No hay informacion sobre idiomas ni sobre el comportamiento de las lentes en idiomas distintos del corpus de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-4b-instruments
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-qwen3-4b-instruments/blob/main/LICENSES.md
- Paquete base: https://huggingface.co/stdlogits/drowse-web-qwen3-4b
- Aplicacion: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Corpus de ajuste: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
