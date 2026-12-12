# t8star/Comfy-SenseNova-Realita

## Resumen

Comfy-SenseNova-Realita es un empaquetado listo para ComfyUI del modelo SenseNova-Realita V1.0, un modelo de generacion de video a partir de imagen (image-to-video) y de audio (audio-to-video) desarrollado originalmente por SenseNova (el laboratorio de IA de SenseTime) y redistribuido por el usuario t8star en formato diffusers, safetensors y GGUF. El modelo base es lightx2v/SenseNova-Realita-V1.0-FP8, una version cuantizada en FP8 del original, y este repositorio anade los ficheros de configuracion y los pesos GGUF necesarios para ejecutarlo en el ecosistema ComfyUI sin montar un pipeline manual.

El interes practico del modelo esta en su doble modalidad de entrada: puede animar una imagen fija o sincronizar un clip de video con una pista de audio, lo que lo situa en la categoria de modelos de generacion de video condicionada por audio (audio-driven video generation). Con aproximadamente 33.120 millones de parametros y un repositorio de 366,7 GB, es un modelo de gran tamano pensado para inferencia en GPU de datacenter o en configuraciones multi-GPU, no para equipos de consumo.

La relevancia actual viene de la combinacion de tres factores: la licencia comunitaria de MiniMax (minimax-h3-community-license-agreement), que permite uso comercial bajo condiciones, el soporte de cuantizacion GGUF que reduce los requisitos de VRAM, y la integracion nativa con ComfyUI, que lo hace accesible a flujos de trabajo de creadores sin necesidad de codigo. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video, base SenseNova-Realita V1.0) |
| Parametros totales | 33.122.992.896 (~33,1 mil millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (version base lightx2v), GGUF (incluido en el repo) |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | minimax-h3-community-license-agreement (acceso gated) |
| Formato de pesos | safetensors, GGUF, diffusers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por el nombre y la categoria (image-to-video y audio-to-video con pipeline diffusers) se trata de un modelo de difusion para generacion de video, probablemente un transformer de difusion (DiT) con acondicionamiento por imagen y por audio, pero no se confirma en la model card ni en los metadatos. El modelo base es SenseNova-Realita V1.0, publicado por SenseNova, y este repositorio es una redistribucion cuantizada (FP8 y GGUF) preparada para ComfyUI.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Cualquier afirmacion al respecto seria especulativa y no se incluye.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video): anima una imagen fija generando una secuencia de frames coherente.
- Generacion de video condicionada por audio (audio-to-video): sincroniza el movimiento con una pista de audio, util para doblaje, avatares parlantes o musica.
- Soporte de prompts en chino e ingles.
- Integracion con ComfyUI mediante nodos y flujos de trabajo preconfigurados.
- Formatos de pesos multiples (safetensors, GGUF) para distintos niveles de VRAM.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, es un modelo generativo de video).
- No se documenta thinking mode, vision de entrada arbitraria ni capacidades de audio de salida.

## Casos de uso

- Animacion de retratos para redes sociales: a partir de una foto fija y un clip de audio, el modelo genera un video con movimiento facial y labial sincronizado, adecuado para contenido de creadores.
- Doblaje y localizacion de video: se toma el video original y una pista de audio en otro idioma y el modelo regenera el movimiento para que coincida con la nueva locucion.
- Avatares parlantes para atencion al cliente: generar respuestas en video de un presentador virtual a partir de un audio TTS, integrado en un pipeline de ComfyUI.
- Previsualizacion de storyboards: animar ilustraciones o conceptos fijos para validar secuencias antes de produccion.
- Contenido musical: generar visuales que reaccionen a la pista de audio para videoclips o visualizers.
- Prototipado de efectos visuales: producir clips cortos de referencia para equipos de VFX sin rodaje.
- Marketing y e-commerce: animar fotos de producto con audio promocional para anuncios cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con ~33,1 mil millones de parametros, en FP8 se estiman del orden de 33-40 GB solo para pesos, mas memoria para activaciones y el VAE de video, por lo que se recomienda 48-80 GB de VRAM.
- La version GGUF permite reducir requisitos, pero no se especifican los niveles de cuantizacion ni su VRAM exacta.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En consumer, solo GPU con 24 GB o mas (RTX 4090, RTX 5090) y probablemente con cuantizacion agresiva y offloading.
- Despliegue: ComfyUI (soporte nativo via este repo), diffusers; no se documenta soporte de vLLM, TGI, llama.cpp ni Ollama (no aplica a modelos de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy-SenseNova-Realita | ~33,1 B | no disponible | image-to-video, audio-to-video | minimax-h3-community (gated) | Hugging Face, ComfyUI |
| SenseNova-Realita V1.0 (original) | ~33,1 B (misma base) | no disponible | image-to-video, audio-to-video | no disponible en esta ficha | Hugging Face (lightx2v) |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- Licencia minimax-h3-community-license-agreement: revisar las clausulas antes de uso comercial; no es una licencia open source permisiva.
- Solo soporta prompts en chino e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de artefactos y alucinacion visual en videos largos o con movimientos complejos, tipico de modelos de difusion de video.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos web puede reproducir sesgos de genero, etnia y cultura.
- Requisitos de hardware muy elevados; no apto para GPU de consumo sin cuantizacion agresiva.
- Tamano del repositorio de 366,7 GB: la descarga completa requiere espacio en disco considerable.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual.

## Enlaces

- Hugging Face: https://huggingface.co/t8star/Comfy-SenseNova-Realita
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Version GGUF: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Version FP8: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
