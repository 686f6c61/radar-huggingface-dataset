# signalNotNoise/triposr-mlx

## Resumen
`signalNotNoise/triposr-mlx` es una conversion de pesos del modelo TripoSR de Stability AI y Tripo AI al formato y layout que consume el runtime MLX Swift dentro del proyecto apple-mlx-foundations. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es un empaquetado de inferencia que remapea claves y layouts del checkpoint original para que los modulos Swift puedan cargarlo verificando formas y rechazando claves no usadas.

El modelo resuelve la tarea de image-to-3D: a partir de una imagen en color genera una malla tridimensional, lo que lo hace relevante para desarrolladores que quieren ejecutar reconstruccion 3D en el ecosistema Apple (Swift/MLX) sin depender de Python. La conversión fija la revision upstream `5b521936b01fbe1890f6f9baed0254ab6351c04a` y publica el artefacto canonico `triposr_swift_ready.safetensors` junto con ficheros de procedencia, checksums y resumenes de validacion.

El repo ocupa 1.7 GB, se distribuye bajo licencia MIT (heredada del release upstream) y no declara idiomas porque su entrada es una imagen y su salida una malla 3D, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo upstream TripoSR, pipeline image-to-3d) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es `triposr_swift_ready.safetensors` sin variantes cuantizadas declaradas |
| Idiomas soportados | no disponible (no aplica: entrada visual) |
| Licencia | MIT (upstream TripoSR: MIT, Copyright (c) 2024 Tripo AI & Stability AI) |
| Formato de pesos | safetensors (`triposr_swift_ready.safetensors`, layout remapeado para Swift/MLX) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo upstream ni datos de entrenamiento; se limita a indicar que se trata de una conversion de formato y layout del checkpoint de `stabilityai/TripoSR`, sin entrenamiento ni fine-tuning adicional. La conversion esta fijada a la revision upstream `5b521936b01fbe1890f6f9baed0254ab6351c04a` y se documenta en `provenance.json`, que registra hashes del checkpoint upstream, del pack intermedio y de los ficheros derivados, asi como commits de codigo y entorno.

El proceso de conversion genera un pack intermedio `triposr_mlx.safetensors` con las claves upstream antes del remapeo, que no se publica y solo existe entre los dos scripts de conversion. El artefacto final remapea claves y layouts para los modulos Swift; el cargador verifica formas y rechaza claves no utilizadas. La validacion publicada incluye paridad de tensores Python-Swift (tokens, backbone, triplanes, densidad y color) con correlacion alta pero no bit-exacta, y un smoke test end-to-end de malla en Swift. El horneado de texturas y la eliminacion de fondo no estan incluidos en la ruta Swift; esos pasos quedan cubiertos por el `run.py` de Python.

## Capacidades
- Generacion de malla 3D a partir de una imagen (pipeline image-to-3d).
- Carga en runtime MLX Swift mediante `ThreeDGenerationRuntime` con configuracion `.tripoSR(weightsURL:)`.
- Carga directa del runtime query-only mediante `TripoSRModel.loadWeights(from:)` en el paquete Swift `TripoSR`.
- Verificacion de integridad mediante `checksums.sha256` (SHA-256 de todos los ficheros del bundle excepto el propio fichero de checksums).
- Reproducibilidad de la conversion mediante `reproduce_export.py` a partir del checkpoint upstream.
- No se declaran capacidades de texto, codigo, tool calling, agentes, multilingue, vision general, audio ni modo de razonamiento.

## Casos de uso
- Prototipado 3D en apps Apple: integrar `ThreeDGenerationRuntime` en una app Swift para convertir una foto de producto en una malla preliminar y previsualizarla en SceneKit o RealityKit, aprovechando que el runtime es nativo MLX Swift.
- Herramientas de diseno internas en macOS: generar borradores de malla a partir de bocetos o fotos de referencia para iterar rapidamente antes de modelado manual, con la ventaja de no requerir un entorno Python.
- Catalogos de e-commerce: producir representaciones 3D basicas de articulos a partir de fotografias existentes para vistas interactivas, aceptando que el horneado de texturas debe hacerse por la ruta Python.
- Educacion y demo tecnica: mostrar en un curso o taller el flujo completo image-to-3D en Swift, usando `validation/mesh-smoke.json` y `validation/parity-summary.json` como evidencia reproducible.
- Investigacion en reconstruccion 3D: usar el bundle como punto de partida verificado (checksums y procedencia) para experimentos de paridad numerica entre implementaciones Python y Swift.
- Pipelines de assets para videojuegos o AR: generar mallas de baja fidelidad para blockouts y luego refinar en herramientas de modelado, siempre que el equipo asuma la ausencia de eliminacion de fondo en la ruta Swift.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento son los resumenes de validacion del propio bundle: paridad de tensores Python-Swift con correlacion alta (no bit-exacta) y un smoke test de malla en Swift, sin metricas numericas publicadas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada; el repo pesa 1.7 GB, lo que da una cota inferior del espacio de pesos en memoria.
- GPU recomendadas: no disponible; el runtime objetivo es MLX Swift, orientado a hardware Apple (Apple Silicon), aunque la model card no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con GPUs NVIDIA ni con CUDA.
- Opciones de despliegue: runtime MLX Swift del proyecto apple-mlx-foundations; ruta Python upstream (`run.py`) para horneado de texturas y eliminacion de fondo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signalNotNoise/triposr-mlx | no disponible | no aplica (imagen) | sin benchmarks publicados; solo validacion de paridad y smoke test | MIT | Hugging Face, runtime MLX Swift |
| stabilityai/TripoSR (upstream) | no disponible | no aplica (imagen) | no disponible en la informacion proporcionada | MIT | Hugging Face, ruta Python |
| Otras alternativas image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al checkpoint upstream `stabilityai/TripoSR`, del que este repo es una conversion de formato y layout sin cambios de pesos.

## Limitaciones y advertencias
- Es una conversion de formato, no un modelo nuevo: cualquier limitacion del TripoSR upstream se hereda integramente.
- La paridad Python-Swift es de correlacion alta pero no bit-exacta; no debe asumirse equivalencia numerica exacta entre ambas rutas.
- El horneado de texturas y la eliminacion de fondo no estan implementados en la ruta Swift; hay que usar el `run.py` de Python para esos pasos.
- El pack intermedio `triposr_mlx.safetensors` no se publica; quien quiera reproducir la conversion debe regenerarlo con los scripts incluidos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La licencia MIT permite uso comercial, pero se debe conservar la atribucion a Tripo AI & Stability AI segun `licenses/TripoSR.txt` y `NOTICE`.
- No se declaran idiomas ni capacidades de texto; no es adecuado para tareas de NLP.
- Riesgo de alucinacion geometrica: al ser un generador de mallas a partir de una sola imagen, no hay datos en la informacion proporcionada sobre fidelidad geometrica ni sobre sesgos en la reconstruccion.

## Enlaces
- Hugging Face: https://huggingface.co/signalNotNoise/triposr-mlx
- Modelo upstream: https://huggingface.co/stabilityai/TripoSR
- Repositorio del runtime: https://github.com/signalnotnoise/apple-mlx-foundations
- Revision upstream fijada: `5b521936b01fbe1890f6f9baed0254ab6351c04a`
