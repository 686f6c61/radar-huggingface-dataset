# Patil/PrismVAE

## Resumen

PrismVAE es un decodificador VAE para los modelos de difusion FLUX.2 e Ideogram 4.6 que reduce drásticamente el uso de memoria y el tiempo de decodificacion en imagenes grandes sin introducir artefactos de color. Lo publica el usuario Patil como un paquete de codigo y pesos (Apache 2.0) que reimplementa el decoder del VAE oficial de FLUX.2 usando estadisticas globales de la imagen completa en cada capa GroupNorm, calculando solo las salidas por franjas (strips) en lugar de mosaicos con solapamiento.

El problema que resuelve es tecnico y recurrente: cuando se decodifican imagenes de 2048x2048 o 4096x4096 en GPU con poca memoria, los pipelines suelen recurrir a "tiled decoding", lo que provoca desplazamientos de color porque las capas GroupNorm ven solo el mosaico y no la imagen completa. PrismVAE mantiene las estadisticas globales y elimina costuras y deriva de color, con un error medio de 0,11 niveles de color frente a 8,07 del decodificado por mosaicos (1536 px con solapamiento de 256 px) en una imagen de 4096x4096.

El modelo base es black-forest-labs/FLUX.2-klein-4B y los pesos son una copia sin modificar de su VAE (84.046.371 parametros). No es un modelo generativo en si, sino una pieza de infraestructura de inferencia (decoder) para pipelines de difusion. Su relevancia actual radica en habilitar la decodificacion de imagenes de alta resolucion en GPUs consumer y en entornos con VRAM limitada, con modos `fast`, `low` y `auto` que reducen el pico de memoria de 9,51 GB a 1,20-2,22 GB en 2048x2048.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder) de FLUX.2/Ideogram 4.6; decoder con GroupNorm global y computo por franjas |
| Parametros totales | 84.046.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/autoencoder) |
| Tipos de cuantizacion | bfloat16 (referencia y mediciones publicadas); no se documentan otras |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via diffusers / AutoencoderKLFlux2) |

## Arquitectura y entrenamiento

Se trata de un VAE convolutional con capas GroupNorm, heredado integramente de FLUX.2 Klein 4B (y con pesos practicamente identicos a los del VAE de Ideogram 4.6: 248 de 251 tensores son iguales, y los 3 restantes son estadisticas de normalizacion que la decodificacion con Ideogram no usa). El aporte de PrismVAE no es un reentrenamiento ni un ajuste fino: es una reimplementacion del decoder que preserva las estadisticas globales de la imagen completa en cada GroupNorm y calcula solo la salida por franjas. De este modo se evitan los mosaicos y las costuras.

No hay datos de entrenamiento, tokens, dataset ni etapas de RLHF/DPO porque el modelo no se entrena: es una copia de los pesos del VAE de referencia. La innovacion tecnica es el calculo por franjas con estadisticas globales, que mantiene la fidelidad numerica (las diferencias frente a una decodificacion normal son solo redondeos en bfloat16) mientras reduce el pico de memoria y el tiempo. El modo `low` manda los mapas de caracteristicas grandes a memoria principal; `auto` selecciona `fast` si cabe en la memoria libre. El encoder no se modifica.

## Capacidades

- Decodificacion de latentes VAE de FLUX.2/Ideogram 4.6 a imagenes en rango -1..1.
- Decodificacion de imagenes grandes (4096x4096) sin artefactos de color ni costuras.
- Modos de inferencia `fast`, `low` y `auto` para ajustar memoria y velocidad.
- Compatibilidad con diffusers (AutoencoderKLFlux2) y con la libreria looped-diffusion (v0.2 o superior).
- Integracion en ComfyUI mediante nodo "Prism VAE Decode (Low VRAM)".
- Reduccion del pico de memoria respecto a la decodificacion normal (medido en NVIDIA L40S).
- No incluye generacion de texto, codigo, tool calling ni capacidades multilingues: es un decoder de imagen.

## Casos de uso

- Decodificacion de imagenes 4096x4096 en GPUs con VRAM limitada: usar el modo `low` reduce el pico de memoria a 2,03 GB y mantiene la fidelidad de color, lo que permite generar o restaurar imagenes grandes en entornos donde el decodificado normal (9,51 GB en 2048x2048) no cabe.
- Pipelines de generacion con FLUX.2 Klein 4B: sustituir el VAE por defecto en diffusers o looped-diffusion para ahorrar memoria y acelerar el paso de decodificacion (por ejemplo, 424 ms frente a 742 ms en 2048x2048 con `fast`).
- Flujos de ComfyUI en estaciones de trabajo con poca GPU: instalar el nodo "Prism VAE Decode (Low VRAM)" para evitar que ComfyUI cambie a decodificacion por mosaicos y provoque deriva de color.
- Produccion de imagenes de alta resolucion para impresion o carteles: la ausencia de costuras y de desplazamiento de color (error medio 0,11 niveles frente a 8,07 con mosaicos) evita retoques posteriores de color.
- Servicios de inferencia multiusuario: el modo `auto` ajusta el consumo de memoria a la memoria libre de la GPU, lo que ayuda a mantener un throughput estable sin fallos por OOM.
- Investigacion sobre decodificacion VAE eficiente: sirve de implementacion de referencia para comparar estrategias de tiling frente a computo por franjas con estadisticas globales.
- Integracion en pipelines de difusion personalizados: el modulo `ideogram_decoder.py` solo requiere PyTorch, lo que facilita su uso fuera de diffusers en scripts propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo no es un modelo de lenguaje. Si se publican metricas de rendimiento de memoria y tiempo sobre NVIDIA L40S en bfloat16:

