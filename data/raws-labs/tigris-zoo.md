# raws-labs/tigris-zoo

## Resumen

TiGrIS model zoo (repositorio `raws-labs/tigris-zoo`) es una coleccion de modelos precompilados en formato `.tgrs` pensada para inferencia embebida mediante el runtime `tigris-ml`. No se trata de un modelo generativo unico, sino de un catalogo de artefactos con distintos cometidos (el ejemplo de la model card es `electricity-hourly`, un modelo de prediccion de series temporales), cada uno acompanado de su propia documentacion de tarea, preprocesado de entrada, unidades de salida, resultados de evaluacion y limitaciones.

El repositorio incluye, por cada artefacto, un `readme.md` especifico, un `example-input.bin` con su `example-output.bin` de referencia y un `evaluation.json` que registra la fidelidad con la que el runtime reproduce la salida de referencia. La distribucion se realiza mediante la CLI de `tigris-ml` (`tigris zoo list`, `tigris zoo fetch`, `tigris codegen`), que permite descargar builds compatibles y generar codigo C a partir del modelo.

Su relevancia actual es acotada pero especifica: cubre el nicho de despliegue de modelos en entornos con recursos muy limitados (embebidos, sin GPU, con restricciones de memoria de arena "fast/slow"), donde se necesita un artefacto autocontenido, con requisitos de runtime explicitos y verificacion de fidelidad numerica frente a una referencia. El repositorio figura con 0 descargas y 1 like en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (catalogo de modelos precompilados en formato `.tgrs`; no se especifica arquitectura por artefacto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `per-model-licenses` (licencia distinta por modelo; consultar `license.txt` de cada artefacto) |
| Formato de pesos | `.tgrs` (formato propio del runtime TiGrIS); exportacion a C mediante `tigris codegen` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los modelos del zoo: el repositorio actua como catalogo de artefactos precompilados y delega la documentacion de cada modelo en el `readme.md` de su artefacto correspondiente (`models/<model>/artifacts/<artifact-id>/`). No se indican numero de parametros, tipo de red (transformer, CNN, SSM, etc.), volumen de datos de entrenamiento, composicion del dataset ni si hubo etapas de ajuste como RLHF o DPO.

Lo que si documenta la model card es el contrato de ejecucion: requisitos de runtime con un rango de versiones registrado en `download.json` (un maximo nulo implica que no hay corte superior conocido, y las versiones probadas se listan aparte), requisitos de memoria de arena "fast" y "slow" que excluyen buffers externos, pila y metadatos del runtime, y un manifiesto de build original que permanece inmutable cuando se actualizan los registros de compatibilidad del catalogo. La CLI soporta filtrado por compatibilidad de build antes de seleccionar la publicacion mas reciente, y la generacion de codigo C (`--format core`) para integrar el modelo en firmware o sistemas sin Python.

## Capacidades

- Ejecucion de modelos precompilados en entornos embebidos mediante el runtime `tigris-ml`, sin necesidad de GPU ni de frameworks de deep learning completos.
- Prediccion de series temporales: el ejemplo documentado en la model card es `electricity-hourly`, orientado a predecir consumo electrico por horas.
- Verificacion de fidelidad numerica: cada artefacto incluye `example-input.bin`, `example-output.bin` y `evaluation.json` para comprobar que el runtime reproduce la salida de referencia.
- Exportacion a codigo C mediante `tigris codegen`, lo que permite compilar el modelo dentro de una aplicacion nativa.
- Gestion de dependencias de runtime: `download.json` declara el rango de versiones de `tigris-ml` compatible con cada build.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Prediccion de consumo electrico horario: usar el artefacto `electricity-hourly` para estimar demanda por hora en un dispositivo de campo (contador inteligente, gateway industrial) sin conexion a la nube, aprovechando que el modelo se ejecuta con el runtime TiGrIS y requisitos de arena acotados.
- Integracion en firmware mediante C: ejecutar `tigris codegen downloaded-model/model.tgrs --format core -o model.c` y compilar el resultado dentro de una aplicacion embebida, evitando arrastrar un stack de Python al dispositivo.
- Validacion de despliegue en CI: descargar el artefacto con `tigris zoo fetch`, ejecutar `example-input.bin` y comparar la salida con `example-output.bin` y `evaluation.json` para detectar regresiones de fidelidad numerica tras actualizar el runtime.
- Seleccion automatica de builds compatibles: usar los filtros del catalogo para escoger el build mas reciente cuyo rango de versiones de runtime coincida con el instalado en produccion, sin tocar el manifiesto de build original.
- Analisis de presupuesto de memoria en dispositivos: consultar los requisitos de arena "fast" y "slow" (que excluyen buffers externos, pila y metadatos) para dimensionar la RAM disponible antes de desplegar el modelo en un MCU o SoC concreto.
- Auditoria de licencias en un producto: revisar el `license.txt` y la procedencia de cada artefacto descargado, dado que el zoo agrupa modelos con licencias distintas bajo la etiqueta `per-model-licenses`.
- Reproduccion de evaluaciones de referencia: usar `evaluation.json` para documentar en un informe interno el grado de coincidencia entre el runtime y la salida de referencia de cada modelo del catalogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que cada artefacto incluye un `evaluation.json` con la fidelidad de reproduccion del runtime frente a la salida de referencia, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El catalogo esta orientado a ejecucion embebida en CPU, sin GPU.
- GPU recomendadas: no aplica segun la informacion disponible; el runtime TiGrIS y los artefactos `.tgrs` estan disenados para entornos embebidos.
- Cabe en GPU consumer: no disponible; el caso de uso declarado es embebido.
- Opciones de despliegue: runtime `tigris-ml` (instalable con `pip install tigris-ml`) y exportacion a C con `tigris codegen --format core`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria: los requisitos de arena "fast" y "slow" se documentan por build y excluyen buffers externos, pila y metadatos del runtime; no se dan cifras concretas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (catalogo de modelos embebidos en formato propio con runtime asociado).

## Limitaciones y advertencias

- Licencias heterogeneas: el repositorio usa `license: other` con `per-model-licenses`; es obligatorio inspeccionar el `license.txt` y la procedencia de cada artefacto antes de cualquier uso comercial.
- No es un modelo unico: el repositorio es un catalogo; las capacidades, calidad y limitaciones dependen del artefacto concreto que se descargue.
- Acoplamiento al runtime: cada build declara un rango de versiones de `tigris-ml` en `download.json`; usar una version fuera de rango puede invalidar la fidelidad numerica.
- Un maximo nulo en `download.json` significa que no hay corte superior conocido, no que la compatibilidad este garantizada; las versiones probadas se listan por separado.
- Los requisitos de arena "fast" y "slow" excluyen buffers externos, pila y metadatos, por lo que el consumo real de memoria del sistema sera mayor que la cifra documentada.
- No hay informacion sobre sesgos, idiomas, riesgo de alucinacion ni comportamiento fuera de distribucion; para el ejemplo de series temporales, la calidad dependera del dominio de entrenamiento del artefacto.
- El repositorio registra 0 descargas y 1 like, y un tamano de 0.0 GB en el momento de la consulta; la madurez y el soporte de la comunidad no estan acreditados.
- La model card no documenta ningun pipeline de Hugging Face (`pipeline: no disponible`), por lo que no se puede cargar con `transformers` de forma estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/raws-labs/tigris-zoo
- Paquete `tigris-ml`: no se proporciona URL directa; se instala con `pip install tigris-ml`
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada
