# ThalisAI/solstice-80m

## Resumen

Solstice 80M es un modelo de difusion texto-a-imagen especializado en la generacion de sprites de pixel art de 32x32 pixeles con canal alfa (RGBA). Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0. Se trata de un diffusion transformer con formulacion rectified-flow y arquitectura de tipo hourglass (embudo), que parte como base de Nyx-36M y utiliza un codificador de texto T5Gemma-2b congelado. El modelo genera imagenes pequenas y altamente estructuradas, un nicho muy concreto dentro de la generacion de imagenes.

La relevancia del modelo reside en su especializacion: en lugar de competir en generacion fotorrealista de alta resolucion, ataca el problema de producir assets de pixel art coherentes, con transparencia y a un coste computacional muy bajo (80 millones de parametros). Esto lo hace atractivo para pipelines de videojuegos, prototipado rapido de sprites y herramientas de autor integradas en editores.

Es importante senalar que el propio autor advierte de que el entrenamiento esta incompleto: los checkpoints son una release interina y los pesos, prompts y ejemplos pueden cambiar en futuras versiones. El modelo actual es la version r80-1202, que sustituye a la retirada s80-1201.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con rectified flow, topologia hourglass (stem convolucional + bloques DiT en rejillas 16x16 y 8x8 + head convolucional) |
| Parametros totales | 80M (segun denominacion del modelo; el dato exacto no se detalla en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; el codificador de texto es T5Gemma-2b) |
| Tipos de cuantizacion | No disponible de forma explicita; se distribuyen pesos en safetensors (fp32 en los ejemplos ONNX) y exportaciones ONNX |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX (teacher, student de 20, 10 y 5 pasos) |

## Arquitectura y entrenamiento

Solstice 80M emplea una arquitectura hourglass heredada de Nyx-36M: un stem convolucional y un head a resolucion 32x32, bloques DiT sobre rejillas de tokens de 16x16 y 8x8, y conexiones skip a 32x32 y 16x16. La version r80-1202 introduce tres cambios respecto a la retirada s80-1201: rebalanceo de profundidad (de 2+20+2 a 4+12+4 bloques DiT, ensanchando las etapas 16x16 de 256 a 384 y el stem/head de 64 a 128 canales), prediccion del sprite limpio x̂₀ en lugar de velocidad (aunque `forward()` sigue devolviendo una velocidad para compatibilidad con samplers existentes) y self-conditioning, donde el stem recibe 8 canales (sprite ruidoso mas la estimacion previa del sprite limpio).

El modelo usa un codificador de texto T5Gemma-2b congelado y se entrena con rectified flow. La model card indica que el entrenamiento esta incompleto y que los datos estan siendo reetiquetados (recaptioning) bajo nuevas reglas, con un reentrenamiento previsto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Se incluyen destilaciones a 20, 10 y 5 pasos, lo que reduce el coste de inferencia.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles con canal alfa RGBA a partir de descripciones de texto.
- Salida con transparencia (alpha binario en los ejemplos mostrados).
- Generacion condicionada por prompts descriptivos cortos; el autor indica que responde mejor a descripciones que a nombres escuetos.
- Muestreo con distintos numeros de pasos gracias a los students destilados (20, 10 y 5 pasos) y al teacher.
- Soporte de LoRA (se muestra un LoRA de textura "ghost" con trigger `spectral style`).
- Exportacion a ONNX para despliegue en navegador (WebGPU) y en ComfyUI.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el modelo es exclusivamente texto-a-imagen.

## Casos de uso

