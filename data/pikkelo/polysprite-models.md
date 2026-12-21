# pikkelo/polysprite-models

## Resumen

`pikkelo/polysprite-models` no es un modelo de lenguaje, sino un repositorio de pesos auxiliares (LoRAs, adapters y decodificadores VAE/TAE) para Polysprite, un estudio local-first orientado a la generación de sprites 2D en pixel-art y personajes y props 3D low-poly. Lo publica el usuario `pikkelo` en Hugging Face con un tamaño total de repositorio de 0,5 GB y una licencia marcada como `other`.

El repositorio agrupa 11 ficheros en formato `safetensors`: cuatro adapters y LoRAs para el modelo base Anima (transparencia RGBA nativa, T-pose condicionada por referencia frontal, pintado de texturas multi-vista de 6 ángulos y estilos pixel-art), tres decodificadores VAE/TAE rápidos para Anima (alpha 8x, alpha binario 2x y decodificador directo pixel-art) y un decodificador de previsualización en vivo para los latentes de Hunyuan3D-2 Paint.

Su relevancia es de nicho: cubre la parte de post-procesado y control de estilo de un pipeline de generación de assets para videojuegos, con decodificadores de muy bajo coste (entre 2,3 y 8,1 MiB) pensados para previsualización por paso. No hay información sobre arquitectura del modelo base, parámetros, contexto ni idiomas, porque el repositorio no contiene un modelo generativo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adapters y decodificadores sobre modelos base: Anima, derivado de NVIDIA Cosmos-Predict2-2B, y Hunyuan3D-2 Paint) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `safetensors` sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | `other`: CircleStone Labs Non-Commercial License v1.2 para `anima/**` (derivada de NVIDIA Open Model License) y Tencent Hunyuan 3D 2.0 Community License para `hy3d_paint/preview_tae.safetensors` |
| Formato de pesos | `safetensors` (con `SHA256SUMS.txt` para verificación de integridad) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura de los modelos base ni los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se describe son los componentes individuales y su función:

- `anima/adapters/alpha.safetensors` (126,0 MiB): adapter de transparencia RGBA nativa para Anima.
- `anima/adapters/front_tpose.safetensors` (43,8 MiB): adapter de T-pose de personaje condicionada por una referencia frontal.
- `anima/adapters/mvpaint.safetensors` (111,3 MiB): adapter de pintado de texturas multi-vista en 6 ángulos.
- `anima/loras/pixel_art.safetensors` (87,6 MiB): LoRA de estilo pixel-art con ejes de estilo 2D para generación de sprites 2D y 3D.
- `anima/loras/pixel_painterly.safetensors` y `anima/loras/pixel_retro.safetensors` (43,8 MiB cada uno): variantes opcionales de estilo pixel-art con acabado pictórico y retro.
- `anima/loras/gamecg.safetensors` (43,8 MiB): LoRA de estilo de personaje CG pintado para juegos.
- `anima/vae/alpha_tae.safetensors` (3,2 MiB): decodificador neuronal rápido de alpha 8x guiado por RGB con limpieza de bordes.
- `anima/vae/pixel_alpha_tae.safetensors` (8,1 MiB): decodificador rápido de alpha binario 2x guiado por RGB para recortes de pixel-art a 1x.
- `anima/vae/pixel_tae.safetensors` (7,7 MiB): decodificador directo de pixel-art 2x y decodificador de previsualización en vivo por paso.
- `hy3d_paint/preview_tae.safetensors` (2,3 MiB): decodificador de previsualización por paso, basado en TAESD (MIT) ajustado sobre latentes de Hunyuan3D-2 Paint.

La innovación técnica destacable es el uso de decodificadores TAE (Tiny AutoEncoder) para previsualización en vivo durante la generación, con tamaños de entre 2,3 y 8,1 MiB, lo que permite ver el progreso paso a paso sin ejecutar el VAE completo. El modelo base Anima se declara derivado de NVIDIA Cosmos-Predict2-2B, un modelo de difusión de 2B parámetros, pero no se aportan más datos de entrenamiento.

## Capacidades

