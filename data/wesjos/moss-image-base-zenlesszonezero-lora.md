# wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA

## Resumen

MOSS-Image-Base-ZenlessZoneZero-LoRA es un adaptador LoRA de estilo para el modelo de generación de imágenes MOSS-Image-Base, desarrollado por OpenMOSS y compuesto por un DiT denso de 5.100 millones de parámetros y un codificador de texto Qwen3.5-9B. El LoRA, publicado por el usuario wesjos en Hugging Face, reproduce el estilo artístico del videojuego *Zenless Zone Zero*: colores muy saturados, renderizado limpio con contornos gruesos, escenarios urbanos con cartelería y personajes estilizados junto a criaturas tipo Bangboo.

El adaptador se activa mediante la palabra de disparo `zenlesszonezero_style`, que debe anteponerse al prompt. El repositorio contiene nueve checkpoints del mismo entrenamiento, con rango 32 y alpha 32, desde el paso 1000 hasta el paso 3000 (checkpoint final sin sufijo). El tamaño total del repo es de 1,3 GB, con archivos individuales de 149 MB en formato safetensors y precisión fp16.

Es relevante porque muestra el flujo completo de fine-tuning de estilo sobre un modelo de difusión abierto de última generación: entrenamiento DiT-only sobre 80 imágenes, documentación del plateau de divergencia respecto al modelo base y checkpoints intermedios para ajustar la intensidad del estilo. El LoRA se entrenó en una única RTX 4090 en 1 hora y 49 minutos, lo que lo convierte en un caso práctico de bajo coste para adaptación estilística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre DiT denso; base: MOSS-Image-Base (5.1B DiT + Qwen3.5-9B text encoder) |
| Parametros totales | 504 tensores en fp16 (loRA); modelo base de 5.1B DiT + 9B text encoder |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (modelo de difusión de imagen, no de texto) |
| Tipos de cuantizacion | bf16 en el modelo base; LoRA en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (prompts en inglés y chino según la model card) |
| Licencia | Apache-2.0 (LoRA); el modelo base MOSS-Image-Base tiene licencia propia en ModelScope |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El LoRA se aplica únicamente al DiT de MOSS-Image-Base, dejando congelado el codificador de texto Qwen3.5-9B. Se instalan 504 tensores en fp16 con rango 32 y alpha 32. El entrenamiento usó 80 imágenes seleccionadas del estilo *Zenless Zone Zero*, con captions en lenguaje natural antepuestas por la palabra de disparo y un dropout de captions de 0,05.

Los hiperparámetros fueron: resolución única de 1024, batch size 1, learning rate 1e-4, optimizador AdamW8bit en bf16, objetivo flow matching y 3000 pasos, equivalentes a unas 37 epochs. El entrenamiento completo requirió 1 hora y 49 minutos en una RTX 4090 (aproximadamente 2,06 s por iteración), con una pérdida media en los últimos 300 pasos de 0,409. El autor documenta una divergencia creciente respecto al modelo base medida en diferencias absolutas de píxel RGB a 512²: 22,6 (paso 500), 30,4 (paso 1000), 29,0 (paso 1500), 31,9 (paso 2000), 31,3 (paso 2500) y 31,1 (paso 3000), lo que indica que el estilo se estabiliza a partir del paso 1000.

## Capacidades

- Generación de imágenes estilizadas mediante MOSS-Image-Base: escenas urbanas, cartelería, personajes estilizados y criaturas tipo Bangboo.
- Reproducción de paleta saturada y contornos gruesos característicos del estilo objetivo.
- Control de intensidad del estilo seleccionando checkpoints intermedios (pasos 1000 a 3000).
- Aplicación mediante palabra de disparo `zenlesszonezero_style` antepuesta al prompt.
- Compatible con ComfyUI usando los archivos diffusers del modelo base.
- Condicionamiento en inglés y chino a través del codificador Qwen3.5-9B del modelo base.
- No dispone de tool calling, agentes, visión clásica ni modo de razonamiento; es un adaptador de generación de imagen.

