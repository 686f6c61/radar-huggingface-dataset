# ThalisAI/solstice-batman-lora

## Resumen

Solstice Batman LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M en su variante pixel art, desarrollado por ThalisAI (thalismind). Su funcion es incorporar al modelo base la capacidad de generar sprites de Batman, el personaje de DC Comics, en formato pixel art de 32x32 pixeles, tanto con el traje de superheroe como en su identidad civil de Bruce Wayne. El adaptador se activa mediante la palabra clave `Batman` en el prompt y se entreno sobre 182 sprites sinteticos.

El modelo resuelve un problema concreto de personalizacion: el modelo base Solstice 62M respeta las descripciones de vestuario pero no reproduce la identidad del personaje. El LoRA anade esa identidad sin necesidad de reentrenar el modelo completo, lo que permite integrarlo en flujos de generacion de sprites para videojuegos con un coste computacional minimo. Con 62 millones de parametros de base, el sistema completo es desplegable en GPU de consumo, y el adaptador ocupa apenas unos megabytes en formato safetensors.

Su relevancia actual radica en el ecosistema de LoRAs para modelos pequenos: demuestra que un modelo de 62M puede especializarse en personajes concretos mediante adaptadores de rango 16, con soporte en ComfyUI y con pesos publicados en Apache 2.0 (aunque la licencia no cubre los derechos del personaje). La version del adaptador es d62-1211, publicada el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion text-to-image Solstice 62M; rango 16 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 62M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos del adaptador (los derechos del personaje Batman no estan cubiertos) |
| Formato de pesos | safetensors (`batman.safetensors` en fp32 y `batman.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre los pesos del modelo Solstice 62M en su version d62-1211 (modelo Regular; tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza del adaptador). El modelo base es un generador text-to-image de pixel art de 62 millones de parametros, con un codificador de texto por defecto sujeto a acceso restringido, y una alternativa abierta llamada Solstice Prism 60M (T5Gemma-2B) que permite ejecutar la generacion con entre 1,0 y 1,4 GB de memoria GPU.

El adaptador se entreno sobre 182 sprites sinteticos de Batman. El entrenamiento cubre cuatro conjuntos de vestuario: el traje gris con capucha y capa azules (traje insignia), el traje blindado negro, el traje de negocios oscuro de Bruce Wayne y la camisa blanca medio desabrochada de Bruce Wayne. Las captions de entrenamiento establecen dos vocabularios de proporciones para figuras de cuerpo completo (`game proportions` para cabeza grande y cuerpo corto, `film proportions` para figura esbelta con cabeza pequena), que se omiten en los retratos de busto. El adaptador funciona mejor con una fuerza de 1,0.

## Capacidades

- Generacion de sprites de Batman en pixel art de 32x32 pixeles con el traje de superheroe o como Bruce Wayne.
- Activacion mediante la palabra clave `Batman` en el prompt de texto.
- Control de proporciones corporales mediante dos palabras clave: `game proportions` y `film proportions`.
- Soporte de cuatro conjuntos de vestuario descritos en el prompt: traje gris con capucha azul, traje blindado negro, traje de negocios Bruce Wayne y camisa blanca Bruce Wayne.
- Vistas y encuadres: frontal, tres cuartos, lateral y trasera; cuerpo completo y retrato de busto.
- Integracion con el modelo base Solstice 62M, incluyendo las variantes Regular y Turbo.
- Compatibilidad con ComfyUI mediante el nodo LoRA del repositorio Pixel Art Nodes.
- Generacion reproducible con semillas (`seed`), con prefijo automatico `pixel art, 32px, ` anadido por `generate.py`.
- No se declaran capacidades de tool calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Generacion de sprites para videojuegos indie: con prompts que describen vestuario, pose y vista, el adaptador produce sprites de 32x32 de Batman listos para integrar en plantillas de personaje de juegos de rol o plataformas, ahorrando trabajo de dibujo manual.
- Prototipado rapido de assets en pipelines de arte: el LoRA se puede cargar en ComfyUI con Pixel Art Nodes para previsualizar cientos de poses y variantes de vestuario antes de la produccion final.
- Creacion de contenido fan y mods para juegos retro: el modelo base no dibuja al personaje sin el adaptador, por lo que este LoRA habilita la generacion de variantes consistentes en estilo pixel art sin necesitar modelos grandes de difusion.
- Demostracion de personalizacion ligera en investigacion de modelos pequenos: permite estudiar como un adaptador de rango 16 sobre un modelo de 62M adquiere identidad de personaje con solo 182 ejemplos sinteticos.
- Generacion de retratos de busto para fichas de personaje o interfaces de dialogo: el modo retrato (sin palabra clave de proporciones) funciona con tomas de tres cuartos o frente.
- Evaluacion de adaptadores comparativos: el repositorio LoRA Atlas y el Embedding Atlas permiten explorar y comparar este adaptador con otros LoRAs para Solstice 62M, util para decidir que adaptador usar en un catalogo de personajes.
- Pruebas de despliegue en hardware modesto: con `--text-encoder prism-60m` el sistema completo corre en 1,0 a 1,4 GB de VRAM, adecuado para portatiles con GPU integrada o GPUs de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desconocida para el adaptador en aislamiento; el sistema completo con Solstice 62M y el codificador de texto abierto Prism 60M requiere entre 1,0 y 1,4 GB de GPU, segun la model card.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1,4 GB de VRAM deberia bastar con Prism 60M.
- Cabe en GPU de consumo: si, con el codificador abierto Prism 60M; no se detalla el requisito con el codificador por defecto (sujeto a acceso restringido).
- Opciones de despliegue: `generate.py` del repositorio Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; el adaptador es un safetensors estandar de LoRA, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-batman-lora | LoRA sobre Solstice 62M | Base 62M; adaptador rango 16 | No disponible | Sin benchmarks publicados | Apache 2.0 (pesos; personaje no cubierto) | Hugging Face, ComfyUI |
| LoRAs de Solstice 62M (catalogo) | LoRAs sobre Solstice 62M | Base 62M; rango variable | No disponible | Sin benchmarks publicados | Segun cada LoRA | Catalogo en Hugging Face y LoRA Atlas |
| Modelos de pixel art de mayor tamano | Difusion text-to-image | No disponible | No disponible | No disponible | Variable | Hugging Face |

La comparativa con alternativas se limita al catalogo de LoRAs del propio ecosistema Solstice 62M; no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre los pesos del adaptador, pero no los derechos del personaje Batman, propiedad de DC Comics; su uso comercial puede requerir autorizacion adicional.
- El adaptador solo encaja con los pesos d62-1211; no es compatible con otras versiones del modelo base.
- El modelo base tiene sesgos de generacion de pixel art de 32x32; la fidelidad al personaje depende de describir el vestuario y las proporciones, y la pose y la direccion pueden variar segun la semilla.
- En las variantes Turbo el efecto puede ser mas fuerte de lo deseado; se recomienda bajar la fuerza del adaptador.
- En prompts sin la palabra `Batman` el adaptador puede dibujar el traje del personaje sin nombre; el comportamiento fuera de distribucion no esta documentado.
- Riesgo de alucinacion y fidelidad limitada: no se han publicado evaluaciones cuantitativas de calidad ni de consistencia.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento del prompt en lenguas distintas del ingles.
- El tamano del repositorio figura como 0.0 GB en Hugging Face, lo que no permite verificar el peso real de los archivos.
- No hay informacion sobre cuantizaciones alternativas, latencia en produccion ni compatibilidad con servidores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-batman-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=batman
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Catalogo de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
