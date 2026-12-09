# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 80M es un modelo de difusión de texto a imagen especializado en la generación de sprites de pixel art de 32×32 píxeles con canal alfa (RGBA) y transparencia binaria nativa. Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0. A diferencia de los modelos de imagen convencionales, que generan imágenes de gran resolución y requieren un reescalado posterior, Solstice dibuja el sprite directamente a su tamano final, sin reescalado ni eliminación de fondo. Esto lo hace especialmente adecuado para pipelines de videojuegos y herramientas de creación de assets.

El modelo combina un transformer de difusión con rectified flow y un encoder de texto congelado (google/t5gemma-2b-2b-ul2). El checkpoint principal, denominado l62-1204, tiene 61,6M de parámetros y se publica junto con un profesor y cuatro estudiantes destilados (20, 10 y 5 pasos), en formato Safetensors y ONNX. La inferencia es muy rápida: el estudiante de 20 pasos genera un sprite en 0,43 s con ONNX en una sola GPU y permite lotes de aproximadamente 50 sprites por segundo.

La relevancia actual del modelo radica en su nicho: la generación de sprites pixel art con transparencia correcta es un problema mal cubierto por los modelos generalistas, y Solstice lo aborda con un modelo pequeno, entrenable mediante LoRA en unos 15 minutos y desplegable en WebGPU en el navegador. Conviene senalar que el autor indica que el entrenamiento está incompleto y que los pesos y prompts cambiarán en futuras versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con rectified flow (texto a imagen) |
| Parametros totales | 61,6M (modelo de difusión); el encoder de texto T5Gemma 2B-2B-UL2 va congelado y aparte |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por el encoder de texto T5Gemma) |
| Tipos de cuantizacion | no disponible (se distribuyen Safetensors y ONNX en precision original) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos; el encoder T5Gemma es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |
| Resolucion de salida | 32×32 píxeles, RGBA con transparencia binaria |
| Variantes publicadas | Profesor (30 pasos Heun) y estudiantes de 20, 10 y 5 pasos, más un modelo de guidance |
| Tamano del repo | 14,8 GB |

## Arquitectura y entrenamiento

Solstice 80M es un modelo de difusión basado en transformer que emplea rectified flow como formulación de entrenamiento. El modelo de imagen tiene 61,6M de parámetros y se condiciona mediante un encoder de texto congelado, google/t5gemma-2b-2b-ul2, que se descarga aparte y requiere aceptar los términos de Gemma en Hugging Face. La arquitectura parte de Bhoidy/nyx-image-36m como punto de partida, según indica el autor.

El pipeline de entrenamiento incluye un modelo profesor y varios estudiantes obtenidos por destilación, lo que reduce el número de pasos de muestreo de 30 (Heun) a 20, 10 o 5 pasos Euler. El autor menciona además un modelo de guidance separado. Los datos de entrenamiento consisten en sprites pixel art generados y revisados, con un proceso de recaptioning manual: los sprites producidos por Krea 2 con las LoRAs de pixel art del mismo autor se revisan y se etiquetan a mano para convertirse en datos de entrenamiento. No se especifica el número de tokens ni la composición exacta del dataset. El autor advierte que el entrenamiento está incompleto y que habrá un reentrenamiento con las nuevas captiones.

## Capacidades

