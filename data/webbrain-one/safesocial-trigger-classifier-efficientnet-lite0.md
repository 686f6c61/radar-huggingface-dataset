# webbrain-one/safesocial-trigger-classifier-efficientnet-lite0

## Resumen

SafeSocial Trigger Classifier (variante EfficientNet-Lite0) es un clasificador de imágenes multi-etiqueta compacto, distribuido en formato ONNX, desarrollado por webbrain-one como capa de moderación visual y bienestar para su agente de navegador WebBrain. Su tarea es detectar disparadores de comparación social propios de redes tipo Instagram (estatus de lujo, FOMO social, comparación corporal, viajes, etc.) directamente en el dispositivo, antes de que el contenido se renderice en el feed del usuario.

El modelo parte de un backbone `timm/tf_efficientnet_lite0` (1280 dimensiones de características) entrenado de extremo a extremo con etiquetas generadas por un profesor LLM (`qwen3.6-35b-a3b` servido con vLLM). Se distribuye como un único `model.onnx` (opset 17) acompañado de un manifiesto JSON con etiquetas, umbrales por etiqueta y preprocesado, pensado para ejecutarse con ONNX Runtime en CPU, en navegador (WebGPU/WASM) o en móvil.

Su relevancia radica en el enfoque: moderación sensible ejecutada localmente, sin enviar imágenes a servidores, con una taxonomía reducida de 10 etiquetas. No obstante, todas las métricas publicadas son de acuerdo estudiante-profesor, no de verdad humana, y el propio autor señala que falta una evaluación verificada por personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite0 (backbone `timm/tf_efficientnet_lite0`, feature dim 1280) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se distribuye en float32; el manifiesto no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificación visual; las etiquetas están en inglés) |
| Licencia | other (licencia personalizada; consultar términos en el repositorio) |
| Formato de pesos | ONNX (opset 17), entrada `pixel_values` NCHW float32, salida `probabilities` con sigmoide multi-etiqueta |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-Lite0 entrenada de extremo a extremo para clasificación multi-etiqueta con activación sigmoide. La entrada es una imagen RGB redimensionada a 256x256 y recortada al centro a 224x224, normalizada con media y desviación estándar de ImageNet en formato NCHW. La salida es un vector de 10 probabilidades independientes, una por etiqueta, con umbrales específicos por etiqueta ajustados en validación y empaquetados en `safesocial-model.json`.

El entrenamiento utilizó etiquetas generadas por un profesor (`qwen3.6-35b-a3b` ejecutado con vLLM local) sobre una taxonomía reducida. Los datos combinan `kkcosmos/instagram-images-with-captions` (19.991 filas válidas) y una parte de `prithvijaunjale/instagram-images-with-captions` (2.641 filas), para un total de 22.632 filas fusionadas, más un 20% aproximado de datos auxiliares de Karpathy COCO (4.500 filas de entrenamiento), durante 20 épocas. El checkpoint publicado corresponde a la ejecución aux20 de 20 épocas documentada en `paper/core_20k_findings.md`. Dos etiquetas de la taxonomía amplia anterior (`envy` y `financial_fomo`) se eliminaron antes de esta ejecución por ser demasiado subjetivas o demasiado raras en la muestra de imágenes.

## Capacidades

- Clasificación multi-etiqueta de imágenes en 10 categorías: `romance_jealousy`, `social_fomo`, `luxury_status`, `travel_lifestyle`, `body_beauty_comparison`, `achievement_status`, `social_proof_popularity`, `exclusivity_access`, `none` y `uncertain`.
- Detección simultánea de varias etiquetas por imagen mediante salida sigmoide independiente y umbrales por etiqueta.
- Inferencia en el dispositivo con ONNX Runtime: CPU, WebGPU/WASM en navegador y móvil.
- Integración en un pipeline de filtrado previo al renderizado de contenido en feeds sociales.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un clasificador visual.

## Casos de uso

