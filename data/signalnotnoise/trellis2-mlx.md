# signalNotNoise/trellis2-mlx

## Resumen

`signalNotNoise/trellis2-mlx` es un paquete de pesos cuantizados en formato MLX (bundle formatVersion 2) que convierte los modelos de generación de malla 3D a partir de una imagen `microsoft/TRELLIS.2-4B` y `microsoft/TRELLIS-image-large` para su ejecución en Apple Silicon mediante el paquete Swift `signalnotnoise/trellis.2-mlx-swift`. El problema que resuelve es doble: por un lado, adapta un pipeline de image-to-3D de Microsoft a la pila MLX/Metal, de modo que pueda ejecutarse en macOS sin GPU NVIDIA; por otro, reduce el peso total de 14,97 GB en precisión completa a 8,11 GB mediante cuantización afín Q8 con grupos de 64.

El paquete contiene ocho checkpoints: cinco transformers de flujo, dos decodificadores U-Net dispersos y un decodificador de estructura dispersa que se mantiene en precisión completa. El autor declara validación en un M3 Max con resultados geométricamente equivalentes al bundle sin cuantizar (Chamfer RMS de 0,45 % y 0,39 % de la diagonal del bounding box en los pipelines `512` y `1024_cascade`) y paridad en tiempos. Es relevante para desarrolladores que quieran ejecutar generación de mallas 3D local en equipos Apple, aunque el condicionador de imagen (DINOv3 ViT-L/16 de Meta) no se redistribuye y debe obtenerse aparte.

La licencia del bundle es MIT, heredada de los pesos originales de Microsoft, y el paquete no está afiliado ni a Microsoft ni a Meta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 8,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TRELLIS.2 con 5 flow transformers, 2 decodificadores U-Net dispersos y 1 decodificador de estructura dispersa en precisión completa |
| Parametros totales | No disponible de forma explicita; el nombre del modelo base es TRELLIS.2-4B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo image-to-3D, no de texto) |
| Tipos de cuantizacion | Q8 afín con grupos de 64 en 7 de los 8 checkpoints; el decodificador de estructura dispersa sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Bundle MLX (manifest.json, normalization.json, pipeline.json y directorio weights/) |
| Tamano del repo | 8,1 GB |
| Libreria | mlx |
| Pipeline | image-to-3d |
| Condicionador externo | DINOv3 ViT-L/16 de Meta (no incluido, gated) |

## Arquitectura y entrenamiento

El bundle es una conversión de los pesos de `microsoft/TRELLIS.2-4B` (snapshot `af44b45f2e35a493886929c6d786e563ec68364d`) y de `microsoft/TRELLIS-image-large`, usado como decodificador de estructura dispersa. La arquitectura subyacente combina transformadores de flujo para la generación y decodificadores U-Net dispersos para refinar la representación; el runtime Swift orquesta los ocho checkpoints según el pipeline seleccionado (`512` o `1024_cascade`). La cuantización se aplica con ámbito declarado en cabeceras `quantization_scope`: `transformer_blocks` en los cinco flow transformers y `sparse_unet_decoder` en los dos U-Net dispersos. El decodificador de estructura dispersa se mantiene en el layout de precisión completa y nunca se cuantiza.

La conversión se realizó con un convertidor en NumPy puro (`scripts/convert_weights.py --quantize 8`) del repositorio del runtime, y el layout empaquetado está verificado contra `quantized_matmul` de MLX en los tests de ese repositorio. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre si hubo RLHF o DPO en el modelo original; la model card no lo detalla. La validación de producción reportada se hizo en un M3 Max con la CLI en modo Release, semilla 42 y un cutout de silla de TripoSR, midiendo Chamfer RMS y tiempos en los pipelines `512` y `1024_cascade`.

## Capacidades

- Generación de mallas 3D a partir de una única imagen (pipeline image-to-3D).
- Dos pipelines de generación: `512` y `1024_cascade`, con niveles de detalle distintos.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con el paquete Swift `trellis.2-mlx-swift` y con Mesquette.
- Exportación a GLB mediante la CLI (`--generate <bundle> <dino.safetensors> <image> <out.glb>`).
- Verificación de integridad mediante `checksums.sha256`.
- No se documentan capacidades de texto, tool calling, agentes ni multilingües; el modelo es exclusivamente de visión a 3D.

## Casos de uso

