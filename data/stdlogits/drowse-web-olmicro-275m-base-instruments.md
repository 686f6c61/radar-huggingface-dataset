# stdlogits/drowse-web-olmicro-275m-base-instruments

## Resumen
Este repositorio contiene los paquetes opcionales de instrumentos para drowse del modelo base Olmicro 275M (familia `stdlogits/drowse-web-olmicro-275m-base`), orientados a ejecución en navegador mediante WebGPU y a tareas de interpretabilidad. No es un conjunto de pesos listo para generación de texto: se trata de artefactos auxiliares (paquetes de lentes) que drowse.ai instala por encima del modelo base.

Los paquetes disponibles son **R lens** y **S lens**, ajustados por drowse sobre las activaciones del modelo. La R lens estima qué dirección de activación dispone al modelo a decir algo; la S lens estima qué tokens de entrada parece haber leído. Ambos fueron entrenados usando el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`) y almacenan matrices y estadísticas ajustadas, no texto del corpus.

Es relevante ahora para desarrolladores que trabajen en interpretabilidad de transformers pequeños 100% cliente: los artefactos se distribuyen con fijación inmutable de revisión y verificación SHA-256 por archivo, lo que facilita auditoría y reproducibilidad en pipelines de análisis de activaciones ejecutados en WebGPU. El tamaño total del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los instrumentos se asocian al modelo base Olmicro 275M; arquitectura del base no detallada en la información disponible) |
| Parametros totales | 275M (según nombre del repositorio y modelo base; no detallado en la model card) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia "other"; ver LICENSES.md por componente) |
| Formato de pesos | artefactos de drowse (matrices ajustadas y estadísticas); no aplica formato estándar de pesos (safetensors/GGUF) |

## Arquitectura y entrenamiento
El repositorio distribuye artefactos de interpretabilidad, no un modelo entrenado desde cero. Las lentes **R** y **S** consisten en matrices y estadísticas ajustadas sobre las activaciones del modelo base `stdlogits/drowse-web-olmicro-275m-base`, según indica la model card. La R lens se orienta a leer "qué dispondría al modelo a decir" una representación interna; la S lens se orienta a estimar qué tokens de entrada parecen haber sido leídos.

El ajuste de las lentes se realizó sobre el dataset **FineWeb-Edu** en su variante `sample-10BT` (revisión `87f09149`). Cada paquete incluye un `ATTRIBUTION.md` con créditos del corpus y un manifiesto que registra el corpus exacto y su hash. Los paquetes no contienen texto del corpus, solo matrices y estadísticas ajustadas. No se detallan en la información disponible hiperparámetros de entrenamiento, número de tokens vistos ni técnicas de ajuste (supervisión, RLHF/DPO, etc.).

## Capacidades
- Generación de texto: no aplicable directamente; el modelo Olmicro 275M base no describe capacidades de generación en la información disponible.
- Interpretabilidad de activaciones: soporte para leer direcciones y conductas propensas del modelo (R lens) e identificar tokens de entrada aparentemente procesados (S lens).
- Ejecución en navegador: los artefactos están diseñados para cargarse mediante drowse.ai, con usuarios web y GPU del cliente vía WebGPU.
- Integración con catálogo drowse: descargas fijadas a revisión inmutable y verificación SHA-256 de cada fichero.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Auditoría educativa de interpretabilidad en navegador: cargar R lens y S lens sobre activaciones de Olmicro 275M y visualizar qué rasgos internos se asocian a un token o frase concreta; útil para talleres porque no requiere backend.
- Análisis de "qué leyó el modelo": aplicar S lens a prompts en los que el base produce respuestas inesperadas para estimar qué tokens de entrada contribuyen más a una decisión, sin salir del entorno cliente.
- Reproducibilidad de experimentos: gracias a la fijación de revisión y verificación SHA-256 por archivo, los investigadores pueden asegurar que los artefactos cargados coinciden exactamente con una versión publicada.
- Demostración de técnicas de atribución en navegador: usar los paquetes para construir notebooks/demos interactivos que muestren cómo funcionan las lentes sobre un transformer de 275M.
- Evaluación de robustez en texto educativo: como las lentes se ajustaron sobre FineWeb-Edu, son adecuadas para explorar el comportamiento interno del modelo con contenido de dominio educativo.
- Tooling de inspección en CI: integrar los manifiestos y hashes en un pipeline que valide los artefactos antes de publicarlos en un catálogo interno de interpretabilidad.
- Prototipado de interfaces WebGPU: servir como caso de prueba para aplicaciones de inspección de modelos en el navegador con artefactos relativamente ligeros (≈0,1 GB).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; se trata de artefactos de interpretabilidad, no de pesos de modelo, por lo que no aplica una estimación de VRAM equivalente a inferencia de texto.
- GPU recomendadas: no disponible; requiere un navegador compatible con WebGPU y una GPU que soporte WebGPU para ejecutar drowse.ai en cliente.
- Cabe en consumer GPU: no disponible como dato cerrado; los artefactos ocupan 0,1 GB y están orientados a ejecución en cliente.
- Opciones de despliegue: drowse.ai (catálogo y carga en navegador); no se indican soportes oficiales para vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponibles comparativas en la información proporcionada; se trata de artefactos de interpretabilidad específicos del modelo base Olmicro 275M y de la aplicación drowse.ai, no de un modelo generativo comparable.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-275m-base-instruments | 275M base (artefactos auxiliares) | no disponible | no disponible | mixed-artifact-licenses | Hugging Face + catálogo drowse.ai |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo generativo ni un conjunto de pesos: son paquetes de instrumentos que deben cargarse sobre `stdlogits/drowse-web-olmicro-275m-base`. No caben esperas de inferencia directa.
- Sesgos conocidos: las lentes se ajustaron sobre FineWeb-Edu, de dominio educativo en inglés, por lo que su comportamiento fuera de ese dominio no está garantizado; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero las lecturas de las lentes son estimaciones estadísticas y pueden interpretarse erróneamente si se presentan como "pruebas" de causalidad.
- Limitaciones de idioma: no disponibles; el idioma de los datos de ajuste es inglés (FineWeb-Edu), pero la model card no especifica idiomas soportados.
- Licencia: `mixed-artifact-licenses`; se aplica por componente y debe revisarse `LICENSES.md` antes de uso comercial o redistribución. No es una licencia abierta estándar y puede bloquear usos empresariales.
- Producción: los ficheros se han de instalar vía drowse.ai, que fija revisión inmutable y verifica SHA-256; otras vías de descarga manual no ofrecen esas garantías.
- Ausencia de datos de rendimiento: no hay benchmarks, latencias ni métricas de calidad publicadas en la información disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base-instruments/blob/main/LICENSES.md
- Aplicación drowse: https://drowse.ai
- Dataset de ajuste FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu (revisión citada en la model card: `87f09149`)
