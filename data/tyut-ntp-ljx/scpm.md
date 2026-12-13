# TYUT-NTP-ljx/SCPM

## Resumen

SCPM (Source-Conditioned Prototype Matching) es un conjunto de checkpoints de PyTorch publicados por el autor TYUT-NTP-ljx para reproducir los experimentos de un articulo enviado a ICML 2027 sobre transferencia adversarial dirigida en el dominio del radar de apertura sintetica (SAR). No es un modelo de lenguaje ni un modelo generativo de proposito general: es una coleccion de clasificadores sustitutos, evaluadores de azimut completo, generadores de perturbaciones adversariales y estadisticas de prototipos, todo entrenado sobre el dataset publico MSTAR SOC-10 con chips de 128x128 y diez clases de vehiculos.

El problema que aborda es la transferibilidad de ataques adversariales dirigidos en escenarios de caja negra cuando el sustituto solo ha visto un subconjunto limitado de angulos de azimut. La propuesta SCPM condiciona la generacion de la perturbacion a prototipos de la clase fuente, de modo que la perturbacion transferida mantenga su objetivo en evaluadores con cobertura azimutal completa. El repositorio incluye 164 ficheros (5,709 GB) que cubren tres arquitecturas sustitutas, diez arquitecturas evaluadoras, tres particiones de azimut y tres semillas, ademas de variantes de ablacion y generadores de objetivo fijo.

Su relevancia es acotada pero clara para el campo de la robustez adversarial en percepcion remota: proporciona pesos congelados y un manifiesto de integridad SHA-256 que permiten replicar tablas numericas sin necesidad de reentrenar, algo poco habitual en publicaciones de ataques adversariales. No contiene imagenes MSTAR, ni codigo de entrenamiento o evaluacion, ni predicciones por imagen. La licencia es "other" y restringe explicitamente el uso operativo o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (ResNet-18/34/101, ResNeXt-50, DenseNet-121, MobileNetV2, EfficientNet-B2, GLN, Inception-v3, ShuffleNetV2) como sustitutos y evaluadores; generadores SCPM condicionados a prototipos |
| Parametros totales | no disponible (depende de la arquitectura concreta de cada checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, entrada 128x128) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (vision por computador sobre imagenes SAR) |
| Licencia | other (sin licencia para uso operativo o comercial) |
| Formato de pesos | checkpoints PyTorch `.pt` (no autodescriptivos; requieren las definiciones de modelo del proyecto) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino un ecosistema de checkpoints. Los sustitutos son clasificadores convolucionales estandar (rn18, rn34, dn121, rn101, rnx50, mnv2, enb2, gln, incv3, snv2) entrenados sobre subconjuntos de azimut del dataset MSTAR SOC-10. Los evaluadores son las mismas diez arquitecturas reentrenadas con cobertura de azimut completo, lo que permite medir la transferibilidad del ataque a modelos que han visto mas angulos que el sustituto. Los generadores SCPM producen perturbaciones digitales con cota pixel a pixel de 16/255, condicionadas a prototipos de la clase fuente.

El protocolo experimental usa tres particiones de azimut (half, sector, interleaved o Alternating) y tres semillas (128, 129, 130). La asignacion de objetivo es un mapeo ciclico fijo de clases para la tabla principal, y dos objetivos fijos (BRDM2, T72) para el estudio de objetivo fijo. El directorio de ablaciones cubre 20 configuraciones no finales: barrido de capa (2, 3, penultima) y beta (0, 0.25, 0.5, 0.75, 1), mas variantes euclidea, CE auxiliar, solo-fuente y media online. Los generadores finales son los de capa 3 con beta 0.5. No se documenta en la model card el numero de tokens ni la composicion del dataset de entrenamiento mas alla de la referencia a MSTAR SOC-10.

## Capacidades

