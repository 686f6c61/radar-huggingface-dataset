# vizcraft/glowjob-models

## Resumen

GlowJob models es un paquete de artefactos de inferencia (no un modelo único) publicado por Vizcraft.pl Jacek Jabłonowski para su aplicacion de retoque fotografico GlowJob, disponible en Android y PC. El repositorio agrupa seis componentes ONNX que cubren relighting, generacion de fondos, recorte de sujeto, estimacion de profundidad y reescalado, empaquetados en variantes de CPU de 8 bits y en programas compilados para las NPU Hexagon de Qualcomm.

El nucleo generativo es un UNet de Stable Diffusion 1.5 derivado de IC-Light fc sobre Realistic Vision V5.1, acoplado al VAE `sd-vae-ft-mse` y al text encoder CLIP ViT-L/14. El resto de piezas son modelos auxiliares de vision: BiRefNet-lite para cut-out, Depth Anything V2 Small para el relight en 3D y Real-ESRGAN x4plus para el upscaling. Todos los ficheros son versiones modificadas de los originales: convertidos a ONNX, con tamanos de entrada fijos y cuantizados a 8 bits o compilados con Qualcomm AI Engine Direct (QNN).

La relevancia de este repositorio es limitada como modelo de proposito general: sus pesos estan pensados para ser consumidos por la app GlowJob, no para uso independiente, y las variantes NPU solo funcionan en SoCs concretos (SM8845, SM8650, SC8380XP). Aun asi, documenta un caso interesante de despliegue de difusion en dispositivo movil con aceleracion NPU y de empaquetado reproducible mediante `manifest.json` con hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SD 1.5 / IC-Light fc) + VAE + text encoder CLIP ViT-L/14; auxiliares BiRefNet-lite, Depth Anything V2 Small y Real-ESRGAN x4plus |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (text encoder CLIP con limite de 77 tokens) |
| Tipos de cuantizacion | 8 bits para CPU; programas compilados QNN para NPU Hexagon |
| Idiomas soportados | no disponible |
| Licencia | CreativeML OpenRAIL-M (componentes generativos); MIT, Apache-2.0 y BSD-3-Clause en auxiliares |
| Formato de pesos | ONNX (CPU) y binarios QNN para NPU |
| Tamano del repositorio | 14,1 GB |
| Pipeline | image-to-image |
| Plataformas | Android (raiz del repo) y Windows (`pc/`) |
| SoCs soportados | SM8845 (Snapdragon 8 Gen 5), SM8650 (Snapdragon 8 Gen 3), SC8380XP (Snapdragon X Elite) |

## Arquitectura y entrenamiento

El componente generativo es un UNet de Stable Diffusion 1.5 adaptado mediante IC-Light fc, una tecnica de relighting condicionado que permite recolocar la iluminacion de una fotografia existente sin regenerar la escena. Sobre esa base se ha aplicado el checkpoint Realistic Vision V5.1, orientado a fotografia realista. El pipeline completo incluye el VAE `sd-vae-ft-mse` de Stability AI para codificar y decodificar latentes y el text encoder CLIP ViT-L/14 de OpenAI para condicionamiento por prompt.

No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre procesos de RLHF o DPO. Los autores solo documentan el proceso de conversion: exportacion a ONNX, fijacion de tamanos de entrada, cuantizacion a 8 bits para las variantes CPU y compilacion con Qualcomm AI Engine Direct (QNN) para las variantes NPU. Los modelos auxiliares son BiRefNet-lite (via rembg) para segmentacion de sujeto, Depth Anything V2 Small para profundidad y Real-ESRGAN x4plus para superresolucion x4. Cada fichero se lista en `manifest.json` con su tamano y hash SHA-256, lo que permite verificar integridad en la descarga desde la app.

## Capacidades

- Relighting fotografico: recoloca la iluminacion de una imagen de entrada manteniendo la identidad del sujeto.
- Generacion de fondos: sustituye el fondo de un retrato mediante el UNet de difusion condicionado por prompt de texto.
- Recorte de sujeto (cut-out): segmentacion de primer plano con BiRefNet-lite.
- Relight en 3D: estimacion de profundidad con Depth Anything V2 Small para iluminacion volumetrica.
- Upscaling x4: superresolucion con Real-ESRGAN x4plus.
- Inferencia en dispositivo: variantes CPU de 8 bits y variantes NPU compiladas para SoCs Qualcomm concretos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un pipeline de vision, no un LLM.
- No hay capacidades multilingues declaradas; el condicionamiento por texto se limita al vocabulario CLIP.

## Casos de uso