- Prototipado rapido de assets para videojuegos: generar sprites de objetos, armas, pociones y personajes en 32x32 con transparencia para iterar sobre el diseno antes de encargar arte final, gracias a su bajo coste y a la salida RGBA directa.
- Herramientas de autor integradas en editores: el modelo exportado a ONNX puede ejecutarse en el navegador via WebGPU (existe un Space de demostracion), permitiendo generar sprites dentro de una herramienta web sin backend.
- Pipelines de ComfyUI: los nodos de pixel art del autor permiten encadenar Solstice con otros nodos para generar hojas de sprites (sprite sheets) de forma automatizada.
- Generacion de variaciones tematicas con LoRA: aplicar el LoRA de textura "ghost" u otros para producir familias coherentes de sprites con un estilo concreto (por ejemplo, un set de enemigos espectrales).
- Relleno de contenido para juegos indie y game jams: producir rapidamente iconos de inventario, objetos de escenario o elementos de interfaz en pixel art coherente con una paleta y estilo.
- Investigacion en generacion de imagenes de baja resolucion: servir como banco de pruebas ligero (80M) para estudiar rectified flow, self-conditioning y destilacion de pasos en dominios altamente estructurados.
- Educacion y demos: modelo pequeno y desplegable en navegador para ensenar conceptos de diffusion transformers sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card muestra ejemplos cualitativos (36 sprites generados con el student de 20 pasos, 20 pasos Euler, guidance 4, semilla 42) pero no incluye metricas cuantitativas como FID, CLIP score ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 80M de parametros, la huella de pesos es muy reducida (del orden de cientos de MB en fp32); el grueso del coste proviene del codificador de texto T5Gemma-2b congelado, que domina los requisitos de memoria. No se proporcionan cifras exactas de VRAM en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta pensado para ejecutarse incluso en navegador via WebGPU (ONNX).
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y entornos integrados, dado el reducido tamano del modelo de difusion (el limitante es el text encoder).
- Opciones de despliegue: ONNX Runtime (incluido WebGPU en navegador), ComfyUI mediante los nodos de pixel art del autor, y safetensors para frameworks de difusion habituales.
- Latencia y throughput: no se proporcionan cifras en la informacion disponible; los students de 5, 10 y 20 pasos reducen el numero de evaluaciones del modelo frente al teacher.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / dominio | Contexto / encoder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 80M (r80-1202) | 80M | 32x32 RGBA pixel art | T5Gemma-2b congelado | Apache 2.0 | Hugging Face, ONNX, ComfyUI |
| Nyx-36M (Bhoidy/nyx-image-36m) | 36M | Pixel art (base arquitectonica de Solstice) | No disponible | No disponible | Hugging Face |
| Modelos texto-a-imagen generalistas (p. ej. SD) | Cientos de millones a miles de millones | Alta resolucion, fotorrealismo | CLIP/T5 | Variables | Amplia |

La comparacion cuantitativa con alternativas especializadas en pixel art no esta disponible en la informacion proporcionada. Nyx-36M es el referente directo por ser la base arquitectonica y de la que se reutilizan prompts de benchmark.

## Limitaciones y advertencias

- Entrenamiento incompleto: el autor advierte explicitamente de que los checkpoints son interinos y que pesos, prompts y ejemplos cambiaran tras el reetiquetado y reentrenamiento.
- Dominio muy restringido: solo genera sprites de 32x32 en pixel art; no es adecuado para imagenes de mayor resolucion ni para otros estilos.
- Riesgo de alucinacion y baja fidelidad en prompts complejos: al ser un modelo de 80M, la adherencia a descripciones largas o detalladas puede ser limitada; el autor recomienda descripciones cortas.
- Idiomas: no se documenta soporte multilingue; los ejemplos estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- Sesgos: no se documentan analisis de sesgos; al entrenarse presumiblemente con arte de pixel y sprites, puede reproducir estereotipos visuales del dominio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, no detallada en la informacion disponible.
- Dependencia del text encoder: requiere cargar T5Gemma-2b, lo que incrementa los requisitos frente al tamano aparente del modelo de difusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Demo en Space (WebGPU): https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Nodos ComfyUI de pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Modelo base arquitectonico (Nyx-36M): https://huggingface.co/Bhoidy/nyx-image-36m
- Codificador de texto: https://huggingface.co/google/t5gemma-2b-2b-ul2