- Generación de texto a imagen de sprites pixel art de 32×32 píxeles en RGBA.
- Transparencia binaria nativa, sin necesidad de eliminación de fondo posterior.
- Generación directa a tamano real, sin reescalado.
- Control de la semilla de ruido inicial y de la escala de guidance (por defecto 4, rango habitual 1-7).
- Muestreo configurable: Heun para el profesor, Euler para los estudiantes.
- Destilación por pasos: variantes de 20, 10 y 5 pasos para distintos compromisos de calidad y velocidad.
- Entrenamiento de LoRA sobre el modelo en aproximadamente 15 minutos.
- Ejecución en navegador mediante WebGPU a través de un Space de Hugging Face.
- Inferencia en CPU y GPU (PyTorch) y en ONNX.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de assets para videojuegos: el modelo produce sprites de 32×32 con transparencia binaria lista para importar en motores como Godot o Unity, sin pasos de postprocesado de fondo.
- Prototipado rápido de personajes y objetos: con 0,43 s por sprite en ONNX, un disenador puede iterar decenas de variantes por prompt en segundos y seleccionar las mejores.
- Creación de hojas de sprites por lotes: el throughput de aproximadamente 50 sprites por segundo en lotes permite generar conjuntos completos de assets (por ejemplo, 36 sprites cotidianos como en la galería del autor) en una sola pasada.
- Personalización de estilo mediante LoRA: un estudio puede entrenar una LoRA en unos 15 minutos para adaptar el modelo a la paleta y el estilo de su juego concreto.
- Herramientas creativas en el navegador: el Space con WebGPU permite ofrecer generación de sprites a usuarios finales sin instalación ni backend GPU propio.
- Generación de datos sintéticos para otros modelos: los sprites generados, tras revisión y captioning manual, alimentan el propio pipeline de entrenamiento, un caso de uso replicable para aumentar datasets de pixel art.
- Integración en pipelines de CI/CD de assets: al ser un modelo pequeno con salida determinista por semilla, se puede automatizar la regeneración de sprites en pruebas y builds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí proporciona datos de velocidad: el estudiante de 20 pasos genera un sprite en 1,25 s con PyTorch y 0,43 s con ONNX en una sola GPU, con un throughput de aproximadamente 50 sprites por segundo en lotes. No se aportan métricas de calidad (FID, precisión de paleta, etc.).

## Requisitos de hardware

- El modelo de difusión tiene solo 61,6M de parámetros, por lo que la VRAM necesaria para los pesos es muy reducida (del orden de cientos de MB en precisión original).
- El encoder de texto T5Gemma 2B-2B-UL2, congelado, es el componente más pesado y condiciona el consumo de VRAM y el tiempo de carga inicial.
- Cabe en GPUs de consumo (RTX 4090, RTX 3090 y previsiblemente gamas inferiores); no se especifican requisitos mínimos exactos.
- Soporta inferencia en CPU mediante PyTorch (`device="cpu"`).
- Despliegue disponible mediante PyTorch + Transformers + Safetensors, ONNX y WebGPU en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia: 1,25 s por sprite con PyTorch y 0,43 s con ONNX (estudiante de 20 pasos); el profesor requiere 30 pasos Heun y es más lento.
- Throughput: aproximadamente 50 sprites por segundo en lotes con ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de salida | Transparencia nativa | Licencia | Formato |
|---|---|---|---|---|---|
| Solstice 80M (l62-1204) | 61,6M (difusión) + encoder T5Gemma 2B congelado | 32×32 RGBA | Sí, binaria | Apache 2.0 | Safetensors, ONNX |
| Bhoidy/nyx-image-36m | 36M (aproximado, punto de partida arquitectónico) | no disponible | no disponible | no disponible | no disponible |
| Krea 2 + Pixel Art LoRAs | no disponible (modelo base grande) | alta resolución, requiere reescalado | no, requiere eliminación de fondo | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el entrenamiento está incompleto: los pesos, prompts y ejemplos cambiarán en futuras versiones, por lo que no es recomendable fijar una versión para producción sin prever actualizaciones.
- La salida está limitada a 32×32 píxeles; no genera resoluciones mayores de forma nativa.
- El encoder de texto T5Gemma está sujeto a los términos de Gemma y requiere aceptación explícita en Hugging Face, lo que anade un paso de configuración y posibles restricciones de uso.
- No se documentan idiomas soportados ni sesgos conocidos; los ejemplos de prompts están en inglés.
- Riesgo de alucinación y de sprites mal formados inherente a los modelos de difusión pequenos; el autor recomienda cuantización de paleta antes de usar la salida.
- No se especifican limitaciones de contexto del encoder ni restricciones de licencia adicionales más allá de Apache 2.0 para el modelo de difusión.
- El repo ocupa 14,8 GB, lo que puede complicar la descarga completa; se recomienda usar `allow_patterns` para bajar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Space de demostración con WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Encoder de texto T5Gemma 2B-2B-UL2: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida arquitectónico: https://huggingface.co/Bhoidy/nyx-image-36m
- Prompts de ejemplo de la galería: https://huggingface.co/ThalisAI/solstice-80m-pixel-art/blob/main/prompts/everyday-36.txt
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-80m-pixel-art/blob/main/LICENSE
