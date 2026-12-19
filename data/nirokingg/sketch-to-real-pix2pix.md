# nirokingg/sketch-to-real-pix2pix

## Resumen

`nirokingg/sketch-to-real-pix2pix` es un conjunto de generadores U-Net procedentes de una GAN condicional Pix2Pix, exportados a formato ONNX para su uso en navegador. El modelo resuelve la traduccion de bocetos o mapas de bordes a imagenes fotorrealistas en dominios concretos: zapatos, bolsos y bocetos a mano alzada. Lo publica el usuario `nirokingg`, con codigo, entrenamiento y pesos PyTorch originales en el repositorio de GitHub de NasserHossam.

El paquete incluye tres variantes con resolucion y calidad muy distintas: `shoes.onnx` (256 px, entrenado con Edges2Shoes), `handbags.onnx` (256 px, Edges2Handbags) y `sketchy.onnx` (128 px, Sketchy, experimental). Los pesos se almacenan en float16 pero la computacion se realiza en float32. El interes practico esta en su ligereza y en el formato ONNX, que permite ejecutar la inferencia en el cliente sin backend GPU dedicado.

No es un modelo de lenguaje ni un modelo fundacional: es un modelo de imagen-a-imagen de dominio estrecho, con metricas de validacion publicadas (L1, PSNR y SSIM) que permiten evaluar su calidad real antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN condicional Pix2Pix con generador U-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | pesos en float16, computo en float32 (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Resolucion de entrada | 256 px (`shoes.onnx`, `handbags.onnx`), 128 px (`sketchy.onnx`) |
| Entrada | tensor float32 `[1, 3, S, S]`, lineas oscuras sobre fondo blanco, escalado a [-1, 1] |
| Salida | tensor float32 `[1, 3, S, S]` en [-1, 1] |
| Tamano del repo | 0,4 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

Cada variante es el generador U-Net de una Pix2Pix cGAN (Isola et al., 2017) entrenada para traducir un mapa de bordes o boceto a una fotografia. La model card indica que `shoes.onnx` y `handbags.onnx` usan sobremuestreo con convolucion transpuesta y "resize + conv" respectivamente, mientras que `sketchy.onnx` usa convolucion transpuesta. No se detalla la profundidad del U-Net ni el discriminador empleado (PatchGAN es lo habitual en Pix2Pix, pero no se confirma en la informacion disponible).

Los datos de entrenamiento son: Edges2Shoes con 20.000 pares durante 15 epocas en GPU de Kaggle; Edges2Handbags con 10.000 pares durante 15 epocas en GPU de Kaggle; y Sketchy con 5.000 pares entrenados en CPU, marcado como experimental y de boceto a mano alzada. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento posteriores, algo esperable en un modelo GAN de este tipo.

## Capacidades

- Traduccion de bocetos o mapas de bordes a imagenes fotorrealistas en dominios especificos (zapatos, bolsos).
- Generacion de imagen a partir de entrada condicional con control por contorno, no por prompt textual.
- Inferencia en navegador gracias a la exportacion ONNX y al almacenamiento de pesos en float16.
- Ejecucion en CPU viable (la variante `sketchy.onnx` se entreno integramente en CPU).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision de alto nivel ni audio.

## Casos de uso

- Prototipado de diseno de calzado: un disenador dibuja el contorno de una zapatilla y el modelo `shoes.onnx` genera una propuesta fotorrealista a 256 px para iterar rapidamente sobre la forma antes de modelar en 3D.
- Diseno de bolsos y marroquineria: `handbags.onnx` permite convertir bocetos de silueta en imagenes de referencia para presentaciones comerciales o validacion con clientes.
- Demos interactivas en navegador: al estar en ONNX, el modelo puede cargarse en una pagina web con ONNX Runtime Web y ofrecer una demo de "boceto a foto" sin servidor de inferencia.
- Aumento de datos para vision por computador: generar pares sinteticos boceto-foto para entrenar o aumentar datasets de segmentacion de contornos o clasificacion de producto.
- Educacion y divulgacion de GANs: el modelo sirve como ejemplo didactico de Pix2Pix condicional con metricas publicadas (L1, PSNR, SSIM) para explicar el efecto de la resolucion y del tamano del dataset.
- Filtros creativos en aplicaciones moviles o web: integracion ligera para convertir trazos del usuario en imagenes estilizadas en dominios acotados, con la advertencia de que la calidad cae fuera de los dominios entrenados.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre 200 imagenes de validacion:

| Archivo | Entrenado con | Resolucion | Sobremuestreo | Val L1 (menor mejor) | PSNR (mayor mejor) | SSIM (mayor mejor) |
|---|---|---|---|---|---|---|
| `shoes.onnx` | Edges2Shoes, 20.000 pares x 15 epocas | 256 px | convolucion transpuesta | 0,073 | 16,1 dB | 0,748 |
| `handbags.onnx` | Edges2Handbags, 10.000 pares x 15 epocas | 256 px | resize + conv | 0,111 | 13,8 dB | 0,641 |
| `sketchy.onnx` | Sketchy, 5.000 pares (CPU, experimental) | 128 px | convolucion transpuesta | 0,239 | 10,8 dB | 0,204 |

No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,4 GB y cada variante es un U-Net a 256 px o 128 px, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (RTX 3060 o superior) es sobrada. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web, Mobile), ONNX Runtime Web para navegador, TensorRT tras conversion, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `nirokingg/sketch-to-real-pix2pix` | Pix2Pix cGAN, ONNX | 128-256 px | MIT | Hugging Face + GitHub | Dominios acotados (zapatos, bolsos, bocetos) |
| Pix2Pix original (Isola et al.) | cGAN PyTorch | 256 px | BSD | GitHub oficial | Implementacion de referencia, sin pesos preentrenados por dominio |
| CycleGAN | GAN no apareada | 256 px | BSD | GitHub oficial | Traduccion sin pares, dominios genericos |
| ControlNet (Stable Diffusion) | Difusion condicionada | 512+ px | CreativeML OpenRAIL-M | Hugging Face | Mucho mayor calidad y generalidad, pero requiere GPU y prompt textual |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo solo genera zapatos, bolsos o bocetos segun la variante; fuera de esos dominios la salida sera incoherente.
- Calidad limitada: PSNR de 10,8 a 16,1 dB y SSIM de 0,204 a 0,748 indican resultados aceptables solo en `shoes.onnx`; `sketchy.onnx` es experimental y de baja fidelidad.
- Resolucion maxima de 256 px, insuficiente para produccion grafica sin reescalado posterior.
- Riesgo de artefactos y alucinacion visual: como toda GAN, puede inventar texturas o detalles no presentes en el boceto.
- Sin soporte de prompt textual: no se puede guiar la generacion con lenguaje natural.
- Sin datos de sesgo documentados; al entrenarse con datasets de producto (Edges2Shoes, Edges2Handbags), hereda sus sesgos de estilo y distribucion.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantia ni soporte del autor.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se documentan requisitos de normalizacion mas alla de escalar a [-1, 1]; un preprocesado incorrecto degradara la salida.

## Enlaces

- Hugging Face: https://huggingface.co/nirokingg/sketch-to-real-pix2pix
- Demo en Spaces: https://huggingface.co/spaces/NasserHossam/sketch-to-real-pix2pix
- Codigo, entrenamiento y pesos PyTorch: https://github.com/NasserHossam/Sketch-to-Real-Image-Translation-cGAN
