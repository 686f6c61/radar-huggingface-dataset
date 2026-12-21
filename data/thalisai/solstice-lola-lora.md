# ThalisAI/solstice-lola-lora

## Resumen

Solstice Lola LoRA es un adaptador LoRA de bajo rango desarrollado por ThalisAI (usuario thalimind) sobre el modelo base Solstice 62M Pixel Art, un modelo de difusion de texto a imagen especializado en sprites de pixel art de 32x32. El adaptador ensena al modelo base a generar la coneja Lola Bunny, personaje de Space Jam, con sus rasgos caracteristicos: flequillo crema, orejas largas marrones, coleta y cinta azul en el pelo, manteniendo la capacidad del modelo base para seguir instrucciones de ropa, pose y vista.

El LoRA fue entrenado sobre 266 sprites sinteticos y se distribuye en formato safetensors con rango 16, en fp32 y bf16. La relevancia de esta ficha radica en que documenta un caso concreto de personalizacion de un modelo generativo pequeno (62 millones de parametros) mediante LoRA, una tecnica de ajuste eficiente en parametros que permite especializar modelos base sin reentrenarlos por completo, y que aqui se aplica a un dominio muy acotado como es el pixel art de personajes.

El modelo esta pensado para su uso con el codigo de generacion de Solstice 62M (generate.py, model.py) y tambien puede cargarse en ComfyUI mediante el nodo LoRA de Pixel Art Nodes. Su licencia es Apache 2.0 para los pesos, aunque la model card remite a una seccion de derechos del personaje para el uso de la propiedad intelectual subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 62M en el modelo base; el adaptador LoRA con rango 16 no reporta numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion Sources and rights |
| Formato de pesos | safetensors (lola.safetensors en fp32 y lola.bf16.safetensors en bf16) |
| Version | d62-1211 (2026-12-14) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |
| Rango LoRA | 16 |
| Resolucion de salida | 32x32 sprites |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base Solstice 62M, un modelo de difusion de 62 millones de parametros orientado a la generacion de sprites de pixel art de 32x32. El LoRA se entrena sobre los pesos base de la release d62-1211 y, segun la model card, solo encaja con esos pesos concretos. La documentacion indica que tambien funciona sobre las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza del adaptador si se sobrepasa.

El entrenamiento se realizo sobre 266 sprites sinteticos. La model card detalla que el LoRA aprendio la cara y el pelo del personaje, mientras que la ropa se toma del prompt, lo que indica que el dataset cubria multiples conjuntos de ropa. Los conjuntos de ropa presentes en entrenamiento incluyen: camiseta de baloncesto blanca con ribetes azules y rojos y pantalon corto blanco (de pie y caminando); uniforme de baloncesto verde azulado y naranja sobre camiseta negra de manga larga y mallas; top deportivo amarillo con pantalon corto morado de gimnasio; vestido de tirantes lavanda; top deportivo corto blanco con pantalon corto deportivo azul; y peto vaquero azul sobre camiseta blanca. Ademas, se entrenaron dos palabras clave de proporciones: `game proportions` (cabeza grande y cuerpo corto, estilo sprite de videojuego clasico) y `film proportions` (figura esbelta de unas siete cabezas de altura con cara de pocos pixeles). Los retratos de cabeza y hombros se entrenaron sin palabra clave de proporciones.

## Capacidades

- Generacion de sprites de pixel art de 32x32 de Lola Bunny a partir de prompts de texto.
- Control de proporciones mediante las palabras clave `game proportions` y `film proportions` en sprites de cuerpo entero.
- Seguimiento de ropa descrita en el prompt: tanto conjuntos vistos en entrenamiento como conjuntos nuevos (por ejemplo, un abrigo de invierno rojo con botas marrones).
- Generacion de vistas multiples: frontal, tres cuartos, lateral y trasera.
- Encuadres de cuerpo entero y retratos de cabeza y hombros.
- Control de pose y direccion mediante el prompt, con variacion segun la semilla.
- Integracion con ComfyUI a traves del nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Regular y Turbo del modelo base Solstice 62M.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites para videojuegos retro: el LoRA permite producir sprites de 32x32 de Lola Bunny en pose, vista y ropa especificados por prompt, listos para integrarse en hojas de sprites de un juego de plataformas o de baloncesto.
- Creacion de retratos de personaje para fichas o dialogos: los retratos de cabeza y hombros son, segun la model card, la parte mas solida del adaptador, por lo que resultan adecuados para avatares o iconos de interfaz.
- Prototipado rapido de variantes de vestuario: al tomar la ropa del prompt, el LoRA permite generar al personaje con conjuntos nuevos sin reentrenar, util para explorar disenos antes de encargar arte definitivo.
- Generacion de assets para mods o proyectos de fans: la combinacion de vistas frontal, trasera y lateral facilita crear conjuntos coherentes de sprites para un personaje concreto.
- Pruebas de investigacion sobre LoRA en modelos de difusion pequenos: el adaptador sirve como caso de estudio de ajuste eficiente en parametros sobre un modelo base de 62M, con pesos en fp32 y bf16 para comparar precisiones.
- Automatizacion de pipelines de arte en ComfyUI: al cargarse con el nodo LoRA de Pixel Art Nodes, el adaptador puede encadenarse en flujos de generacion por lotes con semillas y prompts variables.
- Demostraciones de personalizacion de modelos generativos: el caso ilustra como un adaptador de rango 16 sobre un modelo de 62M aprende identidad de personaje con solo 266 ejemplos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de memoria GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que esta restringido (gated).
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria (1,0 a 1,4 GB) cabe en practicamente cualquier GPU consumer actual, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con margen amplio, al requerir menos de 2 GB de VRAM en la configuracion con Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lola LoRA (este) | 62M base + LoRA rango 16 | no aplica | sin benchmarks publicados | Apache 2.0 (pesos) | Hugging Face, repo de 0.0 GB |
| Solstice 62M Pixel Art (base) | 62M | no aplica | sin benchmarks publicados | no disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | 62M base + LoRA | no aplica | sin benchmarks publicados | variable | listados en el LoRA Atlas y en la busqueda de Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero la model card advierte de deriva en algunos prompts ajenos al personaje; un prompt que describa una coneja marron con flequillo rubio y camiseta de baloncesto puede recoger parte de la identidad del personaje.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; los prompts de ejemplo estan en ingles.
- Restricciones de licencia: los pesos son Apache 2.0, pero la model card remite a la seccion Sources and rights para los derechos del personaje Lola Bunny, propiedad intelectual de terceros; el uso comercial del personaje puede estar sujeto a restricciones adicionales no detalladas.
- El LoRA solo encaja con los pesos de la release d62-1211 del modelo base.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y requiere bajar la fuerza del adaptador.
- Las palabras clave de proporciones cambian menos a este personaje que a un personaje humano, porque ya tiene cabeza grande; `game proportions` la hace algo mas baja y ancha.
- Visto desde atras, la parte posterior de la cabeza se dibuja como una forma crema lisa.
- En retratos de cabeza y hombros no debe incluirse palabra clave de proporciones, ya que se entrenaron sin ella.
- La direccion y la pose varian segun la semilla, por lo que no hay control determinista completo.
- El codificador de texto por defecto esta restringido (gated); para evitar la descarga restringida hay que usar `--text-encoder prism-60m`, lo que anade una dependencia adicional.
- El repo aparece con tamano 0.0 GB y 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto muy reciente o poco adoptado; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lola-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lola
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
