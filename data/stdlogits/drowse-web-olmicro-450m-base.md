# stdlogits/drowse-web-olmicro-450m-base

## Resumen

`stdlogits/drowse-web-olmicro-450m-base` es un artefacto de inferencia en navegador derivado de `allenai/olmicro-450m-base`, un modelo base de 450 millones de parametros orientado a generacion de texto por completado (raw completion), sin ajuste instructivo. Lo publica el autor `stdlogits` como parte del proyecto drowse.ai, cuyo motor WebGPU, denominado melatonin, ejecuta el modelo en el dispositivo del usuario y lee y modula sus activaciones durante la generacion.

Su relevancia no reside en el rendimiento bruto, sino en el enfoque de interpretabilidad: el repositorio incluye, ademas de los pesos cuantizados y el tokenizer, un paquete de geometria con estadisticas neutrales y variedades de conceptos por contexto, asi como lentes R y S y neuronas de atencion ajustadas sobre activaciones del propio modelo. Todo ello se distribuye como artefactos para navegador con verificacion de digests SHA-256, lo que permite reproducibilidad y trazabilidad del proceso de cuantizacion.

El contexto declarado es de 2048 y 4096 tokens, y los pesos se almacenan en un formato propietario `q4f32_1` (pesos de 4 bits con computo en float32). No hay informacion sobre datos de entrenamiento, composicion del dataset ni resultados de benchmarks en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `allenai/olmicro-450m-base`; la model card menciona componentes DeltaNet con proyecciones `a_proj` y `b_proj`, aunque no se detalla la arquitectura completa) |
| Parametros totales | 450 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes de contexto) |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con computo en float32; GPTQ en grupos de 32 con una escala en float16 por grupo; `a_proj` y `b_proj` de DeltaNet se mantienen en float16 |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre `mixed-artifact-licenses`; aplica por componente segun `LICENSES.md` |
| Formato de pesos | Formato propietario `q4f32_1` para el motor melatonin (WebGPU); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura completa del modelo base `allenai/olmicro-450m-base`, mas alla de la referencia a capas DeltaNet con proyecciones `a_proj` y `b_proj` que se conservan en float16 durante la cuantizacion. Se trata, por tanto, de una arquitectura que combina mecanismos de atencion con componentes de tipo recurrente/lineal, si bien la documentacion disponible no permite confirmar la composicion exacta ni el numero de capas o cabezas. La model card si menciona "las otras 12" capas ademas de las 3 con neuronas de atencion ajustadas, lo que implica al menos 15 capas.

No se proporcionan datos sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO o tecnicas similares. Lo que si se documenta es el proceso de interpretabilidad y cuantizacion: el script `browser-runtime/convert_q4_artifacts.py` de `stdlogits/drowse.ai` convierte los pesos origen a 4 bits con GPTQ, y las lentes R y S se ajustan sobre activaciones del modelo usando FineWeb-Edu (`sample-10BT`, revision `87f09149`). Las neuronas de atencion se ajustan en 3 capas mediante analisis de componentes independientes sobre claves y consultas de cada cabeza, a partir de 1200 pasajes de 256 tokens; en las otras 12 capas se registran los tokens que activan cada neurona. Los manifiestos de cada paquete registran el corpus exacto y su hash.

## Capacidades

- Generacion de texto por completado sin ajuste instructivo (modelo base, no sigue instrucciones de forma fiable).
- Inferencia en el navegador mediante WebGPU a traves del motor melatonin.
- Contexto configurable de 2048 y 4096 tokens.
- Lectura y direccion de representaciones internas durante la generacion: lentes R (que direccion predispone al modelo a decir) y S (que tokens de entrada parece haber leido).
- Inspeccion de neuronas de atencion: direcciones ajustadas por ICA en 3 capas y tokenizacion por neurona en las 12 restantes.
- Modulacion de la generacion mediante variedades de conceptos incluidas en el paquete de geometria.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible (no declarado).

## Casos de uso

