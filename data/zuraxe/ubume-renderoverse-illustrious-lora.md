# zuraxe/ubume-renderoverse-illustrious-lora

## Resumen

Ubume - Ninja scroll es un adaptador LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre la base AnyIllustrious XL v0.1.1 (variante de Illustrious XL, familia SDXL epsilon). Lo desarrolla NSFWstudio y se distribuye originalmente a traves de la plataforma Renderoverse; el repositorio de Hugging Face es un espejo que preserva los pesos de la version 1.0.0 sin modificar el archivo. No es un checkpoint autonomo: requiere un modelo base SDXL compatible para funcionar.

El modelo resuelve un problema acotado y muy especifico: reproducir de forma consistente un personaje concreto (Ubume) en generacion text-to-image, incluyendo su vestuario, mediante dos disparadores textuales. Es relevante para quien necesite integrar ese personaje en pipelines de generacion de imagenes con ComfyUI u otras herramientas compatibles con LoRA de SDXL, y para quien quiera estudiar el formato de publicacion de adaptadores de personaje de la escena Illustrious.

El tamano del repositorio es de 0,2 GB y el archivo de pesos pesa 185.719.696 bytes, coherente con un LoRA de rango bajo sobre SDXL. La informacion publicada no incluye detalles de entrenamiento, numero de pasos, dataset ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL epsilon; base de referencia AnyIllustrious XL v0.1.1 |
| Parametros totales | no disponible (adaptador; el archivo pesa 185.719.696 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion text-to-image) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (precision nativa del adaptador) |
| Idiomas soportados | no disponible (los prompts de SDXL/Illustrious funcionan mejor en ingles en la practica, pero no se declara) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion (y potencialmente en otras capas) de un UNet SDXL. Los metadatos embebidos en el archivo identifican la base como AnyIllustrious XL v0.1.1 / SDXL epsilon, lo que implica que el adaptador fue entrenado contra esa variante concreta y que su comportamiento puede degradarse con otras bases SDXL. El disparador de personaje es `ubume_renderoverse` y el de vestuario es `Ubumeoutfit`.

No se ha publicado informacion sobre el dataset de entrenamiento (numero de imagenes, resoluciones, composicion), la configuracion del entrenamiento (learning rate, pasos, rango del LoRA, alpha), ni sobre tecnicas de regularizacion o captioning. La model card indica que los metadatos internos describen imagenes de entrenamiento con y sin ropa, motivo por el que el repositorio esta marcado como no apto para todas las audiencias. No hay innovaciones tecnicas declaradas mas alla del propio formato LoRA.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto (Ubume) mediante el disparador `ubume_renderoverse`.
- Control de vestuario asociado al personaje mediante el disparador `Ubumeoutfit`.
- Compatibilidad con checkpoints SDXL, con enfasis en la familia Illustrious XL y en concreto AnyIllustrious XL v0.1.1.
- Integracion en ComfyUI mediante el nodo Load LoRA, colocando el archivo en `ComfyUI/models/loras`.
- Ajuste de intensidad (strength) del adaptador para modular la fidelidad al personaje frente a la libertad creativa del prompt.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente un adaptador de generacion de imagen.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Ilustracion de personaje consistente en series: usar el LoRA con strength moderado (tipicamente 0,6-0,9) para mantener el rostro y el diseno de Ubume estable a lo largo de varias imagenes de una misma narrativa visual.
- Generacion de variantes de vestuario: combinar `ubume_renderoverse` con `Ubumeoutfit` y prompts descriptivos para producir versiones alternativas del atuendo sin perder la identidad del personaje.
- Prototipado rapido en ComfyUI: cargar el adaptador en un grafo existente de SDXL para evaluar si el personaje encaja en un proyecto antes de invertir en un entrenamiento propio.
- Creacion de material promocional o fan art: al estar bajo licencia MIT, se puede redistribuir el adaptador manteniendo la atribucion a NSFWstudio y las notas de licencia, lo que facilita su inclusion en packs o repositorios derivados.
- Investigacion sobre LoRA de personaje: sirve como caso de estudio de un adaptador de ~185 MB con metadatos embebidos que declaran la base de entrenamiento, util para analizar practicas de publicacion en la escena Illustrious.
- Pruebas de compatibilidad entre checkpoints: evaluar como se comporta un LoRA entrenado sobre AnyIllustrious XL v0.1.1 al aplicarse sobre otras bases SDXL, midiendo deriva de estilo y fidelidad del personaje.
- Contenido para audiencias adultas: el repositorio esta marcado como not-for-all-audiences y los metadatos indican imagenes de entrenamiento sin ropa, por lo que su uso previsto incluye ese tipo de contenido, siempre sujeto a la legalidad aplicable y a las condiciones de la plataforma de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este espejo no incluye evaluacion de calidad de imagen ni metricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: la del checkpoint base SDXL, no la del adaptador. Un SDXL en fp16 requiere aproximadamente 8-10 GB de VRAM para generar a 1024x1024; el LoRA anade una sobrecarga marginal (del orden de centenares de MB en funcion de la implementacion).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100 para lotes grandes o despliegue multiusuario.
- Cabe en GPU de consumo: si, siempre que el checkpoint base SDXL quepa; con cuantizacion del base (por ejemplo, fp8 o GGUF en ComfyUI) puede ejecutarse en GPUs de 6-8 GB con resoluciones reducidas.
- Opciones de despliegue: ComfyUI (Load LoRA), Automatic1111/Forge, Diffusers con `load_lora_weights`, y otros runners compatibles con LoRA de SDXL.
- Latencia y throughput: no disponibles. Dependen enteramente del checkpoint base, la GPU y los parametros de muestreo (pasos, sampler, resolucion).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano del archivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ubume - Ninja scroll (este) | LoRA de personaje | AnyIllustrious XL v0.1.1 / SDXL | 185.719.696 bytes | MIT | Hugging Face (espejo) y Renderoverse |
| LoRA de personaje SDXL generico | LoRA de personaje | SDXL o Illustrious | variable (tipicamente 50-200 MB) | variable | Civitai, Hugging Face |
| Checkpoint Illustrious XL | Checkpoint completo | SDXL | varios GB | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre este adaptador y otras alternativas, por lo que la comparativa se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin un checkpoint SDXL compatible no genera nada.
- Entrenado sobre AnyIllustrious XL v0.1.1; su uso con otras bases SDXL puede producir deriva de estilo, perdida de fidelidad del personaje o artefactos.
- No se han publicado evaluaciones de calidad, por lo que la fidelidad al personaje y la robustez ante prompts diversos no estan verificadas de forma independiente.
- Riesgo de sobreajuste al dataset de entrenamiento: con strengths altos puede rigidizar la composicion o degradar la calidad de la imagen.
- Contenido no apto para todas las audiencias: los metadatos describen imagenes de entrenamiento con y sin ropa. Debe desplegarse con filtros y controles de acceso adecuados.
- La licencia MIT cubre el adaptador, pero no otorga derechos sobre personajes, nombres o marcas de terceros; el autor declara que no es un lanzamiento oficial de los titulares de derechos.
- Al redistribuir, deben conservarse la atribucion a NSFWstudio y los avisos de licencia aplicables.
- No hay informacion sobre sesgos, composicion del dataset ni idiomas de los prompts de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de generar atributos del personaje incorrectos o inconsistentes entre generaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuraxe/ubume-renderoverse-illustrious-lora
- Listado original en Renderoverse: https://renderoverse.com/model/ubume-ninja-scroll
- Plataforma Renderoverse: https://renderoverse.com/
