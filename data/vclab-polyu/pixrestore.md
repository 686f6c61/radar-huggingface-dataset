# VCLab-PolyU/PixRestore

## Resumen
PixRestore es un modelo de restauracion de imagen unificada desarrollado por VCLab-PolyU, presentado en AAAI 2027. Resuelve en un unico modelo seis tareas de restauracion degradada (deblur, dehaze, eliminacion de gotas de lluvia, de estelas de lluvia, desnow y mejora de baja luz) mediante un Diffusion Transformer que opera directamente en espacio de pixeles con flow matching y ajuste final con DINO-GAN.

El repositorio publica cuatro escalas (S, B, L y XL) en checkpoints de un solo paso (`--infer-steps 1`) entrenados a 512x512 con `patch_size = 8`, con tamanos de checkpoint de ~123 MB a ~2.30 GB. La relevancia practica radica en que evita modelos separados por degradacion y elimina la necesidad de muestreo iterativo, lo que reduce coste y latencia en pipelines de imagen real. Se acompana de un benchmark real de 600 imagenes sin referencia ground truth para evaluar generalizacion fuera de dominio. El repositorio completo ocupa 9.8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer en espacio de pixeles (pixel-space flow matching con ajuste DINO-GAN) |
| Parametros totales | No disponible (escala S: hidden 384, 12 capas, 6 cabezas; B: 768, 12 capas, 12 cabezas; L: 1024, 24 capas, 16 cabezas; XL: 1152, 28 capas, 16 cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolucion de entrenamiento 512x512, `patch_size = 8`; inferencia por tiles con `--tile-size 512 --tile-overlap 128` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 (codigo y pesos); benchmark sujeto a licencias de los datasets originales, solo uso academico no comercial |
| Formato de pesos | safetensors (`clean_weights/ema_model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento
PixRestore emplea un Diffusion Transformer con prediccion en espacio de pixeles y flow matching, en lugar de modelos latentes. Cada escala incorpora un codificador visual DINOv2 (ViT-S/14 en S, ViT-B/14 en B, ViT-L/14 en L y XL). Los cuatro checkpoints son EMA y funcionan en un unico paso de inferencia (`--infer-steps 1`, `--cfg-scale 1.0`), lo que los convierte en modelos de tipo one-step. El ajuste final se realiza con DINO-GAN, es decir, con una discriminacion basada en caracteristicas de DINOv2.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset de entrenamiento ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de imagen). Si se documenta que el entrenamiento se realiza a 512x512 y que el modelo se evalua fuera de dominio con un benchmark propio de imagenes reales degradadas.

## Capacidades
- Restauracion unificada de imagen en seis degradaciones: deblur, dehaze, eliminacion de gotas de lluvia (`deraindrop`), eliminacion de estelas de lluvia (`derainstreak`), desnow y mejora de baja luminosidad.
- Generacion en un solo paso de inferencia, sin bucle de muestreo iterativo.
- Inferencia de alta resolucion (2K/4K) mediante tiling con mezcla gaussiana (`--tile-size 512 --tile-overlap 128`) sin recortar la imagen original.
- Soporte de inferencia multi-GPU con `accelerate` (`--multi_gpu`).
- Procesamiento de imagen individual o por lotes (carpeta o manifiesto JSONL).
- No es un modelo de texto, por lo que no ofrece generacion de lenguaje, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Fotografia de consumo en movil: correccion de desenfoque por trepidacion con un solo paso de inferencia y checkpoint S (~123 MB), adecuado para ejecucion local en dispositivos con recursos limitados.
- Vigilancia y trafico: recuperacion de imagenes de camaras nocturnas o con niebla mediante las tareas `lowlightenhancement` y `dehaze`, reduciendo la necesidad de mantener modelos independientes por condicion ambiental.
- Pipelines de vision por computador: preprocesado de imagenes degradadas antes de deteccion o segmentacion, con un unico modelo que cubre seis tipos de degradacion.
- Drones y sistemas embarcados: mejora de capturas aereas con lluvia o nieve usando la escala B (~476 MB) y despliegue en GPU de gama media.
- Archivo y restauracion digital: procesado por lotes de colecciones fotograficas mediante manifiesto JSONL (`real_testdata.json`) y `accelerate` multi-GPU.
- Evaluacion academica de restauracion: uso del benchmark `PixRestore_RealWorld_Benchmark.zip` (600 imagenes, 512x512, sin ground truth) para medir generalizacion fuera de dominio.
- Edicion de imagen a gran resolucion: imagenes 2K/4K con inferencia por tiles para evitar perdida de detalle en border y mantener la resolucion original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en las tablas 5 y S.2 del paper sobre el benchmark real de 600 imagenes, pero no incluye los valores numericos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Los checkpoints por escala ocupan ~123 MB (S), ~476 MB (B), ~1.57 GB (L) y ~2.30 GB (XL); el codificador DINOv2 y las activaciones a 512x512 anaden consumo no cuantificado en la informacion.
- GPU recomendadas: no especificadas; el ejemplo oficial usa 8 GPU en paralelo (`CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7` con `--num_processes 8`).
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; por tamano de checkpoint, las escalas S y B son las mas plausibles para GPU de gama media.
- Opciones de despliegue: script `inference.py` del repositorio de GitHub con `accelerate` para multi-GPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles; se indica inferencia en un paso (`--infer-steps 1`) y opciones de tiling para resoluciones altas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixRestore (S/B/L/XL) | No disponible (hidden 384-1152) | 512x512 nativo; tiling para 2K/4K | Diffusion Transformer en pixeles, un paso | Apache 2.0 | Hugging Face + GitHub |
| DiffUIR | No disponible | No disponible | Restauracion unificada guiada por difusion | No disponible | Fuente parcial citada en el benchmark (`derainstreak`) |
| Modelos especializados por degradacion (Deblur, Dehaze, Desnow) | No disponible | No disponible | Especificos por tarea | No disponible | No disponible en la informacion |

La model card no proporciona comparativas cuantitativas con alternativas; la referencia a DiffUIR aparece solo como fuente de datos del benchmark, no como comparacion de rendimiento.

## Limitaciones y advertencias
- No hay resultados de benchmarks numericos en la informacion disponible; no es posible verificar el rendimiento frente a modelos especializados.
- El modelo esta entrenado a 512x512; las imagenes de mayor resolucion dependen de la inferencia por tiles, con riesgo de artefactos de costura si se reduce el solapamiento.
- La evaluacion fuera de dominio del benchmark es sin ground truth, por lo que la calidad debe validarse con metricas subjetivas o sin referencia.
- El benchmark de 600 imagenes proviene de datasets publicos con licencias propias y esta restringido a uso academico y no comercial; los usuarios deben citar los datasets originales.
- Sesgos y limite de idiomas: no aplica a texto, pero no se documentan sesgos demograficos ni de contenido de imagen; no hay informacion sobre sesgos conocidos.
- Riesgo de alucinacion visual: los modelos de restauracion basados en difusion pueden inventar texturas o detalles no presentes en la imagen original; no se cuantifica en la informacion disponible.
- Los pesos y el codigo son Apache 2.0, pero el uso comercial del benchmark incluido no esta permitido.
- No se documentan requisitos minimos de hardware ni rendimiento (latencia, throughput), lo que dificulta estimar costes de produccion.
- El numero de descargas registrado es 0 y la informacion techica de entrenamiento (tokens, dataset) no esta publicada.

## Enlaces
- Hugging Face: https://huggingface.co/VCLab-PolyU/PixRestore
- Paper (arXiv): https://arxiv.org/pdf/2608.16793
- Project page: https://csslc.github.io/pixrestore-page/
- Codigo (GitHub): https://github.com/csslc/PixRestore
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: ling-chen.sun@connect.polyu.hk
