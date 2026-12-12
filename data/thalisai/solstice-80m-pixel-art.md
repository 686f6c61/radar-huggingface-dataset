# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 80M es un modelo de difusión de texto a imagen especializado en la generación de sprites de pixel art de 32×32 píxeles con canal alfa (RGBA). Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0. A diferencia de los modelos de imagen de propósito general, que generan imágenes grandes y luego hay que reducirlas y recortarles el fondo, Solstice dibuja el sprite directamente a su tamaño final con transparencia binaria limpia: no hay reescalado ni eliminación de fondo posterior.

El modelo de difusión cuenta con 61,6 millones de parámetros y sigue una formulación de rectified flow sobre una arquitectura transformer, partiendo como base de nyx-image-36m. Se acompaña de un codificador de texto congelado, T5Gemma-2b-2b-ul2, aunque la propia familia incluye codificadores alternativos mucho más ligeros (Solstice Prism de 60M y 140M) que reducen el consumo de VRAM de unos 6 GB a aproximadamente 1 GB. Está pensado para ser pequeño y rápido: la variante Turbo de 20 pasos dibuja un sprite en torno a 0,4 s en una GPU con ONNX y alcanza unos 50 sprites por segundo en lotes.

Su relevancia práctica está en la producción de assets para videojuegos: genera sprites y tilesets de forma masiva, rápida y ligera, se integra en ComfyUI mediante nodos propios, puede ejecutarse en el navegador con WebGPU y admite LoRAs de estilo entrenables en unos 15 minutos. Es una versión interina: el autor está recaptionando los datos de entrenamiento y prevé reentrenar el modelo, por lo que los pesos y ejemplos pueden cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow (texto a imagen) |
| Parametros totales | 61,6 M (modelo de difusion); el codificador de texto es externo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por codificador de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos safetensors y ONNX |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |
| Resolucion de salida | 32×32 pixeles, RGBA con transparencia binaria |
| Variantes incluidas | Regular y Turbo de 20, 10 y 5 pasos |
| Tamano del repo | 15,6 GB |
| Codificador de texto | T5Gemma-2b-2b-ul2 (congelado, con acceso restringido); alternativas Solstice Prism 60M y 140M |
| Fecha de snapshot | 1204 (modelo l62-1204) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión que emplea rectified flow como formulación de entrenamiento, con un codificador de texto T5Gemma-2b-2b-ul2 congelado que aporta el condicionamiento. La arquitectura parte de nyx-image-36m y se ha escalado hasta los 61,6M de parámetros. Se publican varias destilaciones de pasos (Turbo 20, 10 y 5 pasos) que permiten reducir el coste de inferencia manteniendo la calidad, además de un modelo Regular. La salida es directamente un sprite de 32×32 en RGBA, lo que evita etapas de postproceso.

El autor indica que los datos de entrenamiento están siendo recaptionados manualmente y que el modelo se reentrenará con esas nuevas descripciones, lo que lo convierte en una versión interina. Parte de los datos de entrenamiento se generan con Krea 2 junto con los LoRAs de pixel art del mismo autor, y esos sprites pasan por revisión y captioning manual antes de incorporarse. Se incluyen nueve LoRAs de estilo junto con el script de entrenamiento, que permite entrenar un LoRA en unos 15 minutos. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles en RGBA con transparencia binaria limpia, sin recorte de fondo.
- Generación de tilesets: el Solstice Tileset LoRA dibuja un conjunto de 16 tiles de terreno a partir de dos nombres de material.
- Estilos personalizables mediante LoRAs (nueve estilos incluidos) entrenables en unos 15 minutos con el script proporcionado.
- Inferencia rápida: variantes Turbo de 20, 10 y 5 pasos; aproximadamente 0,4 s por sprite y unos 50 sprites por segundo en lotes.
- Ejecución ligera: con los codificadores Prism de 60M o 140M consume alrededor de 1 GB de VRAM en lugar de 6 GB.
- Ejecución en navegador mediante WebGPU (Space oficial).
- Integración en ComfyUI mediante los nodos Pixel Art Nodes.
- Exportación a ONNX para despliegue.
- Soporte de lotes y de semilla fija para reproducibilidad.
- No se documentan tool calling, capacidades de agente, visión de entrada ni audio.

