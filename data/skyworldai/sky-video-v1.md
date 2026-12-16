# SkyWorldAI/Sky-Video-v1

## Resumen

Sky-Video-v1 es un LoRA de generacion de video texto-a-video publicado por SkyWorldAI sobre el modelo base Wan-AI/Wan2.2-TI2V-5B. Su proposito es aplicar un estilo visual concreto, activado mediante el trigger `skyvid style` (nubes luminosas, cielo nocturno estrellado en tonos azul marino y escenas suenadas de estetica cute), sobre las capacidades del modelo base Wan 2.2 TI2V-5B.

El repositorio tiene un tamano de 0,6 GB, coherente con un adaptador LoRA mas los ficheros auxiliares de audio, y se distribuye bajo licencia Apache 2.0. En el momento de la consulta el autor indica que el entrenamiento sigue en curso y que el fichero del modelo y las muestras se publicaran mas adelante, por lo que el modelo no esta listo para uso en produccion.

La relevancia actual es limitada: se trata de un adaptador de nicho estilistico, sin descargas ni likes, sin benchmarks publicados y con la model card en estado de borrador. Resulta util unicamente como referencia de un pipeline LoRA sobre Wan 2.2 y por el modulo de audio MMAudio incluido, que anade sonido a clips generados silenciosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusion texto-a-video Wan-AI/Wan2.2-TI2V-5B (arquitectura exacta del adaptador: no disponible) |
| Parametros totales | no disponible (el modelo base Wan2.2-TI2V-5B declara 5B en su nombre, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; duracion de clip no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt del trigger esta en ingles) |
| Licencia | Apache 2.0 para el LoRA; el modulo de audio MMAudio incluido es CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | no disponible (repo de 0,6 GB; el fichero del modelo aun no se ha publicado) |

## Arquitectura y entrenamiento

Sky-Video-v1 es un adaptador LoRA entrenado sobre Wan-AI/Wan2.2-TI2V-5B, un modelo de difusion texto-a-video (y texto+imagen-a-video) de la familia Wan 2.2. El adaptador no modifica la arquitectura del modelo base: se limita a inyectar pesos de bajo rango que sesgan la generacion hacia el estilo Sky, activado con el trigger `skyvid style`. La model card no detalla el rango del LoRA, las capas objetivo, el numero de pasos de entrenamiento, el dataset ni el numero de tokens o clips utilizados.

El autor declara explicitamente que el entrenamiento esta en curso y que el fichero del modelo y las muestras se publicaran mas adelante. No se documenta ningun tipo de ajuste por preferencias (RLHF/DPO), ni innovaciones tecnicas propias del adaptador. El unico componente adicional descrito es el modulo de audio `audio/mmaudio_small_44k.pth`, procedente de hkchengrex/MMAudio, que se usa en ComfyUI mediante los nodos MMAudio para anadir sonido a los clips, ya que Wan genera video silencioso.

## Capacidades

- Generacion de video texto-a-video con el estilo Sky (nubes luminosas, cielo nocturno azul marino, escenas suenadas) mediante el trigger `skyvid style`.
- Generacion de clips cortos de caracter onirico, segun el propio autor el punto fuerte del modelo.
- Herencia de las capacidades del modelo base Wan2.2-TI2V-5B (texto-a-video y, por el sufijo TI2V, tambien imagen-a-video), aunque la model card no las detalla.
- Generacion de video silencioso; la incorporacion de audio requiere el modulo MMAudio incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de generacion de video).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el trigger y la documentacion estan en ingles.
- Capacidades especiales: ninguna adicional documentada (sin modo thinking, vision de entrada ni audio nativo en el adaptador).

## Casos de uso

- Creacion de clips de fantasia y escenas oniricas para contenido editorial o redes sociales: el trigger `skyvid style` produce de forma consistente nubes luminosas y cielos estrellados, util para piezas de ambientacion breve.
- Fondos animados para menus, pantallas de carga o transiciones en aplicaciones: los clips cortos de estetica suenada encajan como loops o transiciones, siempre que el modelo se encuentre ya publicado.
- Prototipado de pipelines LoRA sobre Wan 2.2: el repositorio sirve como ejemplo de adaptador estilistico y de integracion con ComfyUI para equipos que quieran replicar el flujo de entrenamiento.
- Generacion de video con audio en ComfyUI: combinando el LoRA con los nodos MMAudio y el fichero `mmaudio_small_44k.pth` se obtienen clips con sonido a partir de video silencioso.
- Pruebas de investigacion sobre control estilistico en difusion de video: permite estudiar como un LoRA de bajo rango sesga la estetica de un modelo base de 5B sin reentrenarlo.
- Demostraciones y material de marketing de bajo coste: el autor lo orienta a clips cortos y suenados, adecuados para piezas promocionales breves, no para video de alta fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas cuantitativas (FVD, CLIP score, VBench ni similares) ni comparaciones numericas con otros modelos; la unica valoracion cualitativa de la model card es que el modelo no alcanza el nivel de Veo ni de modelos frontera y que rinde mejor en clips cortos y suenados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El LoRA ocupa 0,6 GB en disco, pero la inferencia requiere cargar el modelo base Wan2.2-TI2V-5B, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible; por el tamano del modelo base (5B) se intuye la necesidad de GPU con VRAM alta, pero no hay datos confirmados en la ficha.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos MMAudio para el audio; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion de video y no se documentan alternativas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sky-Video-v1 (LoRA sobre Wan2.2-TI2V-5B) | no disponible (base 5B) | no disponible | sin benchmarks; autor lo situa por debajo de Veo | Apache 2.0 (audio CC-BY-NC-4.0) | pesos aun no publicados |
| Wan-AI/Wan2.2-TI2V-5B (modelo base) | 5B (segun nombre) | no disponible | no disponible en esta ficha | no disponible en esta ficha | disponible en Hugging Face |
| Veo (referencia citada por el autor) | no disponible | no disponible | nivel frontera segun el autor | propietaria | no disponible en esta ficha |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas; el unico comparable directo identificable es el modelo base Wan2.2-TI2V-5B.

## Limitaciones y advertencias

- Estado inacabado: la model card indica que el entrenamiento sigue en curso y que el fichero del modelo y las muestras se publicaran mas adelante; no debe usarse en produccion.
- Calidad limitada: el propio autor reconoce que el modelo no esta al nivel de Veo ni de modelos frontera y que solo rinde bien en clips cortos y suenados.
- Sin datos de sesgo, alucinacion ni cobertura idiomatica; la informacion disponible no permite evaluarlos.
- Audio no comercial: el modulo MMAudio incluido (`audio/mmaudio_small_44k.pth`, de hkchengrex/MMAudio) se distribuye bajo CC-BY-NC-4.0, por lo que su uso comercial esta restringido aunque el LoRA sea Apache 2.0.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma y hereda las limitaciones, la licencia y los requisitos de Wan2.2-TI2V-5B.
- Sin descargas ni likes y sin resultados de benchmarks publicados; no hay evidencia externa de calidad.
- El trigger `skyvid style` esta en ingles y no se documenta soporte multilingue de prompts.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Video-v1
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modulo de audio MMAudio (origen citado): https://github.com/hkchengrex/MMAudio
