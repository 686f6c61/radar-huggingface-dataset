# webbrain-one/DeepSeek-V4-Flash-0731-Vision-NVFP4

## Resumen

DeepSeek V4 Flash 0731 Vision NVFP4 es un checkpoint multimodal desarrollado por WebBrain que añade capacidad de visión al modelo de lenguaje DeepSeek V4 Flash 0731. La propuesta conecta el backbone de razonamiento y agentes de DeepSeek con el codificador visual MoonViT-3d extraído de Kimi-K2.6, mediante un proyector PatchMerger entrenado por WebBrain. El resultado es un modelo image-text-to-text que mantiene congelados tanto el backbone de texto como la torre de visión, entrenando únicamente el proyector de 40,1 millones de parámetros que une ambos mundos.

El checkpoint parte de la conversión NVFP4 de MJPansa, que preserva el modelo original de DeepSeek con precisión mixta: los pesos de los expertos enrutados están en NVFP4, mientras que atención, expertos compartidos, cabeza y rutas MTP conservan los formatos de origen descritos en `config.json` y `hf_quant_config.json`. El paquete completo ocupa 176,5 GB y contiene 304.637.403.566 parámetros totales según los safetensors publicados.

La relevancia de este checkpoint es doble: por un lado demuestra una técnica de acoplamiento visión-lenguaje de bajo coste (solo se entrena el proyector, no el backbone), y por otro está optimizado para hardware Blackwell con SGLang como motor de servicio. El autor advierte que no es una arquitectura multimodal estándar de Transformers ni de SGLang, y que requiere un parche de código fuente y un modelo/procesador externos para funcionar. La integración se considera experimental.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone DeepSeek V4 Flash (MoE, según nomenclatura de expertos enrutados) y torre de visión MoonViT-3d; proyector PatchMerger |
| Parametros totales | 304.637.403.566 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; FP8 y otros formatos de origen para atención, expertos compartidos, cabeza y MTP (precisión mixta); torre de visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (48 shards de texto + `vision_tower.safetensors` + `mm_projector.safetensors`) |

## Arquitectura y entrenamiento

El modelo combina tres piezas. El backbone de texto es DeepSeek V4 Flash 0731, que conserva los tensores DSpark/MTP del checkpoint original de DeepSeek. La torre de visión es MoonViT-3d, extraída de Kimi-K2.6 en 329 tensores BF16 y mantenida congelada. El puente entre ambos es un proyector PatchMerger entrenado por WebBrain con 6 tensores BF16 y 40.119.040 parámetros, que ejecuta la secuencia LayerNorm, fusión de parches 2x2, Linear(4608, 4608), GELU y Linear(4608, 4096). Durante el entrenamiento del proyector, tanto el backbone de texto como la torre de visión permanecieron congelados.

La integración preserva los identificadores de enrutamiento de los tokens de texto; las posiciones de imagen reciben identificadores deterministas de una paleta de 64 IDs incluida en el repositorio. El modelo admite un único marcador literal `<image>` y un máximo de 512 tokens de imagen fusionados. El checkpoint de texto es de precisión mixta: los pesos de expertos enrutados están en NVFP4 y el resto de rutas conserva los formatos de origen, por lo que no se trata de un checkpoint íntegramente NVFP4. El paquete incluye un recibo de conversión (`conversion-receipt.json`) y un manifiesto del adaptador de visión (`VISION_ADAPTER_MANIFEST.json`) con hashes SHA-256 verificables.

## Capacidades