## Casos de uso

- Producción masiva de assets para videojuegos: generar cientos o miles de sprites de objetos, personajes y elementos de escenario en lotes a unos 50 sprites por segundo, adecuado para prototipado rápido y para rellenar catálogos de assets.
- Creación de tilesets de terreno: con el Tileset LoRA se genera un conjunto coherente de 16 tiles a partir de dos materiales, útil para construir mapas de niveles sin trabajo manual de pixel art.
- Pipelines de arte en ComfyUI: integrar los nodos Pixel Art Nodes en flujos existentes para generar sprites condicionados por prompts junto al resto del pipeline de arte.
- Prototipado en el navegador: usar el Space WebGPU para que diseñadores prueben prompts y estilos sin instalar nada, acelerando la iteración de dirección artística.
- Estilización por proyecto: entrenar un LoRA de estilo en unos 15 minutos con el script incluido para adaptar el modelo a la paleta y el trazo de un juego concreto.
- Generación de iconos y elementos de interfaz en pixel art: sprites pequeños con transparencia directa que se pueden insertar en UI sin pasos de recorte.
- Automatización de variaciones: fijar una semilla y variar el prompt para producir familias coherentes de sprites derivados de un mismo diseño base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card aporta datos de velocidad, no de calidad medida con benchmarks estándar: aproximadamente 0,4 s por sprite con el modelo Turbo de 20 pasos en ONNX sobre una GPU, y alrededor de 50 sprites por segundo en lotes.

## Requisitos de hardware

- VRAM estimada: unos 6 GB con el codificador T5Gemma-2b; aproximadamente 1 GB con los codificadores Solstice Prism de 60M o 140M.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona ejecución en una única GPU y despliegue en ONNX, además de WebGPU en navegador.
- GPU de consumo: con el codificador Prism y ~1 GB de VRAM, el modelo cabe holgadamente en cualquier GPU de consumo moderna; no se detallan modelos concretos.
- Opciones de despliegue: PyTorch con el script generate.py incluido, ONNX, ComfyUI mediante Pixel Art Nodes y WebGPU en el navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~0,4 s por sprite con Turbo 20 pasos en ONNX sobre una GPU; ~50 sprites por segundo en lotes. Las variantes de 10 y 5 pasos reducen aún más el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 80M (l62-1204) | 61,6 M (difusion) | Sprites 32×32 RGBA, pixel art | no aplica | Apache 2.0 | Hugging Face, ONNX, WebGPU, ComfyUI |
| nyx-image-36m | 36 M (punto de partida arquitectonico) | Texto a imagen | no aplica | no disponible en la informacion | Hugging Face |
| Krea 2 con LoRAs de pixel art | no disponible | Pixel art (usado para generar datos de entrenamiento) | no aplica | no disponible en la informacion | Hugging Face (LoRAs del mismo autor) |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo entre estos modelos; la comparativa se limita a parametros, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Versión interina: el autor advierte que los datos se están recaptionando y que el modelo se reentrenará, por lo que pesos, prompts y ejemplos pueden cambiar.
- Salida muy restringida: solo genera sprites de 32×32 píxeles; no es un modelo de imagen de propósito general.
- Idiomas: no se documentan idiomas soportados; los ejemplos de prompt están en inglés.
- Codificador de texto con acceso restringido: T5Gemma-2b requiere aceptar los términos de Gemma e iniciar sesión; para evitarlo hay que usar los codificadores Prism.
- Riesgo de alucinación y de sprites incoherentes: al ser un modelo pequeño, la fidelidad al prompt puede fallar en descripciones complejas; no se documentan métricas de calidad.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0 para el modelo, pero el uso del codificador T5Gemma está sujeto a los términos de Gemma, que condicionan el uso comercial del pipeline completo.
- No se documentan limitaciones de contexto ni de despliegue en producción más allá de las propias del tamaño del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de tilesets: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRAs de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Arquitectura base nyx-image-36m: https://huggingface.co/Bhoidy/nyx-image-36m
- Codificador de texto T5Gemma-2b-2b-ul2: https://huggingface.co/google/t5gemma-2b-2b-ul2
