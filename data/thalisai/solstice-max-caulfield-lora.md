# ThalisAI/solstice-max-caulfield-lora

## Resumen

Solstice Max Caulfield LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art que se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion text-to-image de 62 millones de parametros. Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0. Su proposito es especializar el modelo base en la representacion del personaje Max Caulfield (Life is Strange: Double Exposure), generando sprites y retratos de 32×32 pixeles con varias vistas, poses y seis conjuntos de ropa.

El adaptador se entrena con datos sinteticos (sprites generados por Krea 2 con adaptadores de personaje de la comunidad) y utiliza preservacion previa del 50 % para minimizar la deriva del modelo base en prompts no relacionados con el personaje. Funciona tanto con el modo Regular como con el modo Turbo del modelo base y se integra mediante nodos personalizados de ComfyUI o el script de generacion del repositorio base.

Su relevancia es practica: ofrece un ejemplo reproducible de adaptacion LoRA sobre un modelo de difusion muy pequeno (62 M de parametros, apto para GPU de consumo) para el caso de arte pixelado de personajes concretos, con documentacion de hiperparametros, perdidas de validacion y evaluacion de deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image base (Solstice 62M) |
| Parametros totales | No disponible para el adaptador; modelo base 62 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (reducido desde rango 16) y alpha 16, aplicado sobre las capas de atencion y MLP del modelo base, incluyendo los dos bloques de pixeles de 32×32 (configuracion `all+pix`). El entrenamiento se realizo con AdamW a 2e-4 (100 pasos de calentamiento y luego tasa constante), batch 16, mirroring activado y un 50 % de preservacion previa (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje). Se uso un conjunto de datos sintetico de sprites Krea 2 de cuerpo entero y retratos, con aproximadamente un 10 % reservado para validacion.

La version 1.0 (d62-1224) se entreno durante 5.000 de 5.000 pasos. La perdida de validacion paso de 0,0982 a 0,0574 (minimo de 0,0561 en el paso 4.000). Sobre 156 sprites ordinarios no relacionados en conjunto de retencion, la perdida cambio un +0,3 % respecto al modelo base, lo que indica una deriva muy baja. Existe tambien una version beta (d62-1211) en el paso 3.750 de 10.000. La preservacion previa y la evaluacion de deriva son los elementos tecnicos destacables; no se emplean tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de sprites y retratos de pixel art de 32×32 pixeles a partir de prompts en texto.
- Especializacion en el personaje Max Caulfield: pelo bob castano, freckles y reconocimiento entre vistas.
- Seis conjuntos de ropa definidos por prompt: abrigo marron y vaqueros oscuros, cazadora vaquera azul, impermeable amarillo mostaza, jersey granate con falda de cuadros, vestido de noche verde esmeralda y bano azul marino.
- Control de proporciones mediante etiquetas: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura mas alta).
- Vistas y poses: frontal, lateral izquierda, de cuerpo entero y retrato; saludo que levanta una mano.
- Renderizado de camara (mejor en plano de cintura hacia arriba).
- Compatible con modos Regular y Turbo del modelo base, con fuerza de LoRA sugerida de 1.0.
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades multimodales de entrada (es text-to-image puro).

## Casos de uso

- Prototipado de personajes para videojuegos indie: generar hojas de sprites de 32×32 con varias vistas y poses para un personaje concreto antes de invertir en arte manual.
- Generacion de retratos para dialogos o interfaces: el LoRA produce primeros planos con freckles y bob castano adecuados para avatares o retratos de conversacion.
- Pruebas de vestuario y variantes de diseno: los seis conjuntos de ropa permiten explorar combinaciones de vestuario sobre el mismo personaje con prompts cortos.
- Creacion de material promocional o fan art: sprites pixelados de Max Caulfield para banners, iconos o ilustraciones de comunidad, siempre respetando los derechos del personaje.
- Evaluacion de tecnicas LoRA: el repositorio documenta hiperparametros, perdidas y deriva, lo que lo convierte en un caso de estudio reproducible para quien investiga adaptacion de modelos de difusion pequenos.
- Integracion en flujos ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede encadenar con el modelo base para generar lotes de sprites en produccion artistica.
- Educacion y talleres: ejemplo accesible (modelo base de 62 M) para ensenar conceptos de LoRA, preservacion previa y evaluacion de deriva en difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos son de entrenamiento y deriva: perdida de validacion de 0,0982 a 0,0574 (minimo 0,0561 en el paso 4.000) y cambio de perdida de +0,3 % sobre 156 sprites ordinarios no relacionados respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 62 M de parametros, la huella es muy reducida (del orden de cientos de MB en fp32 y la mitad en bf16 para los pesos del adaptador).
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo base; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: por el tamano del modelo base (62 M), es previsible que quepa en GPU de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (PyTorch), nodo LoRA de Pixel Art Nodes en ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Max Caulfield LoRA (este) | LoRA sobre difusion text-to-image | Base 62 M; adaptador rango 8 | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel-art (base) | Difusion text-to-image | 62 M | No aplica | No disponible en esta ficha | Hugging Face |
| Krea 2 + Pixel-Art LoRAs | Difusion text-to-image con LoRA | No disponible | No aplica | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Derechos del personaje: Max Caulfield pertenece a Life is Strange: Double Exposure (Square Enix / Deck Nine). El repositorio no esta afiliado ni respaldado por esas empresas y la licencia Apache 2.0 de los pesos del adaptador no otorga derechos sobre el personaje, el nombre ni la imagen. Revisar las normas aplicables, especialmente para uso comercial.
- Licencias de terceros: los avisos de licencia de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas; no se han fusionado pesos de adaptadores de terceros en este LoRA.
- Deriva en prompts no relacionados: sin el nombre del personaje, los retratos de mujeres de pelo castano adoptan un bob mas corto similar al de Max; la evaluacion de deriva (+0,3 %) mide deriva, no parecido.
- Consistencia limitada: el bob y el abrigo se mantienen entre vistas, pero un retrato sonriente sale como primer plano apretado sin hombros; la camara se lee mejor en plano de cintura hacia arriba.
- Resolucion fija de 32×32 pixeles: no apta para imagenes de alta resolucion sin postprocesado.
- Idiomas: no disponibles; los prompts de ejemplo estan en ingles.
- Riesgo de alucinacion: propio de modelos de difusion; pueden aparecer artefactos o detalles inconsistentes en poses complejas.
- Datos sinteticos: el entrenamiento usa sprites generados por Krea 2, lo que puede introducir sesgos o estilos heredados de ese generador.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-max-caulfield-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=max-caulfield
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2 Pixel-Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
