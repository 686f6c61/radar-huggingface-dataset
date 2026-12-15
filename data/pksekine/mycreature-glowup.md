# pksekine/mycreature-glowup

## Resumen

My Creature: Glow up es una conversión a Core ML (pesos float16) del modelo de difusión SDXS-512-Dreamshaper de IDKiro, junto con su ControlNet de bocetos (sdxs-512-dreamshaper-sketch). El autor, pksekine, lo publica como ficheros para inferencia en dispositivo (on-device) destinados a la función "Glow up" del juego infantil *My Creature*: redibujar el dibujo de una criatura hecho por un niño en un estilo de dibujo animado pulido, en un solo paso y sin conexión.

Técnicamente se trata de una pipeline de difusión latente de un solo paso (one-step) que combina un codificador de texto CLIP, un UNet, un decodificador VAE reducido y un ControlNet de bocetos, todo fusionado en un único modelo Core ML llamado `Generator`, más un segundo modelo `TextEncoder`. El repositorio ocupa 1,3 GB y no incluye pesos en safetensors ni GGUF, sino artefactos Core ML para el ecosistema Apple.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de despliegue concreto para una aplicación iOS/macOS. Resulta útil como ejemplo de cómo destilar y empaquetar un modelo de difusión de un paso para ejecución local en hardware Apple con latencia muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente de un paso (SDXS) con ControlNet de bocetos, codificador de texto CLIP, UNet y decodificador VAE reducido; empaquetado como Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | float16 (pesos convertidos a float16); no se documentan otras |
| Idiomas soportados | no disponible (el prompt de texto se codifica con CLIP en ingles, segun los ficheros del tokenizador) |
| Licencia | CreativeML Open RAIL++-M (etiquetada como openrail++), con restricciones de uso del anexo A |
| Formato de pesos | Core ML (paquetes `Generator` y `TextEncoder`), mas `vocab.json`, `merges.txt`, `noise.f32` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es SDXS (Song et al., arXiv:2403.16627), una familia de modelos de difusión latente de un solo paso con condicionamiento por imagen. En esta conversión se fusionan en un único modelo Core ML (`Generator`) el muestreador de un paso, el ControlNet de bocetos, el UNet y el decodificador; el codificador de texto CLIP se mantiene como modelo separado (`TextEncoder`). Los pesos se convierten a float16 y se incluye una semilla de ruido fija (`noise.f32`, semilla 7) para que la generación sea determinista.

No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por preferencias (RLHF/DPO) en la información disponible. La innovación técnica relevante es la destilación a un único paso de muestreo, que elimina la necesidad de iteraciones múltiples y hace viable la inferencia en dispositivo en el juego. La conversión a Core ML permite ejecutar el pipeline en el Neural Engine o la GPU de Apple sin servidor.

## Capacidades

- Generación de imagen a partir de un boceto (sketch-to-image) y un prompt de texto, en un solo paso de muestreo.
- Redibujado estilizado: transforma un dibujo infantil en una versión "pulida" de estilo dibujo animado.
- Condicionamiento por ControlNet de bocetos, que preserva la estructura del dibujo de entrada.
- Inferencia en dispositivo (on-device) mediante Core ML, sin conexión a red.
- Generación determinista gracias a la semilla de ruido fija incluida (`noise.f32`, semilla 7).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto/audio.

## Casos de uso

- Función "Glow up" en el juego *My Creature*: el modelo recibe el boceto de la criatura dibujada por el niño y devuelve una versión redibujada en estilo cartoon en un solo paso, ejecutándose en el dispositivo del usuario.
- Aplicaciones infantiles de dibujo en iOS/macOS: integrar el pipeline Core ML para ofrecer una previsualización estilizada inmediata del dibujo sin enviar imágenes a un servidor, lo que reduce costes y protege la privacidad de los menores.
- Modo sin conexión en tablets y móviles: al ser Core ML y no requerir red, funciona en entornos sin conectividad o con políticas de datos restrictivas (aulas, dispositivos compartidos).
- Prototipado de experiencias creativas con latencia baja: la naturaleza de un solo paso permite respuestas casi instantáneas, adecuada para interfaces donde el usuario espera ver el resultado al instante.
- Generación determinista para pruebas y control de calidad: la semilla fija incluida facilita reproducir exactamente la misma salida en tests de regresión de la app.
- Base para fine-tuning o destilación en otros estilos: al estar construido sobre SDXS-512-Dreamshaper y su ControlNet, sirve como punto de partida para adaptar el pipeline a otros estilos o dominios con las mismas restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple mediante Core ML (Neural Engine o GPU), requisito implícito del formato; no se especifica hardware mínimo en la información disponible.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 1,3 GB y los pesos están en float16, pero no se documenta el pico de memoria en ejecución.
- GPU recomendadas: no disponible; al ser Core ML, el objetivo son chips Apple (series A y M), no GPUs NVIDIA.
- Cabe en hardware de consumo Apple (iPhone, iPad, Mac con chip de la serie M) por diseño, aunque no se detallan modelos concretos.
- Opciones de despliegue: Core ML (paquetes `Generator` y `TextEncoder`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible; la model card solo indica que la generación es "en un paso".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| My Creature: Glow up (esta ficha) | no disponible | no aplica | no disponible | CreativeML Open RAIL++-M | Core ML, 1,3 GB, 0 descargas |
| IDKiro/sdxs-512-dreamshaper | no disponible | no aplica | no disponible | CreativeML Open RAIL++-M | Hugging Face (modelo base) |
| IDKiro/sdxs-512-dreamshaper-sketch | no disponible | no aplica | no disponible | CreativeML Open RAIL++-M | Hugging Face (ControlNet de bocetos) |

Los dos modelos base son las alternativas directas: esta ficha es una conversión empaquetada de ambos para Core ML, con los componentes fusionados en un solo `Generator` y pesos en float16. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: diseñado exclusivamente para la función "Glow up" de un juego concreto; no es un modelo de propósito general.
- Licencia CreativeML Open RAIL++-M con restricciones de uso del anexo A: conviene revisar las limitaciones de uso antes de cualquier despliegue comercial distinto del previsto.
- No se documentan sesgos conocidos ni evaluación de alucinación; al ser un modelo de imagen, el riesgo se traslada a sesgos en el estilo generado y a la fidelidad al boceto.
- El prompt de texto se procesa con el tokenizador CLIP incluido (`vocab.json`, `merges.txt`), orientado a inglés; no se documenta soporte multilingüe.
- Generación determinista por semilla fija: útil para reproducibilidad, pero limita la variedad de salidas si no se modifica el ruido de partida.
- Dependencia del ecosistema Core ML: no es portable directamente a entornos Linux o GPUs NVIDIA sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni documentación de evaluación.
- No se especifican requisitos mínimos de hardware ni latencias medidas, por lo que el rendimiento real en dispositivo debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/pksekine/mycreature-glowup
- Modelo base (text encoder, UNet, VAE): https://huggingface.co/IDKiro/sdxs-512-dreamshaper
- Modelo base (ControlNet de bocetos): https://huggingface.co/IDKiro/sdxs-512-dreamshaper-sketch
- Paper SDXS: https://arxiv.org/abs/2403.16627
