# nphearum/diy-tesla-fsd-reality-view

## Resumen

`diy-tesla-fsd-reality-view` es un proyecto de código abierto de carácter amateur (fan-made) desarrollado por el usuario nphearum que reimplementa parcialmente la funcionalidad "Reality View" de Tesla FSD v15. Se compone de un pipeline de síntesis de vistas novedosas (novel-view synthesis) para conducción autónoma que combina Gaussian splatting con un modelo de difusión de un solo paso como refinador de imagen.

El modelo base es `nvidia/difix_ref`, un fixer de difusión de 1 paso derivado de SD-Turbo, cuyo UNet y convoluciones skip del decodificador VAE han sido afinados para refinar vistas de calle renderizadas a partir de mapas 3D. El repositorio incluye además un neural fixer destilado de 2 millones de parámetros (`nf.pt`) que procesa frames a 2 ms en fp16, y mallas 3D para el ego-vehicle y plantillas de tráfico.

Es relevante como ejemplo reproducible y didáctico de un pipeline completo de reconstrucción y renderizado de escenas de conducción a partir de logs de Argoverse 2, con métricas publicadas (PSNR 11,40 → 14,48 dB en un drive held-out) y un servidor en vivo que alcanza 30 fps en una RTX PRO 6000. Su uso está restringido a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion de 1 paso (SD-Turbo) + convoluciones skip del decodificador VAE afinadas; neural fixer UNet destilado de 2M parametros |
| Parametros totales | ~865M (difix_ft.pt); 2M (nf.pt) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; se ejecuta en bf16/fp16 |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | NVIDIA License + Stability AI Community License (research/evaluation, non-commercial) |
| Formato de pesos | PyTorch (.pt), NumPy (.npz) para mallas |

Otros datos del repositorio: tamano 1,8 GB; archivos `weights/difix_ft.pt` (1,7 GB), `weights/nf.pt` (12 MB), `weights/car_mesh.npz` (5 MB), `weights/traffic_mesh.npz` (7,6 MB), `labels/labels_*.json`.

## Arquitectura y entrenamiento

El componente principal es `difix_ft.pt`, un modelo de difusión de un solo paso basado en SD-Turbo (UNet de ~865M de parámetros) que actúa como "fixer" sobre vistas renderizadas de mapas 3D. El ajuste fino se realizó con pérdida L2 + LPIPS, optimizador AdamW, learning rate 1e-5, 3000 pasos, batch 4 y precisión bf16, sobre pares (render, foto real, foto frontal) generados manteniendo cámaras fuera del mapa 3D y renderizando sus vistas. El neural fixer `nf.pt` se destiló de `difix_ft.pt` sobre 2000 secuencias renderizadas de 3 frames durante 6000 pasos, logrando 2 ms por frame a 768x432 en fp16.

El pipeline completo incluye reconstrucción de mapas 3D mediante Gaussian splatting a partir de logs de Argoverse 2, renderizado de vistas novedosas y refinado con el fixer de difusión. El servidor en vivo aplica el fixer por frame con mezcla temporal para evitar deriva del neural fixer.

## Capacidades

- Refinado de vistas de calle renderizadas a partir de mapas 3D (novel-view refinement).
- Síntesis de vistas novedosas a partir de grabaciones multi-cámara calibradas.
- Reconstrucción de escenas de conducción mediante Gaussian splatting.
- Renderizado de ego-vehicle y hasta 7 plantillas de vehículos de tráfico (sedán, hatchback, SUV, pickup, van, box truck, bus) seleccionadas por tamaño.
- Servidor en vivo con inferencia a 30 fps en RTX PRO 6000.
- Etiquetado de vehículos mediante modelo de visión para el drive de Pittsburgh (opcional).
- No soporta tool calling, agentes, ni capacidades de texto/multilingües (es un modelo de visión exclusivamente).

## Casos de uso

- Investigación en síntesis de vistas novedosas para conducción autónoma: el pipeline permite reconstruir escenas a partir de logs de Argoverse 2 y evaluar la calidad del refinado con métricas PSNR y LPIPS frente a fotos reales held-out, útil para comparar métodos de splatting y difusión.
- Reproducción didáctica de sistemas tipo Reality View: el proyecto documenta el método completo (mapa 3D, renderizado, fixer de difusión) y sirve como referencia educativa para quien quiera entender cómo se compone un pipeline de reconstrucción y visualización de escenas de conducción.
- Evaluación de fixers de difusión en dominios de calle: `difix_ft.pt` puede compararse con `difix_ref` original sobre el mismo drive de Argoverse 2 (log `04994d08-156c-3018-9717-ba0e29be8153`) para medir la ganancia del ajuste fino en PSNR y LPIPS.
- Prototipado de visualizaciones 3D interactivas en navegador: el servidor en vivo y la demo 3D de la página del laboratorio permiten inspeccionar mapas reconstruidos sin necesidad de entrenar un modelo propio.
- Benchmarking de latencia de fixers neuronales destilados: `nf.pt` a 2 ms/frame en fp16 sirve para estudiar el compromiso entre velocidad y calidad frente al fixer de difusión completo (1,7 GB, 865M parámetros).
- Estudio de detección de vehículos aparcados frente a en movimiento: el pipeline incluye heurísticas y comprobación fotográfica sobre los puntos reconstruidos, útil para analizar limitaciones de métodos basados en puntos.

## Benchmarks y rendimiento

| Metrica | difix_ref (base) | difix_ft (fine-tuned) |
|---|---|---|
| PSNR (drive held-out Washington DC `0b5142c1`) | 11,40 dB | 14,48 dB |
| LPIPS (mismo drive) | 0,622 | 0,530 |
| PSNR mapas entrenados sobre fotos held-out | no disponible | ~22,5-23,3 dB |
| Throughput servidor en vivo (RTX PRO 6000) | no disponible | 30 fps con fixer, ~10 ms de margen |
| Latencia neural fixer `nf.pt` (768x432 fp16) | no disponible | 2 ms/frame |

