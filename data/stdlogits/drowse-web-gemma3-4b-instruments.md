# stdlogits/drowse-web-gemma3-4b-instruments

## Resumen

`stdlogits/drowse-web-gemma3-4b-instruments` es un repositorio de artefactos auxiliares ("packs") para drowse.ai, un entorno de interpretabilidad mecanicista que se ejecuta en el navegador sobre WebGPU. No es un checkpoint de un modelo de lenguaje: contiene matrices y estadisticas ajustadas sobre las activaciones de Gemma 3 4B, junto con una version reempaquetada del autoencoder disperso Gemma Scope 2 de Google DeepMind para su carga desde el navegador.

El repositorio agrupa cuatro tipos de pack: las lentes R y S (ajustes propios de drowse que mapean vectores de activacion a disposiciones a generar y a tokens de entrada "leidos"), un pack de unidades con lecturas y contrastes de capas para neuronas y cabezas de atencion, y las features de Gemma Scope (SAE de 16k features del residual stream tras la capa 17). Todo ello esta destinado a inspeccionar el comportamiento interno de Gemma 3 4B desde una aplicacion web, no a servir el modelo como endpoint de generacion.

Es relevante porque demuestra un patron de distribucion de artefactos de interpretabilidad empaquetados para ejecucion en cliente (WebGPU) con verificacion de integridad mediante SHA-256 y revisiones inmutables. El autor indica que estos packs se han movido al repositorio `stdlogits/drowse-web-gemma3-4b`, bajo `packs/`, y que este repositorio se mantiene por compatibilidad con copias antiguas de drowse.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: packs de interpretabilidad (matrices de lentes, estadisticas de capas, SAE) sobre Gemma 3 4B; Gemma 3 es un transformer con atencion local/global alternada (dato del modelo base, no detallado en la model card) |
| Parametros totales | No disponible para este repositorio (son artefactos derivados); el modelo base es Gemma 3 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los packs no son pesos en formato de cuantizacion de inferencia) |
| Idiomas soportados | No disponibles en la model card del repositorio |
| Licencia | `other` / `mixed-artifact-licenses` (aplica por componente, ver LICENSES.md) |
| Formato de pesos | `safetensors` (artefactos de navegador, no un checkpoint de Transformers); tamano del repo: 8,7 GB |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo generativo. Produce artefactos derivados de Gemma 3 4B: las lentes R y S de drowse son ajustes sobre las activaciones del modelo, donde la lente R interpreta que disposicion a decir tiene un vector y la lente S que tokens de entrada parece haber leido el modelo. El pack de unidades contiene lecturas y contrastes de capas para neuronas y cabezas de atencion, vinculados a esas lentes y a las estadisticas neutras del pack principal.

Las lentes se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT`, revision `87f09149`); cada pack de lentes y unidades incluye un `ATTRIBUTION.md` con la atribucion del corpus y un manifiesto con el corpus exacto y su hash. Los packs contienen matrices y estadisticas ajustadas, no texto del corpus. Ademas, se empaqueta sin cambios el SAE de Gemma Scope 2 de Google DeepMind para el residual stream tras la capa 17 (`resid_post/layer_17_width_16k_l0_medium`, 16k features), reacondicionado para su carga en navegador. No se documenta en la model card ningun proceso de RLHF, DPO ni datos de entrenamiento adicionales propios.

## Capacidades

- Interpretabilidad mecanicista en navegador sobre Gemma 3 4B: lectura de disposiciones a generar (lente R) y de tokens de entrada aparentemente leidos (lente S).
- Inspeccion de neuronas y cabezas de atencion mediante lecturas y contrastes de capas (pack de unidades).
- Analisis de features del residual stream tras la capa 17 mediante el SAE Gemma Scope 2 de 16k features.
- Ejecucion en cliente con WebGPU a traves de drowse.ai, con descarga fijada a revisiones inmutables y verificacion SHA-256 de cada fichero.
- No es un modelo de generacion de texto, codigo, vision ni tool calling: no se documentan esas capacidades para este repositorio.

## Casos de uso

- Auditoria de activaciones de Gemma 3 4B en local: cargando los packs desde drowse.ai se pueden inspeccionar neuronas y cabezas de atencion sin servidor, util para laboratorios que quieren explorar el modelo en el navegador.
- Analisis de features con SAE: usar las 16k features de Gemma Scope 2 sobre el residual stream de la capa 17 para estudiar que direcciones de representacion se activan ante entradas concretas.
- Estudio de atribucion de Tokens de entrada: con la lente S se puede examinar que tokens del prompt parecen haber sido "leidos" por el modelo en cada capa, como apoyo a analisis de prompts.
- Docencia y divulgacion de interpretabilidad: el empaquetado WebGPU permite demostrar conceptos de SAEs, lentes y unidades sin infraestructura GPU dedicada.
- Reproducibilidad de experimentos: los manifiestos con corpus y hashes, junto a las revisiones inmutables, permiten reconstruir el entorno exacto de un analisis.
- Compatibilidad con versiones anteriores de drowse.ai: mantener copias antiguas del cliente funcionando mientras se migra al repositorio principal `stdlogits/drowse-web-gemma3-4b`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,7 GB; el almacenamiento necesario en cliente depende de que packs se descarguen.
- Al ejecutarse en navegador via WebGPU, el requisito principal es un navegador con soporte WebGPU y una GPU compatible; no se especifican modelos de GPU ni VRAM minima en la model card.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI: estos artefactos no son un checkpoint de Transformers y se instalan a traves de drowse.ai.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de packs de interpretabilidad empaquetados para WebGPU sobre Gemma 3 4B. Como referencia del componente SAE, el original es `google/gemma-scope-2-4b-it`, del que este repositorio reempaqueta la capa 17 (16k features).

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `transformers`, vLLM ni llama.cpp; solo mediante drowse.ai.
- Las lentes y unidades son ajustes propios de drowse sobre activaciones de Gemma 3 4B; su validez depende del modelo base y de la revision concreta usada.
- El SAE de Gemma Scope 2 se reempaqueta "sin cambios"; cualquier limitacion del SAE original (cobertura de features, capa unica, 16k features) se hereda.
- La licencia es mixta por componente (`mixed-artifact-licenses`): hay que revisar `LICENSES.md` antes de cualquier uso, incluido el comercial.
- El repositorio se mantiene por compatibilidad; el autor indica que los packs estan ahora en `stdlogits/drowse-web-gemma3-4b`, por lo que puede quedar obsoleto.
- No se documentan idiomas soportados ni sesgos conocidos en la model card.
- Riesgo de alucinacion: no aplica directamente al repositorio (no genera texto), pero las interpretaciones derivadas de lentes y SAEs deben tratarse como aproximaciones, no como explicaciones causales definitivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments
- Repositorio principal con los packs: https://huggingface.co/stdlogits/drowse-web-gemma3-4b
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Codigo fuente de drowse.ai: https://github.com/stdlogits/drowse.ai
- Gemma Scope 2 4B IT (Google DeepMind): https://huggingface.co/google/gemma-scope-2-4b-it/tree/3e94b68be95290aada5b7525cf431d3040f81bb1
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
