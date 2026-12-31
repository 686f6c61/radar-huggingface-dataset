# stdlogits/drowse-web-gpt2-base

## Resumen

`drowse-web-gpt2-base` es un checkpoint de GPT-2 base (124,4 millones de parametros) publicado por el usuario `stdlogits` como artefacto de soporte para [drowse.ai](https://drowse.ai), una aplicacion que ejecuta el modelo en el navegador mediante WebGPU y lo lee e interviene a nivel de flujo residual durante la generacion. El modelo deriva directamente de `openai-community/gpt2` y conserva su arquitectura original, su tokenizador y su ventana de contexto de 1024 tokens, pero redistribuye los pesos en `float16` con computo en `float32` para reducir el coste de descarga y ejecucion en cliente.

Su interes no reside en la calidad de generacion —es un GPT-2 base sin ajuste por instrucciones—, sino en el enfoque de interpretabilidad y control asociado: el repositorio incluye un paquete de geometria (`packs/`) con estadisticas neutras, variedades conceptuales por contexto y neuronas de atencion (direcciones de claves, consultas y salidas ajustadas por analisis de componentes independientes sobre 1.200 pasajes de 256 tokens). Ademas, el autor publica el motor de inferencia WebGPU (`melatonin`) y los scripts de conversion y verificacion de digests, lo que convierte al proyecto en una pieza relevante para quien trabaja en IA interpretable ejecutable en dispositivo.

Con 163 descargas y licencia compuesta (`mixed-artifact-licenses`, que aplica por componente), el modelo esta pensado como base de investigacion y como motor de una aplicacion concreta, no como un modelo listo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 base de OpenAI) |
| Parametros totales | 124.439.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | pesos en float16 con computo en float32; no se documentan formatos GGUF ni int8/int4 |
| Idiomas soportados | no disponible (el modelo base original es principalmente ingles) |
| Licencia | `mixed-artifact-licenses` (otra; aplica por componente segun `LICENSES.md`) |
| Formato de pesos | safetensors (checkpoint de Transformers) |

## Arquitectura y entrenamiento

Es un GPT-2 base estandar: transformer causal solo decoder con atencion multi-cabeza y capas de feed-forward, 12 capas, 12 cabezas y un ancho de 768, lo que da los 124,4 millones de parametros reportados por los metadatos del Hub. No hay innovaciones arquitectonicas propias: el autor documenta explicitamente que los pesos provienen de la revision `607a30d783dfa663caf39e06633721c8d4cfcd7e` de `openai-community/gpt2`, convertidos a float16 mediante el script `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`. No se ha realizado entrenamiento adicional, ajuste por instrucciones, RLHF ni DPO.

La parte diferencial son los artefactos de interpretabilidad que acompanan a los pesos. El repositorio incluye un paquete de geometria central con estadisticas neutras y variedades conceptuales por defecto para cada contexto, ajustadas con el motor `melatonin` mediante el script `webui/scripts/build-hosted-whitener.mjs`, y un paquete `packs/attention` con neuronas de atencion: direcciones ajustadas a claves, consultas y salidas de cada cabeza mediante analisis de componentes independientes (ICA), sumables de forma exacta a lo que la cabeza calcula. Se indica que el modelo se lee en el flujo residual y que no incluye paquetes de lentes ni de unidades. No se documenta el corpus de preentrenamiento original de GPT-2 en esta ficha; los 1.200 pasajes de 256 tokens citados corresponden al ajuste de las neuronas de atencion, con atribucion en `packs/attention/ATTRIBUTION.md`.

## Capacidades