- Generación de texto y razonamiento heredados del backbone DeepSeek V4 Flash 0731.
- Comprensión de imágenes: capturas de pantalla, gráficos, paneles de control y editores enriquecidos, orientada a agentes de navegador.
- Integración de un marcador `<image>` por petición, con hasta 512 tokens de imagen fusionados.
- Preservación de los identificadores de enrutamiento de tokens de texto y asignación determinista de IDs de enrutamiento a posiciones de imagen.
- Soporte de los tensores DSpark/MTP del checkpoint original de DeepSeek.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no confirmadas explícitamente en la información disponible, aunque el backbone de origen está descrito por el autor como orientado a razonamiento y agentes.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Agentes de navegador que interpretan el estado visual de la web: el modelo puede procesar capturas de pantalla para localizar controles, leer paneles de control y entender editores enriquecidos, que es precisamente el escenario para el que WebBrain lo construyó.
- Automatización de tareas sobre gráficos y dashboards: al recibir una imagen de un panel, el modelo puede describir tendencias y responder preguntas sobre los datos representados, combinando la percepción visual con el razonamiento del backbone.
- Extracción de información de documentos escaneados o PDFs renderizados como imagen: el marcador `<image>` permite adjuntar una página y formular preguntas sobre su contenido, con el límite de 512 tokens de imagen fusionados.
- Asistencia en edición de contenido visual: el modelo puede razonar sobre la disposición y apariencia de elementos en una captura para guiar acciones posteriores de un agente.
- Evaluación comparativa de modelos abiertos en tareas visión-lenguaje: el checkpoint sirve como referencia para medir el coste y la calidad de añadir visión a un backbone de texto congelado mediante un proyector entrenado.
- Investigación sobre acoplamiento de encoders visuales y backbones MoE: la combinación MoonViT + PatchMerger + DeepSeek V4 Flash es un caso reproducible de entrenamiento de solo proyector con backbone congelado, útil para estudiar transferencia entre modalidades.
- Despliegue en hardware Blackwell con SGLang: entornos que ya operan infraestructura Blackwell pueden servir el modelo con el parche de código y el modelo/procesador externos incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona un benchmark propio de frontera entre modelos abiertos americanos y chinos en el que DeepSeek V4 Flash destacó por su relación calidad-coste, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 176,5 GB y los pesos de texto suman más de 300.000 millones de parámetros en precisión mixta, por lo que se requiere hardware de centro de datos.
- GPU recomendadas: hardware Blackwell, según la model card (tags `blackwell` y `nvfp4`); no se detallan modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del checkpoint y el requisito de NVFP4/Blackwell, no es esperable que quepa en GPU de consumo convencionales.
- Opciones de despliegue: SGLang con modelo y procesador externos y parche de código fuente; no es compatible con Transformers estándar ni con SGLang estándar según el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4 Flash 0731 Vision NVFP4 (este) | 304.637.403.566 | no disponible | Sí (MoonViT-3d + PatchMerger) | other | Hugging Face, 218 descargas, 33 likes |
| DeepSeek V4 Flash 0731 (original) | no disponible | no disponible | No (solo texto) | no disponible | Hugging Face (deepseek-ai) |
| MJPansa DeepSeek V4 Flash 0731 NVFP4 | no disponible | no disponible | No | no disponible | Hugging Face |
| Kimi-K2.6 | no disponible | no disponible | Sí (MoonViT-3d de origen) | no disponible | Hugging Face (moonshotai) |

## Limitaciones y advertencias

- Integración experimental: no es una arquitectura multimodal estándar de Transformers ni de SGLang; requiere parche de código fuente y modelo/procesador externos.
- Estado de construcción incompleto: las pruebas de paridad de texto y de generación de imágenes en hardware Blackwell objetivo con la imagen SGLang aún no se han ejecutado según la model card.
- Soporte limitado de imágenes: un único marcador `<image>` por petición y un máximo de 512 tokens de imagen fusionados.
- Precisión mixta: solo los expertos enrutados están en NVFP4; otras rutas conservan formatos de origen, lo que complica la reproducibilidad exacta del rendimiento.
- Licencia "other": no se especifican términos de uso comercial en la información disponible; es necesario consultar el texto de la licencia antes de un despliegue en producción.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad visual.
- Sesgos conocidos: no documentados en la información disponible.
- Dependencia de hardware Blackwell y SGLang: limita la portabilidad a infraestructuras más convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/DeepSeek-V4-Flash-0731-Vision-NVFP4
- Modelo base NVFP4: https://huggingface.co/MJPansa/DeepSeek-V4-Flash-0731-NVFP4
- Commit del modelo base: https://huggingface.co/MJPansa/DeepSeek-V4-Flash-0731-NVFP4/commit/64d64cd89bc63a66aa46506da89d7821f7491c62
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Kimi-K2.6 (origen de MoonViT-3d): https://huggingface.co/moonshotai/Kimi-K2.6
- Commit de Kimi-K2.6: https://huggingface.co/moonshotai/Kimi-K2.6/commit/7eb5002f6aadc958aed6a9177b7ed26bb94011bb
- WebBrain: https://webbrain.one/
- Blog del benchmark de frontera: https://www.webbrain.one/blog/american-chinese-open-model-frontier-gap-benchmark
- Manifiesto del adaptador de visión: https://huggingface.co/webbrain-one/DeepSeek-V4-Flash-0731-Vision-NVFP4/blob/main/VISION_ADAPTER_MANIFEST.json
- Recibo de conversión: https://huggingface.co/webbrain-one/DeepSeek-V4-Flash-0731-Vision-NVFP4/blob/main/conversion-receipt.json