- Prototipado rápido de activos 3D en macOS: un desarrollador con un Mac con Apple Silicon puede generar una malla GLB a partir de una foto de producto usando la CLI del runtime, sin depender de GPU NVIDIA ni de servicios en la nube.
- Integración en una app de escritorio nativa de macOS: el bundle se carga desde Swift con `trellis.2-mlx-swift`, de modo que la generación 3D ocurre en local y los datos del usuario no salen del equipo.
- Generación de assets para videojuegos o escenas AR quick-look: el pipeline `512` produce mallas más ligeras adecuadas para previsualización, mientras que `1024_cascade` aporta mayor detalle para assets finales.
- Reconstrucción de objetos para impresión 3D: a partir de una captura del objeto, se obtiene una malla exportable a GLB que puede convertirse a STL y repararse antes de imprimir.
- Pruebas de investigación en pipelines image-to-3D sobre Apple Silicon: el formato bundle con `manifest.json`, `normalization.json` y `pipeline.json` facilita reproducir experimentos con una semilla fija (la validación del autor usa la semilla 42).
- Evaluación comparativa de cuantización: al incluir el autor medidas de Chamfer RMS frente al bundle en precisión completa, el paquete sirve como referencia para estudiar el impacto de Q8 group-64 en pipelines generativos 3D.
- Pipeline de escritorio dentro de Mesquette: aplicaciones que ya usan esa integración pueden incorporar generación 3D local como funcionalidad adicional sin cambiar de framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos aportados por el autor son de validación geométrica y de memoria:

| Metrica | Valor |
|---|---|
| Chamfer RMS (pipeline 512) frente a precisión completa | 0,45 % de la diagonal del bounding box |
| Chamfer RMS (pipeline 1024_cascade) frente a precisión completa | 0,39 % de la diagonal del bounding box |
| Peso total del bundle cuantizado | 8.106.895.566 bytes |
| Peso en precisión completa | 14.967.462.750 bytes |
| Paridad de tiempos frente al bundle sin cuantizar | Si, según el autor |

No se han facilitado cifras de latencia absoluta, throughput ni comparación con otros modelos image-to-3D.

## Requisitos de hardware

- El bundle ocupa 8,1 GB en disco; la inferencia requiere cargar los ocho checkpoints y, adicionalmente, el condicionador DINOv3 ViT-L/16 externo.
- VRAM o memoria unificada estimada: no disponible de forma explícita; el autor valida en un M3 Max, por lo que se necesita un equipo Apple Silicon con memoria unificada holgada para cargar el bundle más el condicionador.
- GPU recomendadas: Apple Silicon (validado en M3 Max). No hay datos de ejecución en A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Metal.
- Compatibilidad con GPU de consumo: si, en Macs con Apple Silicon; no se documenta soporte en GPUs consumer de NVIDIA o AMD.
- Opciones de despliegue: runtime Swift `signalnotnoise/trellis.2-mlx-swift` (CLI en modo Release) e integración Mesquette. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo 3D.
- Latencia y throughput: no disponibles; el autor solo afirma paridad de tiempos respecto al bundle en precisión completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signalNotNoise/trellis2-mlx (este bundle) | Base TRELLIS.2-4B; 8,1 GB en Q8 | No aplica | Chamfer RMS 0,39-0,45 % frente a FP | MIT | Hugging Face, 0 descargas |
| microsoft/TRELLIS.2-4B | 4B (según nombre) | No aplica | Referencia de precisión completa | MIT | Hugging Face |
| microsoft/TRELLIS-image-large | No disponible | No aplica | Usado aquí como decodificador de estructura dispersa | MIT | Hugging Face |
| TripoSR | No disponible | No aplica | Usado por el autor como imagen de prueba (cutout de silla) | No disponible en la información | No disponible en la información |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks cruzados entre ellos.

## Limitaciones y advertencias

- El condicionador DINOv3 ViT-L/16 de Meta no se redistribuye: es un modelo con acceso restringido (gated) y licencia propia, y debe obtenerse con una cuenta de Hugging Face. Sin él, el runtime no puede generar mallas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta; no hay evidencia de uso en producción por terceros.
- La validación se limita a un M3 Max, una semilla (42) y un único caso (cutout de silla de TripoSR); no hay pruebas de robustez con otras entradas, objetos o resoluciones.
- El pipeline `1024_cascade` y el bundle completo exigen memoria unificada considerable; no se documentan requisitos mínimos de RAM.
- No se han publicado métricas de calidad perceptual ni de benchmarks estándar; el único criterio geométrico es el Chamfer RMS frente al modelo sin cuantizar.
- La cuantización Q8 group-64 puede introducir degradaciones no medidas en casos distintos al validado.
- La licencia MIT cubre los pesos de Microsoft según el autor, pero el uso del condicionador DINOv3 queda sujeto a la licencia de Meta, que puede restringir el uso comercial.
- El proyecto no está afiliado a Microsoft ni a Meta; la procedencia del bundle depende de las verificaciones del autor y de `checksums.sha256`.

## Enlaces

- Hugging Face: https://huggingface.co/signalNotNoise/trellis2-mlx
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Decodificador de estructura dispersa: https://huggingface.co/microsoft/TRELLIS-image-large
- Runtime Swift: https://github.com/signalnotnoise/trellis.2-mlx-swift
- Condicionador externo (gated): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Documentación del runtime citada: `docs/PLAN.md` y `docs/wiki/04-Memory-and-Performance.md` en el repositorio del runtime.
