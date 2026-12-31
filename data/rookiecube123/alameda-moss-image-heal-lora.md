# RookieCube123/Alameda-MOSS-Image-heal-lora

## Resumen

Alameda-MOSS-Image-heal-lora es un adaptador LoRA de texto a imagen entrenado sobre el modelo base MOSS Image Heal, publicado por el usuario RookieCube123 en Hugging Face. Su finalidad es fijar la identidad visual de Alameda, un personaje de fan-art de una comunidad online con pelo lavanda plateado, ojos violetas, un pasador turquesa y un atuendo concreto de sudadera azul pálido a rayas, camisa blanca, lazo azul y falda de cuadros azul oscuro.

El adaptador se distribuye en tres checkpoints (v2 en los pasos 1648 y 2000, y una rama experimental v3 en el paso 1697) con rango y alpha 8, pensados para cargarse en ComfyUI mediante el nodo Load LoRA (Model Only) con fuerza 1.0 y la palabra de activación `alamchan`. El repositorio ocupa 0,2 GB y la ficha está redactada en chino e inglés.

Su relevancia es acotada: no es un modelo fundacional, sino un ajuste de personaje para un pipeline concreto (MOSS Image Heal + codificador de texto Qwen 3.5 9B + VAE de Flux 2). Resulta útil para quien quiera reproducir el personaje de forma consistente, pero no aporta capacidades nuevas ni benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion MOSS Image Heal |
| Parametros totales | no disponible (adaptador LoRA con rank 8 y alpha 8) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible para el LoRA; el ejemplo usa base `moss_image_heal_int8_convrot.safetensors` y codificador `qwen3.5_9b_w4a8_gptq.safetensors` |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 8 entrenado sobre MOSS Image Heal, un modelo de difusion de texto a imagen. El pipeline de referencia combina el modelo de difusion con un codificador de texto Qwen 3.5 9B (tipo `moss_image`) y el VAE `flux2-vae_small.safetensors`, con latentes de tipo Flux 2 a 1024 x 1024, muestreador euler/simple, 25 pasos, CFG 3 y denoise 1.0. El nodo SkipLayerGuidanceDiTSimple se configura con `single_layers = 22` y `start_percent = 0.0`, `end_percent = 1.0`.

El entrenamiento de la rama v2 uso resolucion 768 x 768 en su fase final (de ahi el 768 en los nombres de fichero) y llega hasta el paso 2000. La rama v3 parte de los pesos v2 del paso 1648, reinicializa el optimizador AdamW y anade 49 pasos con batch 1 y learning rate pico de 2e-5, hasta el paso 1697. Esa epoca adicional incluye 39 imagenes a 1024 x 1024, cuatro recortes de detalle a 768 x 768 y seis a 512 x 512. No se documenta el dataset completo, el numero total de imagenes de entrenamiento ni si hubo tecnicas como RLHF o DPO (no aplicables a un LoRA de difusion).

## Capacidades

