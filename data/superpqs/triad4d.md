# superpqs/triad4d

## Resumen

Triad4D es un modelo de reconstruccion 4D (geometria y movimiento a lo largo del tiempo) publicado por el usuario superpqs bajo licencia Apache 2.0. Se distribuye como un unico checkpoint de pesos en formato safetensors (`triad4d.safetensors`) que actua como backend de inferencia para reconstruir secuencias a partir de la configuracion CORE4D LOSO_20231003_1, en el paso de entrenamiento 2000. No es un modelo de lenguaje: es un componente de vision por computador orientado a reconstruccion volumetrica temporal.

El repositorio tiene un tamano de 0,5 GB y no incluye model card detallada mas alla de las instrucciones de uso: descargar el checkpoint, cargarlo mediante `Triad4D.from_pretrained` desde el paquete de inferencia complementario y verificar la integridad con el fichero `SHA256SUMS`. La plantilla corporal externa (body template) que necesita el pipeline se distribuye por separado y debe aportarla el usuario, lo que implica una dependencia adicional fuera del repositorio.

Es relevante ahora porque el ecosistema de reconstruccion 4D de cuerpos humanos esta dominado por pipelines de investigacion poco empaquetados; Triad4D ofrece un checkpoint unico con SDK de inferencia y evaluacion sobre CORE4D publicados en GitHub, lo que facilita la reproducibilidad. Sin embargo, la ausencia de documentacion tecnica en el repositorio limita seriamente cualquier evaluacion cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backend de reconstruccion 4D; no se especifica transformer, difusion ni otra familia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de vision/reconstruccion) |
| Tipos de cuantizacion | no disponible (solo se distribuye safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`triad4d.safetensors`), con verificacion SHA256 en `SHA256SUMS` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el nombre y el uso descrito (reconstruccion 4D, checkpoint unico de inferencia, evaluacion sobre CORE4D) se trata de un modelo de vision orientado a reconstruir forma y movimiento de cuerpos humanos a partir de secuencias, pero la model card no detalla si emplea transformers, difusion, campos de radiancia neuronales o un esquema hibrido.

Respecto al entrenamiento, solo consta la referencia al split LOSO_20231003_1 del dataset CORE4D (leave-one-subject-out) y el paso 2000 como checkpoint publicado. No se indican numero de tokens o frames de entrenamiento, composicion del dataset, ni si hubo etapas de ajuste fino con RLHF, DPO o similares (no aplicables a este dominio). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconstruccion 4D de cuerpos humanos: genera geometria y movimiento temporal a partir de entradas de secuencia, segun el uso previsto del checkpoint.
- Backend de inferencia unico: se carga con `Triad4D.from_pretrained` desde el SDK complementario.
- Integracion con plantilla corporal externa: requiere un body template licenciado por separado que aporta el usuario.
- Evaluacion reproducible: el repositorio de GitHub incluye ejemplos y evaluacion sobre CORE4D.
- Verificacion de integridad: checksums SHA256 publicados para el checkpoint.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No consta modo thinking, vision general, audio ni otras capacidades especiales mas alla de la reconstruccion 4D descrita.

## Casos de uso

- Captura de movimiento sin marcadores: usar el checkpoint para reconstruir la pose y el movimiento de un sujeto a lo largo de una secuencia, sustituyendo sistemas de captura con trajes de marcadores en estudios de animacion.
- Animacion y videojuegos: generar animaciones de personajes a partir de video o secuencias de entrada, integrando la salida en pipelines de rigging una vez aplicada la plantilla corporal externa.
- Analisis biomecanico: extraer trayectorias articulares temporales para estudiar patrones de movimiento en rehabilitacion o deporte, con la cautela de validar la precision frente a sistemas opticos.
- Investigacion en vision 4D: reproducir la evaluacion sobre CORE4D con el split LOSO_20231003_1 para comparar metodos de reconstruccion bajo condiciones controladas.
- Prototipado de pipelines de reconstruccion: al ser un checkpoint unico con SDK, sirve como base para integrar reconstruccion 4D en herramientas propias antes de escalar a modelos mayores.
- Docencia y experimentacion: el tamano de 0,5 GB y la licencia Apache 2.0 permiten desplegarlo en entornos academicos sin coste de licencia, siempre que se resuelva la dependencia de la plantilla corporal externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia la existencia de una evaluacion CORE4D en el repositorio de GitHub, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 0,5 GB en disco, pero el consumo en memoria depende de la arquitectura y de la resolucion de las secuencias de entrada, datos no publicados.
- GPU recomendadas: no disponible. Por el tamano del checkpoint es plausible que quepa en GPU de consumo, pero no hay confirmacion del autor.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: paquete de inferencia propio (`Triad4D.from_pretrained`) segun el SDK de GitHub; no consta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de reconstruccion 4D.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no detalla arquitectura, parametros, datos de entrenamiento ni metricas, lo que impide evaluar su calidad antes de desplegarlo.
- Dependencia externa: requiere una plantilla corporal (body template) con licencia separada que el usuario debe aportar; sin ella el pipeline no es funcional.
- Checkpoint unico y paso concreto (step 2000): no se documenta si existen versiones mas avanzadas ni como afecta el paso elegido a la calidad.
- Sesgos conocidos: no documentados; en reconstruccion de cuerpos son esperables sesgos hacia la demografia, vestimenta y condiciones de iluminacion del dataset CORE4D.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si en forma de geometria o movimiento plausible pero incorrecto en oclusiones y poses extremas.
- Limitaciones de contexto o idioma: no aplica; no es un modelo linguistico.
- Licencia Apache 2.0: permite uso comercial, pero la plantilla corporal externa puede tener terminos distintos que el usuario debe verificar.
- Para produccion: la falta de benchmarks, de garantias de soporte y de versionado claro desaconseja su uso critico sin una validacion propia sobre datos del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superpqs/triad4d
- SDK de inferencia, ejemplos y evaluacion CORE4D: https://github.com/qspang/triad4d
