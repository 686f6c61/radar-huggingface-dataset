# ThalisAI/solstice-woodblock-print-lora

## Resumen

Solstice Woodblock Print LoRA es un adaptador de estilo (LoRA) para el modelo de generación de imágenes por difusión Solstice 62M, desarrollado por ThalisAI (thalismind). El adaptador transforma la salida del modelo base: al anteponer el disparador `woodblock print` a cualquier caption, el sujeto se representa dentro de una escena de grabado japonés (ukiyo-e) a todo color en la baldosa de 32×32 píxeles, con olas, montañas nevadas, flores de cerezo o puentes rojos en índigo, bermellón y crema.

El modelo es relevante porque es un ejemplo de ajuste ligero y reproducible sobre un modelo de difusión pequeño y abierto: un LoRA de rango 16 con 0,9 millones de parámetros en fp32 (o bf16) que permite añadir un estilo pictórico concreto sin reentrenar el modelo base, con licencia Apache 2.0 y pesos en formato safetensors. Está diseñado específicamente para el pipeline text-to-image de Solstice 62M, y su utilidad se limita a ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión ThalisAI/solstice-62m-pixel-art |
| Parametros totales | 0,9 M parámetros (rango 16 en las capas indicadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión texto-a-imagen; resolución de salida 32×32 píxeles) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo `woodblock-print.bf16.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas lineales de *cross-attention* y sobre las capas lineales de atención y MLP de las capas de píxeles del modelo base. Se entrenó con AdamW a 2e-4, tamaño de lote 16, 1.500 pasos y *mirroring* activado. La mitad de cada lote se compone del conjunto *prior* (los sprites originales sin disparador), de modo que el modelo aprende la asociación entre el disparador y el estilo sin alterar el comportamiento base cuando el disparador está ausente. Todos los hiperparámetros están documentados en `train-config.json`.

Los datos de entrenamiento proceden de los propios sprites del modelo base, redibujados con un modelo de imagen (Krea 2 con el LoRA de pixel-art del mismo autor, image-to-image a fuerza 0,9) mediante prompts que describen captions originales con un paisaje de grabado japonés antepuesto, en color plano (índigo, bermellón y crema) con contornos oscuros y sin texto. Cada captura redibujada se volvió a leer a 32×32; un 10 % de pares se reservó para validación y los sujetos de las imágenes no aparecen en el conjunto. El LoRA se entrenó sobre la versión redibujada bajo el caption original con el disparador.

## Capacidades

- Generación de texto a imagen en estilo grabado japonés (ukiyo-e) sobre el modelo base Solstice 62M.
- Aplicación de estilo mediante el disparador textual `woodblock print` antepuesto al caption.
- Fuerza del adaptador controlable (`--lora-strength`), con rango recomendado de 0,75 a 1,0; por encima de 0,75 la salida es una baldosa opaca y completa, sin fondo transparente.
- Conservación del sujeto original (centrado, con forma y colores propios) sobre la escena de fondo.
- Compatibilidad con los modelos Turbo del base, con efecto potencialmente más fuerte (se recomienda reducir la fuerza).
- Integración con ComfyUI mediante el nodo LoRA de `comfyui-pixel-art-nodes`.
- El adaptador no responde al disparador si no se aplica el LoRA (el modelo base apenas cambia con el disparador), y las capturas sin disparador permanecen próximas al modelo base.
- No incluye herramientas de razonamiento, *tool calling*, visión de entrada, voz ni soporte multilingüe documentado.

## Casos de uso

- Generación de iconos o cartas de escena para juegos indie: el LoRA produce baldosas opacas de 32×32 con un paisaje de fondo y un sujeto centrado, útiles como *scene cards* o iconos con fondo.
- Añadir una estética de grabado japonés coherente a un corpus de sprites pixel-art existente sin reentrenar el modelo base.
- Producción de fondos y miniaturas para prototipos de videojuegos de estilo ukiyo-e a bajo coste computacional (el base de 62 M permite inferencia en 1,0–1,4 GB de VRAM con el text encoder ligerol).
- Personalización de estilo por prompt para variaciones temáticas (olas, montañas nevadas, flores de cerezo, puentes rojos) mediante la fuerza del LoRA y el seed.
- Experimentación en investigación sobre destilación/adaptación de estilo con adaptadores pequeños: sirve como caso reproducible de LoRA de rango 16 con *prior set* en la mezcla de lotes.
- Integración en flujos de ComfyUI para prototipado rápido de assets visuales con un nodo LoRA dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base de 62 M ejecuta inferencia en aproximadamente 1,0–1,4 GB de VRAM usando el text encoder `prism-60m` (en lugar del encoder por defecto *gated*).
- La VRAM del LoRA es despreciable en comparación (0,9 M parámetros; archivo fp32 de tamaño mínimo o bf16 a la mitad).
- No se especifica GPU recomendada por el autor; por el tamaño del base, debería ejecutarse en GPUs de consumo con pocos GB de VRAM, pero no hay datos confirmados en la información disponible.
- Despliegue: `generate.py` del repo base con `--lora` y `--lora-strength`, y ComfyUI mediante `comfyui-pixel-art-nodes`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible: no se han encontrado modelos directamente comparables en la información proporcionada (adaptadores de estilo ukiyo-e para difusión de 62 M son inusuales). Como referencia del ecosistema, el base Solstice 62M y sus LoRA Turbo no se detallan con datos de rendimiento.

## Limitaciones y advertencias

- El adaptador solo encaja con los pesos `d62-1211` del modelo Solstice 62M; no es transferible a otros modelos base.
- Con fuerza ≥ 0,75 el resultado es una baldosa opaca sin transparencia, por lo que no sirve como sprite recortado; a 0,75 aproximadamente un tercio de las baldosas se llenan frente al 100 % a 1,0.
- Riesgo de alucinación visual: el sujeto puede deformarse o salirse del estilo; el autor recomienda usar fuerza 1,0 para escenas completas y bajar la fuerza en modelos Turbo.
- El disparador `woodblock print` antepuesto es necesario; sin él el efecto es mínimo. El prefijo `pixel art, 32px, ` lo añade `generate.py`, no el caption.
- No hay datos sobre sesgos, idiomas ni rendimiento en benchmarks; el modelo trabaja con los idiomas soportados por su text encoder base (no disponible).
- Licencia Apache 2.0 permite uso comercial, pero se debe cumplir con la licencia del modelo base y del text encoder gated empleado.
- Repositorio con 0 descargas y 0 *likes* en el momento de la consulta: sin comunidad validada ni pruebas externas.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-woodblock-print-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=woodblock-print
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- LoRA de pixel-art sobre Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Catálogo de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
