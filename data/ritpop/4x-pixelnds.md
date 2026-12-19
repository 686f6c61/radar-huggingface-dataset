# ritpop/4x-PixelNDS

## Resumen

4x-PixelNDS es una coleccion de dos modelos de superresolucion 4x especializados en texturas de videojuegos de muy baja resolucion, en concreto texturas de Nintendo DS (NDS) y de juegos 3D retro. Lo desarrolla el usuario ritpop y se publica en Hugging Face bajo licencia WTFPL. El problema que resuelve es el reescalado de texturas de 32x32 a 128x128 pixeles que presentan cuantizacion de color de la epoca (RGB555 y paletas de 16 a 256 colores) y tramado Floyd-Steinberg, casos en los que los upscalers genericos de ESRGAN producen artefactos.

La coleccion incluye dos variantes con arquitecturas distintas: un ESRGAN (RRDBNet, 64nf, 23nb) orientado a texturas cel-shaded y cartoon, y un SPAN (48 canales, 6 bloques) mucho mas rapido y ligero, pensado para lotes grandes y texturas 3D estilizadas mas variadas. Ambos operan a escala 4x en RGB de 3 canales y se distribuyen en formato safetensors con pesos EMA del generador. El repositorio ocupa aproximadamente 0,1 GB.

Es relevante para proyectos de preservacion, remasterizacion y modding de juegos de NDS y consolas retro, asi como para pipelines de reescalado de texturas en motores 3D, donde el coste computacional y la fidelidad al estilo original son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESRGAN (RRDBNet, 64nf, 23nb) y SPAN (48 canales, 6 bloques) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; fine-tuning en FP16 AMP) |
| Idiomas soportados | no disponible (modelo de imagen, no textual) |
| Licencia | WTFPL |
| Formato de pesos | safetensors (pesos EMA del generador) |
| Escala | 4x |
| Canales de color | RGB (3 canales) |
| Tamano del repositorio | 0,1 GB |
| Framework de entrenamiento | traiNNer-redux |

## Arquitectura y entrenamiento

La primera variante, `4x-PixelNDS-v1.safetensors`, emplea una arquitectura ESRGAN basada en RRDBNet con 64 caracteristicas (64nf) y 23 bloques residuales (23nb). Se parte del modelo base PixelPerfectV4 de Mutin Choler (WTFPL) y se afina con traiNNer-redux sobre 3.504 pares de texturas 3D estilizadas de juegos (HR de 128x128 a 512x512, LR de 32x32 a 128x128), con edge-bleed de alfa antes de la conversion. La degradacion de baja resolucion combina aproximadamente un 54% de vecino mas cercano y un 46% de box downscaling, sin JPEG, y un 60% de cuantizacion de color estilo NDS (RGB555 de 15 bits y paletas Median Cut de 16 a 256 colores), con aproximadamente la mitad aplicando tramado Floyd-Steinberg suave. El entrenamiento usa lq_size de 32, augmentacion de volteos horizontales/verticales y rotacion, batch efectivo de 16, FP16 AMP, lr_g de 2e-5 y lr_d de 5e-5.

La segunda variante, `4x-PixelNDS-SPAN-v1.safetensors`, usa SPAN con 48 canales de caracteristica, 6 bloques, bias activado y sin normalizacion. Se afina desde 4x-PBRify-UpscalerSPANV4 de Kim2091 (CC0-1.0, parte de PBRify_Remix) con traiNNer-redux sobre 6.118 pares de texturas 3D estilizadas mas 218 pares de validacion, con downscaling 4x sin perdida (Nearest/Box) y cuantizacion y tramado NDS, sin JPEG. Se selecciona el checkpoint de 2.500 iteraciones (EMA) con lq_size de 32, augmentacion de volteos y rotacion, batch efectivo de 32 (16 por GPU en 2 GPU), FP16 AMP, AdamW con lr_g de 5e-5 y lr_d de 1e-4 con discriminador DUnet, y perdidas MSSIMLoss (0,5), PerceptualLoss (0,01), HSLuvLoss (1,0) y GANLoss (0,1).

## Capacidades

- Superresolucion de imagen 4x en RGB de 3 canales.
- Reescalado de texturas de muy baja resolucion (32x32 a 128x128) a 4x.
- Tratamiento especifico de cuantizacion de color de NDS: RGB555 de 15 bits y paletas Median Cut de 16 a 256 colores.
- Manejo de tramado Floyd-Steinberg presente en las texturas de origen.
- Orientacion a texturas cel-shaded y cartoon (variante ESRGAN) y a texturas 3D estilizadas mas amplias (variante SPAN).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No procesa canales alfa de forma nativa: los modelos son solo RGB; el alfa debe gestionarse por separado.

