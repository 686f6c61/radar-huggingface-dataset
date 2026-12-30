# sebekblessing/klein-4b-ane

## Resumen

`sebekblessing/klein-4b-ane` es una conversión a Core ML del modelo de generación de imágenes texto-a-imagen FLUX.2 [klein] 4B de Black Forest Labs, cuantizado a INT8 y empaquetado en bundles `.mlmodelc` para ejecutarse sobre la Apple Neural Engine (ANE) en iOS. Lo publica el usuario sebekblessing como complemento opcional de su propio repositorio `sebekblessing/klein-4b-gpu`, que aporta el lector de prompts Qwen3-4B, el codificador/decodificador TAE, el tokenizador y un fallback en GPU Metal para edición y trabajos con LoRA.

El problema que resuelve es llevar un modelo de difusión de 4B parámetros a dispositivos iOS aprovechando la NPU de Apple, evitando ejecutar todo el grafo en la GPU Metal. El modelo se divide en cinco bundles que reparten los `double_blocks` y `single_blocks` del transformer, más un módulo de preparación que corre en CPU (`cpuOnly`) y se descarga antes de cargar los bloques principales. El repositorio ocupa 3,9 GB y la licencia declarada es Apache 2.0.

Es relevante porque permite inferencia local de FLUX.2 [klein] 4B en iPhone/iPad con un footprint de memoria pico de ~5,38 GB a 768×768, lo que exige firmar la app con una cuenta de Apple Developer de pago y los entitlements `com.apple.developer.kernel.increased-memory-limit` y `extended-virtual-addressing`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FLUX.2 [klein] 4B) convertido a Core ML, con bloques `double_blocks` y `single_blocks`; no disponible el detalle interno exacto de la arquitectura base |
| Parametros totales | 4B (segun el nombre del modelo base FLUX.2-klein-4B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (modelo texto-a-imagen; el prompt se procesa con Qwen3-4B en el repo `klein-4b-gpu`) |
| Tipos de cuantizacion | INT8 per-channel con activaciones en 16 bits (W8A16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` (bundles compilados), con `manifest.json` y checksums SHA-256 |

Desglose de los bundles:

| Bundle | Funcion | Tamano |
|---|---|---|
| `files/klein_ane_w8_prep.mlmodelc/` | `time_in`, modulaciones y `txt_in` (ejecucion `.cpuOnly`) | ~187 MB |
| `files/klein_ane_w8_p0.mlmodelc/` | `img_in` + `double_blocks[0..2]` | ~704 MB |
| `files/klein_ane_w8_p1.mlmodelc/` | `double_blocks[3..4]` + `single_blocks[0..3]` | ~938 MB |
| `files/klein_ane_w8_p2.mlmodelc/` | `single_blocks[4..11]` | ~938 MB |
| `files/klein_ane_w8_p3.mlmodelc/` | `single_blocks[12..19]` + `final_linear` | ~939 MB |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo base; únicamente describe la conversión a Core ML. FLUX.2 [klein] 4B es un modelo texto-a-imagen de 4B parámetros desarrollado por Black Forest Labs, y esta versión es un finetune/derivado publicado por sebekblessing con el tag `base_model:finetune` sobre `black-forest-labs/FLUX.2-klein-4B`.

La innovación técnica destacable de esta ficha es el particionado del grafo para ANE: el módulo de preparación (`time_in`, modulaciones, `txt_in`) ejecuta en `.cpuOnly` mediante Accelerate/BNNS y se descarga antes de cargar los bloques `p0..p3`, lo que minimiza el pico de memoria y evita los bloqueos de compilación JIT de MPSGraph y los problemas de `S=1` en Conv2d sobre ANE. Los bloques del transformer se reparten secuencialmente y se cuantizan a INT8 per-channel con activaciones FP16 (W8A16). El repositorio incluye el script exportador `build/export_klein_ane.py`.

## Capacidades

- Generación de imágenes texto-a-imagen (T2I) a través de Core ML sobre ANE en iOS.
- Modo edición de imagen (`NT=4736`), que por defecto corre en la GPU Metal 4 y se puede forzar a ANE con la variable de entorno `KLEIN_ANE_ALLOW_EDIT=1`.
- Procesamiento de prompts mediante el lector Qwen3-4B incluido en el repositorio complementario `sebekblessing/klein-4b-gpu`.
- Codificación y decodificación latente mediante TAE (proporcionado por `klein-4b-gpu`).
- Compatibilidad con trabajos de LoRA a través del fallback de GPU Metal del repositorio complementario.
- Ejecución local en dispositivo, sin dependencia de servicios en la nube.
- Lista de descarga gestionada mediante `manifest.json` con checksums SHA-256 para verificar la integridad de cada bundle.

## Casos de uso

- Generación de imágenes offline en apps de iOS: integrar los cinco bundles `.mlmodelc` en una app nativa firmada con el entitlement de memoria extendida para generar imágenes de 768×768 sin conexión a internet.
- Edición de imágenes en el dispositivo con el modo edición (`NT=4736`) apoyado en la GPU Metal 4, útil para apps de retoque o modificación guiada por prompt en iPhone/iPad.
- Prototipos de privacidad en el borde: escenarios donde el prompt y la imagen no deben salir del dispositivo, aprovechando que la inferencia se ejecuta íntegramente en local sobre ANE.
- Personalización con LoRA: aprovechar el fallback Metal y el soporte LoRA del repositorio `klein-4b-gpu` para adaptar estilos concretos (por ejemplo, estilos de marca) en aplicaciones de creación de contenido.
- Pipelines de generación por lotes en macOS/iOS para diseñadores: usar los checksums SHA-256 del `manifest.json` paraValidar la descarga de pesos en entornos de producción y automatizar la instalación de los bundles.
- Evaluación de compresión INT8 en hardware de Apple: usar esta conversión como banco de pruebas para medir el impacto de W8A16 sobre la calidad de imagen y sobre el uso del ANE frente a la GPU Metal.
- Distribución de pesos a través del repositorio: los desarrolladores pueden descargar solo los bundles que necesiten (por ejemplo, T2I de 768×768) según los recursos del dispositivo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es el pico de memoria: ~5,38 GB para T2I a 768×768 sobre ANE.

## Requisitos de hardware

- VRAM/memoria pico estimada: ~5,38 GB en T2I a 768×768 sobre ANE.
- Hardware objetivo: Apple Neural Engine en dispositivos iOS.
- Requisito de firma: app firmada con cuenta de Apple Developer de pago, con los entitlements `com.apple.developer.kernel.increased-memory-limit` y `extended-virtual-addressing`.
- Ejecución parcial en CPU: `klein_ane_w8_prep.mlmodelc` corre en `.cpuOnly` (Accelerate/BNNS).
- Fallback GPU: el modo edición (`NT=4736`) usa GPU Metal 4 por defecto; se puede forzar ANE con `KLEIN_ANE_ALLOW_EDIT=1`.
- Tamaño en disco: repositorio de 3,9 GB distribuido en cinco bundles `.mlmodelc`.
- Opciones de despliegue: Core ML en iOS (formato `.mlmodelc`), más el ecosistema del repositorio complementario `sebekblessing/klein-4b-gpu` para tokenizador, Qwen3-4B, TAE y fallback Metal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sebekblessing/klein-4b-ane` (esta ficha) | 4B | no disponible | sin benchmarks publicados; pico ~5,38 GB a 768×768 en ANE | Apache 2.0 | Core ML `.mlmodelc` en Hugging Face |
| `black-forest-labs/FLUX.2-klein-4B` | 4B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun esta ficha) | Hugging Face |
| `sebekblessing/klein-4b-gpu` | 4B + Qwen3-4B para prompt | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- No es un modelo independiente: requiere el repositorio `sebekblessing/klein-4b-gpu` para el lector de prompts, el TAE, el tokenizador y el fallback Metal.
- Requisito de cuenta de Apple Developer de pago y entitlements específicos para superar el límite de memoria en iOS; sin ello no se puede alcanzar el pico de ~5,38 GB.
- La cuantización INT8 per-channel con activaciones FP16 (W8A16) puede degradar la calidad de imagen frente a los pesos originales; no se han publicado evaluaciones cuantitativas de esa degradación.
- El modo edición no usa ANE por defecto; el override `KLEIN_ANE_ALLOW_EDIT=1` puede acarrear los problemas de `S=1` en Conv2d sobre ANE mencionados por el autor.
- `klein_ane_w8_prep.mlmodelc` se ejecuta en CPU, por lo que introduce una fase fuera del ANE.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo.
- El repositorio no tiene descargas ni likes registrados; el ecosistema y la documentación de terceros son limitados.
- Verificar siempre la integridad de cada bundle usando los SHA-256 del `manifest.json` antes de cargarlo.
- Licencia Apache 2.0 declarada; conviene confirmar las condiciones del modelo base FLUX.2 [klein] 4B antes de un uso comercial en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebekblessing/klein-4b-ane
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio complementario (Qwen3-4B, TAE, tokenizador, fallback Metal): https://huggingface.co/sebekblessing/klein-4b-gpu