## Requisitos de hardware

- VRAM estimada: `difix_ft.pt` (1,7 GB en disco, ~865M parámetros) requiere aproximadamente 4-6 GB de VRAM en bf16/fp16 para inferencia; `nf.pt` (12 MB, 2M parámetros) cabe en cualquier GPU consumer.
- GPU recomendadas: RTX PRO 6000 (única GPU probada por el autor, 30 fps en servidor en vivo). Por tamaño, el fixer completo debería caber en RTX 4090, RTX 3090, A100, H100 y GPUs con 8 GB o más; no se han publicado mediciones en esas tarjetas.
- Cabe en GPU consumer: sí, `nf.pt` en cualquier GPU; `difix_ft.pt` en tarjetas con al menos ~6 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch mediante `fix.py --weights` o `rt/server.py --difix-weights` del repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 2 ms/frame para `nf.pt` a 768x432 fp16; 30 fps estables con el fixer de difusión activo en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| diy-tesla-fsd-reality-view (este) | ~865M (fixer) + 2M (neural fixer) | Novel-view refinement de escenas de conducción | NVIDIA + Stability AI (research only) | Hugging Face + GitHub |
| nvidia/difix_ref | ~865M (SD-Turbo UNet) | Fixer de difusión 1 paso para renderizado 3D | NVIDIA License (research/evaluation) | Hugging Face (NVIDIA) |
| SD-Turbo (Stability AI) | ~865M | Difusión de texto a imagen 1 paso | Stability AI Community License | Hugging Face |
| Tesla FSD v15 Reality View | no disponible | Visualización 3D en vehículo | Propietaria, no disponible | No disponible públicamente |

La comparativa directa más relevante es con `nvidia/difix_ref`, del que este modelo es un ajuste fino: la mejora medida es de +3,08 dB PSNR y -0,092 LPIPS en el drive held-out. Frente a SD-Turbo, el ajuste fino especializa el fixer en vistas de calle renderizadas. No hay modelos comparables de código abierto con el pipeline completo (splatting + fixer + servidor en vivo) documentados en la información disponible.

## Limitaciones y advertencias

- Proyecto amateur de fin de semana, no un sistema de conducción: no debe usarse en producción ni en vehículos reales.
- No hay modelo de difusión entrenado sobre múltiples formas y tipos de vehículos; los coches se representan con 7 plantillas fijas CC0 seleccionadas por tamaño, y formas inusuales se renderizan mal. Personas y bicicletas quedan como puntos sin procesar.
- No reacciona a información de tráfico: no lee señales, semáforos, reglas de carril ni comportamiento de otros usuarios. Solo reconstruye y reproduce lo grabado.
- Solo funciona offline sobre grabaciones multi-cámara calibradas (logs de Argoverse 2 de ~16 s); no opera en vivo desde un coche. Un vídeo de dashcam simple solo funciona de forma aproximada con odometría visual.
- Objetos aéros eliminados: todo lo que esté a más de 3 m de altura y a menos de 3 m del recorrido se descarta para evitar fantasmas, por lo que faltan semáforos y señales colgantes.
- La distinción entre vehículos aparcados y en movimiento es heurística y comete errores (en la comprobación fotográfica de Pittsburgh, el tipo "pickup" basado en tamaño casi siempre era incorrecto).
- Calidad de imagen limitada: los mapas entrenados alcanzan ~22,5-23,3 dB PSNR en fotos held-out; el ajuste fino de difusión sube un drive held-out de 11,40 a 14,48 dB PSNR. El navegador muestra los mapas sin el aspecto de difusión.
- El neural fixer rápido deriva hacia rayas o manchas oscuras en rollouts largos cuando se alimenta de su propia salida; se ejecuta por frame con mezcla temporal, más estable pero más suave que Difix.
- Probado en un solo tipo de GPU (RTX PRO 6000); no se midió el tiempo end-to-end. El entrenamiento de mapas y los ajustes finos no son deterministas.
- Las etiquetas de vehículos solo existen para el drive de Pittsburgh.
- Restricciones de licencia: `difix_ft.pt` y `nf.pt` son obras derivadas de NVIDIA `difix_ref` (NVIDIA License, solo investigación o evaluación, no comercial) y de SD-Turbo (Stability AI Community License). Los datos de Argoverse 2 son CC BY-NC-SA 4.0 (atribución, no comercial, share-alike).
- La malla del ego-vehicle (`car_mesh.npz`, "2024 Model 3" de RBLXSupercars) tiene procedencia y licencia no verificadas según NOTICE.
- No afiliado ni respaldado por Tesla.

## Enlaces

- Hugging Face: https://huggingface.co/nphearum/diy-tesla-fsd-reality-view
- Modelo base: https://huggingface.co/nvidia/difix_ref
- Página del laboratorio (write-up, método, demo 3D en vivo): https://faceninja.net/lab/diy-tesla-fsd-reality-view/
- Código en GitHub: https://github.com/faceninjahq/diy-tesla-fsd-reality-view
- Vídeo en YouTube: https://youtu.be/xrI0tEDHsHM
- Licencia NVIDIA difix_ref: https://huggingface.co/faceninjahq/diy-tesla-fsd-reality-view/blob/main/LICENSE-NVIDIA-difix_ref.txt
- Guía de descarga de Argoverse 2: https://argoverse.github.io/user-guide/getting_started.html
- Términos de uso de Argoverse 2: https://argoverse.github.io/user-guide/terms_and_conditions.html
