# tysirai/Florence-2-large-STR

## Resumen

Florence-2-large-STR es una adaptacion especializada del modelo vision-lenguaje Florence-2 (base large) orientada a reconocimiento de texto en escena (*scene text recognition*, STR). Lo publica el usuario tysirai bajo el identificador `tysirai/Florence-2-large-STR`, con pipeline `image-to-text` y etiquetas que lo clasifican como VLM y `str/recognition`.

El modelo resuelve la tarea de transcribir cadenas de texto presentes en imagenes naturales: rotulos, senaletica, matricula de vehiculos o texto en fotografias. Se distribuye como modelo alojado con pesos en formato safetensors y licencia MIT, y su referencia arquitectonica es el paper de Florence-2 (arXiv:2311.06242).

Su relevancia actual radica en que los modelos VLM genericos suelen degradarse en STR de gran dificultad (texto curvado, artistico, multi-orientado o de baja resolucion). Esta variante reporta metricas especificas de reconocimiento sobre 11 conjuntos de prueba de la clasica STR y sobre los sub-benchmarks de Union14M-L, lo que permite evaluarla directamente contra baselines de OCR dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Florence-2 large (transformer vision-lenguaje; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento: `undisclosed` |
| Formato de pesos | safetensors |
| Tamano del repo | 0.0 GB segun la ficha de Hugging Face (dato probablemente no sincronizado) |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo deriva de Florence-2-large, un modelo vision-lenguaje de un solo componente que unifica tareas de vision (deteccion, segmentacion, captioning, OCR) mediante prompts de texto. La model card solo declara la referencia al paper arXiv:2311.06242 y la tarea `str/recognition`; no se detalla si el encoder visual, el backbone o el decoder fueron modificados respecto al Florence-2 original.

Los datos de entrenamiento se declaran como `undisclosed`: no se especifica el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO o fine-tuning supervisado con pares imagen-texto de STR. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). La evaluacion declarada procede de la ejecucion `b65649fed250ed4e` del leaderboard «TysirAI str board 2026.6».

## Capacidades

- Reconocimiento de texto en escena (*scene text recognition*) sobre imagenes naturales y de documentos.
- Generacion de texto a partir de imagen (*image-to-text*) bajo el pipeline estandar de Transformers.
- Evaluacion especifica en escenarios dificiles: texto curvado, artistico, multi-orientado, de baja resolucion (TextZoom) y texto en dominios como senaletica o matricula (SVHN, COCO-Text).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidad especial adicional: no disponible.

## Casos de uso

- Digitalizacion de senaletica urbana: extraer automaticamente el texto de fotografias de carteles y rotulos para construir un indice geolocalizado; el modelo rinde de forma razonable en IC03 (56,94 % de exactitud de palabra) y IC15 (30,67 %).
- Lectura de matriculas de vehiculo: aplicacion en control de accesos o inventario de flota, dado que el modelo reporta 31,15 % de exactitud de palabra en SVHN, un dataset de digitos y texto en contexto vehicular.
- Procesado de facturas y tickets fotografados: support para pipelines de captura documental, combinando el modelo en la fase de deteccion/texto corto con reglas posteriores de validacion.
- Indexacion de imagenes de catalogo: transcribir texto incrustado en imagenes de e-commerce (promociones, etiquetas) para poblar metadatos de busqueda semantica.
- Accesibilidad: generacion automatica de descripciones textuales del contenido escrito en imagenes para usuarios con discapacidad visual, usando la salida del modelo como texto intermedio.
- Analisis de escenas artisticas o graffiti: el modelo incluye metricas especificas sobre el benchmark `artistic` de Union14M-L (23,89 % de exactitud de palabra), util para catalogacion cultural o deteccion de marcas.
- Automatizacion de inventario en almacen: lectura de etiquetas y codigos alfanumericos sobre envases, con verificacion contra un catalogo maestro.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (datos no verificados, `verified: false`, procedentes del leaderboard «TysirAI str board 2026.6», run `b65649fed250ed4e`):

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 71,33 | 85,61 |
| SVT | test | 54,40 | 74,54 |
| IC03 | test | 56,94 | 74,87 |
| IC13 | test | 62,19 | 79,13 |
| IC15 | test | 30,67 | 53,59 |
| SVTP | test | 29,77 | 52,82 |
| CUTE80 | test | 50,35 | 72,34 |
| SVHN | test | 31,15 | 31,19 |
| COCO-Text-V2 | valid | 17,71 | 37,62 |
| TextZoom | test | 43,40 | 63,65 |
| Union14M-L `curve` | benchmark_curve | 29,35 | 64,64 |
| Union14M-L `multi-oriented` | benchmark_multi_oriented | 11,61 | 33,63 |
| Union14M-L `artistic` | benchmark_artistic | 23,89 | 58,85 |

No se han publicado resultados de comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia general, un Florence-2-large en precision completa suele requerir del orden de 1,5-3 GB de VRAM en fp16, pero el dato no se ha confirmado en esta ficha.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo (RTX 3060, RTX 4090): no confirmado en la informacion disponible; en principio, un modelo de la familia Florence-2-large con fp16 se ajusta a GPU de consumo de 8 GB o mas, pero debe verificarse.
- Opciones de despliegue: Transformers (pipeline `image-to-text`) es la via natural; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados (parametros, contexto, licencia de terceros) en la informacion proporcionada. Referencias de la misma familia que pueden considerarse:

| Modelo | Parametros | Contexto | Licencia | Benchmark declarado |
|---|---|---|---|---|
| tysirai/Florence-2-large-STR | no disponible | no disponible | MIT | ver tabla anterior |
| Florence-2-large (original, Microsoft) | no disponible en esta fuente | no disponible en esta fuente | MIT (pesos) / Apache-2.0 (codigo) | no disponible en esta fuente |
| Florence-2-base (Microsoft) | no disponible en esta fuente | no disponible en esta fuente | MIT (pesos) / Apache-2.0 (codigo) | no disponible en esta fuente |

Advertencia: solo se dispone de los resultados del modelo evaluado; no hay cifras publicadas para los comparadores en la informacion recogida.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; los modelos de OCR de escena suelen mostrar peor rendimiento con alfabetos no latinos y con texto artistico o muy inclinado (el propio modelo obtiene 11,61 % de exactitud de palabra en `multi-oriented`).
- Riesgo de alucinacion: no documentado en la model card; la evaluacion se centra en exactitud de palabra y 1-NED, que penalizan directamente las inserciones y sustituciones.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el entrenamiento no esta documentado (`training_data: undisclosed`).
- Restricciones de licencia: pesos bajo MIT; codigo declarado Apache-2.0. La licencia de datos de entrenamiento no esta divulgada, lo que puede afectar al cumplimiento en despliegues comerciales estrictos.
- Caveats para produccion: el modelo se marca como «hosted» (no hay pesos publicados en el repo, que figura con 0.0 GB); esto implica que la inferencia debe hacerse via infraestructura del autor o contactando al mantenimiento. Las metricas estan marcadas como no verificadas (`verified: false`) y proceden de un leaderboard propio («TysirAI str board»), no de un benchmark de terceros.
- El autor no es la organizacion que desarrollo Florence-2 (Microsoft); se trata de una adaptacion de terceros, con el riesgo de deriva o desalineacion con la documentacion original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Florence-2-large-STR
- Paper de referencia (Florence-2): https://arxiv.org/abs/2311.06242
- Leaderboard de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Datasets Union14M-L-STR (sub-benchmarks curve, multi-oriented, artistic): https://huggingface.co/datasets/tysirai/Union14M-L-STR
