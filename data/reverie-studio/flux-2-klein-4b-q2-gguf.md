# reverie-studio/FLUX.2-klein-4B-Q2-GGUF

## Resumen

FLUX.2-klein-4B-Q2-GGUF es un conjunto de pesos cuantizados en formato GGUF del modelo de generación de imágenes texto-a-imagen FLUX.2 [klein] 4B, desarrollado originalmente por Black Forest Labs. Este repositorio, publicado por reverie-studio, no es un modelo nuevo sino un espejo fijado (pinned mirror) de los ficheros que su modelo de imagen "Lean" utiliza, empaquetados para su ejecución con stable-diffusion.cpp. Incluye el transformer de difusión cuantizado a Q2_K, un codificador de texto Qwen3-4B también en Q2_K y el VAE de FLUX.2 en safetensors.

El modelo resuelve el problema de ejecutar un generador de imágenes de 4.000 millones de parámetros en hardware con recursos limitados, gracias a la cuantización agresiva a 2 bits (Q2_K) con calibración imatrix. La relevancia actual radica en que permite inferencia de texto-a-imagen de la familia FLUX.2 en entornos de consumo, con un total de aproximadamente 3,7 GB de pesos y una licencia Apache-2.0 que facilita su uso comercial.

La arquitectura subyacente es un transformer de difusión (modelo base FLUX.2-klein-4B) con 4.022.468.096 parámetros totales, acompañado de un codificador de texto Qwen3-4B y un VAE específico de FLUX.2. El contexto y los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base FLUX.2-klein-4B) + codificador de texto Qwen3-4B + VAE FLUX.2 |
| Parametros totales | 4.022.468.096 (transformer de difusion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (transformer y text encoder), safetensors para VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (transformer y text encoder), safetensors (VAE) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-4B es un transformer de difusión para generación de imágenes a partir de texto. Este repositorio redistribuye tres componentes: el transformer de difusión cuantizado a Q2_K, un codificador de texto Qwen3-4B cuantizado a Q2_K (que procesa el prompt) y el VAE de FLUX.2 en safetensors (que decodifica el latente en imagen). La cuantización Q2_K se ha generado con calibración imatrix, según indican las etiquetas del repositorio, lo que busca preservar la calidad con un tamaño de pesos reducido.

Los ficheros son byte-idénticos a sus fuentes originales (unsloth/FLUX.2-klein-4B-GGUF para el transformer, unsloth/Qwen3-4B-GGUF para el text encoder y black-forest-labs/FLUX.2-klein-4B para el VAE), y se verifican mediante SHA256SUMS. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El ejemplo de la model card sugiere un flujo de inferencia con 4 pasos y cfg-scale 1.0, propio de modelos de difusión destilados.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image).
- Ejecución mediante stable-diffusion.cpp, con un comando de ejemplo que combina diffusion-model, llm y vae.
- Inferencia con pocos pasos (el ejemplo usa 4 pasos), adecuada para modelos destilados.
- Cuantización Q2_K con imatrix orientada a reducir requisitos de memoria.
- Compatible con endpoints según la etiqueta endpoints_compatible.
- Etiqueta conversational en el repositorio.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, vision o audio: no aplica a un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en hardware de consumo: al ocupar aproximadamente 3,7 GB en Q2_K, permite ejecutar un modelo FLUX.2 de 4B en equipos con VRAM limitada usando stable-diffusion.cpp.
- Prototipado rápido de conceptos visuales: con 4 pasos de inferencia y cfg-scale 1.0, se pueden iterar prompts rápidamente para explorar ideas de diseño.
- Integración en pipelines locales de creación de contenido: el formato GGUF y stable-diffusion.cpp facilitan su despliegue en herramientas de escritorio sin dependencia de servicios en la nube.
- Reproducibilidad de entornos: al ser un espejo fijado con SHA256SUMS, garantiza que los pesos no cambien entre ejecuciones, útil para pipelines de CI o evaluación.
- Generación de ilustraciones para documentación o blogs: permite crear imágenes de acompañamiento en local con licencia Apache-2.0, sin restricciones comerciales.
- Investigación sobre cuantización extrema: sirve como caso de estudio para medir la degradación de calidad de un modelo de difusión a 2 bits frente a sus versiones de mayor precisión.
- Despliegue en entornos con recursos restringidos: útil en estaciones de trabajo sin GPU de gama alta, donde un modelo de mayor precisión no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,7 GB; con overhead de ejecución y el VAE en safetensors, se estima un consumo en torno a 5-7 GB, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: no disponibles de forma oficial; por tamaño, cabría en GPUs de consumo con 6-8 GB de VRAM o más.
- Cabe en GPU de consumo: previsiblemente sí, en modelos con al menos 6-8 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: stable-diffusion.cpp (mencionado explícitamente en la model card). Otras opciones como vLLM, llama.cpp u Ollama no están documentadas para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Q2-GGUF (este) | 4.022.468.096 | no disponible | GGUF + safetensors | Apache-2.0 | Hugging Face |
| FLUX.2-klein-4B (base) | 4.022.468.096 | no disponible | safetensors | Apache-2.0 | Hugging Face (black-forest-labs) |
| FLUX.2-klein-4B-GGUF (unsloth) | 4.022.468.096 | no disponible | GGUF | Apache-2.0 | Hugging Face (unsloth) |

Las tres variantes comparten los mismos parámetros y licencia; la diferencia principal es el nivel de cuantización y el empaquetado. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q2_K a 2 bits puede degradar la calidad de imagen frente a versiones de mayor precisión (Q4, Q8 o safetensors originales); no se han publicado métricas de esa degradación.
- Es un espejo de terceros: la responsabilidad del mantenimiento recae en reverie-studio, no en Black Forest Labs.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes o no fieles al prompt, especialmente con cuantización agresiva.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el NOTICE y las licencias de los componentes (Qwen3-4B y VAE) por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- Compatibilidad limitada a stable-diffusion.cpp según la documentación; no se garantiza funcionamiento en otros runners.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reverie-studio/FLUX.2-klein-4B-Q2-GGUF
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Fuente del transformer GGUF: https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF
- Fuente del text encoder: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