- Clasificacion de imagenes SAR de 128x128 en diez clases de vehiculos (MSTAR SOC-10) mediante los clasificadores sustitutos y evaluadores incluidos.
- Generacion de perturbaciones adversariales dirigidas en regimen de caja negra, con transferibilidad medida sobre evaluadores de azimut completo.
- Evaluacion de robustez adversarial de clasificadores SAR ATR bajo restriccion de azimut limitado en el sustituto.
- Reproduccion de las tablas numericas del articulo mediante los checkpoints congelados y el manifiesto de integridad.
- Estudio de ablacion de componentes (capa, beta, funcion de perdida, estrategia de prototipo) mediante los 60 checkpoints de ablacion.
- Estudio de objetivo fijo (BRDM2, T72) mediante los 12 generadores de la carpeta `fixed`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar los checkpoints de `generators/scpm/` y los evaluadores de `evaluators/` para recalcular las tasas de exito de ataque reportadas en el articulo, verificando la integridad con `manifest.json`.
- Evaluacion de robustez de un clasificador SAR propio: usar los generadores publicados como ataques de referencia y medir la tasa de exito sobre un modelo nuevo entrenado con MSTAR, comparando con los evaluadores incluidos.
- Estudio de transferibilidad entre arquitecturas: emplear los nueve pares sustituto-arquitectura y los cuarenta evaluadores para analizar como varia la transferencia entre familias convolucionales (ResNet, DenseNet, EfficientNet, etc.).
- Analisis de sensibilidad al azimut: comparar las tres particiones (half, sector, interleaved) para cuantificar cuanto degrada la transferibilidad la limitacion de azimut en el sustituto.
- Ablacion metodologica: reutilizar los 60 checkpoints de ablacion para estudiar el efecto de la capa, el peso beta y la funcion de perdida sobre la transferibilidad, sin reentrenar.
- Docencia y formacion en seguridad de modelos: usar el paquete como caso practico de ataque adversarial dirigido en percepcion remota, con la advertencia de que son perturbaciones digitales sin validacion fisica.
- Verificacion de integridad de artefactos: el manifiesto SHA-256 permite practicar flujos de validacion de checkpoints en pipelines de investigacion reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un PDF del articulo (v2) con hash SHA-256 `aa43a2808cc61aa26b902cc130d6fddf466808704c04cd06641e60e03d606e0c` y menciona 297 filas agregadas archivadas para la reproduccion estadistica, pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende de la arquitectura concreta. Los clasificadores convolucionales tipo ResNet-18 o MobileNetV2 sobre entradas de 128x128 caben holgadamente en GPUs de consumo (menos de 2 GB en FP32 para el modelo, mas el lote de imagenes).
- Los evaluadores mas pesados (ResNet-101, ResNeXt-50, Inception-v3, DenseNet-121) requieren mas memoria, pero siguen siendo manejables en una RTX 4090 o superior; no se documentan cifras exactas.
- GPU recomendadas: no especificadas por el autor. Por tamano de las arquitecturas, una RTX 3090/4090 es suficiente para inferencia y evaluacion; A100/H100 solo serian necesarias para reentrenamiento a gran escala.
- Opciones de despliegue: no se documentan. Los ficheros son checkpoints PyTorch que requieren las definiciones de modelo del proyecto; no hay versiones GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros paquetes de checkpoints de ataque adversarial dirigido en SAR con los que comparar parametros, contexto, rendimiento o licencia. La comparacion con modelos de lenguaje o de vision generica no seria pertinente por la naturaleza del artefacto.

## Limitaciones y advertencias

- No es un modelo de proposito general: es un paquete de checkpoints de investigacion para un articulo concreto; no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Los pesos no son autodescriptivos: requieren las definiciones de arquitectura del proyecto, que no se incluyen en el repositorio.
- No contiene imagenes MSTAR, codigo de entrenamiento ni codigo de evaluacion; la reproduccion completa exige acceso al dataset y al codigo del proyecto.
- Las perturbaciones son digitales (cota 16/255) sobre chips de 128x128; no hay validacion fisica ni operativa. El autor prohibe explicitamente su uso contra sistemas operativos.
- Licencia "other": no se concede licencia para uso operativo ni comercial. El uso esta limitado a reproducibilidad e investigacion en robustez.
- Riesgo de doble uso: los pesos son artefactos de ataque adversarial; los usuarios deben cumplir los terminos de MSTAR, los requisitos de revision institucional y las normas de control de exportaciones aplicables.
- El articulo esta marcado como envio a ICML 2027 y con autores anonimos; los resultados no han pasado necesariamente revision por pares en el momento de la publicacion del repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma porque no aplican a este tipo de artefacto; no obstante, el rendimiento depende fuertemente del dataset MSTAR y no se garantiza su generalizacion a otros sensores o resoluciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TYUT-NTP-ljx/SCPM
- PDF del articulo (v2), referenciado por hash en la model card: no disponible como URL directa en la informacion proporcionada
- Paquete de reproduccion estadistica (solo tablas, bajo peticion a los autores): no disponible como URL
- Dataset MSTAR SOC-10: no disponible como URL en la informacion proporcionada
