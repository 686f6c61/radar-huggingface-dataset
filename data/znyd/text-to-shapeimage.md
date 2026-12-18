# znyd/text-to-shapeImage

## Resumen

Text-to-Shape Latent Diffusion U-Net es un modelo de difusion latente texto-a-imagen de 71,33 millones de parametros entrenado desde cero en PyTorch por el autor znyd, asociado al repositorio ZentResearch/chaotic-intelligence. Resuelve una tarea muy acotada: generar imagenes sinteticas de formas geometricas 2D coloreadas (circulos, cuadrados, triangulos) a partir de descripciones textuales en ingles, a resolucion 256 x 256.

Su relevancia es fundamentalmente educativa y de investigacion: demuestra el pipeline completo de un modelo de difusion latente (VAE congelado, codificador de texto CLIP congelado, U-Net entrenable con atencion cruzada y planificador DDIM) con un presupuesto de computo muy reducido, entrenado en una unica NVIDIA RTX 3060 de 12 GB. No es un modelo de proposito general y no compite con los modelos de difusion de gran escala.

El checkpoint publicado contiene unicamente los pesos de la U-Net (`final.pt`, repo de 0,3 GB); el VAE y el codificador de texto se descargan automaticamente en inferencia desde `stabilityai/sd-vae-ft-mse` y `CompVis/stable-diffusion-v1-4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net latente personalizada (32x32 -> 16x16 -> 8x8) con cross-attention y self-attention en 8x8 |
| Parametros totales | 71.327.492 (71,33 M) entrenables en la U-Net; VAE y CLIP congelados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto codificado con CLIP; sin limite documentado) |
| Tipos de cuantizacion | no disponible; inferencia documentada en BF16 (GPU) y FP32 (CPU) |
| Idiomas soportados | no disponible; los prompts de ejemplo estan en ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`) |

Otros datos tecnicos documentados:

| Parametro | Valor |
|---|---|
| Resolucion de salida | 256 x 256 |
| VAE congelado | `stabilityai/sd-vae-ft-mse` |
| Codificador de texto congelado | `CompVis/stable-diffusion-v1-4` (CLIP) |
| Planificador de ruido | 1000 pasos, scaled-linear (`beta_start=0.00085`, `beta_end=0.012`) |
| Muestreo | DDIM determinista, 50 pasos, Classifier-Free Guidance con `w = 5.0` |
| Dataset | `Maazwaheed/set_SHAPES` (9.000 train / 500 val / 500 test) |
| Entrenamiento | 10.000 actualizaciones de optimizador, batch 64, BF16, RTX 3060 12 GB |
| Tamano del repo | 0,3 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La U-Net opera en el espacio latente del VAE `sd-vae-ft-mse` y procesa mapas de 32x32 que se reducen a 16x16 y 8x8. Incorpora cross-attention para condicionar en las representaciones de CLIP y self-attention en el nivel 8x8. El codificador de texto es el CLIP de Stable Diffusion 1.4, congelado durante todo el entrenamiento, igual que el VAE; solo se optimizan los 71,33 M de parametros de la U-Net.

El entrenamiento parte de cero (no hay inicializacion desde pesos de Stable Diffusion) y se realiza sobre el dataset sintetico `Maazwaheed/set_SHAPES`, con 9.000 imagenes de entrenamiento, 500 de validacion y 500 de test. Se ejecutaron 10.000 actualizaciones de optimizador con batch de 64 en BF16 sobre una RTX 3060 de 12 GB. No se documenta el numero de tokens de texto, la composicion detallada del dataset ni si hubo etapas de ajuste por preferencias (RLHF/DPO); al tratarse de un modelo de difusion condicionado, el ajuste se realiza sobre el objetivo de prediccion de ruido. La inferencia usa DDIM determinista de 50 pasos con CFG de peso 5,0.

## Capacidades

