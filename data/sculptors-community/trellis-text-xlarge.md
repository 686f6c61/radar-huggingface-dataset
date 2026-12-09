# sculptors-community/TRELLIS-text-xlarge

## Resumen

TRELLIS-text-xlarge es un modelo de generacion de activos 3D a partir de texto desarrollado originalmente por Microsoft Research. Genera una malla 3D completa con textura de color a partir de un prompt textual, mediante dos etapas de flow matching sobre vóxeles dispersos. Este repositorio concreto, publicado por sculptors-community, no es un modelo nuevo sino una conversion del layout de pesos original al formato de pipeline de la libreria `sculptors`, con un subdirectorio por componente y un indice `sculptors_index.json`.

La relevancia de esta ficha radica en que el modelo original esta pensado para ejecutarse con el codigo de Microsoft, mientras que esta conversion permite cargarlo con una API unificada (`sc.Pipeline.from_pretrained`) y exportar directamente a GLB. El resultado es una malla de 50.000 caras con textura de color base de 1024 px, con el eje Y hacia arriba dentro del cubo `[-1, 1]^3`.

El modelo se apoya en un codificador de texto CLIP ViT-L/14 (solo la mitad de texto, bajo licencia MIT) y en dos transformadores de flow matching (estructura y latente) junto con dos decodificadores (estructura y malla). Los decodificadores proceden de `microsoft/TRELLIS-image-large`, no del repositorio de texto original, tal como hace el pipeline original. El repositorio ocupa 4,9 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas de flow matching sobre vóxeles dispersos (transformador de estructura + transformador latente) con decodificadores de estructura y de malla |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por el codificador de texto CLIP ViT-L/14) |
| Tipos de cuantizacion | no disponible; los pesos se cargan en float16 (transformadores y decodificador de malla) y float32 (codificador de texto); se puede forzar float32 con `dtype=torch.float32` |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizador de CLIP ViT-L/14) |
| Licencia | MIT |
| Formato de pesos | safetensors, organizados en subcarpetas por componente con `sculptors_index.json` |

## Arquitectura y entrenamiento

El pipeline sigue el diseno de TRELLIS: un transformador de estructura genera una representacion de vóxeles dispersos a partir de la condicion de texto, y un transformador latente refina esa representacion. Ambos son transformadores de flow matching. Despues, un decodificador de estructura y un decodificador de malla convierten la representacion latente en una malla poligonal con textura. La condicion de texto proviene del codificador de CLIP ViT-L/14 (solo la torre de texto y el tokenizador), que se carga en float32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al trabajo original de Microsoft y no se detallan en la model card de esta conversion. La innovacion tecnica destacable es el uso de representaciones 3D estructuradas (vóxeles dispersos) en lugar de campos de radiancia o Gaussianas, lo que permite generar mallas directamente. Esta conversion omite los dos decodificadores restantes del original (a Gaussianas 3D y a campo de radiancia) porque `sculptors` no los ha portado; como consecuencia, la textura se hornea a partir de los colores que predice el decodificador de malla, en lugar de renderizar las Gaussianas, y resulta mas borrosa que la del original.

## Capacidades

- Generacion de mallas 3D texturizadas a partir de un prompt de texto, con 50.000 caras y textura de color base de 1024 px.
- Exportacion directa a GLB mediante `sc.export_to_glb`.
- Control de reproducibilidad mediante semilla en el generador de PyTorch.
- Carga en precision mixta (float16 para transformadores y decodificador de malla, float32 para el codificador de texto) o en float32 completo para CPU.
- Condicionamiento textual mediante CLIP ViT-L/14 (torre de texto).
- No incluye: vision, audio, tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de agente. Es un modelo puramente generativo 3D.

## Casos de uso