- Generacion de texto autorregresiva en modo completado crudo (modelo base, no ajustado a instrucciones).
- Lectura e intervencion en el flujo residual durante la generacion, con estadisticas neutras y variedades conceptuales por contexto.
- Analisis de cabezas de atencion mediante neuronas ICA que descomponen claves, consultas y salidas.
- Ejecucion en cliente via WebGPU a traves del motor `melatonin`, con descargas fijadas a revisiones inmutables y verificacion SHA-256 por fichero.
- Integracion con el ecosistema Transformers (`library_name: transformers`) y compatibilidad con text-generation-inference y endpoints.
- No se documentan tool calling, capacidad de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de interpretabilidad mecanistica: usar las neuronas de atencion y las variedades conceptuales incluidas para estudiar que direcciones del flujo residual correlacionan con conceptos concretos, reproduciendo los ajustes con los scripts publicados.
- Control de generacion en navegador: integrar el checkpoint en una aplicacion WebGPU que lea y modifique la activacion en el flujo residual durante la decodificacion, sin necesidad de servidor.
- Educacion y demostraciones interactivas: mostrar en una pagina web como un transformer de 124 millones de parametros calcula y distribuye representaciones, aprovechando el contexto de 1024 tokens y el tamano de repo de 0,8 GB.
- Experimentos de steering conductual: comparar salidas con y sin intervencion sobre las direcciones de atencion para medir el efecto de desplazar representaciones en una tarea de completado.
- Prototipado rapido de pipelines de texto: servir el modelo con TGI o Transformers como linea base ligera de completado en tareas de generacion corta (menos de 1024 tokens).
- Reproducibilidad de artefactos: auditar la cadena de custodia (revision del checkpoint fuente, script de conversion a float16, digests de ficheros) para validar un flujo de distribucion de pesos verificable.
- Analisis comparativo de cabezas: extraer las direcciones ICA por cabeza y correlacionarlas con fenomenos gramaticales o de copia, dado que las neuronas suman exactamente el computo de la cabeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,25 GB para los pesos en float16 y del orden de 0,5 GB con activaciones y cache KV para 1024 tokens; el computo en float32 aumenta ligeramente el uso de memoria temporal.
- GPU recomendadas: cualquier GPU con soporte WebGPU o CUDA de gama media y alta; para servidor, A100 o H100 son sobredimensionadas, y una RTX 4090, L4 o T4 resultan adecuadas.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta dedicada con al menos 1 GB de VRAM, e incluso en iGPU con WebGPU.
- Opciones de despliegue: motor propio `melatonin` sobre WebGPU, Transformers, text-generation-inference (el repositorio esta marcado como endpoints-compatible) y aplicacion de escritorio drowse.ai, que instala los pesos desde su catalogo con verificacion SHA-256.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/drowse-web-gpt2-base` | 124,4 M | 1024 | base GPT-2 sin ajuste; no se publican benchmarks | `mixed-artifact-licenses` | Hugging Face y catalogo de drowse.ai |
| `openai-community/gpt2` | 124,4 M | 1024 | base original; mismo comportamiento de completado | MIT | Hugging Face |
| `gpt2-medium` | 355 M | 1024 | mayor capacidad, mas coste de inferencia | MIT | Hugging Face |
| Pythia-160M | 160 M | 2048 | base interpretable con checkpoints intermedios | Apache-2.0 | Hugging Face |

Frente al GPT-2 original, el valor anadido es la conversion a float16, el empaquetado de artefactos de interpretabilidad y la verificacion de integridad; el comportamiento de generacion es el del modelo base de OpenAI.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no seguira ordenes ni mantendra un rol de asistente de forma fiable.
- Riesgo de alucinacion alto en tareas factuales, agravado por los 124 millones de parametros y por una ventana de contexto de solo 1024 tokens.
- Idiomas soportados no documentados; con GPT-2 base cabe esperar un dominio mayoritario del ingles y un rendimiento pobre en castellano.
- Sesgos heredados del corpus de preentrenamiento de GPT-2 (toxicidad, estereotipos de genero y raza) sin mitigaciones documentadas.
- Licencia compuesta `mixed-artifact-licenses`: las condiciones aplican por componente y deben revisarse en `LICENSES.md` antes de cualquier uso comercial; no se garantiza que todo el repositorio sea apto para produccion.
- Los paquetes de lentes y de unidades no estan incluidos; las neuronas de atencion se descargan despues de los pesos.
- Los pesos en float16 pueden introducir pequenas divergencias numericas respecto al checkpoint original en float32.
- Las descargas deben fijarse a revisiones inmutables y verificarse por SHA-256; usar revisiones no fijadas rompe la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gpt2-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gpt2-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
