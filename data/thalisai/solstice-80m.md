# ThalisAI/solstice-80m

## Resumen

Solstice 80M es un modelo de difusion texto-a-imagen especializado en la generacion de sprites de pixel art de 32×32 en formato RGBA. Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0. Resuelve un problema muy concreto: producir assets graficos de pixel art coherentes y con canal alfa a partir de descripciones textuales cortas, algo que los modelos generativos de proposito general no hacen bien por su sesgo hacia imagenes naturales de alta resolucion.

Arquitectura y tamano: es un transformer de difusion con flujo rectificado (rectified flow) y estructura de reloj de arena (hourglass), con un codificador de texto T5Gemma-2b congelado. El modelo se denomina "80M" por su orden de magnitud de parametros, aunque la model card no desglosa el recuento exacto. La version actual es la r80-1202, que incluye el modelo profesor y estudiantes destilados de 20, 10 y 5 pasos, exportados tanto a Safetensors como a ONNX.

Es relevante ahora porque el entrenamiento esta declarado como incompleto: se trata de una release interina cuyos pesos y prompts cambiaran. Aun asi, ofrece una via practica para generar sprites con transparencia en pipelines de desarrollo de videojuegos, con variantes destiladas que reducen el numero de pasos de muestreo y una exportacion ONNX pensada para ejecucion en navegador via WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con flujo rectificado, estructura hourglass (DiT) |
| Parametros totales | no disponible (denominado "80M" por orden de magnitud) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto via T5Gemma-2b) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos fp32 en ONNX y Safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo mantiene el esquema hourglass de estilo Nyx: un stem y una cabeza convolucionales que operan a 32×32, bloques DiT sobre rejillas de tokens de 16×16 y 8×8, y conexiones residuales (skip connections) a 32×32 y 16×16. Respecto a la version anterior s80-1201 introduce tres cambios. Primero, rebalanceo de profundidad: la distribucion de bloques DiT pasa de 2 + 20 + 2 a 4 + 12 + 4, las etapas de 16×16 se ensanchan de 256 a 384 canales, el stem y la cabeza pasan de 64 a 128 canales, y el nucleo de 8×8 se mantiene en anchura 384. Segundo, prediccion de sprite limpio: la cabeza predice directamente x̂₀, aunque `forward()` sigue devolviendo una velocidad v = (x_t − x̂₀) / max(t, 0.05) para mantener compatibilidad con muestreadores de modelos de velocidad. Tercero, autocondicionamiento (self-conditioning): el stem recibe 8 canales, la imagen ruidosa mas la estimacion previa de sprite limpio del propio modelo.

El codificador de texto es T5Gemma-2b-2b-ul2, congelado durante el entrenamiento. La model card declara explicitamente que el entrenamiento esta incompleto: los datos se estan reetiquetando (recaptioning) manualmente bajo nuevas reglas y el modelo se reentrenara con esas etiquetas. El proyecto se desarrollo en paralelo con las LoRAs Krea 2 Pixel Art: las LoRAs se entrenan sobre los sprites de Solstice y, a su vez, Krea 2 con esas LoRAs genera nuevos sprites que, tras revision y etiquetado manual, se incorporan como datos de entrenamiento de Solstice. No se detalla el numero de tokens ni la composicion exacta del dataset.

## Capacidades

