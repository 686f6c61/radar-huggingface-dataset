# softandsweet/stabilityai-triposr-rngd-fxbex

## Resumen

Este repositorio, publicado por el usuario softandsweet bajo el identificador `softandsweet/stabilityai-triposr-rngd-fxbex`, es un paquete de ejecución derivado de TripoSR de Stability AI, orientado a la reconstrucción 3D a partir de una única imagen (pipeline `image-to-3d`). No se trata de un modelo de lenguaje, sino de un modelo generativo de mallas 3D con textura: recibe una imagen y produce un mesh GLB texturizado. La aportación de este repositorio no es un reentrenamiento, sino un artefacto de despliegue optimizado para el acelerador NPU Furiosa RNGD mediante el formato propietario FXBX y el compilador FuryNo5.

El modelo base es `stabilityai/TripoSR`, cuyos pesos originales no se copian en el paquete: se descargan en el primer uso desde el checkpoint `model.ckpt` del repositorio original, se verifica su SHA-256 y se convierten a BF16. El paquete incluye únicamente tres tensores precalculados (una incrustación posicional de 512 px y un par de pesos y bias de una ConvTranspose reformulada como capa Linear). El tamaño total del repositorio es de 7,2 GB, aunque buena parte corresponde a los artefactos de compilación y a versiones previas conservadas.

La relevancia de esta ficha es acotada y muy específica: sirve para quien quiera ejecutar TripoSR sobre hardware Furiosa RNGD con un plan de ejecución compilado, no para quien busque un modelo nuevo con capacidades ampliadas. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y su documentación está redactada en coreano. La licencia declarada es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TripoSR (transformer de reconstruccion 3D basado en triplane; no disponible el detalle de capas en la informacion proporcionada) |
| Parametros totales | no disponible (el paquete incluye solo 3 tensores precalculados; los pesos completos se descargan del checkpoint original) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no procesa texto) |
| Tipos de cuantizacion | BF16 (conversion del checkpoint original en el primer uso); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | FXBX (formato propietario de Furiosa); el checkpoint original se descarga como `model.ckpt` |
| Resolucion de malla | 256³ de rejilla, textura UV de 2048 px |
| Entorno de ejecucion | fxbx 0.9.5 o superior, Furiosa Torch/TCC 2026.4.0, Python 3.11, Mesa EGL |
| Tamano del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es TripoSR, un sistema de reconstruccion 3D de una sola imagen que genera una representacion triplane a partir de la imagen de entrada y consulta despues esa representacion para producir densidad y color en coordenadas 3D. El repositorio no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de `stabilityai/TripoSR`. No hay reentrenamiento ni fine-tuning documentado en este paquete: la etiqueta `base_model:finetune` del repositorio no va acompanada de ninguna descripcion del proceso de ajuste.

La innovacion tecnica de este repositorio es de despliegue, no de modelado. Se compilan dos planes de ejecucion con FuryNo5: uno para la fase de escena (imagen a triplane, aproximadamente 45 ms) y otro para la fase de consulta (coordenadas 3D a densidad y color, aproximadamente 2 ms por llamada). Una version anterior del paquete (`2026.4.0-mesh256-fxbx5`) carecia del `manifest.json` que agrupa las ejecuciones y por eso operaba por etapas, con unos 290 ms en la fase de escena; la version `fxbx6` corrige esto y recupera los 45 ms. La precision declarada frente a la ejecucion original en CPU con FP32 es de un chamfer de malla del 0,33 % de la diagonal, con 52.873 vertices generados frente a 53.002 de referencia.

## Capacidades

- Generacion de mallas 3D texturizadas en formato GLB a partir de una unica imagen de entrada.
- Produccion de una rejilla de 256³ con textura UV de 2048 px en la version actual del paquete.
- Ejecucion sobre NPU Furiosa RNGD con planes compilados, lo que reduce la latencia de la fase de escena a unos 45 ms.
- Verificacion de integridad del checkpoint original mediante SHA-256 antes de la conversion a BF16.
- Conservacion de releases anteriores con configuracion reducida (malla de 64³ y textura de 256 px, con 1,78 GB de pesos incluidos).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni procesamiento de lenguaje natural: es un modelo puramente visual y geometrico.
- No se documentan capacidades multilingues ni modos especiales como thinking.

## Casos de uso

