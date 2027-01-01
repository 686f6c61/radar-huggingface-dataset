# stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments

## Resumen
Repositorio de artefactos auxiliares ("pico instruments") para el modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico`: dos paquetes ópticos de interpretabilidad, denominados R lens y S lens, empaquetados como ficheros de navegador para la aplicación web drowse.ai (WebGPU). El paquete R lens asigna a una dirección del espacio de activaciones la disposición del modelo a producir determinados tokens; el S lens estima qué tokens de entrada parecen haber sido "leídos". Los lentes se ajustaron sobre activaciones del modelo usando una muestra del corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`).

Este repositorio se mantiene únicamente por compatibilidad con copias de drowse.ai abiertas antes de la migración: los paquetes activos residen ahora en el directorio `packs/` del repositorio del modelo base `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico`. No contiene pesos del modelo, sino matrices y estadísticas ajustadas, lo que explica su tamaño reducido (0,2 GB).

No se trata, por tanto, de un modelo generativo autónomo: es un componente de inspección de activaciones que solo tiene sentido junto al modelo base y a la aplicación drowse.ai, que verifica el SHA-256 de cada fichero y fija cada descarga a una revisión inmutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de interpretabilidad; no es un modelo de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no corresponde (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | mixed-artifact-licenses (por componente, según LICENSES.md) |
| Formato de pesos | artefactos de navegador empaquetados para drowse.ai; matriz y estadísticas del ajuste de cada lente |

## Arquitectura y entrenamiento
No es un modelo de lenguaje: es un par de lentes lineales ajustadas sobre las activaciones internas del modelo `drowse-web-sprout-1.1-btga-bgdn-pico`. La R lens mapea una dirección del espacio de activaciones a la tendencia del modelo a verbalizar ciertos tokens; la S lens estima la contribución de los tokens de entrada (qué tokens parece haber "leído" el modelo). No se documenta en la información disponible ni la dimensión de las matrices, ni el método de ajuste, ni el número de muestras/activaciones utilizadas.

El ajuste se realizó sobre el corpus FineWeb-Edu, concretamente `sample-10BT` en la revisión `87f09149`. Cada paquete incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto con el corpus exacto y su hash. Los paquetes contienen únicamente matrices y estadísticas ajustadas; no contienen texto del corpus.

## Capacidades
- Lectura sobre activaciones del modelo base (R lens): estimación de qué tokens tiende a producir el modelo dada una dirección de activación.
- Lectura de atención de entrada (S lens): estimación de qué tokens de entrada el modelo parece haber leído.
- Integración en navegador vía WebGPU, a través de la aplicación drowse.ai.
- Instalación y verificación de integridad automáticas: el catálogo de drowse.ai fija cada descarga a una revisión inmutable y comprueba el SHA-256 de cada fichero.
- No realiza generación de texto, razonamiento, código ni soporte multilingüe por sí mismo: son artefactos de análisis.
- No dispone de tool calling, function calling ni comportamientos de agente propios.

## Casos de uso
- Diagnóstico de comportamiento en front-end: cargar los paquetes en drowse.ai para inspeccionar qué activaciones internas del modelo se inclinan hacia ciertas respuestas, útil para depurar salidas indeseadas durante el desarrollo.
- Análisis de "atención leída": aplicar la S lens para verificar si el modelo está usando realmente las instrucciones del prompt, un chequeo útil en evaluación de robustez frente a distracciones.
- Investigación en interpretabilidad sin infraestructura GPU: los artefactos se ejecutan en el navegador, de modo que un investigador puede reproducir experimentos de lectura de activaciones desde un portátil.
- Verificación de integridad de artefactos en producción: el catálogo de drowse.ai y los hashes SHA-256 permiten auditar que el paquete descargado coincide con el ajuste original, algo relevante en pipelines con requisitos de trazabilidad.
- Soporte de copias heredadas: mantener compatibilidad con instancias de drowse.ai abiertas antes de la migración que aún apuntan a este repositorio.
- Educación y demostraciones: mostrar de forma visual en el navegador cómo se leen direcciones de activaciones y tokens de entrada, sin necesidad de clonar el modelo completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no es aplicable directamente; los artefactos se ejecutan en el navegador sobre la GPU del cliente mediante WebGPU.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el navegador; el modelo base tiene extensión desconocida en la información disponible.
- Cabida en GPU de consumo: depende del modelo base y de la capacidad WebGPU del dispositivo; no disponible.
- Opciones de despliegue: drowse.ai (aplicación web con carga de paquetes y verificación SHA-256) y sus copias heredadas que apuntan a este repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-sprout-1.1-btga-bgdn-pico-instruments | Paquete de lentes de interpretabilidad | no aplicable | no disponible | mixed-artifact-licenses | Repositorio heredado, solo para copias antiguas de drowse.ai |
| drowse-web-sprout-1.1-btga-bgdn-pico | Modelo base con packs en `packs/` | no disponible | no disponible | no disponible | Activo; destino migrado de estos paquetes |
| Altems de interpretabilidad (p. ej. lentes sobre modelos abiertos) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los paquetes están en proceso de obsolescencia: el README indica explícitamente que se conservan solo para copias de drowse.ai abiertas antes de la migración; los packs activos están en `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico`.
- Dependencia crítica de la aplicación: no se documenteda un uso fuera de drowse.ai; el catálogo de la aplicación fija revisión y verifica SHA-256, por lo que instalar manualmente los ficheros perdería esas garantías.
- Licencia por componente (`mixed-artifact-licenses`): los términos pueden variar entre ficheros; es obligatorio leer `LICENSES.md` antes de cualquier redistribución o uso comercial.
- Sesgos y alucinaciones: no evaluados ni documentados en la información proporcionada; las lentes interpretan activaciones y no garantizan una lectura causal fiable de la intención del modelo.
- Corpus de ajuste: las lentes se ajustaron sobre FineWeb-Edu `sample-10BT` (revisión `87f09149`); su comportamiento fuera de ese dominio (p. ej. código, matemáticas) no está validado.
- Idiomas: no disponibles; no se documenta cobertura multilingüe.
- No contiene pesos ni hash propio del modelo base: la compatibilidad debe validarse contra la revisión exacta del modelo base citada por la aplicación.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments
- Repositorio del modelo base con los packs activos: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments/blob/main/LICENSES.md
- Aplicación drowse.ai: https://drowse.ai
- Corpus de ajuste FineWeb-Edu (sample-10BT): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
