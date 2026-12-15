# ThalisAI/solstice-ugly-sweater-lora

## Resumen

Solstice Ugly Sweater LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es aplicar un estilo concreto de punto navideno —jersey de colores rojo, verde y blanco con motivos de copo de nieve y bandas en zigzag— a los sprites generados por el modelo base. El adaptador se activa anteponiendo la frase `ugly christmas sweater` a la descripcion de la imagen.

El modelo resuelve un problema acotado: incorporar un estilo estacional coherente a un generador de pixel art de 62 millones de parametros sin reentrenar el modelo base. El LoRA tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en formato safetensors, compatible con el flujo de generacion del modelo base y con nodos de ComfyUI. Es relevante ahora por su publicacion reciente (diciembre de 2026) y porque demuestra un caso de uso de personalizacion ligera en modelos pequenos de difusion para pixel art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; el archivo se distribuye en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP, asi como a las capas de pixeles del modelo base Solstice 62M (release d62-1211). El entrenamiento se realizo con AdamW a una tasa de aprendizaje de 2e-4, tamano de lote 16, 1.500 pasos y espejado (mirroring) activado. Cada lote se compone al 50 % de un conjunto previo (prior set) de 239 sprites planos sin el trigger, para preservar el comportamiento del modelo base cuando el trigger no esta presente.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base: 239 sprites planos se redibujaron como versiones tejidas mediante un modelo de imagen (Krea 2) con un LoRA de pixel art propio, en modo image-to-image con fuerza 0,9, y se releyeron a 32x32. El LoRA se entreno sobre el sprite redibujado de cada par bajo la descripcion original (incluidas las palabras de color) con el trigger antepuesto. Se reservaron 24 pares para validacion. La perdida de validacion bajo de 0,1686 (modelo base) a 0,1512 a los 250 pasos y se mantuvo entre 0,147 y 0,149 desde los 500 hasta los 1.500 pasos; se eligio el guardado de 1.500 pasos por inspeccion visual. Sobre 256 sprites ordinarios de validacion sin trigger, la perdida es un 3,5 % superior a la del modelo base.

## Capacidades

- Generacion de imagenes pixel art de 32x32 con estilo de jersey navideno cuando se antepone `ugly christmas sweater` a la descripcion.
- Aplicacion del estilo a criaturas y personas (mantienen cabeza, extremidades y accesorios, y ganan un cuerpo tejido).
- Aplicacion del estilo a objetos (manzana, seta, bota, silla, copa de arbol, hoja de espada), que se cubren de punto manteniendo su forma.
- Motivo de punto consistente: copo de nieve o cruz con bandas en zigzag y punteadas en rojo, verde y crema.
- Tratamiento diferenciado de materiales: metal y hueso (espada, craneo) reciben una banda o cobertura tejida en lugar de perder por completo su material original.
- Control de intensidad del efecto mediante `--lora-strength`: 0,75 a 1,0 para el aspecto completo; 0,5 produce bandas tejidas o cuerpos parcialmente tejidos.
- Preservacion del comportamiento base cuando no se usa el trigger.
- Compatibilidad con los modelos Turbo del base, donde el efecto puede ser mas fuerte y conviene reducir la fuerza.

## Casos de uso

- Generacion de sprites navidenos para videojuegos: el modelo produce sprites de 32x32 con estilo de jersey tejido listos para integrar en tilesets o assets de un juego con tematica de invierno, usando descripciones concretas como `ugly christmas sweater, orange cat sitting, side view, facing right`.
- Creacion de packs de assets estacionales: un estudio puede generar de forma masiva variantes tejidas de un catalogo de sprites existente (animales, objetos, personajes) para lanzar un pack navideno sin redibujar manualmente.
- Prototipado rapido de estetica: disenadores pueden evaluar como queda un personaje u objeto con textura de punto antes de encargar arte final, gracias a la fuerza ajustable del LoRA (0,5 para bocetos, 1,0 para el aspecto completo).
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se inserta en flujos de generacion existentes para producir sprites tematicos de forma automatizada.
- Generacion de imagenes para tarjetas, pegatinas o merchandising navideno: el modelo puede crear iconos pixel art de objetos cotidianos (tetera, bota, manzana) cubiertos de punto para productos impresos o digitales.
- Educacion y demostracion tecnica: sirve como ejemplo reproducible de entrenamiento de un LoRA de estilo sobre un modelo de difusion pequeno (62M), con configuracion completa publicada en `train-config.json`, para quien quiera replicar el flujo.
- Experimentacion con transferencia de estilo en modelos ligeros: investigadores pueden usar el adaptador para estudiar como un LoRA de rango 16 modifica la salida de un modelo de 62M y comparar la fidelidad del estilo frente al coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de perdida de validacion durante el entrenamiento:

| Metrica | Modelo base | LoRA (250 pasos) | LoRA (500-1.500 pasos) |
|---|---|---|---|
| Perdida de validacion (pares reservados) | 0,1686 | 0,1512 | 0,147-0,149 |
| Perdida en 256 sprites sin trigger | referencia | no disponible | +3,5 % sobre el base |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que es de acceso restringido (gated).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para el modelo base de 62M mas el LoRA; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, dado el reducido tamano del modelo base y del adaptador (2,5M de parametros en fp32).
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de difusion).
- Latencia y throughput estimados: no disponible. La generacion de las imagenes de muestra uso 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRA de estilo para modelos de pixel art comparables, ni resultados de rendimiento que permitan una comparacion cuantitativa. Como referencia interna, el propio autor publica otros LoRA para Solstice 62M en la coleccion `base_model:adapter:ThalisAI/solstice-62m-pixel-art`, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos de la release d62-1211 del modelo base; no funciona con otras versiones.
- En los modelos Turbo del base el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza del adaptador.
- Las palabras de color de la descripcion no se respetan en el cuerpo tejido (siempre rojo, verde y blanco), aunque las partes pequenas conservan su color propio.
- El trigger sin el LoRA oscurece algunos sujetos y dibuja pequenas manchas, pero no genera jerseys; conviene no confundir ambos efectos.
- El conjunto de entrenamiento es pequeno (239 pares) y los sujetos de las imagenes de muestra no estan en el set, por lo que la generalizacion a sujetos muy distintos no esta cuantificada.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de fidelidad fuera del conjunto de validacion; la informacion disponible no permite descartar artefactos en sujetos complejos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codificador de texto por defecto del modelo base es de acceso restringido (gated), lo que puede condicionar el despliegue.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo se indica como 0.0 GB, lo que sugiere que los metadatos pueden estar incompletos.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-ugly-sweater-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2 usado en la generacion de datos: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Coleccion de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
