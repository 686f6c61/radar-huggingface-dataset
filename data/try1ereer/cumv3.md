# try1ereer/CumV3

## Resumen

CumV3 es un adaptador LoRA para generación de vídeo e imagen (pipeline declarado como text-to-image en Hugging Face) entrenado sobre el modelo base Wan2.2-I2V (image-to-video) de 14B parámetros, concretamente sobre la versión NSFW general de lopi999 y sobre los submodelos de bajo y alto ruido. Lo desarrolla el usuario try1ereer y se distribuye con licencia Apache 2.0. El adaptador está diseñado para generar contenido explícito de tipo facial, activado mediante una frase de disparo concreta. El repositorio ocupa 1,2 GB, lo que es coherente con un LoRA de rango bajo sobre un modelo de 14B.

El modelo no es un modelo fundacional autónomo: es un adaptador que requiere descargar y ejecutar el modelo base Wan2.2-I2V de 14B en un pipeline de difusión compatible con diffusers. La model card menciona además una versión experimental para LTX 2.3, entrenada sin audio, que el propio autor reconoce que funciona peor con fluidos que Wan.

Por su naturaleza (contenido sexual explícito, cero descargas y cero likes en el momento de la consulta, creado el 5 de diciembre de 2026), se trata de un artefacto de nicho, sin benchmarks publicados ni documentación técnica más allá de la model card. Su relevancia es limitada fuera del ámbito concreto para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Wan2.2-I2V 14B (submodelos high-noise y low-noise) |
| Parametros totales | no disponible (el LoRA se aplica sobre un base de 14B; el numero de parametros del adaptador no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion; la longitud viene determinada por el pipeline del modelo base) |
| Tipos de cuantizacion | no disponible (depende del modelo base; el repo solo contiene los pesos del LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de LoRA en diffusers; tamano del repo 1,2 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de difusion entrenado sobre Wan2.2-I2V 14B, en sus variantes de bajo y alto ruido, partiendo del modelo base NSFW de lopi999. No se especifican en la model card el rango del LoRA, el learning rate, el número de pasos ni el tamaño del dataset; solo se indica que se entrenó con un dataset propio del autor y que existe una variante experimental reentrenada sobre LTX 2.3 sin audio. La activación se realiza mediante la frase de disparo `cum shoots out of his penis and lands on her face`.

La innovación técnica es mínima: se trata de un ajuste fino paramétricamente eficiente (PEFT) sobre un modelo de difusión vídeo/imagen, sin cambios arquitectónicos. El autor señala que LTX 2.3 "no entiende los fluidos tan bien como Wan", lo que sugiere que el LoRA depende fuertemente de las características del base Wan2.2 y no es portable de forma trivial a otros backbones.

## Capacidades

- Generación de vídeo/imagen condicionada por texto con la frase de disparo indicada.
- Funciona con o sin un hombre presente en la imagen inicial (según la model card, al ser I2V).
- Compatible con pipelines diffusers que carguen el base Wan2.2-I2V 14B y sus submodelos high/low noise.
- Variante experimental para LTX 2.3 (sin audio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imágenes/vídeo, no un LLM.
- Capacidades multilingües: no disponibles; el prompt de disparo está en inglés.
- No dispone de modo thinking, visión ni audio (la variante LTX se entrenó explícitamente sin audio).

## Casos de uso

- Generación de vídeo corto explícito para el nicho concreto del adaptador: se cargaría el base Wan2.2-I2V 14B en diffusers, se aplicaría el LoRA y se usaría la frase de disparo junto con una imagen inicial; es el uso previsto por el autor.
- Investigación sobre PEFT en modelos de difusión de vídeo: el adaptador sirve como ejemplo de cómo un LoRA de 1,2 GB modifica el comportamiento de un base de 14B en un dominio muy específico.
- Pruebas comparativas Wan2.2 vs LTX 2.3: la existencia de ambas variantes permite evaluar la fidelidad de fluidos entre backbones, tal como sugiere el autor.
- Prototipado de pipelines I2V con submodelos high/low noise: útil para validar la integración de LoRAs en flujos de dos etapas de ruido.
- Estudio de sesgos y seguridad en modelos NSFW: el artefacto puede emplearse para auditar cómo los LoRAs específicos amplifican sesgos y contenido explícito.
- Docencia sobre riesgos de modelos abiertos: caso práctico de por qué la licencia Apache 2.0 no implica ausencia de riesgos de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA aislado; el base Wan2.2-I2V 14B requiere, en la práctica, GPUs de gama alta (típicamente 24 GB o más en cuantizaciones agresivas, y 40-80 GB en precisión completa), aunque el dato exacto no se documenta en la información proporcionada.
- GPU recomendadas: no disponible en la información; por el tamaño del base (14B) se sitúa en el rango de A100/H100 o RTX 4090 para cuantizaciones, sin confirmación del autor.
- ¿Cabe en GPU consumer? No disponible; depende del base y de la cuantización, no del LoRA.
- Opciones de despliegue: diffusers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CumV3 (este) | LoRA sobre base 14B | no aplica | sin benchmarks | Apache 2.0 | Hugging Face, 0 descargas |
| lopi999/Wan2.2-I2V_General-NSFW-LoRA (base) | LoRA sobre Wan2.2-I2V 14B | no aplica | sin benchmarks publicados en la informacion | no disponible en la informacion | Hugging Face |
| Wan2.2-I2V 14B (modelo fundacional) | 14B | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face / repos oficiales |

No se dispone de datos de benchmarks ni de métricas comparativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido sexual explícito: el adaptador está entrenado para generar material NSFW; no es apto para uso general ni para entornos sin control de edad.
- Sesgos: al ser un LoRA de nicho entrenado con un dataset privado no documentado, se desconocen los sesgos de género, cuerpo o etnia introducidos.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incoherente, artefactos y resultados no fieles al prompt.
- Dependencia del base: requiere el modelo Wan2.2-I2V 14B y la versión NSFW de lopi999; no funciona de forma autónoma.
- Licencia Apache 2.0 declarada, pero el uso comercial de contenido NSFW puede infringir normativas locales y las políticas de las plataformas de distribución; verificar la licencia del modelo base antes de cualquier uso comercial.
- Sin documentación técnica: no se publican hiperparámetros de entrenamiento, tamaño del dataset ni evaluación, lo que dificulta la reproducibilidad.
- Cero tracción (0 descargas, 0 likes) y fecha de creación futura en los metadatos, lo que aconseja tratar el artefacto con cautela.
- Idiomas no especificados; el prompt de disparo está en inglés y no se garantiza soporte multilingüe.
- La variante LTX 2.3 es experimental y, según el autor, inferior en fidelidad de fluidos.

## Enlaces

- Hugging Face: https://huggingface.co/try1ereer/CumV3
- Modelo base: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