- Prototipado rapido de activos 3D para videojuegos: generar una malla base a partir de una descripcion textual ("a chair looking like an avocado") y exportarla a GLB para retocarla en Blender o Maya, reduciendo el tiempo de bloqueo inicial.
- Generacion de mobiliario y decoracion para visualizacion arquitectonica: producir variantes de sillas, lamparas o mesas con textura de color base que sirvan como borradores en renders de interior.
- Creacion de props para escenarios virtuales y experiencias de realidad aumentada: obtener mallas ligeras (50.000 caras) con textura de 1024 px, adecuadas para motores en tiempo real.
- Iteracion conceptual en diseno de producto: generar multiples variantes con distintas semillas a partir del mismo prompt para explorar formas antes de modelar en CAD.
- Poblado de catalogos 3D de bajo coste: producir activos de relleno para bibliotecas de assets o escenas de prueba en pipelines de investigacion.
- Docencia y demostraciones de generacion 3D: ilustrar el flujo texto-a-malla en cursos de graficos por computador usando la API de `sculptors` y la exportacion a GLB.
- Generacion de assets para impresion 3D conceptual: obtener mallas cerradas y texturizadas que sirvan como punto de partida antes de reparar la topologia para fabricacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio pesa 4,9 GB en safetensors y los pesos se cargan en float16 (transformadores y decodificador de malla) y float32 (codificador de texto), por lo que se necesita espacio para los pesos mas las activaciones de las dos etapas de flow matching y los decodificadores.
- GPU recomendadas: no disponible en la model card; por el tamano del repositorio y el uso de float16, se recomienda una GPU con al menos 8-12 GB de VRAM, aunque el dato no esta confirmado por el autor.
- Compatibilidad con GPU de consumo: probable en tarjetas con suficiente VRAM, pero no confirmado; el ejemplo de uso emplea `.to("cuda")`.
- Opciones de despliegue: libreria `sculptors` (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota: para CPU se debe pasar `dtype=torch.float32`.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| sculptors-community/TRELLIS-text-xlarge | Texto a 3D (flow matching sobre vóxeles dispersos) | Malla con textura (GLB) | MIT | Hugging Face, via `sculptors` |
| microsoft/TRELLIS-text-xlarge | Texto a 3D (modelo original) | Malla, Gaussianas 3D y campo de radiancia | MIT | Hugging Face, codigo original de Microsoft |
| microsoft/TRELLIS-image-large | Imagen a 3D | Malla, Gaussianas 3D y campo de radiancia | MIT | Hugging Face |

La diferencia principal frente al original es que esta conversion solo incluye los decodificadores de estructura y de malla, no los de Gaussianas 3D ni campo de radiancia, y que la textura se hornea desde los colores del decodificador de malla en lugar de renderizar las Gaussianas. No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- La textura es mas borrosa que la del modelo original porque el horneado se hace desde los colores del decodificador de malla y no renderizando Gaussianas.
- No incluye los decodificadores a Gaussianas 3D ni a campo de radiancia del original; solo produce mallas.
- Es una conversion de layout, no un modelo nuevo: cualquier merito del modelo corresponde a los autores originales.
- No se dispone de informacion sobre sesgos del modelo; al condicionarse con CLIP, puede heredar sesgos del corpus de entrenamiento de CLIP y de TRELLIS.
- Riesgo de alucinacion geometrica: la malla generada puede no corresponder fielmente al prompt o presentar topologia defectuosa.
- Idiomas soportados no documentados; el comportamiento multilingue depende del tokenizador de CLIP ViT-L/14 y no esta garantizado.
- La licencia MIT permite uso comercial, pero se recomienda verificar los terminos del modelo base y del codificador CLIP (ambos MIT segun la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Para produccion, conviene revisar la topologia y las UV de las mallas generadas antes de integrarlas en pipelines automatizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sculptors-community/TRELLIS-text-xlarge
- Modelo base original: https://huggingface.co/microsoft/TRELLIS-text-xlarge
- Modelo de imagen del que proceden los decodificadores: https://huggingface.co/microsoft/TRELLIS-image-large
- Codificador de texto CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Paper citado (Structured 3D Latents for Scalable and Versatile 3D Generation): https://huggingface.co/papers/2412.01506
- Referencia arXiv: arxiv:2412.01506