## Casos de uso

- Ilustración de fan art estilizado: generar imágenes con apariencia *Zenless Zone Zero* usando el checkpoint final, ajustando la fuerza del LoRA entre 0,8 y 1,0 según el peso deseado del estilo.
- Concept art urbano: producir escenarios con tiendas y cartelería en resolución 1024×1024 o 768×1024 para prototipado visual rápido.
- Diseño de personajes estilizados: explorar variantes de personajes con paleta saturada y contorno grueso antes de refinar en un pipeline de arte final.
- Creación de assets para proyectos personales: generar fondos y elementos decorativos en la estética del juego para uso personal y experimental.
- Ajuste fino de la intensidad del estilo: emplear checkpoints intermedios (por ejemplo, paso 1000 o 1500) cuando se busca una mezcla más sutil entre el estilo base y el juego.
- Investigación en transferencia de estilo con LoRA: replicar el flujo sobre MOSS-Image-Base para estudiar la curva de divergencia y el mínimo de datos eficaz (80 imágenes, 3000 pasos, 1,8 horas).
- Experimentación en ComfyUI: integrar el LoRA en flujos nodales con 50 pasos, guidance 3,0 y shift 5, valores por defecto del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta la divergencia relativa frente al modelo base en píxeles RGB (paso 500: 22,6; paso 1000: 30,4; paso 1500: 29,0; paso 2000: 31,9; paso 2500: 31,3; paso 3000: 31,1) y la pérdida final de 0,409.

## Requisitos de hardware

- El LoRA pesa 149 MB por checkpoint; el modelo base MOSS-Image-Base necesita cargar un DiT de 5,1B, un codificador de texto de 9B y un VAE, lo que requiere espacio en VRAM no disponible en la documentación.
- El entrenamiento del LoRA se completó en una única RTX 4090 (24 GB) en 1 hora y 49 minutos; se infiere que la inferencia cabe en una GPU consumer de gama alta semejante.
- Configuración documentada para ComfyUI con los archivos `moss-image-base-bf16.safetensors`, `moss-image-qwen3.5-9b-bf16.safetensors` y `moss-image-vae.safetensors`.
- Se recomienda resolución 768×1024 o 1024×1024, 50 pasos, guidance 3,0 y shift 5.
- Opciones de despliegue: ComfyUI según la model card; en vLLM, llama.cpp, Ollama o TGI no aplica por ser un modelo de difusión de imagen, y no se documentan alternativas.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- El LoRA se entrenó con solo 80 imágenes, por lo que puede sobrerrepresentar los elementos presentes en esas muestras y perder generalidad.
- El entrenamiento se realizó en un único bucket de resolución 1024; otros tamaños pueden degradar la estética.
- La palabra de disparo es obligatoria para activar el estilo; omitirla puede dar resultados intermedios o inconsistentes.
- Riesgo de artefactos propios de los modelos de difusión y de alucinación de detalles en textos y cartelería.
- Uso legal: el creador declara que se entrenó con capturas de pantalla del juego para investigación y uso creativo personal. *Zenless Zone Zero* y sus recursos son marcas de miHoYo/HoYoverse, sin afiliación ni respaldo oficial. Antes de un uso comercial del estilo es necesario valorar los derechos aplicables.
- La licencia del LoRA es Apache-2.0, pero el modelo base MOSS-Image-Base tiene su propia licencia en ModelScope que debe respetarse.
- El LoRA depende por completo del modelo base; no funciona sin cargar el DiT, el codificador Qwen3.5-9B y el VAE de MOSS-Image-Base.
- En la información disponible no constan datos sobre sesgos, idiomas o comunidad de uso (0 descargas, 0 likes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA
- Modelo base MOSS-Image-Base en ModelScope: https://modelscope.cn/models/openmoss/MOSS-Image-Base
