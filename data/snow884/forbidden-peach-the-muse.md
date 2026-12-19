# snow884/forbidden-peach-the-muse

## Resumen

The Muse es un LoRA de personaje entrenado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2. El adaptador se ha entrenado a partir de material asociado a la plataforma Forbidden Peach y a la obra "From Beauty to Rot", con la palabra de activacion `fpchr1themuse`.

El repositorio contiene un unico adaptador LoRA con dos variantes de ruido (low-noise y high-noise) que corresponden a los dos expertos del modelo base Wan 2.2. El tamano del repo es de 0,6 GB, coherente con un LoRA de rango bajo sobre un modelo de video de 14B parametros. No se trata de un modelo de lenguaje: no genera texto, codigo ni razonamiento, sino que modula la generacion de video del modelo subyacente para reproducir la apariencia de un personaje concreto.

Su relevancia es acotada: es un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados y con licencia "other" heredada del modelo base. Resulta util unicamente para quien ya disponga de Wan2.2-T2V-A14B y quiera generar video del personaje referido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan2.2-T2V-A14B, modelo de difusion texto-a-video |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Wan2.2-T2V-A14B tiene 14B parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 0,6 GB; previsiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

The Muse es un LoRA de personaje, no una arquitectura propia. Se aplica sobre Wan-AI/Wan2.2-T2V-A14B, un modelo de difusion para generacion de video a partir de texto. El autor indica que el adaptador incluye dos ficheros correspondientes a los expertos de ruido de Wan 2.2: uno de bajo ruido (low-noise) y otro de alto ruido (high-noise), lo que refleja el esquema de dos expertos del modelo base.

No se dispone de informacion sobre el numero de imagenes o clips de entrenamiento, el numero de pasos, el rango del LoRA, la tasa de aprendizaje ni la composicion del dataset. La model card solo indica que el entrenamiento se hizo sobre material de Forbidden Peach para la obra "From Beauty to Rot", y que en el repositorio se incluyen un retrato y el video fuente. No consta que se haya aplicado RLHF, DPO ni ninguna tecnica de alineacion, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion de video texto-a-video condicionada al personaje "The Muse", heredando las capacidades del modelo base Wan2.2-T2V-A14B.
- Activacion mediante la palabra clave `fpchr1themuse` en el prompt.
- Dos variantes de ruido (low-noise y high-noise) para integrarse en el pipeline de muestreo de Wan 2.2.
- Consistencia de personaje entre generaciones, objetivo principal de un LoRA de personaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el prompt depende del codificador de texto del modelo base.
- No dispone de modo thinking, vision ni audio como capacidades propias del adaptador.

## Casos de uso

- Generacion de clips de personaje consistente: usar el LoRA con el prompt `fpchr1themuse` sobre Wan2.2-T2V-A14B para producir planos del personaje en distintas escenas manteniendo su apariencia.
- Prototipado de narrativa visual: generar secuencias de prueba para la obra "From Beauty to Rot" o proyectos derivados antes de producir material final.
- Creacion de storyboards animados: combinar el adaptador con prompts de escena para previsualizar planos de un guion.
- Contenido para redes o demos: producir clips cortos del personaje para presentaciones o portfolios, siempre que la licencia del modelo base lo permita.
- Investigacion sobre LoRA de personaje en video: usar el adaptador como referencia para estudiar el efecto de los expertos low-noise y high-noise en la consistencia de identidad.
- Fine-tuning iterativo: partir de este LoRA como base para entrenar variantes del personaje con nuevo material, reutilizando la palabra de activacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Wan2.2-T2V-A14B (14B parametros) y del pipeline de difusion de video, no del LoRA (0,6 GB).
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabe esperar requisitos de GPU de gama alta (A100, H100 o similares), pero no se confirma en la informacion.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible. El adaptador esta pensado para cargarse junto a Wan2.2-T2V-A14B en el pipeline de inferencia de Wan; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The Muse (snow884) | LoRA de personaje sobre Wan2.2-T2V-A14B | Adaptador (base 14B) | no aplica | no disponible | other | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | 14B | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| Otros LoRA de personaje sobre Wan 2.2 | LoRA de personaje | Adaptador | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un LoRA de personaje entrenado con material especifico, puede reproducir sesgos esteticos del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de texto; en video, riesgo de artefactos y de deriva de identidad del personaje fuera de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; el adaptador depende del codificador de texto del modelo base.
- Restricciones de licencia: la licencia es "other" y hereda las condiciones del modelo base Wan2.2-T2V-A14B. Es necesario revisar los terminos del modelo base antes de cualquier uso comercial.
- El adaptador esta ligado a una version concreta de Wan 2.2 y a sus dos expertos de ruido; usarlo con otras versiones o pipelines puede degradar el resultado.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- La palabra de activacion `fpchr1themuse` es obligatoria para activar el personaje; sin ella el LoRA puede introducir artefactos no deseados.
- El contenido de origen (Forbidden Peach, "From Beauty to Rot") puede tener restricciones adicionales de uso o de contenido; conviene verificarlas.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-muse
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/fb88e234-fdcd-4cbd-a04f-56d95a3c3bdb
- Obra "From Beauty to Rot": https://forbiddenpeach.adamland.net/browse/v/0f2f07f9-38dd-4221-996a-acb9a29722e6
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
