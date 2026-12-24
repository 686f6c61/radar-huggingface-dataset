# ThalisAI/solstice-makima-lora

## Resumen

Solstice Makima LoRA es un adaptador de bajo rango (LoRA) para generacion de imagen texto-a-imagen, publicado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su funcion es especializar ese modelo de 62 millones de parametros en la generacion de sprites y retratos en estilo pixel art del personaje Makima, con soporte para seis conjuntos de ropa distintos y vistas de cuerpo completo, tres cuartos, frontal y trasera.

El adaptador se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0 y se integra mediante un nodo LoRA en Pixel Art Nodes para ComfyUI o mediante el script `generate.py` del repositorio del modelo base. Se entrena con 266 sprites sinteticos generados con Krea 2 (incluidos 84 retratos) y 38 de validacion, con rango y alpha de 16 y un 50 % de preservacion previa.

Es relevante porque demuestra un flujo de trabajo completo de personalizacion de modelos generativos pequenos para activos de videojuego: un modelo base de 62M, un adaptador ligero y un conjunto de instrucciones de prompting estructurado que controla proporciones, vista y vestuario con vocabulario cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (base: ThalisAI/solstice-62m-pixel-art) |
| Parametros totales | No disponible (rango y alpha 16 en capas de atencion y MLP; modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (cubre los pesos del adaptador; no otorga derechos sobre el personaje, nombre o imagen) |
| Formato de pesos | safetensors (`makima.safetensors` en fp32 y `makima.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion texto-a-imagen especializado en pixel art. El entrenamiento utilizo 304 sprites sinteticos generados con Krea 2: 266 para entrenamiento (84 de ellos retratos) y 38 reservados para validacion. Se aplico un 50 % de preservacion previa (prior preservation) para reducir el olvido de las capacidades originales del modelo base.

El entrenamiento se detuvo en el paso 1.750 de 2.000, con una perdida de validacion que paso de 0.1243 a 0.0738. Sobre 256 sprites ordinarios sin la palabra clave del personaje, la perdida cambio un +3,49 % respecto al modelo base; la propia model card aclara que esta metrica mide deriva (drift) y no fidelidad de semejanza. El adaptador funciona tanto con la variante Regular (normal) como con Turbo del modelo base.

## Capacidades

- Generacion de sprites pixel art a 32x32 y retratos del personaje Makima.
- Control de vestuario mediante seis descripciones cerradas (camisa y corbata, abrigo largo negro, jersey de punto crema, vestido negro de coctel, vestido corset negro y camisa abierta con falda lapiz).
- Control de proporciones con las palabras clave `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta).
- Control de encuadre y vista: cuerpo completo, retrato de cabeza y hombros, frontal, tres cuartos y vista trasera.
- Uso con la palabra clave `Makima` al inicio del prompt; fuerza recomendada de 1.0.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales de entrada.

## Casos de uso

- Generacion de hojas de personaje para un juego indie: partiendo de un unico prompt y variando la palabra clave de encuadre se obtienen las vistas frontal, trasera y de tres cuartos de un mismo personaje con proporciones coherentes, utiles como referencia para spritesheets 32x32.
- Protojuego de RPG 2D: el modelo produce sprites de 32x32 directamente consumibles en motores como Godot o Unity, lo que acelera la creacion de arte provisional antes de contratar pixel art definitivo.
- Retratos para dialogos e interfaces: con los prompts de retrato de la model card se generan bustos a mayor nivel de detalle que los sprites de cuerpo completo, adecuados para cajas de dialogo.
- Variantes de vestuario para un mismo personaje: los seis conjuntos de ropa permiten poblar un catalogo de apariencias o estados narrativos (uniforme, abrigo, ropa casual) sin reentrenar.
- Pruebas de concepto de personalizacion con LoRA: el adaptador sirve como ejemplo reproducible de entrenamiento de un LoRA de rango 16 sobre un modelo base pequeno, con configuracion de entrenamiento publicada (`train-config.json`).
- Generacion por lotes en pipelines de arte: el script `generate.py` acepta semilla y salida, por lo que se puede automatizar la produccion de conjuntos de sprites con semillas fijas para mantener consistencia.
- Evaluacion de deriva de adaptadores: la comparativa base frente a adaptador sobre prompts sin la palabra clave permite medir cuanto afecta el LoRA a generaciones ajenas al personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion del entrenamiento (0.1243 a 0.0738) y el cambio de perdida del +3,49 % sobre 256 sprites sin la palabra clave, que mide deriva y no calidad ni semejanza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M con adaptador LoRA y pesos en fp32 o bf16, el requisito es bajo y deberia caber en GPU de consumo.
- GPU recomendadas: no disponibles; por tamano del modelo base es viable en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano de 62M parametros; no se detallan cuales.
- Opciones de despliegue: ComfyUI con el nodo LoRA de Pixel Art Nodes, o el script `generate.py` del repositorio del modelo base con el parametro `--lora`.
- Latencia y throughput estimados: no disponibles.
- Variante bf16: reduce el tamano del archivo a la mitad respecto a fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThalisAI/solstice-makima-lora | No disponible (base de 62M) | LoRA sobre difusion texto-a-imagen | Apache 2.0 (adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | 62M | Modelo base de difusion pixel art | No disponible en la informacion | Hugging Face |
| Alternativas de LoRA de personajes para modelos de difusion grandes | No disponible | LoRA sobre SDXL/SD u otros | Variables | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre solo los pesos del adaptador; no otorga derechos sobre el personaje, el nombre ni la imagen de Makima. Es un proyecto independiente no respaldado por los titulares de derechos.
- Los dos vestidos negros (coctel y corset) se parecen a escala de juego; la model card recomienda usar proporciones de pelicula o un retrato para distinguir el escote.
- El vestido corset puede generar mangas blancas en algunas semillas, segun la propia documentacion.
- El modelo se entrena con datos sinteticos (Krea 2), por lo que la fidelidad al personaje original no esta garantizada ni medida con metricas de semejanza.
- El adaptador puede introducir deriva en prompts ajenos al personaje (+3,49 % de perdida sobre sprites sin la palabra clave).
- La calidad depende de seguir el esquema de prompting cerrado (palabra clave al inicio, fuerza 1.0, vocabulario de ropa y encuadre); fuera de ese esquema no hay garantias.
- No hay informacion sobre sesgos, alucinacion en texto (no aplica) ni cobertura linguistica de prompts; los ejemplos estan en ingles.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El entrenamiento se detuvo en el paso 1.750 de 2.000, por lo que el modelo no esta entrenado hasta convergencia completa.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-makima-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts de ejemplo (referenciado en la model card): `prompts.txt` en el repositorio
- Configuracion de entrenamiento (referenciado en la model card): `train-config.json` en el repositorio
- Licencia (referenciada en la model card): `LICENSE` en el repositorio