- Generación y control de sprites 2D en pixel-art y personajes y props 3D low-poly, siempre a través del pipeline Polysprite y de los modelos base correspondientes.
- Transparencia RGBA nativa en las salidas mediante el adapter `alpha`.
- Condicionamiento por referencia frontal para generar T-poses de personaje coherentes.
- Pintado de texturas multi-vista en 6 ángulos mediante el adapter `mvpaint`.
- Control de estilo mediante LoRAs: pixel-art con ejes de estilo 2D, acabado pictórico, acabado retro y estilo CG pintado de juego.
- Decodificación rápida de alpha (8x y binario 2x) y de pixel-art (2x) para recortes y previsualización.
- Previsualización en vivo por paso de difusión con los decodificadores TAE.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Producción de sprites para videojuegos 2D: el LoRA `pixel_art` con ejes de estilo 2D permite generar variantes coherentes de un mismo personaje o prop manteniendo la estética pixel-art del proyecto.
- Generación de hojas de personaje con transparencia: el adapter `alpha` produce RGBA nativo y el decodificador `pixel_alpha_tae` entrega recortes binarios a 1x listos para motores de juego que no admiten canal alfa suavizado.
- Creación de T-poses para rigging: el adapter `front_tpose` condiciona la pose a partir de una única referencia frontal, lo que simplifica la preparación de personajes para animación esquelética.
- Texturizado de assets 3D low-poly: el adapter `mvpaint` pinta texturas coherentes en 6 ángulos, útil para props y personajes que se van a ver desde múltiples cámaras.
- Previsualización interactiva en un estudio local: los decodificadores TAE de 2,3 a 8,1 MiB permiten mostrar cada paso de difusión en tiempo real en hardware modesto, acelerando la iteración de prompts y estilos.
- Exploración de estilos artísticos: los LoRAs `pixel_painterly`, `pixel_retro` y `gamecg` permiten comparar acabados sobre el mismo prompt sin reentrenar el modelo base.
- Integración en pipelines de assets para prototipado: al ser ficheros `safetensors` con sumas SHA-256 publicadas, se pueden versionar y verificar en un repositorio de assets de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los modelos base (Anima deriva de Cosmos-Predict2-2B, pero no se publica el consumo). Los adapters y decodificadores suman menos de 0,5 GB en disco y su huella en VRAM es proporcional a su tamaño.
- GPU recomendadas: no disponible. Los decodificadores TAE (2,3 a 8,1 MiB) están diseñados para ejecutarse en hardware modesto, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: los decodificadores y adapters sí; el modelo base Anima no se especifica.
- Opciones de despliegue: el repositorio está pensado para el estudio Polysprite (https://github.com/pikkelo/polysprite). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `pikkelo/polysprite-models` | Adapters, LoRAs y decodificadores TAE para Anima y Hunyuan3D-2 Paint | 0,5 GB en total (11 ficheros) | `other` (CircleStone no comercial y Tencent Hunyuan 3D 2.0) | Hugging Face |
| `madebyollin/taesd` | Tiny AutoEncoder para previsualización de latentes SD | No disponible | MIT | Hugging Face |
| Hunyuan3D-2 Paint | Modelo de pintado de texturas 3D | No disponible | Tencent Hunyuan 3D 2.0 Community License | Hugging Face |
| NVIDIA Cosmos-Predict2-2B | Modelo de difusión base del que deriva Anima | 2B | NVIDIA Open Model License | Hugging Face |

No se dispone de comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los componentes `anima/**` están bajo la CircleStone Labs Non-Commercial License v1.2 y solo pueden usarse con fines no comerciales y no de producción salvo licencia separada de CircleStone Labs LLC.
- El decodificador `hy3d_paint/preview_tae.safetensors` está sujeto a la Tencent Hunyuan 3D 2.0 Community License y su Acceptable Use Policy, y no está licenciado en la Unión Europea, Reino Unido ni Corea del Sur.
- Los pesos de Anima derivan de NVIDIA Cosmos-Predict2-2B bajo la NVIDIA Open Model License, con las obligaciones de atribución correspondientes.
- No son modelos autónomos: sin el modelo base Anima o Hunyuan3D-2 Paint y sin el pipeline Polysprite, los ficheros no generan nada por sí solos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas ni contexto, al no tratarse de un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de actualización (2026-12-06) es anterior a la de creación (2026-12-15), lo que conviene verificar antes de confiar en los metadatos.
- No se documenta soporte de cuantización ni de despliegue fuera de Polysprite, lo que limita su integración en infraestructuras estándar de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pikkelo/polysprite-models
- Proyecto Polysprite: https://github.com/pikkelo/polysprite
- Lista de checksums: https://huggingface.co/pikkelo/polysprite-models/blob/main/SHA256SUMS.txt
- Licencia CircleStone Labs Non-Commercial v1.2: https://huggingface.co/pikkelo/polysprite-models/blob/main/LICENSES/CircleStone-Labs-Non-Commercial-License-v1.2.md
- Licencia NVIDIA Open Model: https://huggingface.co/pikkelo/polysprite-models/blob/main/LICENSES/NVIDIA-Open-Model-License.txt
- Licencia Tencent Hunyuan 3D 2.0 Community: https://huggingface.co/pikkelo/polysprite-models/blob/main/LICENSES/Tencent-Hunyuan3D-2.0-Community-License.txt
- Política de uso aceptable de Hunyuan 3D 2.0: https://huggingface.co/pikkelo/polysprite-models/blob/main/LICENSES/Tencent-Hunyuan3D-2.0-Acceptable-Use-Policy.txt
- TAESD (base del decodificador de previsualización): https://huggingface.co/madebyollin/taesd