## Casos de uso

- Remasterizacion de texturas de juegos de Nintendo DS: el modelo ESRGAN esta afinado sobre texturas cel-shaded y cartoon con cuantizacion NDS, por lo que reescala texturas de 32x32 a 128x128 respetando la paleta y el tramado originales sin generar artefactos tipicos de upscalers genericos.
- Modding y preservacion de juegos retro 3D: la variante SPAN, mas rapida y ligera, permite procesar lotes grandes de texturas estilizadas de otros juegos retro con un coste computacional bajo.
- Pipelines de reescalado por lotes en produccion: SPAN con 48 canales y 6 bloques ofrece un rendimiento mucho mayor que ESRGAN, adecuado para procesar miles de texturas en un flujo automatizado.
- Integracion en herramientas de autor de texturas: ambos modelos se cargan con spandrel, chaiNNer y traiNNer-redux, por lo que pueden insertarse en cadenas de procesado de imagen existentes.
- Texturas tileables para paredes y suelos: el modelo card recomienda aplicar padding con wrap, clamp o mirror por eje antes del reescalado y recortar la region central 4x para evitar costuras en texturas repetibles.
- Flujos con texturas RGBA: se puede usar el modelo sobre el canal RGB (con edge-bleed en los pixeles transparentes) y reescalar el alfa por separado con Bicubic o Nearest antes de recomponer.
- Investigacion en superresolucion con degradaciones especificas: el dataset y la receta de degradacion (Nearest/Box, cuantizacion RGB555, paletas Median Cut, Floyd-Steinberg) sirven como referencia reproducible para entrenar o evaluar modelos en dominios de baja resolucion con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,1 GB, por lo que ambos modelos son muy ligeros y caben con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por tamano de arquitectura (ESRGAN 64nf/23nb y SPAN 48ch/6 bloques), cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; modelos como A100 o H100 no son necesarios.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos unos pocos GB de VRAM.
- Opciones de despliegue: spandrel, chaiNNer, traiNNer-redux y otros cargadores de safetensors de ESRGAN/SPAN.
- Latencia y throughput estimados: no disponibles. La model card indica cualitativamente que SPAN es "mucho mas rapido y mas pequeno" que ESRGAN, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Licencia | Enfoque |
|---|---|---|---|---|
| 4x-PixelNDS-v1 | ESRGAN (64nf, 23nb) | 4x | WTFPL | Texturas NDS cel-shaded/cartoon con cuantizacion y tramado |
| 4x-PixelNDS-SPAN-v1 | SPAN (48ch, 6 bloques) | 4x | WTFPL | Lotes rapidos y texturas 3D estilizadas amplias |
| PixelPerfectV4 (Mutin Choler) | ESRGAN | 4x | WTFPL | Modelo base de la variante ESRGAN; no especifico de NDS |
| 4x-PBRify-UpscalerSPANV4 (Kim2091) | SPAN | 4x | CC0-1.0 | Modelo base de la variante SPAN; orientado a PBR, no a NDS |

Los dos modelos base son los preentrenamientos de los que parten las variantes de esta coleccion; la diferencia principal es el afinado especifico sobre texturas NDS con cuantizacion de color y tramado. No se dispone de datos cuantitativos de rendimiento para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenados sobre texturas de juegos estilizados, pueden no generalizar bien a fotografias o texturas realistas.
- Riesgo de alucinacion: como todo modelo generativo de superresolucion, puede inventar detalle inexistente al reconstruir texturas de muy baja resolucion.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen).
- Restricciones de licencia: WTFPL, permisiva y sin restricciones practicas para uso comercial. Los modelos base tienen licencias compatibles (WTFPL y CC0-1.0).
- Caveats para produccion: ambos modelos son solo RGB; las texturas con canal alfa requieren gestionar el alfa por separado. Para texturas tileables hay que aplicar padding antes del reescalado para evitar costuras. No se han publicado benchmarks ni cifras de latencia o throughput, por lo que el rendimiento cuantitativo debe medirse en el propio entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ritpop/4x-PixelNDS
- Modelo base PixelPerfectV4: https://openmodeldb.info/models/4x-PixelPerfectV4
- Modelo base 4x-PBRify-UpscalerSPANV4: https://openmodeldb.info/models/4x-PBRify-UpscalerSPANV4
