# TeamAudiyo/MM3-GGUF

## Resumen

MM3-GGUF es una distribucion de pesos cuantizados en formato GGUF del backbone DiT (Diffusion Transformer) del modelo MiniMax-Music-3, desarrollado originalmente por MiniMaxAI y cuantizado por TeamAudiyo. El modelo resuelve la generacion de audio y musica a partir de descripciones textuales (text-to-music y text-to-audio), produciendo canciones estructuradas de hasta 5 minutos en estereo a 32 kHz. Su relevancia actual radica en que permite ejecutar un modelo de generacion musical de alta fidelidad en hardware de consumo, algo impracticable con los pesos originales en BF16.

La arquitectura subyacente es un transformer de difusion (DiT) con aproximadamente 2.457 millones de parametros (2,46 mil millones). El repositorio incluye unicamente el backbone DiT cuantizado; para la inferencia completa se requieren ademas un text encoder y un VAE distribuidos por separado por Comfy-Org. La integracion se realiza a traves de la extension ComfyUI-GGUF, que emplea llama.cpp para cargar los pesos cuantizados.

El modelo se publica bajo licencia Apache-2.0, heredada del release original de MiniMax, lo que facilita su uso comercial. La longitud de contexto, los idiomas soportados y los datos de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parametros totales | 2.457.073.817 (~2,46 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (backbone DiT); text encoder y VAE en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base MiniMax-Music-3 emplea un Diffusion Transformer como backbone generativo, es decir, un transformer entrenado con objetivos de difusion para sintetizar audio musical. La distribucion MM3-GGUF contiene exclusivamente este backbone cuantizado; el pipeline completo se compone de tres piezas: el DiT (GGUF), un text encoder en BF16 que codifica el prompt textual y un VAE (denominado `minimax_music3_dav.safetensors`) que decodifica la representacion latente en audio estereo a 32 kHz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento original. La cuantizacion se ha realizado con llama.cpp a traves de la extension ComfyUI-GGUF, lo que permite cargar los pesos en VRAM reducida manteniendo la estructura del DiT. El tamano del repositorio es de 14,2 GB, correspondiente al conjunto de variantes cuantizadas publicadas.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) con estructura de cancion completa de hasta 5 minutos.
- Generacion de audio a partir de texto (text-to-audio) en estereo a 32 kHz.
- Salida de alta fidelidad en la variante Q8_0, descrita por el autor como casi sin perdida.
- Integracion nativa con ComfyUI mediante nodos `Unet Loader (GGUF)`, `CLIP Text Encode` y `VAE Loader`.
- Ejecucion local en hardware de consumo gracias a la cuantizacion GGUF.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Produccion musical asistida: el modelo genera pistas completas de hasta 5 minutos a partir de un prompt descriptivo, util para bocetos rapidos de composicion en estudios pequenos que no disponen de GPUs de datacenter.
- Creacion de bandas sonoras para video: con la variante Q4_K_M (~6 GB de VRAM) se pueden generar temas de fondo por escena dentro de un flujo de edicion en ComfyUI, sin depender de servicios en la nube.
- Prototipado de jingles y musica publicitaria: la ventana de generacion de hasta 5 minutos permite producir piezas de formato corto completas con estructura (intro, desarrollo, cierre) en una sola pasada.
- Generacion de audio para videojuegos indie: la licencia Apache-2.0 permite integrar el modelo en pipelines de asset generation para musica de niveles y menus, con control de costes al ejecutarse en local.
- Investigacion en generacion musical: el acceso a pesos cuantizados y a las distintas variantes (F16 como referencia, Q8_0 casi sin perdida) facilita estudios de degradacion por cuantizacion en modelos de difusion de audio.
- Automatizacion de contenido para podcasts y streaming: generacion de cortinas musicales y transiciones a partir de descripciones textuales, ejecutada en estaciones de trabajo con GPUs de gama media.
- Demostraciones y docencia: la variante Q3_K_M (~4 GB de VRAM) permite ejecutar el modelo en portatiles con GPU discreta para clases y talleres sobre difusion aplicada a audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona tamanos de archivo y estimaciones de VRAM por variante de cuantizacion, sin metricas objetivas de calidad musical (FAD, CLAP score u otras).

## Requisitos de hardware

- VRAM estimada segun variante (incluye overhead de text encoder y VAE):
  - F16: ~16 GB o mas.
  - Q8_0: ~12 GB.
  - Q6_K: ~10 GB.
  - Q5_K_M: ~8 GB.
  - Q4_K_M: ~6 GB (adecuada para tarjetas de 8 GB).
  - Q3_K_M: ~4 GB (pruebas en VRAM muy reducida).
- GPU recomendadas: no se especifican modelos concretos; por las cifras de VRAM, una RTX 4090 (24 GB) cubre todas las variantes, una RTX 4080/4070 Ti (12-16 GB) cubre Q8_0 y superiores, y tarjetas de 8 GB como la RTX 3060 Ti o 4060 pueden usar Q4_K_M.
- Cabe en GPU de consumo: si, desde Q4_K_M en tarjetas de 8 GB y Q3_K_M en configuraciones de ~4 GB.
- Opciones de despliegue: ComfyUI con la extension ComfyUI-GGUF (via llama.cpp). No se documentan otros runners (vLLM, TGI, Ollama) para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base MiniMax-Music-3 en BF16 requiere mucho mas VRAM que las variantes GGUF aqui publicadas, pero no se han facilitado cifras concretas de rendimiento comparado.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MM3-GGUF (este) | ~2,46 B (DiT) | no disponible | Apache-2.0 | GGUF | Hugging Face |
| MiniMax-Music-3 (base) | no disponible | no disponible | Apache-2.0 | safetensors BF16 | Hugging Face |
| Alternativas de text-to-music | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene solo el backbone DiT; sin el text encoder y el VAE de Comfy-Org el modelo no es funcional.
- La cuantizacion introduce degradacion de calidad: el autor califica Q3_K_M como "fair" y Q4_K_M como "good", por debajo de la referencia F16.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio entrenado con datos no especificados, puede reproducir estilos, voces o patrones presentes en su dataset de entrenamiento.
- Riesgo de alucinacion y de resultados fuera de las indicaciones del prompt: no hay informacion sobre tecnicas de alineacion (RLHF/DPO) ni sobre filtros de seguridad.
- No se especifican los idiomas soportados en los prompts, lo que impide garantizar un comportamiento correcto fuera del ingles.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los componentes auxiliares (text encoder y VAE) antes de desplegar en produccion.
- El flujo depende de ComfyUI y su extension GGUF; no hay soporte documentado para otros servidores de inferencia.
- Las estimaciones de VRAM son del autor y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamAudiyo/MM3-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Integracion ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-Music-3
- Extension ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Perfil del cuantizador: https://huggingface.co/chainlabs
- Licencia Apache-2.0: https://huggingface.co/MiniMaxAI/MiniMax-Music3