- Moderación de feed en navegador: el modelo se ejecuta con ONNX Runtime Web (WebGPU o WASM) y marca imágenes antes de renderizarlas, permitiendo atenuar o plegar contenido con etiquetas de comparación social sin enviar imágenes a un servidor.
- Filtrado de bienestar en aplicaciones móviles: al ser un EfficientNet-Lite0 de 224x224, cabe en inferencia local en móvil y permite ofrecer al usuario un modo de feed reducido en disparadores de estatus o comparación corporal.
- Extensión de navegador para usuarios: una extensión puede clasificar las imágenes de una página y aplicar reglas definidas por el usuario (por ejemplo, ocultar `luxury_status` o `body_beauty_comparison`) con umbrales ajustables desde el manifiesto JSON.
- Investigación sobre exposición a comparación social: el modelo sirve como etiquetador automático de corpus de imágenes de Instagram para estudios de exposición, siempre que se reporten las métricas como acuerdo con el profesor y no como verdad humana.
- Prototipado de sistemas de recomendación sensibles al bienestar: las 10 etiquetas y sus probabilidades pueden alimentar un reordenador de feed que penalice contenido con alta probabilidad de `social_fomo` o `achievement_status`.
- Control de calidad en pipelines de moderación: como primera etapa rápida en CPU para triaje de imágenes antes de modelos más costosos, aprovechando su bajo coste de inferencia y su formato ONNX portable.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden a acuerdo estudiante-profesor contra el profesor `qwen3.6-35b-a3b`, no a precisión contra verdad humana. El propio autor indica que deben reportarse los dos dominios por separado y no mezclar las cifras de COCO en el benchmark principal de dominio Instagram.

Conjunto de test fusionado principal (dominio Instagram, etiquetado por el profesor):

| Metrica | Valor |
|---|---:|
| Micro F1 | 0.6817 |
| Macro F1 | 0.5126 |
| Exact match | 0.2952 |
| Label accuracy | 0.8684 |

Holdout OOD de Karpathy COCO (500 imágenes, etiquetado por el profesor):

| Metrica | Valor |
|---|---:|
| Micro F1 | 0.6526 |
| Macro F1 | 0.3466 |
| Exact match | 0.5480 |
| Label accuracy | 0.9176 |

Umbrales por etiqueta ajustados en validación y publicados en `safesocial-model.json`:

| Etiqueta | Umbral |
|---|---:|
| romance_jealousy | 0.75 |
| social_fomo | 0.80 |
| luxury_status | 0.45 |
| travel_lifestyle | 0.70 |
| body_beauty_comparison | 0.35 |
| achievement_status | 0.90 |
| social_proof_popularity | 0.60 |
| exclusivity_access | 0.60 |
| none | 0.75 |
| uncertain | 1.00 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un EfficientNet-Lite0 en float32 con entrada 224x224, la huella es de decenas de MB y puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; funciona en CPU con `CPUExecutionProvider` de ONNX Runtime y en navegador con WebGPU o WASM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en dispositivos móviles; el diseño está orientado a inferencia en el dispositivo.
- Opciones de despliegue: ONNX Runtime (Python, C++, móvil), ONNX Runtime Web (WebGPU/WASM) en navegador; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo es un clasificador visual multi-etiqueta específico de una taxonomía de comparación social, y no se aportan alternativas de la misma categoría con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Todas las métricas son acuerdo estudiante-profesor frente a `qwen3.6-35b-a3b`, no precisión contra verdad humana; el autor señala que un conjunto de evaluación verificado por personas sigue siendo la principal pieza ausente.
- El macro F1 es bajo (0.5126 en dominio Instagram y 0.3466 en COCO), lo que indica rendimiento desigual entre etiquetas, especialmente en las raras.
- Los umbrales por etiqueta necesitan revisión humana antes de usarse en afirmaciones de producto, según el propio autor.
- El modelo se declara como ayuda de filtrado controlada por el usuario, no como herramienta diagnóstica, autoridad de moderación ni medida de validez humana.
- La licencia es "other" con términos personalizados; debe revisarse antes de cualquier uso comercial.
- El modelo no predice las etiquetas `envy` ni `financial_fomo`, eliminadas de la taxonomía anterior.
- El dominio de entrenamiento es principalmente Instagram; el rendimiento en COCO (OOD) cae de forma notable en macro F1 y exact match, por lo que no debe asumirse generalización fuera de ese dominio.
- No se documentan sesgos conocidos ni evaluaciones por subgrupos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/safesocial-trigger-classifier-efficientnet-lite0
- WebBrain (producto donde se integra): https://webbrain.one/
- Repositorio de webbrain-one en GitHub: https://github.com/webbrain-one/webbrain
