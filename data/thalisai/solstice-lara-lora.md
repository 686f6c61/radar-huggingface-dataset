# ThalisAI/solstice-lara-lora

## Resumen

Solstice Lara LoRA es un adaptador LoRA de estilo personaje para el modelo de generacion de imagen a texto Solstice 62M (`ThalisAI/solstice-62m-pixel-art`), desarrollado por ThalisAI. Empaqueta la representacion de Lara Croft en sprites y retratos pixel art de 32x32 con siete atuendos distintos y cinco vistas (frontal y trasera en proporciones de videojuego, frontal y trasera en proporciones cinematograficas, y retrato).

El adaptador resuelve un problema muy concreto: fijar la identidad visual de un personaje concreto en un modelo base pequeno (62 millones de parametros) sin reentrenarlo por completo. La version publicada es la v2 (identificador interno `d62-1224`), entrenada sobre sprites sinteticos generados con Krea 2 y validada con un conjunto reservado.

Es relevante porque demuestra que un LoRA de rango bajo (reducido a rank 6 tras entrenar a rank 16) puede anadir un personaje especifico a un modelo generativo de 62M con un impacto minimo en el dominio general (variacion de perdida del +0,2% en sprites no relacionados). Su licencia Apache 2.0 y su formato safetensors lo hacen directamente utilizable en pipelines de generacion de assets pixel art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (modelo base Solstice 62M); rank final 6 (entrenado a rank 16), alpha 16, en capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el repositorio ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lara.safetensors` en fp32 y `lara.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Solstice 62M, un generador text-to-image de 62 millones de parametros orientado a pixel art. El LoRA se aplica en capas de atencion y MLP con rango y alpha 16, con un 50% de preservacion previa (prior preservation) consistente en sprites ordinarios generados por el modelo base sin el nombre del personaje. El optimizador es AdamW con tasa 2e-4 (100 pasos de calentamiento y despues constante), batch 16 y aumento por espejo. Tras el entrenamiento a rank 16, el adaptador se reduce a rank 6 mediante el comando `reduce` del entrenador de lanzamiento.

Los datos de entrenamiento son sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. El entrenamiento completo se detuvo en el paso 5.000 de 5.000. La perdida de validacion paso de 0,1218 a 0,0709 (minimo de 0,0702 en el paso 4.500). Sobre 156 sprites no relacionados generados por el modelo base, la perdida cambio un +0,2% respecto al base, metrica que mide deriva y no parecido del personaje. Existe una version beta previa (`d62-1211`) detenida en el paso 1.250 de 2.000. La configuracion de entrenamiento esta publicada en `train-config.json`.

## Capacidades

- Generacion text-to-image en pixel art a 32x32 (sprites y retratos).
- Fijacion de identidad de Lara Croft en prompts con el token `Lara Croft` al inicio.
- Siete atuendos consistentes: teal tank y shorts, bomber jacket, wetsuit, camisa blanca y khaki, tank verde con hacha y arco, bikini y sports bra.
- Dos esquemas de proporcion: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura mas alta).
- Vistas frontal y trasera de cuerpo completo y retrato de cabeza y hombros en tres cuartos.
- Compatibilidad con variantes Regular (normal) y Turbo del modelo base.
- Fuerza de LoRA recomendada de 1,0.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con `generate.py` del checkout del modelo base.

## Casos de uso

- Generacion de sprites de personaje para videojuegos retro: el LoRA fija la identidad de Lara Croft en sprites 32x32 con ascensor de atuendos y vistas frontal/trasera, adecuado para prototipado de juegos con estetica pixel art y un modelo base de solo 62M.
- Creacion de hojas de personaje (character sheets): con prompts por atuendo y semilla fija se producen vistas consistentes en fila y columna, utiles como referencia visual para artistas o como assets de produccion.
- Generacion de retratos para dialogos e interfaces: el modelo produce retratos cabeza y hombros en tres cuartos con los mismos siete atuendos, aplicables a cajas de dialogo o pantallas de seleccion.
- Prototipado de cambios de vestuario: los controles de atuendo permiten explorar combinaciones sobre una pose fija (por ejemplo, tank teal frente a bomber jacket en la misma pose) para evaluar legibilidad de la silueta.
- Automatizacion de assets con ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar generaciones con semilla fija en pipelines por lotes.
- Comparativa de deriva del modelo base: el conjunto de 156 sprites no relacionados permite medir el impacto del adaptador antes de desplegarlo, util para validar LoRAs adicionales sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de entrenamiento y validacion: perdida de validacion de 0,1218 a 0,0709 (minimo 0,0702 en el paso 4.500) y variacion de perdida de +0,2% en 156 sprites no relacionados frente al modelo base.

## Requisitos de hardware

- VRAM estimada: reducida, dado que el modelo base tiene 62 millones de parametros y el adaptador pesa 0,1 GB en fp32 (la mitad en bf16). La carga conjunta de base mas LoRA cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060/4060, RTX 4090, A10, L4 o superiores son suficientes. No se especifican requisitos oficiales.
- En consumer GPU: si, cualquier GPU consumer de los ultimos anos, al tratarse de un modelo de 62M.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o `generate.py` del checkout del modelo base con el flag `--lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a text-to-image).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lara LoRA (`ThalisAI/solstice-lara-lora`) | LoRA sobre base de 62M | No aplica | LoRA text-to-image pixel art | Apache 2.0 | Hugging Face, 0 descargas, 9 likes |
| Solstice 62M pixel art (`ThalisAI/solstice-62m-pixel-art`) | 62M | No aplica | Text-to-image pixel art | No disponible en la informacion | Hugging Face (modelo base) |
| Version beta (`d62-1211`) | LoRA equivalente | No aplica | LoRA text-to-image pixel art | Apache 2.0 | Incluida en el mismo repositorio |

No se dispone de datos de otros LoRAs de personaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de "spill" de color: sin el token `Lara Croft` en el prompt, el control de atuendo teal puede filtrar el color a la piel (en la semilla 0 aparece una cara teal).
- Deriva de identidad: la metrica del +0,2% mide deriva del modelo base, no el parecido fiel al personaje; la validacion se hizo seleccionando checkpoints a ojo sobre hojas de semilla fija.
- Problemas visuales conocidos: la trenza se distingue mejor que la mochila pequena en vistas traseras; un abrigo de invierno puede parecer armadura; algunas vistas frontales giran ligeramente hacia un lado.
- Resolucion limitada a 32x32: no esta pensado para imagenes de mayor resolucion.
- Idioma: los ejemplos de prompt estan en ingles; no se documentan capacidades multilingues.
- Licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base debe respetar su propia licencia (no disponible en la informacion).
- El adaptador esta disenado para un unico modelo base concreto (Solstice 62M con prefijo pixel art); usarlo con otros modelos base no esta soportado.
- Modelo reciente (creado el 2026-12-16) con 0 descargas: no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-lara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.bf16.safetensors
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lara
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