- Prototipado rapido de assets 3D en estudios de videojuegos: a partir de un concept art o una fotografia se obtiene un GLB texturizado que sirve como base para retopologia manual, reduciendo el tiempo inicial de modelado.
- Catalogacion de producto en comercio electronico: generar una malla 3D aproximada desde la foto principal de un articulo para visores web o configuradores, con la textura de 2048 px como suficiente para vistas cercanas.
- Previsualizacion en pipelines de impresion 3D: obtener una malla de referencia para comprobar proporciones y volumen antes de invertir tiempo en un modelado CAD preciso.
- Generacion de contenido para entornos de realidad aumentada: producir mallas ligeras para superposicion en camara en aplicaciones moviles o web, donde la latencia de 45 ms en la fase de escena permite iteracion interactiva.
- Investigacion en reconstruccion 3D: usar el paquete como referencia de despliegue en NPU Furiosa para comparar latencias y precision frente a ejecuciones en CPU o GPU, dado que se documenta el chamfer frente a FP32 en CPU.
- Docencia y demostraciones de aceleradores NPU: el comando `fxbx run TripoSR --sample` permite mostrar el flujo completo imagen a malla en hardware RNGD sin preparar el entorno de pesos manualmente.
- Digitalizacion de patrimonio o piezas fisicas: capturar una fotografia de un objeto y obtener una malla texturizada como borrador para documentacion, asumiendo las limitaciones de una sola vista.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son de latencia y de fidelidad geometrica, no de benchmarks academicos estandar:

| Metrica | Valor |
|---|---|
| Fase de escena (imagen a triplane) | ~45 ms (release `fxbx6`) |
| Fase de escena en release `fxbx5` sin agrupacion | ~290 ms |
| Fase de consulta (coordenadas 3D a densidad y color) | ~2 ms por llamada |
| Chamfer de malla frente a CPU FP32 | 0,33 % de la diagonal |
| Vertices generados frente a referencia | 52.873 frente a 53.002 |
| Resolucion de malla y textura | 256³ y 2048 px |

No se han publicado resultados de benchmarks academicos (PSNR, LPIPS, IoU 3D u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador NPU Furiosa RNGD, con los planes de ejecucion compilados por FuryNo5. No se documenta soporte para GPU convencionales en este paquete.
- Entorno de software: fxbx 0.9.5 o superior, Furiosa Torch/TCC 2026.4.0, Python 3.11 y Mesa EGL.
- VRAM estimada: no disponible para el paquete FXBX; la release anterior con pesos incluidos ocupaba 1,78 GB, lo que da una referencia del orden de magnitud de los pesos en precision reducida.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras), con llama.cpp, Ollama, vLLM ni TGI; el unico runtime descrito es fxbx sobre Furiosa.
- Almacenamiento: 7,2 GB de repositorio, mas la descarga del checkpoint original en el primer uso.
- Latencia: aproximadamente 45 ms para la fase de escena y 2 ms por consulta en la fase de consulta. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (`softandsweet/stabilityai-triposr-rngd-fxbex`) | Image-to-3D sobre NPU Furiosa | no disponible (solo 3 tensores precalculados) | no aplica | MIT | Hugging Face, 0 descargas |
| `stabilityai/TripoSR` | Image-to-3D | no disponible en la informacion proporcionada | no aplica | MIT | Hugging Face, modelo base |
| Otros modelos image-to-3D (por ejemplo, variantes de reconstruccion de una sola vista) | Image-to-3D | no disponible | no aplica | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificables a partir de la informacion proporcionada; los campos no documentados se marcan como no disponibles en lugar de estimarse.

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes, y su documentacion esta en coreano: la madurez y el mantenimiento del paquete no estan contrastados por la comunidad.
- Depende de un formato propietario (FXBX) y de un runtime concreto (fxbx, Furiosa Torch/TCC), lo que limita la portabilidad a otros entornos.
- La etiqueta `base_model:finetune` no va acompanada de ninguna descripcion del ajuste realizado; no hay evidencia documentada de que los pesos se hayan modificado respecto al original.
- La reconstruccion a partir de una sola vista tiene ambiguedad inherente en las zonas oclusas; no se documenta ninguna evaluacion de calidad perceptiva o semantica de la malla generada.
- La fidelidad declarada (chamfer del 0,33 % de la diagonal) se mide frente a una ejecucion en CPU FP32 del mismo modelo, no frente a una referencia ground truth, por lo que mide consistencia numerica y no exactitud geometrica real.
- El primer uso requiere descargar el checkpoint original y verificar su SHA-256; un fallo de red o de integridad bloquea la ejecucion.
- No procesa lenguaje natural ni soporta agentes, tool calling o razonamiento multi-paso; no debe evaluarse con criterios de modelos de lenguaje.
- Licencia MIT heredada del modelo original: permite uso comercial, pero conviene revisar los terminos del checkpoint de `stabilityai/TripoSR` y del runtime Furiosa, que no se detallan en esta informacion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no opera sobre texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/stabilityai-triposr-rngd-fxbex
- Modelo base TripoSR: https://huggingface.co/stabilityai/TripoSR
- Checkpoint original referenciado: https://huggingface.co/stabilityai/TripoSR/tree/5b521936b01fbe1890f6f9baed0254ab6351c04a
- Guia de uso del release: `releases/2026.4.0-mesh256-fxbx6/USAGE.md` (ruta relativa dentro del repositorio)
- Artefacto FXBX actual: `releases/2026.4.0-mesh256-fxbx6/71cac8ac8fc3ad92d6395c1f5a906e71f426a9128bf23fcc871a0b427046ba46/TripoSR.fxbx` (ruta relativa dentro del repositorio)
