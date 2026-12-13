# udgamlabs/Chitra-Tiny

## Resumen

Chitra Tiny es un modelo de difusión texto-a-imagen de 212 millones de parámetros desarrollado desde cero por Udgam Labs. Genera imágenes RGB de 256×256 píxeles a partir de prompts en inglés y está diseñado para ejecutarse en hardware de consumo: aproximadamente 3 segundos por imagen en un Mac con Apple Silicon y más rápido en GPU. El nombre "Chitra" (चित्र) significa "imagen" en sánscrito.

El modelo emplea una arquitectura de diffusion transformer (DiT) de 16 capas y anchura 768, entrenada con difusión de flujo rectificado (rectified flow) en espacio latente y guiado por clasificador libre (classifier-free guidance). Utiliza como codificador de texto google/flan-t5-base congelado y como decodificador de imagen stabilityai/sd-vae-ft-mse congelado, ambos con licencias permisivas.

Su relevancia radica en ser un modelo pequeño, entrenado íntegramente con datos de dominio público y CC0, con licencia Apache-2.0 y código de inferencia incluido en el repositorio. Está pensado como modelo de investigación, educación y punto de partida para fine-tuning, no como sustituto de modelos de mayor escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT), 16 capas, anchura 768 |
| Parámetros totales | 211.646.480 (~212M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |
| Resolución de salida | 256×256 RGB |
| Codificador de texto | google/flan-t5-base (congelado, Apache-2.0) |
| Decodificador de imagen | stabilityai/sd-vae-ft-mse (congelado, MIT) |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

Chitra Tiny es un diffusion transformer entrenado con difusión de flujo rectificado en el espacio latente del VAE sd-vae-ft-mse. El transformer de 16 capas y anchura 768 procesa los latentes junto con las representaciones de texto proporcionadas por flan-t5-base, que permanece congelado durante el entrenamiento. La generación utiliza guiado por clasificador libre, con un valor de guidance por defecto de 7 y 50 pasos de muestreo (25 pasos reduce el tiempo a la mitad con una pequeña pérdida de detalle).

El entrenamiento se realizó desde cero sobre aproximadamente 4,7 millones de imágenes de dominio público y con licencia CC0, con leyendas generadas automáticamente. La model card no detalla el número total de tokens de texto ni la composición exacta del dataset más allá de indicar que las colecciones sobrerrepresentan contenido histórico y occidental. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de imágenes fotorrealistas y fotografías antiguas a partir de descripciones textuales en inglés.
- Generación de pinturas e ilustraciones en estilos como óleo o acuarela.
- Representación de paisajes, edificios, vehículos, comida y sujetos únicos simples.
- Control de la generación mediante guidance (3–5 para mayor variedad, valores altos para mayor literalidad), número de pasos, semilla y prompt negativo opcional.
- Generación por lotes (parámetro `n`) con semillas reproducibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo texto-a-imagen).
- No dispone de modo de pensamiento, visión de entrada ni capacidades de audio.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Investigación en modelos de difusión pequeños: sirve como referencia reproducible para estudiar arquitecturas DiT y flujo rectificado con un coste computacional bajo, gracias a sus 212M de parámetros y su licencia Apache-2.0.
- Educación y docencia: permite ilustrar el funcionamiento interno de un pipeline texto-a-imagen completo (codificador de texto, transformer de difusión y VAE) en un portátil, con un playground Gradio incluido.
- Punto de partida para fine-tuning: al estar entrenado desde cero y publicar pesos en safetensors, es adecuado para adaptar el modelo a dominios concretos (por ejemplo, un estilo artístico o un conjunto de objetos específico) con recursos limitados.
- Generación rápida de bocetos y prototipos visuales: con ~3 s por imagen en Apple Silicon, permite iterar sobre conceptos de baja resolución (256×256) antes de pasar a un modelo mayor.
- Pruebas de pipelines de moderación de contenido: al no incluir filtro de seguridad propio, sirve para validar capas de moderación externas en un entorno controlado de investigación.
- Experimentación con prompts negativos y barridos de semilla: útil para estudiar la variabilidad y el efecto del guidance en modelos pequeños, con resultados medibles mediante FID y CLIP score.

