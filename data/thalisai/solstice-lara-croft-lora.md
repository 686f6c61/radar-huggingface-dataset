# ThalisAI/solstice-lara-croft-lora

## Resumen
solstice-lara-croft-lora es un adaptador LoRA para generacion de imagenes de pixel art desarrollado por ThalisAI. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros especializado en sprites de 32x32 pixeles. El adaptador permite generar representaciones consistentes del personaje Lara Croft en siete atuendos distintos, tanto en cuerpo completo como en retratos y vistas traseras.

El modelo resuelve el problema de mantener la coherencia de un personaje concreto (proporciones, vestuario, accesorios) dentro de un dominio muy restrictivo como es el pixel art a baja resolucion. La LoRA se entrena con 308 sprites sinteticos y funciona tanto con el modo Regular (normal) como con Turbo del modelo base. Su relevancia radica en que demuestra que un adaptador pequeno y de bajo coste puede especializar un modelo de difusion minimo para un personaje concreto sin degradar el comportamiento en prompts generales.

El adaptador se distribuye bajo licencia Apache 2.0 para los pesos, aunque el personaje representado tiene derechos de propiedad intelectual independientes. El repositorio ocupa 0.0 GB segun la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de 62M de parametros |
| Parametros totales | no disponible (el modelo base tiene 62M; el adaptador usa rank y alpha 16 en capas de atencion y MLP) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador); el modelo base no especifica cuantizaciones GGUF |
| Idiomas soportados | no disponible (los prompts se muestran en ingles) |
| Licencia | Apache 2.0 (para los pesos del adaptador; no cubre los derechos del personaje) |
| Formato de pesos | safetensors (lara.safetensors en fp32, lara.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento
El adaptador es una LoRA de bajo rango aplicada sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image especializado en sprites de pixel art de 32x32. El entrenamiento utilizo 352 sprites sinteticos generados con Krea 2: 308 para entrenamiento (incluyendo 98 retratos) y 44 reservados para validacion. La configuracion usa rank y alpha 16 y un 50% de preservacion de prior para reducir el olvido de conocimiento del modelo base.

El entrenamiento se detuvo en el paso 1.250 de 2.000. La perdida de validacion descendio de 0.1237 a 0.0826. En 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.25% respecto al modelo base, lo que el autor presenta como medida de deriva y no de parecido. No se ha publicado informacion sobre el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades
- Generacion de imagenes de pixel art de 32x32 con un personaje consistente (Lara Croft).
- Siete atuendos definidos por prompts: tank top verde azulado, chaqueta bomber, neopreno, camisa blanca, tank top gris-verde con arco y pico, bikini y sujetador deportivo.
- Control de proporciones mediante etiquetas de prompt: "game proportions" (cabeza grande, cuerpo corto), "film proportions" (figura mas alta) y ausencia de etiqueta para retratos.
- Views configurables: cuerpo completo, retratos, vistas frontales, traseras y de tres cuartos.
- Compatibilidad con los modos Regular y Turbo del modelo base; fuerza recomendada de 1.0.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script generate.py del modelo base.
- No se documentan capacidades de tool calling, agentes, multilingues ni vision; es exclusivamente text-to-image.

## Casos de uso
- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 consistentes de Lara Croft en siete atuendos, listos para hojas de sprites de un juego pixel art 2D.
- Prototipado rapido de personajes: equipos de diseno pueden evaluar variantes de vestuario y proporciones sin modelar manualmente cada vista.
- Creacion de retratos para dialogos: la LoRA soporta retratos de cabeza y hombros con encuadres de tres cuartos, utiles en pantallas de conversacion de videojuegos.
- Referencia de estilo pixel art: el adaptador sustituye al modelo base para prompts con el personaje y mantiene la estetica de pixel art de 32x32 con un +3.25% de deriva en prompts ajenos.
- Fomento de datasets sinteticos: los sprites generados pueden servir como material de partida para anotacion o para entrenar clasificadores de sprites mediante el script generate.py con semillas controladas.
- Despliegue local ligero: el adaptador en bf16 reduce el peso a la mitad y cabe en GPUs de consumo junto con un modelo base de 62M, adecuado para talleres de creacion en local.
- Exploracion en el Solstice LoRA Atlas: los pesos pueden inspeccionarse en el atlas publicado por el autor para comparar variantes de prompt y atuendo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de generacion de imagen (FID, CLIP score, etc.) en la informacion disponible. Solo hay metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 0.1237 |
| Perdida de validacion final (paso 1.250/2.000) | 0.0826 |
| Cambio de perdida en 256 sprites sin nombre | +3.25% vs modelo base |
| Sprites de entrenamiento | 308 (98 retratos) |
| Sprites en validacion | 44 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el modelo base tiene 62M de parametros, por lo que la inferencia cabe en GPUs de consumo con margen amplio en fp32 o bf16.
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM es suficiente para un modelo de difusion de 62M; no se especifican A100, H100 ni RTX 4090 como necesarias.
- Cabe en GPU consumer: si, y con holgura; la LoRA en bf16 ocupa la mitad que en fp32.
- Opciones de despliegue: script generate.py del repositorio base, nodo LoRA de Pixel Art Nodes para ComfyUI; no se documenta vLLM, llama.cpp, Ollama ni TGI (no son aplicables a difusion text-to-image).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solstice-lara-croft-lora | LoRA sobre base de 62M | no aplica | sin benchmarks publicos | Apache 2.0 (pesos) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | 62M | no aplica | no disponible | no disponible | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Krea 2 | no disponible | no aplica | no disponible | no disponible | como fuente de datos sinteticos |

Los modelos alternativos de la misma categoria (LoRA de personaje sobre modelos de difusion de pixel art de 62M) no estan documentados en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no hay evaluacion de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: el autor documenta confusion de atributos: la coleta es mas visible que la mochila en vistas traseras, un abrigo de invierno puede parecer armadura y algunas vistas frontales giran ligeramente hacia un lado.
- Limitaciones de contexto o idioma: los prompts se muestran en ingles y no se documenta soporte multilingue; la resolucion de salida esta fijada a 32x32.
- Restricciones de licencia: la Apache 2.0 cubre solo los pesos del adaptador; Lara Croft es un personaje de Tomb Raider propiedad de sus titulares y el repositorio no esta afiliado ni respaldado por ellos. La licencia no otorga derechos sobre el personaje, nombre o imagen, y debe comprobarse su uso comercial. Aplican ademas las licencias de Krea 2 y de Krea-2-Pixel-Art-LoRAs.
- Caveats de produccion: el entrenamiento se detuvo a 1.250 de 2.000 pasos; el +3.25% de deriva en prompts ajenos debe monitorizarse si el adaptador convive con otros prompts en un mismo pipeline.
- El repositorio no incluye fotogramas de juego ni imagenes con derechos; todo el entrenamiento uso imagenes sinteticas.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-lara-croft-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lara
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel-art LoRA de referencia: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.bf16.safetensors
