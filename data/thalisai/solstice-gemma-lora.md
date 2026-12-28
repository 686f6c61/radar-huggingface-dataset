# ThalisAI/solstice-gemma-lora

## Resumen

Solstice Gemma LoRA es un adaptador de bajo rango (LoRA) para generacion de imagen texto-a-imagen, publicado por ThalisAI y disenado para trabajar sobre el modelo base Solstice 62M Pixel Art. Su proposito concreto es aprender la representacion consistente de un personaje llamado Gemma (personaje de *Monster Hunter Wilds*) en formato sprite pixel-art a 32x32, con seis conjuntos de ropa diferentes, vistas completas y retratos.

El adaptador pesa muy poco, se distribuye en safetensors y funciona tanto con el modelo base en modo Regular como en modo Turbo, aplicandose en inferencia (sin fusionar pesos). La relevancia actual radica en que demuestra un flujo de personalizacion de un modelo de diffusion compacto (62M de parametros) mediante LoRA con preservacion previa (prior preservation), una tecnica habitual para anadir un concepto nuevo sin degradar el comportamiento general del modelo base.

No se han publicado datos sobre arquitectura interna del adaptador ni informacion multilingue; la model card se centra en el uso practico, los prompts de disparo y la configuracion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M Pixel Art; arquitectura interna del base no disponible |
| Parametros totales | No disponible (rango 8 en la version final; rango 16 durante el entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; depende del codificador de texto del base) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `gemma.safetensors` y `gemma.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador); licencias separadas para el base y las herramientas de generacion |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Solstice 62M, un modelo de diffusion de 62 millones de parametros orientado a pixel-art y con dos bloques de pixeles de 32x32 en su arquitectura. El LoRA se aplica sobre las capas de atencion y MLP, incluidos esos dos bloques. Durante el entrenamiento se uso rango y alpha 16, con preservacion previa del 50% (es decir, la mitad de las muestras eran sprites ordinarios generados por el modelo base sin el nombre del personaje), optimizador AdamW con tasa 2e-4, 100 pasos de calentamiento y luego constante, tamano de lote 16 y augmentacion espejo. Posteriormente el adaptador se redujo a rango 8 con el comando `reduce` del script de entrenamiento.

El conjunto de datos de entrenamiento esta formado por sprites sinteticos generados con Krea 2 y LoRA de pixel-art, con aproximadamente una decima parte reservada para validacion. Se completaron 5.000 pasos (ultimo checkpoint), con perdida de validacion que bajo de 0,1841 a 0,1128 (minimo 0,1127 en el paso 4.750). Sobre 156 sprites ordinarios fuera de entrenamiento, la perdida cambio +0,4% frente al base, lo que indica baja deriva sobre prompts no relacionados. Existe tambien una version beta (d62-1211) en el paso 3.750 de 10.000.

## Capacidades

- Generacion texto-a-imagen de sprites pixel-art consistentes del personaje Gemma.
- Control por prompt de ropa (seis conjuntos: chaqueta amarilla de herrero, camiseta blanca con peto, abrigo rojo acolchado, tunica verde, armadura de placas de bronce y mono naranja de natacion).
- Soporte de proporciones de juego (`game proportions`) y de cine (`film proportions`).
- Vistas: cuerpo completo, retrato, frontal, lateral izquierdo y trasera aproximada.
- Coherencia de rasgos: pelo rubio en coleta y gafas protectoras se mantienen en la mayoria de conjuntos.
- Funciona en modo Regular y Turbo del modelo base.
- No dispone de tool calling, agentes ni capacidades multilingues documentadas (es un adaptador de imagen).

## Casos de uso

- Generacion de sprites para videojuegos 2D: produccion de hojas de personaje con poses y outfits diferentes a 32x32 para prototipado rapido.
- Creacion de retratos para dialogos: mediante prompts de retrato con hombros visibles, generar imagenes de personaje para cajas de dialogo.
- Variaciones de vestuario en produccion de assets: el mismo personaje con seis conjuntos predefinidos para enemigos, NPC o skins.
- Prototipado de personajes en pipelines ComfyUI: integracion con el nodo LoRA de Pixel Art Nodes para flujos automatizados de generating sprites por lotes con semillas fijas.
- Evaluacion comparativa frente al modelo base: usar el adaptador para comprobar la deriva frente al base en prompts no relacionados (la model card reporta +0,4% de cambio de perdida).
- Demostracion tecnica de LoRA con preservacion previa: ejemplo reproducible de entenamiento de un adaptador sobre un diffusion de 62M para investigadores que quieran replicar el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos reportados son de entrenamiento: perdida de validacion 0,1841 → 0,1128 (minimo 0,1127 en el paso 4.750) y deriva de +0,4% en 156 sprites fuera de entrenamiento respecto al base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre un diffusion de 62M y un archivo en fp32 o bf16 (bf16 a mitad de tamano), la huella es muy reducida en comparacion con modelos de imagen de miles de millones de parametros.
- GPU recomendadas: no disponibles. Por el tamano del base (62M) y el formato safetensors, deberia ejecutarse en GPU consumer y potencialmente en CPU, aunque no se especifica.
- Cabe en GPU consumer: altamente probable por el tamano del modelo base, sin datos oficiales de VRAM minima.
- Opciones de despliegue: nodo LoRA en ComfyUI (Pixel Art Nodes) o script `generate.py` del repositorio base (`pytorch/d62-1224/teacher.safetensors --lora ... --prompt ... --seed 0 --output ...`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gemma LoRA | Adaptador rango 8 sobre base 62M | No disponible | Sin benchmarks; perdida val 0,1128 | Apache 2.0 | Hugging Face (ThalisAI/solstice-gemma-lora) |
| Solstice 62M Pixel Art (base) | 62M | No disponible | Referencia de deriva (+0,4% en el adaptador) | Apache 2.0 (segun la model card del adaptador) | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea 2 + Pixel Art LoRA | No disponible | No disponible | Herramienta de sintesis usada en entrenamiento | Licencias separadas (no incluidas) | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

## Limitaciones y advertencias

- La longitud del pelo, las gafas y accesorios pueden fallar; la model card advierte de que el martillo puede separarse de la mano o duplicarse.
- La vista trasera en tres cuartos tiende a salir como una vista lateral.
- El nombre del personaje debe ir primero en el prompt para activar el adaptador; su ausencia reduce el control sobre el personaje.
- Riesgo de deriva sobre prompts no relacionados bajo (reportado +0,4%), pero medido solo en 156 sprites y con un criterio empirico.
- El repositorio no muestra ningun peso adicional (tamano 0,0 GB) ni archivos de imagen; puede tratarse de un espacio en preparacion.
- Uso comercial: la licencia Apache 2.0 cubre los pesos del adaptador, pero Gemma es un personaje de *Monster Hunter Wilds* y el repositorio no esta afiliado ni respaldado por Capcom. La licencia no otorga derechos sobre el personaje, nombre o semejanza; conviene revisar las condiciones aplicables para uso comercial.
- Las licencias de Krea 2 y del LoRA de pixel-art se aplican por separado y no estan incluidas en este repositorio.
- No se incluyen imagenes de origen (frames de juego, fotogramas) para evitar problemas de derechos.
- Idiomas: no disponible; el comportamiento multilingue del codificador de texto no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gemma-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gemma
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