| Tamano | Decodificado normal | `fast` | `low` |
|---|---|---|---|
| 1024x1024 | 158 ms, 2,38 GB | 84 ms, 0,66 GB | 99 ms, 0,60 GB |
| 2048x2048 | 742 ms, 9,51 GB | 424 ms, 2,22 GB | 1,3 s, 1,20 GB |
| 4096x4096 | no medido | 3,0 s, 8,45 GB | 9,0 s, 2,03 GB |

Fidelidad frente a decodificacion normal en una imagen de 4096x4096 (Looped Ideogram 4.6 dev), en niveles de color 0-255:

| Metodo | Error medio | Error maximo |
|---|---|---|
| Mosaicos con solapamiento (1536 px, 256 px overlap) | 8,07 | 110 |
| PrismVAE | 0,11 | 12 |

Las diferencias restantes se atribuyen a redondeo en bfloat16; no es bit-identico.

## Requisitos de hardware

- VRAM estimada: pico adicional sobre los pesos de 0,60-0,66 GB (1024x1024), 1,20-2,22 GB (2048x2048) y 2,03-8,45 GB (4096x4096) segun modo.
- GPU recomendadas: NVIDIA L40S (mediciones oficiales en bfloat16); GPUs con soporte bfloat16 y al menos 2-3 GB libres para el modo `low`.
- Cabe en GPU consumer: si, en el modo `low`, para resoluciones de hasta 2048x2048 y 4096x4096 con el pico indicado (2,03 GB en 4096x4096), siempre que la GPU soporte bfloat16.
- Opciones de despliegue: diffusers (AutoencoderKLFlux2), looped-diffusion (v0.2 o superior), ComfyUI (nodo "Prism VAE Decode (Low VRAM)") y uso directo con PyTorch mediante `ideogram_decoder.py`.
- Latencia y throughput: 84 ms en 1024x1024 (`fast`), 424 ms en 2048x2048 (`fast`), 3,0 s en 4096x4096 (`fast`) y 9,0 s en 4096x4096 (`low`) sobre NVIDIA L40S en bfloat16.
- El modo `auto` (por defecto) elige `fast` si cabe en la memoria libre; `low` mantiene los mapas de caracteristicas grandes en memoria principal.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto/uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVAE | 84.046.371 | Decoder VAE FLUX.2/Ideogram 4.6 con estadisticas globales | Decodificacion de latentes VAE | Apache 2.0 | Hugging Face (Patil/PrismVAE) |
| VAE de FLUX.2 Klein 4B | mismo VAE (pesos de origen) | Decoder VAE original | Decodificacion normal; requiere mas VRAM | Apache 2.0 | Hugging Face (black-forest-labs/FLUX.2-klein-4B) |
| Decodificado por mosaicos en ComfyUI | no disponible | Tiling con solapamiento | Decodificacion de imagenes grandes con cambio de color | no disponible | integrado en ComfyUI |

No se dispone de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo acelera y reduce memoria en el decoder; el encoder no se modifica.
- No es bit-identico a la decodificacion normal: persisten diferencias por redondeo en bfloat16 (error maximo de 12 niveles de color en 4096x4096).
- En ComfyUI, su propio VAE Decode ya trabaja por franjas y es mas rapido cuando hay memmoria GPU de sobra; el nodo aporta cuando la memoria es escasa y ComfyUI pasaria a mosaicos.
- Es un proyecto no oficial: no lo desarrollan ni lo respaldan Ideogram ni Black Forest Labs.
- Los pesos son una copia sin modificar del VAE de FLUX.2 Klein 4B; la licencia Apache 2.0 se mantiene.
- Repo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso en produccion.
- No hay datos de sesgos (no es un modelo de lenguaje) ni de idiomas; la limitacion es de resolucion, memoria y precision numerica.
- El codigo `ideogram_decoder.py` requiere deshacer la normalizacion de latentes que aplican los pipelines antes de llamar a `vae.decode`.

## Enlaces

- Hugging Face: https://huggingface.co/Patil/PrismVAE
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio looped-diffusion: https://github.com/Tanmaypatil123/looped-diffusion
- Pipeline de ejemplo referenciado: https://huggingface.co/Patil/looped-ideogram-4.6-dev
