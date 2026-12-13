# zhou-lab/methscope

## Resumen

MethScope es una coleccion de modelos preentrenados para el analisis de metilomas de ADN dispersos, distribuida por el laboratorio de Wanding Zhou (Children's Hospital of Philadelphia) a traves del repositorio `zhou-lab/methscope`. No se trata de un modelo de lenguaje: son artefactos especializados en bioinformatica que implementan la codificacion MRMP (Most Recurrent Methylation Pattern), un esquema que permite analizar de forma ultrarrápida datos de metilacion de ADN con cobertura muy baja, tipicos de experimentos de celula unica (scWGBS) o de arrays Infinium.

Cada fichero del repositorio es un bundle autocontenido que incluye su propia definicion de caracteristicas, de modo que una consulta `.cg` se ejecuta directamente contra el modelo sin pasos de preprocesado adicionales. Existen tres tipos de artefacto: clasificadores (`.clfx`), decodificadores de upscaling (`.updecx`) y referencias de deconvolucion (`.msdref`). El repositorio ocupa 21,7 GB e incluye modelos para genoma humano (hg38), raton (mm10) y el array EPICv2, con clasificadores especificos para tiroides pediatrico (invasividad, gen conductor y malignidad).

La relevancia actual del proyecto radica en que resuelve el problema de la dispersión extrema en metilomas de celula unica y de baja cobertura, donde los metodos convencionales pierden potencia estadistica. MethScope ofrece clasificacion de tipos celulares, imputacion/upscaling y deconvolucion de mezclas con verificación de integridad criptografica de los pesos y versionado aditivo de tags, lo que facilita la reproducibilidad en produccion cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal generica: codificacion MRMP (Most Recurrent Methylation Pattern) con clasificadores de banco o de arbol de enrutamiento, decodificadores de upscaling y referencias de deconvolucion |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre regiones genómicas y patrones de metilacion, no sobre tokens de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de bioinformatica, no linguistico); genomas soportados: hg38 (humano) y mm10 (raton), mas array EPICv2 |
| Licencia | CHOP Academic BSD 2-Clause (`chop-academic-bsd-2-clause`); uso comercial requiere licencia del Children's Hospital of Philadelphia |
| Formato de pesos | Bundles propietarios del ecosistema: `.clfx` (clasificador), `.updecx` (decodificador de upscaling), `.msdref` (referencia de deconvolucion) |

## Arquitectura y entrenamiento

MethScope no emplea un transformer ni un modelo de lenguaje. Su nucleo es la codificacion MRMP, que resume la metilacion de ADN en patrones recurrentes sobre regiones del genoma, permitiendo trabajar con metilomas extremadamente dispersos (cobertura de una o pocas lecturas por CpG) sin perder señal biologica. Sobre esa representacion se construyen dos familias de clasificadores: clasificadores de banco (bank) y clasificadores de arbol de enrutamiento (routing-tree), segun describe la documentacion oficial en la pestana Models de methscope-cli.

El repositorio incluye ademas decodificadores de upscaling (`.updecx`), que reconstruyen o imputan perfiles de metilacion de mayor resolucion a partir de datos dispersos, y referencias de deconvolucion (`.msdref`), que permiten estimar la composicion de tipos celulares en mezclas. La model card no detalla el numero de tokens ni la composicion exacta de los datasets de entrenamiento; solo indica que los modelos se entrenaron con datasets publicos cuyos terminos y citas se listan en `zhou-lab/methscope_data`. Tambien se menciona una regla de framework sin parametros (`--framework violation`) para la deteccion de violaciones, cuyo funcionamiento se documenta en la web del proyecto.

Una innovacion destacable es el mecanismo de distribucion: `methscope fetch` verifica cada fichero contra un digest SHA256 compilado en el binario, de modo que una release descarga exactamente los modelos que documenta. Los tags son aditivos y nunca se mueven, garantizando que una version antigua de la CLI siga obteniendo los pesos con los que fue construida.

## Capacidades

- Clasificacion de tipos celulares a partir de metilomas dispersos (anotacion cell-type).
- Imputacion y upscaling de perfiles de metilacion de baja cobertura a mayor resolucion.
- Deconvolucion de mezclas celulares para estimar proporciones de tipos celulares.
- Analisis de datos de secuenciacion WGBS (whole-genome bisulfite sequencing) y de celula unica (scWGBS).
- Procesamiento de datos de arrays Infinium, incluido el array EPICv2.
- Clasificadores especificos para tiroides pediatrico: invasividad, gen conductor y malignidad.
- Soporte multi-especie: modelos para genoma humano (hg38) y de raton (mm10).
- Verificación de integridad de pesos mediante digests SHA256 integrados en la CLI.
- Regla de framework sin parametros para deteccion de violaciones (`--framework violation`).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales en el sentido de los LLM.

