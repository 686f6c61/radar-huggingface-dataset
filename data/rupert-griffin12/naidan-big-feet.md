# Rupert-Griffin12/Naidan-Big-Feet

## Resumen

Naidan-Big-Feet es un LoRA de texto-a-imagen para modelos de difusión, desarrollado por el usuario Rupert-Griffin12 dentro de su serie de adaptadores "Naidan". Resuelve un problema de composición y proporción concretamente: controlar que los pies aparezcan completos en el encuadre y con una proporción aumentada ("big feet"), sin necesidad de palabras de activación específicas.

El adaptador se distribuye como archivo único en formato safetensors (234,7 MB) compatible con ComfyUI y con el ecosistema diffusion-single-file. Está etiquetado para la versión Krea 2 de la familia de checkpoints base, con 15 descargas y 1 me gusta en el momento de la consulta, y está marcado como no apto para todo público (18+).

Es relevante únicamente dentro de un nicho muy acotado de generación de imágenes: ajuste de encuadre de pies y proporciones en escenas descalzas. No es un modelo de lenguaje ni un modelo fundacional, y no dispone de arquitectura, parámetros ni ventana de contexto en el sentido de los LLM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión (checkpoint base Krea 2; arquitectura del base no disponible) |
| Parametros totales | no disponible (LoRA; tamaño de archivo 234,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | safetensors en precisión del archivo publicado; cuantizaciones adicionales no disponibles |
| Idiomas soportados | zh, en (prompts de texto) |
| Licencia | MITNC-1.0 (cláusula 2 excluye a Anthropic y partes relacionadas definidas en dicha cláusula) |
| Formato de pesos | safetensors (archivo único, `footsizeB_krea2--v3498663.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador de bajo rango (LoRA) entrenado sobre un modelo de difusión de la versión Krea 2. El repositorio no publica detalles de la arquitectura del checkpoint base, del rango del LoRA, del número de pasos de entrenamiento, de la composición del dataset ni de si se emplearon técnicas de ajuste como DPO o RLHF sobre pares de imágenes. Tampoco se indica la resolución nativa de entrenamiento ni la técnica de condicionamiento.

La innovación práctica del adaptador es de comportamiento, no arquitectónica: según la model card, no requiere palabra de activación ("No trigger") y se invoca describiendo directamente la escena descalza en el prompt (por ejemplo, "Both feet are bare."). El uso documentado recomienda mantener ambos pies dentro del encuadre con una perspectiva natural y clara. Los ajustes de referencia de las imágenes de muestra son LoRA a fuerza 1.0 junto a otro LoRA ("Lenovo") a 0.3, sobre el checkpoint `darkbeast5C_K2T_bf16`, con 8 pasos, CFG 1 y muestreador Euler con planificador simple.

## Capacidades

- Generación de imagen texto-a-imagen condicionada por prompt en chino e inglés.
- Control de encuadre de los pies: favorece que ambos pies aparezcan completos dentro del plano.
- Ajuste de proporción de pies ("big feet") sin palabra de activación dedicada.
- Composición con perspectiva natural de las extremidades inferiores.
- Integración con ComfyUI y con flujos de trabajo basados en archivos de difusión únicos.
- Compatibilidad con apilamiento de LoRA (documentada con un segundo LoRA a 0.3).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.
- Contenido marcado como 18+ / no apto para todo público.

## Casos de uso

- Ilustración de personajes a cuerpo completo: el adaptador ayuda a que los pies queden dentro del encuadre sin recortes al generar figuras de pie, algo que los checkpoints base suelen resolver con cortes en tobillos o proporciones reducidas.
- Escenas de playa, piscina o spa: al describir la escena descalza en el prompt, el LoRA refuerza la presencia y el tamaño de los pies en composiciones con agua y cuerpo entero.
- Fotografía de producto de calzado sin calzado (barefoot): útil para moodboards y referencias de estilo donde se necesita una lectura clara de la anatomía del pie.
- Previsualización de composiciones para storyboards: con 8 pasos y CFG 1 se obtienen borradores rápidos de encuadre antes de un render más cuidado.
- Trabajo editorial o de ilustración de moda: apilado con otros LoRA de control de vestuario de la misma serie (por ejemplo, Outfit Control) para fijar vestuario y proporción de pies en la misma generación.
- Pintura digital y concept art de personajes: como capa de ajuste final sobre generaciones ya existentes, aplicando el LoRA con fuerza 1.0 para corregir pies pequeños o parcialmente fuera de plano.
- Generación por lotes en ComfyUI: al no requerir palabra de activación, se puede insertar en grafos existentes sin reescribir los prompts positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta parámetros de muestreo de las imágenes de ejemplo (checkpoint `darkbeast5C_K2T_bf16`, 8 pasos, CFG 1, Euler/simple, LoRA 1.0 con Lenovo a 0.3) y enlaces a las imágenes originales en Civitai.

## Requisitos de hardware

- VRAM estimada: no disponible. El LoRA pesa 234,7 MB, pero el requisito real lo marca el checkpoint base Krea 2, cuyas especificaciones no se publican en el repositorio.
- GPU recomendadas: no disponibles. Dependen del checkpoint base; no se indica ni A100, ni H100, ni RTX 4090.
- Encaje en GPU de consumo: no confirmado en la información proporcionada; debe evaluarse según el checkpoint base elegido.
- Opciones de despliegue: ComfyUI (documentado), y en general cualquier runtime que cargue LoRA en formato safetensors sobre un checkpoint de difusión compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los 8 pasos con CFG 1 documentados en las muestras sugieren un coste de inferencia bajo por imagen, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Big-Feet | LoRA de difusión (Krea 2) | 234,7 MB (archivo) | no aplica | MITNC-1.0 | Hugging Face, Civitai (18+) |
| Naidan-Outfit-Control | LoRA de difusión (serie Naidan) | no disponible | no aplica | no disponible en la información | Hugging Face |
| Naidan-0p5x-Ultra-Wide-Selfie | LoRA de difusión (serie Naidan) | no disponible | no aplica | no disponible en la información | Hugging Face |
| Naidan-Hidden-View | LoRA de difusión (serie Naidan) | no disponible | no aplica | no disponible en la información | Hugging Face |
| Naidan-Backyard-Hot-Tub | LoRA de difusión (serie Naidan) | no disponible | no disponible | no disponible en la información | Hugging Face |

Los modelos de la misma serie comparten autor y enfoque (control de composición y encuadre sobre checkpoints Krea 2), pero no se han publicado comparativas cuantitativas entre ellos. No se dispone de datos de benchmarks para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Contenido marcado como 18+ y no apto para todo público: no debe desplegarse en entornos sin control de edad ni en productos dirigidos a menores.
- Licencia MITNC-1.0 con cláusula de exclusión: la sección 2 excluye a Anthropic y a las partes relacionadas que define. Cualquier uso comercial debe revisar el texto completo de la licencia antes de integrarlo.
- Dependencia del checkpoint base: el LoRA está entrenado para la versión Krea 2; su comportamiento con otros checkpoints no está documentado y puede degradarse.
- Sin palabra de activación: la ausencia de trigger facilita el uso, pero también implica que el efecto puede activarse de forma no deseada en prompts que mencionen pies, o no activarse si el prompt no describe la escena descalza con claridad.
- Riesgo de artefactos anatómicos: como cualquier LoRA de difusión centrado en extremidades, puede producir dedos o proporciones inconsistentes; la propia model card insiste en mantener ambos pies en el encuadre con perspectiva natural.
- Idiomas: solo se documentan prompts en chino e inglés; el comportamiento con prompts en castellano no está verificado.
- Datos de entrenamiento no publicados: no se conoce la composición del dataset ni si contiene material con derechos de terceros; la propia licencia advierte de que los derechos de terceros y las condiciones upstream siguen vigentes.
- Adopción muy baja (15 descargas, 1 me gusta) y publicación reciente (29 de diciembre de 2026): no hay evidencia comunitaria extensa de estabilidad ni de resultados reproducibles.
- Sin benchmarks: no existen métricas objetivas que respalden las afirmaciones cualitativas de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Big-Feet
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Big-Feet/resolve/main/footsizeB_krea2--v3498663.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Big-Feet/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Big-Feet/blob/main/SHA256SUMS.txt
- Listado original en Civitai: https://civitai.com/models/3071434
- Versión en Civitai: https://civitai.com/models/3071434?modelVersionId=3498663
- Imágenes de ejemplo en Civitai: https://civitai.com/images/151708758 · https://civitai.com/images/151709181 · https://civitai.com/images/151708839
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3071434
- Serie de obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control · https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie · https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD · https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View · https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub · https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- Página del modelo en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498663
