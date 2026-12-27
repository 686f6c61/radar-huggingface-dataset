# newexpert/pnael_qc

## Resumen

`newexpert/pnael_qc` es un repositorio de Hugging Face publicado por el usuario `newexpert` que contiene un modelo en formato Core ML, presumiblemente orientado a una tarea de control de calidad (QC) sobre imagenes o superficies, segun se desprende de la model card. El repositorio tiene un tamano declarado de 0.0 GB, lo que concuerda con el unico dato tecnico explicito de la model card: un modelo de 50 KB de peso y una entrada de 299x299.

La model card describe un proceso interno de seleccion de variantes ("Cand C" y "Cand D") y menciona metricas de recall sobre "cracks" (grietas), asi como un problema de fuga de datos en la validacion automatica que muestreaba imagenes de entrenamiento. La variante final ("Cand D curated v1") se presenta como la que supero las puertas de validacion manteniendo la caracteristica de entrada a 299x299.

El modelo es relevante unicamente como artefacto experimental o de investigacion: no hay pipeline declarado, no hay licencia, no hay idiomas especificados y no se han publicado benchmarks formales. Cualquier evaluacion seria requiere inspeccionar directamente el fichero Core ML y reproducir las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo Core ML; segun Netron, entrada 299x299) |
| Parametros totales | No disponible (tamano del modelo segun la model card: 50 KB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Core ML (tag `coreml`) |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible proviene de la inspeccion del autor con Netron: el modelo expone una etiqueta de entrada de 299x299 y ocupa 50 KB. Ese tamano es compatible con una red neuronal convolucional pequena o un clasificador ligero, pero la arquitectura concreta, el numero de capas, los canales y el tipo de operaciones no se detallan en la informacion proporcionada. El tag `coreml` indica que los pesos estan empaquetados para el runtime Core ML de Apple.

La model card describe el proceso de entrenamiento de forma cualitativa: una linea base ("Baseline testig hairline recall") obtenia un recall del 8 % en grietas capilares; la validacion automatica parecia perfecta porque muestreaba las mismas grietas que estaban en el conjunto de entrenamiento (fuga de datos). La variante "Cand C" supero las puertas de recall pero cambio la dimension de entrada de 299x299 a 360x360, y la variante "Cand D curated v1" mantuvo la caracteristica de entrada de 299x299 y utilizo ejemplos duros curados, superando todas las puertas. No se especifican el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de ajuste.

## Capacidades

- Clasificacion o deteccion de defectos tipo grieta sobre imagenes de entrada de 299x299, segun la model card.
- Operacion en el runtime Core ML de Apple (dispositivos iOS, macOS, visionOS).
- Inferencia local de huella muy reducida (50 KB de modelo), adecuada para entornos con restricciones de memoria.
- Generacion de texto: no disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (modo reflexion, vision general, audio): no disponible; solo se documenta la entrada de imagen 299x299.

## Casos de uso

- Inspeccion visual de linea de produccion en dispositivos Apple: el modelo podria integrarse como clasificador de grietas en una app de iOS o macOS que capture imagenes de 299x299 y ejecute Core ML en el dispositivo, sin enviar datos a la nube.
- Control de calidad en el borde (edge QC): por su tamano de 50 KB, cabe en chips Apple y permite clasificacion de defectos en tiempo real en camaras industriales con latencia minima.
- Prefiltrado en pipelines de vision: usarlo como primera etapa para descartar imagenes sin grietas y reservar un modelo mayor (segmentacion o deteccion) solo para los candidatos positivos.
- Prototipado de investigacion sobre fuga de datos en validacion: el caso documentado (validacion que muestreaba grietas de entrenamiento) sirve como ejemplo de metodologia para auditar splits antes de publicar metricas.
- Demo educativa de despliegue Core ML: un modelo de 50 KB con entrada fija 299x299 es util para ensenar conversion y ejecucion con Core ML en cursos o talleres.
- Versionado de experimentos ("Cand C" vs "Cand D"): el repositorio documenta un flujo de seleccion de variante por puertas de recall que puede replicarse como plantilla de gestion de modelos en proyectos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita un recall del 8 % para la linea base y afirma que la variante "Cand D curated v1" supero las puertas de recall, sin cifras finales ni conjunto de validacion independiente.

## Requisitos de hardware

- VRAM estimada: no disponible; con un modelo de 50 KB, la inferencia cabe holgadamente en cualquier GPU o en CPU.
- GPU recomendadas: cualquier GPU Apple (serie M) o cualquier hardware compatible con Core ML; no se especifican modelos de GPU dedicadas (A100, H100, RTX 4090) porque el formato Core ML esta orientado a runtime Apple.
- GPU de consumo: cabe en cualquier dispositivo Apple compatible con Core ML; no hay informacion sobre soporte en GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML (runtime nativo de Apple); no se indica soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican al formato Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no publica arquitectura, tarea formal ni licencia, por lo que no es posible establecer comparaciones con modelos de clasificacion de defectos (por ejemplo, clasificadores CNN de inspeccion industrial o modelos tipo ResNet/ViT) sin inventar caracteristicas no documentadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idioma y pipeline no declarados: el modelo no trae metadatos de idioma ni de tarea; su proposito inferido ("QC", "cracks") proviene solo de la model card.
- Fuga de datos documentada en la propia model card: la validacion automatica inicial muestreaba grietas de entrenamiento, lo que inflaba las metricas; las cifras reportadas no estan respaldadas por un benchmark independiente.
- Recall bajo de la linea base (8 %): la capacidad de deteccion real del modelo final no se cuantifica.
- Entrada fija de 299x299: cualquier cambio de resolucion en produccion puede degradar el rendimiento o requerir reentrenamiento, como muestra el caso de "Cand C" con 360x360.
- Riesgo de sobreajuste a un dataset interno no publicado ("curated hard examples"): la generalizacion a dominios, camaras o iluminaciones distintas es desconocida.
- Tamanos de prueba no especificados: no hay informacion sobre precision, recall, F1 ni matriz de confusion del modelo final.
- Cero descargas y cero "likes" en el momento de la consulta: no hay evidencia externa de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/newexpert/pnael_qc
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios de codigo o demos).