- Experimentos de interpretabilidad en el navegador: las lentes R y S y las neuronas de atencion permiten inspeccionar que direcciones de activacion y que tokens de entrada influyen en una generacion determinada sin salir del navegador, lo que resulta adecuado para docencia y prototipado de tecnicas de mecanicistica interpretativa.
- Modulacion de comportamiento en tiempo real: las variedades de conceptos del paquete de geometria permiten desplazar las activaciones hacia un concepto concreto y observar el efecto en la salida, util como herramienta de experimentacion controlada.
- Demos interactivas de bajo coste: al ejecutarse en WebGPU sobre el equipo del usuario, el modelo no requiere servidor ni infraestructura de GPU, lo que lo hace apropiado para demos publicas de generacion de texto con un presupuesto minimo.
- Aplicaciones privadas sin salida de datos: al correr en el dispositivo, los prompts y las salidas no abandonan el navegador, adecuado para prototipos sobre textos sensibles siempre que se asuma la calidad limitada de un modelo de 450 millones de parametros.
- Generacion de completados con contexto medio (2048-4096 tokens): util para autocompletado de parrafos o documentos cortos en herramientas locales, sin expectativas de seguir instrucciones complejas.
- Base para investigacion sobre cuantizacion y verificacion de artefactos: el repositorio documenta el proceso GPTQ, los digests SHA-256 y el manifiesto de artefactos, lo que sirve como referencia reproducible para pipelines de empaquetado de modelos para navegador.
- Integracion como componente en estudios de robustez o alineamiento: al poder leer y dirigir activaciones, se usa para analizar sesgos o tendencias de completado en un modelo base pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a WebGPU en el navegador del usuario; no se declara compatibilidad con backends de servidor.
- VRAM: los pesos ocupan 4 bits por parametro, con lo que el fichero de pesos ronda los 0.2-0.3 GB; el repositorio completo pesa 0.5 GB. El computo se realiza en float32, por lo que el requisito de memoria de trabajo es mayor que el de los pesos almacenados, pero no se especifica cifra exacta.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con soporte WebGPU (incluidas las integradas modernas y tarjetas de gama media); no se detalla una lista de modelos verificados.
- Opciones de despliegue: motor melatonin (WebGPU) via drowse.ai; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no publicarse pesos en GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Ejecucion en navegador | Notas |
|---|---|---|---|---|---|---|
| `stdlogits/drowse-web-olmicro-450m-base` | 450 M | 2048 / 4096 | `mixed-artifact-licenses` | `q4f32_1` (4 bits) | Si, WebGPU (melatonin) | Incluye paquetes de interpretabilidad (lentes R y S, neuronas de atencion) |
| `allenai/olmicro-450m-base` | 450 M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | No declarada | Modelo base de origen; el artefacto de drowse deriva de el |
| Otros modelos base <= 1 B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones, no mantiene formato conversacional y no debe usarse como asistente sin un ajuste posterior.
- Riesgo de alucinacion y de completados incoherentes propios de un modelo de 450 millones de parametros entrenado sobre texto crudo.
- Idiomas soportados no declarados: no hay garantia de cobertura multilingue ni de un rendimiento aceptable fuera del ingles.
- Licencia `mixed-artifact-licenses`: las condiciones aplican por componente y deben consultarse en `LICENSES.md` antes de cualquier uso comercial o redistribucion; no se puede asumir una licencia permisiva unica.
- Artefacto de navegador: la instalacion recomendada es via drowse.ai, que fija cada descarga a una revision inmutable y verifica SHA-256; una descarga manual pierde esas garantias.
- Formato de pesos propietario (`q4f32_1`) para el motor melatonin: no es directamente consumible por vLLM, llama.cpp u otros backends sin reconversion, lo que limita su portabilidad.
- Contexto maximo de 4096 tokens: insuficiente para tareas de documento largo o conversaciones extensas.
- Interpretabilidad dependiente de los paquetes: las lentes y las neuronas de atencion se ajustan sobre FineWeb-Edu y 1200 pasajes de 256 tokens, por lo que su validez fuera de ese dominio y longitud no esta garantizada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al derivar de un modelo base sin alineamiento, puede reproducir sesgos del corpus de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/allenai/olmicro-450m-base (revision `24b0186980af347b9bad0ffc5b43363fef50892b`)
- drowse.ai: https://drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paquete de atribucion de neuronas de atencion: `packs/attention/ATTRIBUTION.md` (dentro del repositorio)
- Manifiesto de artefactos: `hosted-pack-artifacts.json` (dentro del repositorio)