## Casos de uso

- Anotacion de tipos celulares en experimentos de scWGBS: se ejecuta un clasificador `.clfx` sobre la consulta `.cg` del experimento para asignar cada celula a un tipo celular conocido, aprovechando que el bundle lleva su propia definicion de caracteristicas y evita el preprocesado manual.
- Imputacion de metilomas de baja cobertura: el decodificador `.updecx` reconstruye perfiles de mayor resolucion a partir de datos dispersos, lo que permite recuperar señal en regiones con una o dos lecturas por CpG.
- Deconvolucion de muestras de tejido mixto: las referencias `.msdref` estiman la composicion de tipos celulares en biopsias o muestras bulk, util en estudios de heterogeneidad tumoral.
- Clasificacion de malignidad en tiroides pediatrico con EPICv2: los clasificadores especificos permiten evaluar invasividad, gen conductor y malignidad a partir de datos de array, un escenario clinico concreto donde la muestras pediatricas son escasas.
- Analisis de datos de arrays Infinium en cohortes grandes: al ser analisis ultrarrápido sobre patrones MRMP, encaja en pipelines que procesan cientos de muestras de EPICv2 o 450K de forma rutinaria.
- Estudios multi-especie en raton: los modelos mm10 permiten replicar el mismo pipeline de anotacion e imputacion en modelos animales, facilitando la traslacion de hallazgos a humano.
- Control de calidad y reproducibilidad en produccion cientifica: la verificación SHA256 y el versionado aditivo de tags permiten fijar exactamente la version de los modelos usada en un analisis publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pestana Models de la documentacion de methscope-cli para la tabla de modelos y las metricas de precision, que no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 21,7 GB, pero cada bundle se descarga individualmente y su huella en memoria no se especifica.
- GPU recomendadas: no disponible. La CLI no declara requisitos de GPU en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: CLI oficial `methscope` (instalable desde `zhou-lab/methscope-cli`), con subcomando `methscope fetch` para descarga verificada de modelos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: la model card describe el analisis como "ultra-fast", pero no se aportan cifras concretas de latencia ni de muestras por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de imputacion, deconvolucion o anotacion de metilomas con los que establecer una tabla de comparacion fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datasets publicos, pueden heredar los sesgos de composicion de dichos datasets (poblaciones, tejidos y plataformas sobrerrepresentados).
- Riesgo de alucinacion: no aplica en el sentido de los LLM, pero la imputacion y el upscaling generan valores inferidos que deben tratarse como estimaciones, no como mediciones directas.
- Limitaciones de contexto o idioma: el modelo no procesa texto; esta restringido a genomas hg38 y mm10 y a las plataformas cubiertas (WGBS, scWGBS, Infinium, EPICv2). Otras especies o arrays no estan soportados por los modelos listados.
- Restricciones de licencia: licencia CHOP Academic BSD 2-Clause solo para instituciones academicas y sin animo de lucro. El uso comercial requiere licencia expresa del Children's Hospital of Philadelphia (contacto: Dr. Wanding Zhou, zhouw3@chop.edu).
- Dependencia de la CLI: los bundles estan disenados para `methscope-cli`; su uso fuera de esa herramienta no esta documentado y los formatos `.clfx`, `.updecx` y `.msdref` son propietarios.
- Versionado: los tags son aditivos y no se mueven, por lo que actualizar modelos requiere actualizar la CLI; mezclar versiones puede provocar desajustes entre el digest esperado y los ficheros descargados.
- Madurez: el repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que sugiere una adopcion todavia limitada y poca validacion externa independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhou-lab/methscope
- CLI oficial: https://github.com/zhou-lab/methscope-cli
- Licencia de la CLI y los modelos: https://github.com/zhou-lab/methscope-cli/blob/main/LICENSE
- Documentacion (pestana Models): https://zhou-lab.github.io/methscope-cli/#models
- Datos de prueba y fuentes de entrenamiento: https://github.com/zhou-lab/methscope_data
- Fuentes y citas de los datasets: https://github.com/zhou-lab/methscope_data#sources
