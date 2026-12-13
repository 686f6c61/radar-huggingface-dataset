# sm079/unnoodle-models

## Resumen
unnoodle-models es un repositorio de pesos convertidos y cuantizados para unnoodle, una aplicación de iOS que ejecuta modelos de imagen en el propio dispositivo. No se trata de un modelo entrenado desde cero, sino de una redistribución en formato propietario de la aplicación de varios componentes: el transformer de MOSS-Image SFT de OpenMOSS-Team, un codificador de texto Qwen3.5-9B, el VAE de FLUX.2 y tres LoRAs (4 pasos, edición por instrucción y AnyPaint con máscara). Lo publica el desarrollador sm079, autor de la app.

Su relevancia es acotada: el propio autor advierte que estos ficheros "no son útiles fuera de la aplicación". El interés técnico está en el pipeline completo de generación y edición de imágenes en un iPhone, con cuantizaciones agresivas (int8 por filas, 8 bits con paletización) y un total de 15,2 GB de pesos repartidos en seis ficheros.

La ficha describe, por tanto, un artefacto de despliegue más que un modelo investigable de forma aislada. Los datos de arquitectura, entrenamiento y benchmarks corresponden a los modelos de origen, y en la información disponible no se detallan.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión: transformer MOSS-Image SFT + codificador de texto Qwen3.5-9B + VAE FLUX.2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 por filas (transformer), 8 bits con paletización (text encoder), fp16 (VAE y LoRAs) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .ckpt en formato propio de la app unnoodle (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
El repositorio no entrena ningún modelo: aplica conversión de formato y cuantización sobre checkpoints existentes. El componente principal es el transformer de MOSS-Image SFT (OpenMOSS-Team), cuantizado a int8 por filas en un fichero de 5,4 GB. El texto se codifica con Qwen3.5-9B en 8 bits con paletización (8,2 GB), obtenido a través de Comfy-Org/MOSS-Image. La parte de autoencoder corresponde al VAE de FLUX.2 de Black Forest Labs en fp16 (0,2 GB).

Sobre esa base se aplican tres LoRAs en fp16: una de 4 pasos (0,8 GB) procedente de akhaliq/MOSS-Image-SFT-4-steps, que reduce el número de pasos de muestreo; una de edición por instrucción (0,4 GB); y AnyPaint (0,2 GB) de yijunwang2/moss-anypaint para edición con máscara. El autor documenta el proceso de conversión en docs/models.md del repositorio de la app. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO de los modelos de origen en la información proporcionada.

## Capacidades
- Generación de imágenes a partir de texto (pipeline text-to-image).
- Edición de imágenes por instrucción en lenguaje natural mediante la LoRA de edición.
- Inpainting y edición con máscara mediante la LoRA AnyPaint.
- Muestreo acelerado en 4 pasos gracias a la LoRA dedicada, orientado a latencia baja en dispositivo.
- Ejecución local en iPhone sin conexión a servidores externos, una vez descargados los pesos.
- Descarga gestionada por la app con verificación de tamaño y SHA-256 por fichero.
- No se documentan capacidades de tool calling, agentes, audio ni visión general más allá del pipeline de imagen.

## Casos de uso
- Edición de fotos en el móvil sin conexión: la LoRA de edición por instrucción permite modificar una imagen con una frase descriptiva, sin enviar datos a la nube, lo que resulta adecuado para contenido privado.
- Retoque con máscara: AnyPaint permite borrar o sustituir regiones concretas de una imagen, útil para eliminar objetos no deseados en fotografías personales.
- Generación rápida de bocetos e ideas: la LoRA de 4 pasos reduce el coste de muestreo, lo que encaja con la creación iterativa de variaciones visuales en el dispositivo.
- Prototipado de apps iOS de imagen: el repositorio sirve como referencia de cómo empaquetar y cuantizar un pipeline de difusión completo para ejecución en hardware móvil.
- Creación de contenido para redes sin infraestructura de servidor: al ejecutarse en el teléfono, evita costes de GPU en la nube para volúmenes pequeños.
- Distribución de pesos verificables: el esquema de SHA-256 y tamaños por fichero facilita la integridad de descargas en producción móvil.
- No es un caso de uso válido el despliegue en servidores con vLLM, TGI o llama.cpp, ya que el formato es exclusivo de la app.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Almacenamiento: 15,2 GB de pesos totales, más el espacio necesario para la app y los ficheros temporales.
- Memoria: no disponible la VRAM o RAM estimada; el pipeline está pensado para ejecutarse en un iPhone, no en GPU de escritorio.
- GPU recomendadas: no aplica; el destino es el hardware del iPhone (no se especifica modelo mínimo de dispositivo).
- Cabe en GPU de consumo: no disponible, al no existir formato compatible con llama.cpp, vLLM u Ollama.
- Opciones de despliegue: exclusivamente la app unnoodle para iOS; no hay soporte documentado para otros runners.
- Latencia y throughput: no disponibles; la LoRA de 4 pasos sugiere optimización de latencia, pero no se aportan cifras.

## Comparativa con modelos similares
No disponible. El repositorio no es un modelo autónomo comparable con otros checkpoints de difusión, sino una conversión en formato propietario para una app concreta. Como referencia de origen, el transformer base es MOSS-Image SFT y el codificador de texto es Qwen3.5-9B, pero no se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias
- Los ficheros solo funcionan dentro de la app unnoodle; el autor indica explícitamente que no son útiles fuera de ella.
- El formato .ckpt es propietario y no es compatible con safetensors, GGUF ni con los runners habituales.
- Las cuantizaciones int8 y de 8 bits con paletización pueden degradar la calidad de imagen frente a los checkpoints originales en fp16 o bf16.
- No se documentan sesgos del modelo; al ser una conversión de MOSS-Image, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación visual y de resultados imprecisos en edición por instrucción, sin métricas publicadas que lo cuantifiquen.
- Idiomas soportados no disponibles; el codificador Qwen3.5-9B es multilingüe, pero no se confirma el comportamiento de los prompts en castellano.
- Licencia Apache-2.0 en los componentes de origen, aunque conviene revisar el fichero NOTICE del repositorio para las atribuciones y condiciones exactas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sm079/unnoodle-models
- Repositorio de la app: https://github.com/sm079/unnoodle-ios
- Documentación de conversión: https://github.com/sm079/unnoodle-ios/blob/main/docs/models.md
- Modelo base del transformer: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoints de Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- LoRA de 4 pasos: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- LoRA AnyPaint: https://huggingface.co/yijunwang2/moss-anypaint