- Generacion de imagenes de texto a imagen del personaje Alameda mediante la palabra de activacion `alamchan`.
- Reproduccion consistente de rasgos concretos: pelo lavanda plateado, ojos violetas, pasador turquesa, sudadera azul palido a rayas, camisa blanca, lazo azul y falda de cuadros.
- Control de escena, accion, iluminacion y composicion mediante prompts descriptivos en ingles o chino.
- Integracion con ComfyUI a traves del nodo Load LoRA (Model Only) y del flujo de nodos documentado.
- Compatibilidad con el nodo SkipLayerGuidanceDiTSimple del pipeline Flux 2.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un adaptador de imagen, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan-art del personaje: generar escenas nuevas de Alameda con el prompt `alamchan` al inicio y descripciones de accion y entorno, manteniendo rasgos consistentes entre imagenes.
- Creacion de material para una comunidad online: producir banners, avatares o ilustraciones de perfil del personaje con una identidad visual estable, util para foros y redes.
- Comparacion de checkpoints en un flujo de trabajo: fijar semilla y prompt (por ejemplo semilla 471011) y alternar entre v2 1648, v2 2000 y v3 1697 para evaluar diferencias en pasador, ojos y emblema del cuello.
- Prototipado de personajes en ComfyUI: usar el adaptador como plantilla para entrenar LoRAs de otros personajes con la misma configuracion de pipeline (MOSS Image Heal, Qwen 3.5 9B, Flux 2 VAE).
- Generacion de escenas narrativas: producir ilustraciones de Alameda en contextos como una estacion de tren con luz de atardecer, segun el prompt de ejemplo de la model card.
- Pruebas de prompt adherence: evaluar como responde el modelo a descripciones detalladas de vestuario y accion, util para calibrar prompts en produccion.
- Uso educativo sobre LoRA de difusion: el repositorio documenta pasos de entrenamiento, resoluciones y comparativa de checkpoints, lo que sirve como referencia para quien aprenda a entrenar adaptadores de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base MOSS Image Heal y del codificador Qwen 3.5 9B; el ejemplo emplea la variante cuantizada int8 del modelo base y una version GPTQ w4a8 del codificador, lo que reduce el consumo frente a pesos en precision completa.
- GPU recomendadas: no disponible. El pipeline de referencia (1024 x 1024, 25 pasos, CFG 3) es el que documenta el autor, sin cifras de VRAM ni latencia.
- Cabe en GPU de consumo: no disponible; el uso de cuantizacion int8 y w4a8 sugiere que el autor busca reducir requisitos, pero no se confirma.
- Opciones de despliegue: ComfyUI, con los nodos Load Diffusion Model, Load LoRA (Model Only), SkipLayerGuidanceDiTSimple y KSampler. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LoRA de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alameda-MOSS-Image-heal-lora | LoRA de personaje sobre MOSS Image Heal | rank 8, alpha 8 | no aplica | sin benchmarks | no disponible | Hugging Face, 0 descargas, 1 like |
| Otros LoRA de personaje para MOSS Image Heal | LoRA de personaje | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |
| LoRA de personaje para Flux / SDXL | LoRA de personaje | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa se limita a la categoria (adaptadores LoRA de personaje para modelos de difusion).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Alucinacion y deriva de identidad: el propio autor indica que con una sola comparacion (v2 1648 frente a v3 1697) no se puede afirmar que v3 se parezca mas a Alameda; el pasador y el emblema del cuello varian.
- Dependencia del pipeline: el adaptador solo funciona con el modelo base MOSS Image Heal, el codificador Qwen 3.5 9B de tipo `moss_image` y el VAE de Flux 2; no es portable a otros modelos de difusion.
- Cargar un solo checkpoint a la vez: el autor advierte de no cargar varios adaptadores simultaneamente.
- Cobertura de idiomas limitada a zh y en en los prompts; no hay datos sobre otros idiomas.
- Sin benchmarks publicados ni cifras de VRAM o latencia, lo que dificulta estimar su rendimiento en produccion.
- Repositorio con 0 descargas y 1 like: senal de que el adaptador no ha sido validado por la comunidad.
- Es un personaje de fan-art de una comunidad online: posibles implicaciones de derechos sobre el diseno del personaje no aclaradas en la model card.
- Fecha de creacion y actualizacion en el repositorio (diciembre de 2026) resulta inusual; conviene verificar la procedencia del artefacto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RookieCube123/Alameda-MOSS-Image-heal-lora
- Checkpoint v2 768 1648: https://huggingface.co/RookieCube123/Alameda-MOSS-Image-heal-lora/resolve/main/Alam_MOSS_v2_768_1648.safetensors
- Checkpoint v2 768 2000: https://huggingface.co/RookieCube123/Alameda-MOSS-Image-heal-lora/resolve/main/Alam_MOSS_v2_768_2000.safetensors
- Checkpoint v3 mix1024 1697: https://huggingface.co/RookieCube123/Alameda-MOSS-Image-heal-lora/resolve/main/Alam_MOSS_v3_mix1024_1697.safetensors