## Benchmarks y rendimiento

Resultados medidos por el propio autor con las mismas semillas y ajustes para cada modelo comparado.

| Prueba | Chitra Tiny | Referencia |
|---|---|---|
| FID, 5.000 imágenes reservadas (menor es mejor) | 22,1 | Guidance 4, 50 pasos; imágenes del mismo tipo que el entrenamiento |
| CLIP score, ViT-L/14 (mayor es mejor) | 26,2 | Imágenes reales reservadas con sus leyendas: 27,5 |
| GenEval global (mayor es mejor) | 0,190 (guidance 4) · 0,219 (guidance 7) | Stable Diffusion 1.5: 0,426 en el mismo harness |

Desglose de GenEval con guidance 7:

| Objeto único | Dos objetos | Conteo | Colores | Posición | Atribución de color |
|---|---|---|---|---|---|
| 0,60 | 0,10 | 0,15 | 0,39 | 0,01 | 0,07 |

En objetos únicos, el modelo obtiene 0,85 en objetos comunes en sus datos de entrenamiento y 0,33 en objetos raros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 212M de parámetros en el transformer y los componentes congelados (flan-t5-base y sd-vae-ft-mse), el modelo está pensado para ejecutarse en un portátil, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente VRAM para los componentes auxiliares; la model card cita Apple Silicon como referencia (~3 s por imagen) y afirma que es más rápido en GPU.
- Cabe en GPU de consumo: sí, según la model card ("runs comfortably on a laptop").
- Opciones de despliegue: script de inferencia incluido (`chitra_tiny.py`), API Python (`ChitraTiny.from_pretrained`) y playground Gradio local (`app.py` en `http://127.0.0.1:7860`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput: ~3 s por imagen en Mac con Apple Silicon; 25 pasos aproximadamente la mitad de tiempo que 50 pasos. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | GenEval global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chitra Tiny | 212M | 256×256 | 0,219 (guidance 7) | Apache-2.0 | Hugging Face, código en GitHub |
| Stable Diffusion 1.5 | ~860M (UNet) | 512×512 | 0,426 (mismo harness) | CreativeML OpenRAIL-M | Amplia |
| google/flan-t5-base (codificador) | 220M | no aplica | no aplica | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos pequeños comparables en la información proporcionada.

## Limitaciones y advertencias

- Débil con objetos cotidianos poco frecuentes (frisbees, tostadoras, zanahorias): 0,33 en objetos raros frente a 0,85 en comunes.
- Dificultad con varias partes en un prompt: posición (0,01), atribución de color (0,07), dos objetos (0,10) y conteo (0,15) en GenEval.
- Problemas con personas, especialmente caras y manos.
- Incapaz de escribir texto legible en las imágenes.
- Resolución limitada a 256×256, lo que restringe el detalle fino.
- No apto para representar personas reales, imágenes periodísticas o fácticas, ni usos donde errores o sesgos puedan causar daño.
- Sin filtro de seguridad propio: requiere moderación de contenido externa en cualquier uso público.
- Los datos de entrenamiento sobrerrepresentan contenido histórico y occidental, lo que puede introducir sesgos.
- Idioma limitado al inglés.
- Licencia Apache-2.0: permite uso comercial, pero el autor no lo recomienda para producción por sus limitaciones de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Chitra-Tiny
- Recorrido visual: https://udgamlabs.github.io/chitra-tiny/
- Código, ejemplos y evaluación en GitHub: https://github.com/udgamlabs/chitra-tiny
- Detalles de evaluación: https://github.com/udgamlabs/chitra-tiny/blob/main/docs/EVALUATION.md
- Codificador de texto: https://huggingface.co/google/flan-t5-base
- Decodificador de imagen: https://huggingface.co/stabilityai/sd-vae-ft-mse
- GenEval: https://github.com/djghosh13/geneval