- Generacion de imagenes 256 x 256 de formas geometricas 2D simples: circulos, cuadrados y triangulos.
- Composicion de escenas con varias formas y atributos de color, tamano y posicion, segun el ejemplo de la model card ("small blue circle in the top left and a large yellow square with a black outline in the bottom right").
- Condicionamiento por prompt de texto libre en ingles mediante CLIP.
- Generacion determinista con DDIM (50 pasos), lo que facilita la reproducibilidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; los ejemplos estan en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Docencia y aprendizaje de difusion latente: el modelo permite estudiar de extremo a extremo el pipeline VAE + CLIP + U-Net + DDIM con un coste de entrenamiento asequible (una sola GPU consumer), revisando el codigo del repositorio `ZentResearch/chaotic-intelligence`.
- Generacion de activos sinteticos para pruebas: producir imagenes controladas de formas coloreadas para validar pipelines de vision por computador, detectores de formas o clasificadores, con control exacto sobre color y geometria.
- Pruebas de integracion de infraestructura de inferencia: al ser un checkpoint pequeno (0,3 GB) con dependencias conocidas (VAE y CLIP de Hugging Face), sirve para validar despliegues de text-to-image en entornos locales antes de pasar a modelos mayores.
- Investigacion en composicion de escenas: el ejemplo de dos formas con atributos independientes (color, tamano, posicion, contorno) permite experimentar con consistencia de atributos y atencion cruzada en un entorno controlado.
- Generacion de datos de aumento para tareas de conteo y localizacion: prompts parametrizados producen pares texto-imagen con etiquetas conocidas por construccion, utiles para entrenar modelos de grounding sencillos.
- Demostraciones educativas interactivas: integrable en notebooks o scripts con configuracion YAML (`configs/inference.yaml`) para mostrar el efecto del prompt, el CFG y el numero de pasos en la salida.
- Reproduccion de experimentos: el caracter determinista de DDIM y la configuracion publicada permiten replicar resultados y comparar variantes de arquitectura con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra exacta; el autor indica que la inferencia usa CUDA y BF16 y que fue probada en una NVIDIA RTX 3060 de 12 GB. El checkpoint de la U-Net es de 0,3 GB y se suman el VAE y el CLIP congelados, por lo que el consumo real es mayor que el del solo checkpoint.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y suficiente VRAM para BF16; el autor valida RTX 3060 12 GB. No hay datos para A100, H100 ni otras GPU.
- GPU consumer: si, segun el autor, en RTX 3060 12 GB; no se documenta el comportamiento en GPU con menos VRAM.
- CPU: soportada cambiando `device: cpu` y `precision: fp32` en `configs/inference.yaml`, sin datos de rendimiento.
- Opciones de despliegue: script propio del repositorio `ZentResearch/chaotic-intelligence` (`scripts/inference.py` con `configs/inference.yaml`), instalacion con `uv`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparaciones publicadas con otros modelos en la informacion proporcionada. Como referencia estructural, se compara con modelos de difusion latente texto-a-imagen de proposito general, aunque no son equivalentes en alcance:

| Modelo | Parametros U-Net | Resolucion | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Text-to-Shape Latent Diffusion U-Net | 71,33 M | 256 x 256 | CLIP de SD 1.4 | MIT | Hugging Face (`znyd/text-to-shapeImage`) |
| Stable Diffusion 1.4 (referencia del codificador) | no disponible en la informacion | 512 x 512 | CLIP ViT-L/14 | CreativeML OpenRAIL-M | Hugging Face (`CompVis/stable-diffusion-v1-4`) |
| Stable Diffusion 1.5 | no disponible en la informacion | 512 x 512 | CLIP ViT-L/14 | CreativeML OpenRAIL-M | Hugging Face |

La comparativa de rendimiento entre ellos no esta disponible; ademas, el modelo de znyd esta entrenado exclusivamente con formas sinteticas y no es intercambiable con los modelos de proposito general.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con formas geometricas 2D sinteticas de `Maazwaheed/set_SHAPES`; no es adecuado para fotografia, escenas complejas ni texto en imagen.
- Riesgo de alucinacion visual: fuera de la distribucion de entrenamiento (formas coloreadas simples) la salida sera impredecible y no debe interpretarse como generacion fiable.
- Idiomas: solo se documentan prompts en ingles; el comportamiento con otros idiomas no esta verificado.
- Sesgos: no se documentan sesgos especificos, pero el dataset sintetico puede inducir sesgos de posicion, tamano o paleta de colores no analizados.
- Licencia MIT: permisiva para uso comercial, pero el modelo depende en inferencia de `stabilityai/sd-vae-ft-mse` y `CompVis/stable-diffusion-v1-4`, cuyas licencias propias (CreativeML OpenRAIL-M en el caso de SD 1.4) deben revisarse antes de un uso comercial.
- Dependencia de descargas en la primera ejecucion: el VAE y el CLIP se descargan automaticamente desde Hugging Face, lo que requiere conectividad y anade peso y VRAM no contabilizados en el repo de 0,3 GB.
- Configuracion por defecto orientada a GPU: la inferencia usa CUDA y BF16; en CPU hay que editar la configuracion y el rendimiento no esta documentado.
- Madurez: 0 descargas y 1 like en el momento de la consulta, sin benchmarks publicados ni validacion externa; tratar como proyecto experimental.
- Fecha de creacion y actualizacion del repositorio: 2026-12-08, con una ventana de actualizacion de unos 21 minutos; no hay historial de versiones documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/znyd/text-to-shapeImage
- Repositorio de codigo: https://github.com/ZentResearch/chaotic-intelligence
- Dataset: https://huggingface.co/datasets/Maazwaheed/set_SHAPES
- VAE congelado: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Codificador de texto congelado: https://huggingface.co/CompVis/stable-diffusion-v1-4