- Retoque de retratos en Android: la app integra el UNet de relighting para recolocar la luz principal de una selfi o retrato sin necesidad de conexion, aprovechando la NPU del Snapdragon 8 Gen 3 o 8 Gen 5.
- Generacion de fondos para fotografia de producto: el pipeline image-to-image permite sustituir el fondo de una foto de catalogo por uno generado a partir de un prompt, con el VAE y el text encoder incluidos en el paquete.
- Recorte automatico para e-commerce: BiRefNet-lite extrae el sujeto de la imagen para componer sobre fondos neutros o transparentes en flujos de publicacion masiva.
- Relight volumetrico para estudios pequenos: Depth Anything V2 Small aporta el mapa de profundidad necesario para simular luces direccionales coherentes con la geometria de la escena.
- Reescalado de imagenes de baja resolucion: Real-ESRGAN x4plus permite preparar originales de camara movil para impresion o para pantallas de alta densidad.
- Procesado por lotes en PC con Snapdragon X Elite: la variante `pc/npu/X1E/` permite ejecutar el mismo pipeline en portatiles ARM con NPU Hexagon, sin GPU dedicada.
- Integracion en pipelines de edicion: al ser ONNX con tamanos fijos, los ficheros `cpu/` pueden encadenarse en herramientas de escritorio o scripts de automatizacion fuera de la app, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FID, LPIPS, PSNR), latencia ni throughput para ninguna de las variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 14,1 GB en total, pero no se desglosa el tamano de cada componente en la informacion proporcionada.
- GPU recomendadas: no aplica para las variantes NPU (requieren SoC Qualcomm); las variantes `cpu/` estan pensadas para ejecucion en CPU de 8 bits.
- Cabe en GPU de consumo: no confirmado; al ser ONNX de 8 bits y modelos SD 1.5, es plausible que quepa en GPUs con 8 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: la app GlowJob (Android y Windows) es el unico consumidor previsto; los ficheros ONNX pueden cargarse con ONNX Runtime, pero las variantes NPU solo funcionan a traves de QNN y en los chips indicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowJob models (vizcraft) | Paquete ONNX de vision | no disponible | no disponible | CreativeML OpenRAIL-M + MIT/Apache/BSD | Solo como componente de la app GlowJob |
| IC-Light (lllyasviel) | Modelo de relighting | no disponible | SD 1.5, 512x512 tipico | Apache-2.0 (repo original) | Pesos abiertos en Hugging Face |
| Realistic Vision V5.1 (SG161222) | Checkpoint SD 1.5 | ~860 M (UNet) | 512x512 | CreativeML OpenRAIL-M | Pesos abiertos en Hugging Face |
| BiRefNet (Zheng et al.) | Segmentacion | no disponible | variable | MIT | Pesos abiertos en Hugging Face |

## Limitaciones y advertencias

- No es un modelo independiente: la model card indica explicitamente que los ficheros son componentes de la app GlowJob y que deben usarse instalando la aplicacion.
- Las variantes NPU solo funcionan en los SoCs listados (SM8845, SM8650, SC8380XP); no son portables a otras GPU o NPU.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso: prohibe usos ilegales, explotacion de menores, desinformacion, difusion de datos personales identificables, difamacion, decision automatizada con efectos legales, discriminacion, consejo medico, entre otros. Cualquier redistribucion debe imponer las mismas restricciones.
- Los componentes auxiliares tienen licencias distintas (MIT, Apache-2.0, BSD-3-Clause), por lo que un uso combinado debe cumplir todas ellas.
- Riesgo de alucinacion visual: al derivar de SD 1.5, el UNet puede introducir artefactos, deformaciones anatomicas o fondos incoherentes con el prompt.
- Sesgos conocidos del checkpoint base (Realistic Vision V5.1) en cuanto a representacion de genero, etnia y edad; no se documenta ninguna mitigacion.
- Idiomas: no se declara soporte multilingue; el condicionamiento por texto esta limitado al vocabulario CLIP.
- No hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo o seguridad.
- El repositorio no incluye resultados de benchmarks, latencias ni consumo energetico, lo que dificulta evaluar su idoneidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vizcraft/glowjob-models
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/vizcraft/glowjob-models/blob/main/LICENSES/CreativeML-OpenRAIL-M.txt
- Avisos de modelos y licencias: https://huggingface.co/vizcraft/glowjob-models/blob/main/LICENSES/MODEL_NOTICES.txt
- IC-Light (Lvmin Zhang): no disponible en la informacion proporcionada
- Realistic Vision V5.1 (SG161222): no disponible en la informacion proporcionada
- Stable Diffusion VAE (Stability AI): no disponible en la informacion proporcionada
- CLIP (OpenAI): no disponible en la informacion proporcionada
- BiRefNet (Peng Zheng et al.): no disponible en la informacion proporcionada
- rembg (Daniel Gatis): no disponible en la informacion proporcionada
- Depth Anything V2 (Lihe Yang et al.): no disponible en la informacion proporcionada
- Real-ESRGAN (Xintao Wang et al.): no disponible en la informacion proporcionada
