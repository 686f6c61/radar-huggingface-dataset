# Nyx8912/krea2-turbo-uncensored-v1.1

## Resumen

krea2-turbo-uncensored-v1.1 es un modelo de difusion para generacion y edicion de imagenes publicado por Nyx8912, derivado de krea/Krea-2-Turbo y conradlocke/krea2-identity-edit. Se trata de un build pre-fusionado y cuantizado en el que se han integrado cinco LoRA sobre los pesos base: detalle facial, edicion de identidad, turbo de 4 pasos, refinado de piel y reduccion de rechazos (NSFW). El resultado es un modelo orientado a generacion rapida (4 a 8 pasos, CFG 1.0) con filtros de seguridad reducidos.

El modelo se distribuye en formatos GGUF y FP8, con un total de aproximadamente 12.820 millones de parametros y un repositorio de 36,4 GB. La arquitectura es un transformer de difusion (no un modelo de lenguaje), pensado para ejecutarse en ComfyUI dentro de la carpeta `diffusion_models`, acompanado de un text encoder Qwen3-VL de 4B en FP8 y un VAE de Qwen Image.

Su relevancia actual radica en la combinacion de velocidad (4 pasos minimos, 16 maximos) con edicion de imagen por prompt y preservacion de identidad, ademas de una licencia MIT permisiva para uso comercial. El modelo esta etiquetado como `not-for-all-audiences` por su contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (image generation/edit) |
| Parametros totales | 12.820.073.036 (~12,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M), FP8, safetensors |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF, safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion derivado de Krea-2-Turbo, con edicion de identidad heredada de krea2-identity-edit. Sobre los pesos base se han fusionado cinco LoRA: Fine Detail LoRA (fuerza 0,75), Identity Edit LoRA (1,0), 4-step Turbo LoRA de rango 64 (1,0), Skin Detail LoRA (0,45) y Refusal Reduction NSFW LoRA de rango 64 (0,8). Esta fusion reduce el numero minimo de pasos de inferencia de 8 a 4 y refina el detalle facial y de piel.

El pipeline emplea un text encoder Qwen3-VL de 4B en FP8 (`qwen3vl_4b_fp8_scaled.safetensors`, 5,24 GB) y un VAE de Qwen Image (`qwen_image_vae.safetensors`, 254 MB). No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto a imagen (text-to-image) con prompts detallados.
- Edicion de imagen (image-to-image) guiada por prompt, incluida la preservacion de identidad.
- Generacion rapida en 4 a 8 pasos con CFG 1.0.
- Resolucion de 1024x1024 (minimo 512x512).
- Reduccion de rechazos para contenido NSFW, con guardrails para contenido ilegal.
- Soporte de prompts en ingles y chino.
- Integracion en ComfyUI mediante loader GGUF actualizado o FP8.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de imagenes de producto: el modelo produce imagenes 1024x1024 en 4 a 8 pasos, adecuado para prototipos rapidos de catalogos y variaciones de diseno.
- Edicion de retratos con preservacion de identidad: el Identity Edit LoRA permite modificar vestimenta, fondo o iluminacion manteniendo el rostro, util para retoque fotografico y sesiones de estudio.
- Creacion de contenido editorial y de moda: los prompts detallados (encuadre, iluminacion, vestuario) se traducen en imagenes consistentes, util para moodboards y conceptos de campana.
- Flujos de trabajo en ComfyUI: al cargarse como transformer en `diffusion_models` con text encoder y VAE separados, se integra en pipelines nodales de produccion grafica.
- Prototipado creativo con contenido sensible: la version uncensored permite explorar conceptos NSFW o artisticos que los modelos base rechazan, siempre con guardrails para contenido ilegal.
- Generacion en GPU de gama consumer: la cuantizacion Q4_K_M (7,22 GB) y FP8 permiten ejecutar el modelo en tarjetas con VRAM moderada, con FP8 aproximadamente el doble de rapido incluso en VRAM baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer Q4_K_M ocupa 7,22 GB; el text encoder FP8 5,24 GB; el VAE 254 MB. En total, aproximadamente 13 GB en disco y una huella de VRAM en torno a 12-16 GB segun cuantizacion y resolucion.
- GPU recomendadas: no disponible de forma explicita; por tamano, tarjetas con 16 GB o mas de VRAM (RTX 4080/4090, A100, H100) son adecuadas.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas; el autor indica que FP8 es 2x mas rapido incluso en VRAM baja.
- Opciones de despliegue: ComfyUI (loader GGUF actualizado o FP8), libreria diffusers.
- Latencia y throughput: no disponible; el autor indica 4-8 pasos por generacion, con minimo de 4 y maximo de 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-turbo-uncensored-v1.1 | ~12,8B | no disponible | 4-8 pasos, CFG 1.0 | MIT | Hugging Face |
| krea/Krea-2-Turbo (base) | no disponible | no disponible | 8 pasos minimo | no disponible | Hugging Face |
| conradlocke/krea2-identity-edit | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ChrisColeTech/krea2-turbo-uncensored-v1.1-FP8 | no disponible | no disponible | FP8, 2x rapido | no disponible | Hugging Face |

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como `not-for-all-audiences` y reduce filtros de seguridad; no debe usarse en entornos no regulados ni con menores.
- Riesgo de alucinacion visual: el autor advierte que la edicion no es perfecta y que los rostros pueden cambiar entre generaciones si el prompt no es suficientemente fuerte.
- Sesgos: no se documentan sesgos especificos, pero al ser un modelo de difusion entrenado con datos no disponibles, pueden aparecer sesgos de representacion.
- Idiomas: solo ingles y chino; los prompts en otros idiomas pueden degradar la calidad.
- Licencia MIT: permite uso comercial, pero el contenido generado debe cumplir la legislacion aplicable; los guardrails solo cubren contenido ilegal.
- Dependencia de ComfyUI: requiere el loader GGUF actualizado (canal remote del ComfyUI Manager) para funcionar correctamente.
- Sin datos de entrenamiento ni benchmarks publicados, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Nyx8912/krea2-turbo-uncensored-v1.1
- Repositorio FP8 de referencia: https://huggingface.co/ChrisColeTech/krea2-turbo-uncensored-v1.1-FP8
- Modelo base: krea/Krea-2-Turbo
- Modelo base de edicion: conradlocke/krea2-identity-edit