- Generacion de sprites de pixel art de 32×32 en RGBA (canal alfa incluido) a partir de texto.
- Respuesta a descripciones cortas y descriptivas mejor que a nombres escuetos.
- Plantilla de prompt recomendada: `pixel art, 32px, <prompt>`.
- Variantes destiladas de 20, 10 y 5 pasos que reducen el coste de muestreo.
- Exportacion ONNX del profesor y de los estudiantes, orientada a ejecucion en navegador (WebGPU).
- Soporte de LoRAs de estilo, con triggers textuales (por ejemplo `spectral style` para la LoRA de textura fantasma).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Generacion de assets para videojuegos: producir sprites de objetos, armas, pociones y personajes directamente en 32×32 RGBA, listos para integrarse en tilesets o atlas de un motor 2D sin postproceso de recorte de fondo.
- Prototipado rapido de arte: iterar sobre descripciones cortas para explorar variantes visuales de un mismo objeto (por ejemplo, distintas pociones o armaduras) antes de encargar el arte final.
- Pipelines automatizados de contenido: usar la variante destilada de 5 o 10 pasos para generar lotes de sprites en un proceso por lotes, reduciendo el coste computacional por imagen.
- Herramientas en navegador: desplegar la exportacion ONNX con WebGPU en una aplicacion web o un Space de Hugging Face para que artistas generen sprites sin infraestructura de servidor GPU.
- Estilizado con LoRAs: aplicar la LoRA de textura (por ejemplo, la de fantasma con trigger `spectral style`) para dotar de un estilo coherente a conjuntos de sprites de un mismo juego.
- Aumento de datos para arte pixelado: generar candidatos que, tras revision y etiquetado manual, alimenten el propio ciclo de entrenamiento del modelo o de LoRAs asociadas.
- Generacion de iconos y objetos para interfaces retro: crear iconos de inventario (llaves, cofres, caliz, cristal) con transparencia para menus de juegos con estetica pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una muestra visual de 36 sprites generados con el estudiante de 20 pasos (fp32 ONNX, 20 pasos Euler, guidance 4, semilla 42, alfa binario) y una comparativa cualitativa de la LoRA de textura a fuerzas 0.5 y 1.0, pero sin metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo del orden de 80M de parametros y un codificador T5Gemma-2b, el grueso del coste en memoria corresponde al codificador de texto.
- GPU recomendadas: no especificadas por el autor; el codificador T5Gemma-2b condiciona los requisitos.
- Compatibilidad con GPU de consumo: probable dada la escala del modelo de difusion, aunque no confirmado en la model card.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU para navegador), Safetensors para frameworks de difusion, y nodos de ComfyUI mediante el repositorio comfyui-pixel-art-nodes.
- Latencia y throughput: no disponibles; la existencia de estudiantes de 5, 10 y 20 pasos sugiere una reduccion proporcional del coste de muestreo respecto al profesor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 80M (r80-1202) | orden de 80M | sprites 32×32 RGBA | texto-a-pixel-art | Apache 2.0 | Hugging Face, ONNX, ComfyUI |
| Nyx-36M (Bhoidy/nyx-image-36m) | 36M | sprites pixel art | texto-a-pixel-art | no disponible | Hugging Face (punto de partida arquitectonico) |
| Krea 2 + LoRAs Pixel Art (ThalisAI) | no disponible | pixel art | texto-a-imagen con LoRA | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento cuantitativos para contrastarlos.

## Limitaciones y advertencias

- Entrenamiento incompleto: los pesos, prompts y ejemplos cambiaran en futuras releases; no es aconsejable fijar esta version en produccion sin prever actualizaciones.
- Modelo de nicho: solo genera sprites de 32×32; no es un modelo de imagen general.
- Idiomas soportados no documentados; el comportamiento multilingue del codificador de texto no esta verificado para esta tarea.
- Riesgo de alucinacion visual: puede producir sprites incoherentes o con detalles incorrectos, especialmente con prompts poco descriptivos.
- Sesgos: no documentados; el dataset de pixel art puede infrarrepresentar ciertos estilos o tematicas.
- Licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantias y el estado interino del entrenamiento traslada el riesgo al usuario.
- Dependencia de un codificador de texto grande (T5Gemma-2b) que puede dominar los requisitos de memoria frente al propio modelo de difusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space de demostracion WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs Krea 2 Pixel Art: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Modelo base arquitectonico Nyx-36M: https://huggingface.co/Bhoidy/nyx-image-36m
- Codificador de texto T5Gemma: https://huggingface.co/google/t5gemma-2b-2b-ul2
