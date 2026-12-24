# ThalisAI/solstice-cyberpunk-lora

## Resumen

Solstice Cyberpunk LoRA es un adaptador de estilo (LoRA) de rango 16 para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es reestilizar cualquier sprite generado por el modelo base a una estetica cyberpunk: cuerpo oscuro con tiras de luz neon en cian y rosa intenso en los bordes. Se activa anteponiendo la frase detonante `cyberpunk neon glow style` a la descripcion del sujeto.

El adaptador ocupa unos 2,5 millones de parametros en fp32 (version bf16 a la mitad de tamano) y se publica en formato safetensors compatible con el nodo LoRA de Pixel Art Nodes en ComfyUI. Es la version d62-1211 (14 de diciembre de 2026), sucesora de la Cyberpunk LoRA del lanzamiento l62-1204, y solo encaja con los pesos d62-1211 del modelo base.

Su relevancia actual radica en que demuestra un flujo de trabajo completo de adaptacion de estilo sobre un modelo pequeno (62M) entrenado con datos sinteticos generados por un modelo de imagen externo (Krea 2) y un LoRA auxiliar, con validacion sobre pares reservados y licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion/generacion Solstice 62M |
| Parametros totales | 2,5 millones (rango 16); el modelo base tiene 62 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `cyberpunk.safetensors` y `cyberpunk.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador aplica rango 16 sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El entrenamiento uso AdamW con tasa de aprendizaje 2e-4, batch de 16, 1500 pasos y mirroring activado; todos los hiperparametros estan en `train-config.json`. La mitad de cada batch correspondia al conjunto previo (prior set): 239 sprites planos sin la frase detonante, para preservar el comportamiento base cuando el trigger no aparece.

Los datos de entrenamiento se generaron de forma sintetica: 239 sprites planos dibujados por el modelo base a partir de captions simples fueron ampliados y redibujados por Krea 2 con un LoRA de pixel art propio, en modo image-to-image con fuerza 0,85 y 0,9, con prompts de version cyberpunk del caption original pero sin las palabras de color. De los dos redibujados se conservo el que tenia mas neon manteniendo el tamano de la fuente, y se leyo de vuelta a 32x32. El LoRA se entreno sobre el sprite redibujado usando el caption plano (con palabras de color) precedido del trigger, de modo que el trigger aprende a anular los colores del caption. Se reservaron 24 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo esta en el conjunto de entrenamiento.

La seleccion del checkpoint se hizo por perdida de validacion en los pares reservados: cayo de 0,1703 en el modelo base a 0,1470 a los 500 pasos y se mantuvo estable (0,1472 a los 1500 pasos). Una primera version entrenada con redibujados mas suaves dejaba algunos sujetos con su color original.

## Capacidades

- Generacion de imagenes pixel art (32x32) con estetica cyberpunk: cuerpo oscuro con tiras de neon cian y rosa.
- Control de intensidad del estilo mediante `--lora-strength`: 1.0 aplica el aspecto completo; 0.5 conserva los colores del sujeto y anade ribetes neon; 0.75 queda cerca del oscurecimiento total; por encima de 1.0 los rellenos se vacian (a 1.25 los sujetos pequenos quedan como meros contornos neon).
- Preserva la forma del sujeto: poses y siluetas siguen al modelo base con la misma semilla.
- Funciona tanto en sujetos artificiales (espadas, sillas, teteras) como organicos (arboles, peces, ranas, setas).
- Compatible con los modelos Turbo de Solstice 62M (el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de soporte de tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de assets para videojuegos indie: producir sprites 32x32 de tematica cyberpunk (items, personajes, mobiliario) a partir de captions simples, listos para atlas de texturas.
- Prototipado rapido de direccion artistica: comparar con la misma semilla el sprite base y su version neon para decidir la paleta del proyecto sin redibujar a mano.
- Creacion de packs tematicos en produccion: automatizar variantes cyberpunk de un catalogo existente de sprites generados por Solstice 62M, manteniendo coherencia de estilo gracias al trigger fijo.
- Uso en ComfyUI dentro de un pipeline de nodos: encadenar generacion base, aplicacion del LoRA y postprocesado para lotes con semillas fijas y resultados reproducibles.
- Ilustracion retro para redes o merchandising: sprites neon de 32x32 ampliables para avatares, pegatinas o camisetas con estetica arcade.
- Experimentacion academica sobre adaptacion de estilo con datos sinteticos: el repo documenta receta, datos y validacion, sirviendo de referencia reproducible para LoRA de bajo rango sobre modelos pequenos.
- Generacion de iconografia tematica en aplicaciones: iconos pixel art con acento neon para interfaces retro o modos oscuros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El unico dato cuantitativo es la perdida de validacion en los 24 pares reservados:

| Metrica | Modelo base | LoRA a 500 pasos | LoRA a 1500 pasos |
|---|---|---|---|
| Perdida de validacion (pares reservados) | 0,1703 | 0,1470 | 0,1472 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto, que es gated, el consumo no esta detallado en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria (1,0 a 1,4 GB) cabe en cualquier GPU consumer moderna (GTX 1060 6 GB o superior, RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: si, segun el rango de memoria indicado.
- Opciones de despliegue: script `generate.py` del repo de Solstice 62M, y ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Cyberpunk LoRA (d62-1211) | 2,5M (LoRA r16) sobre base de 62M | No aplica (text-to-image) | Perdida de validacion 0,1470 | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M base (d62-1211) | 62M | No aplica | Perdida de validacion 0,1703 sin trigger | No disponible en la informacion | Hugging Face |
| Cyberpunk LoRA de l62-1204 | No disponible | No aplica | No disponible | No disponible | Anterior release de Solstice |
| Krea 2 + Pixel Art LoRAs | No disponible | No aplica | No disponible | No disponible | Hugging Face (usado como generador de datos) |

## Limitaciones y advertencias

- A fuerza 1.0 se pierden los colores propios del sujeto: una manzana roja, una tetera blanca o un pato amarillo salen oscuros con trazos cian y rosa. Para conservar algo de color hay que bajar la fuerza.
- Por encima de 1.0 los rellenos se vacian y los sujetos pequenos quedan como contornos neon (a 1.25).
- El detalle interior fino se simplifica a unas pocas tiras de luz.
- Incluso sin el trigger, aplicar el LoRA introduce pequenos cambios en el dibujo de algunos prompts respecto al modelo base.
- El LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza.
- El text encoder por defecto es gated, lo que anade un paso de acceso restringido al flujo de descarga.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no se documentan restricciones adicionales.
- Riesgo de sesgo y alucinacion: no hay informacion disponible sobre sesgos del modelo base ni sobre fidelidad semantica de los sprites generados.
- El conjunto de validacion es pequeno (24 pares) y los datos de entrenamiento son sinteticos, generados por otro modelo, lo que puede limitar la generalizacion a estilos o sujetos no representados.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-cyberpunk-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=cyberpunk
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
