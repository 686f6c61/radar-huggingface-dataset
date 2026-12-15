# ThalisAI/solstice-scooby-doo-lora

## Resumen

Solstice Scooby-Doo LoRA es un adaptador de bajo rango (LoRA) de rango 16 con 2,41 millones de parámetros, desarrollado por ThalisAI (thalismind) para el modelo de generación de imágenes pixel art Solstice 62M. Su función es introducir seis identidades concretas de la franquicia Scooby-Doo (Shaggy Rogers, Velma Dinkley, Daphne Blake, Fred Jones, Scooby-Doo y la Mystery Machine) como disparadores textuales en prompts de generación de sprites de 32×32 píxeles.

El adaptador resuelve un problema acotado: el modelo base no conoce a estos personajes, y el LoRA permite que un nombre en el prompt produzca un sprite reconocible que conserva rostro, pelo y complexión mientras el resto del prompt controla vestuario, encuadre y vista. Se entrenó sobre 292 sprites sintéticos de 32×32 RGBA generados localmente con Krea 2 Turbo y un LoRA de pixel art del mismo autor, sin usar fotogramas de la serie ni imágenes de terceros.

Es relevante porque demuestra una técnica de personalización muy económica (2,41 M de parámetros, fichero safetensors en fp32) sobre un modelo pequeño de 62 M, con seis identidades compartiendo un único adaptador y con evaluación explícita del impacto sobre prompts no relacionados (un 6,1% de aumento de pérdida en 256 sprites de retención). La licencia de los pesos es Apache 2.0, aunque los personajes tienen derechos de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión/text-to-image Solstice 62M; rank 16, alpha 16, aplicado a todas las capas lineales de atención y MLP (`all`) |
| Parámetros totales | 2,41 M (solo el adaptador); el modelo base tiene 62 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto) |
| Tipos de cuantización | no disponible; el adaptador se distribuye en fp32 |
| Idiomas soportados | no disponible (los prompts de la model card están en inglés) |
| Licencia | Apache 2.0 para los pesos; los personajes están sujetos a derechos de terceros |
| Formato de pesos | safetensors (`scooby-doo.safetensors`, fp32) |
| Versión | d62-1211 (2026-12-14) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211, Regular; compatible también con las variantes Turbo) |
| Pipeline | text-to-image |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 insertado en todas las capas lineales de atención y MLP del modelo base Solstice 62M. No modifica la arquitectura del modelo subyacente: se carga como adaptador y solo encaja con los pesos de la release d62-1211. El fichero resultante tiene 2,41 M de parámetros en fp32, el mismo formato que los LoRA propios de la release.

Los datos de entrenamiento son 292 sprites de 32×32 RGBA (de 304 generados; 12 retenidos para validación, dos por nombre) producidos localmente con Krea 2 Turbo text-to-image y el LoRA de pixel art del autor, a partir únicamente de prompts de texto. La distribución es de 64 sprites por cada uno de los cuatro personajes humanos (cuatro vestuarios, ocho direcciones, cuerpo completo y retrato), 32 para Scooby-Doo y 16 para la furgoneta. Cada caption empieza por el nombre y describe vestuario o pose visible, encuadre y dirección; no hay disparador global. Los sprites se revisaron a ojo contra sus captions y se corrigieron dos captions de la furgoneta para ajustarlos a la vista dibujada. No se emplearon fotogramas de la serie, imágenes en línea, imágenes privadas ni LoRA de personajes de terceros.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles con seis disparadores de identidad: `Shaggy Rogers`, `Velma Dinkley`, `Daphne Blake`, `Fred Jones`, `Scooby-Doo` y `the Mystery Machine`.
- Control de vestuario mediante prompt: funciona con prendas no vistas en entrenamiento (esmoquin negro en Shaggy, impermeable verde en Velma, vestido de noche rojo en Daphne, traje gris en Fred, capa roja en Scooby-Doo).
- Control de encuadre y vista: los cuatro personajes cubren vistas frontal, tres cuartos, lateral y trasera, en cuerpo completo y retrato de cabeza y hombros; Scooby-Doo cubre de pie, corriendo, sentado y primeros planos de cabeza; la furgoneta cubre aparcada y en marcha desde ocho direcciones.
- Seguimiento de acciones limitado en los personajes humanos: se entrenaron solo de pie y en retrato, por lo que acciones como comer no se generan correctamente. Scooby-Doo sí sigue instrucciones de correr y sentarse.
- Fuerza del adaptador ajustable: a 1,0 se obtiene el resultado mostrado; a 0,5 el personaje ya es reconocible pero menos limpio. En las variantes Turbo el efecto puede ser más fuerte y conviene bajar la fuerza.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni multilingüismo.

## Casos de uso

- Generación de sprites para videojuegos retro: el LoRA produce sprites de 32×32 de los seis personajes con vistas direccionales coherentes (frontal, tres cuartos, lateral y trasera), lo que permite montar hojas de sprites para prototipos de juegos de aventura o RPG sin trabajo de pixel art manual.
- Prototipado rápido de personajes con vestuario alternativo: al funcionar con prendas no incluidas en el entrenamiento, sirve para explorar variantes de vestuario (esmoquin, impermeable, vestido de noche) manteniendo el rostro y el pelo del personaje, útil en fases de diseño conceptual.
- Creación de retratos para diálogos o interfaces: los personajes humanos cubren retratos de cabeza y hombros en varias vistas, adecuados para avatares de diálogo en juegos narrativos o fichas de personaje.
- Generación de elementos de escena: la Mystery Machine se genera aparcada o en marcha desde ocho direcciones, lo que permite poblar escenas con el vehículo en distintas orientaciones.
- Integración en flujos ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, de modo que puede encadenarse en pipelines de generación por lotes con seeds fijas para producir conjuntos de sprites reproducibles.
- Evaluación y docencia sobre personalización de modelos: el caso ilustra cómo un adaptador de 2,41 M de parámetros introduce seis identidades en un modelo de 62 M, con métricas publicadas de deriva (6,1% de aumento de pérdida en prompts sin disparador), útil como ejemplo práctico de LoRA y de evaluación de olvido catastrófico.
- Generación de assets bajo demanda en memoria reducida: con el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`) el flujo completo se ejecuta en 1,0 a 1,4 GB de memoria de GPU, lo que permite generar sprites en equipos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta una métrica propia de evaluación: sobre 256 sprites ordinarios de retención sin ninguno de los seis nombres, el LoRA incrementa la pérdida del modelo base en un 6,1%, frente al 4,5% de su LoRA de dos nombres. También se documenta cualitativamente que los seis nombres permanecen distintos con seeds fijas (0 y 1) y que los prompts sin nombre no se convierten en los personajes (un gran danés marrón o una mujer pelirroja de vestido morado siguen siendo genéricos).

## Requisitos de hardware

- VRAM estimada: el flujo completo con el codificador de texto alternativo Solstice Prism 60M requiere entre 1,0 y 1,4 GB de memoria de GPU. El codificador de texto por defecto está restringido (gated) y no se detalla su huella.
- GPU recomendadas: no se especifican modelos concretos; por la huella de memoria, cualquier GPU consumer con al menos 1,5-2 GB de VRAM libre debería ser suficiente.
- Cabe en GPU consumer: sí, con el codificador alternativo; el modelo base tiene 62 M de parámetros y el adaptador 2,41 M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; integración en ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scooby-Doo LoRA (este) | LoRA sobre text-to-image pixel art | 2,41 M (adaptador); base 62 M | no aplica | Apache 2.0 (pesos); personajes con derechos de terceros | Hugging Face, 0 descargas, 0 likes |
| LoRA de dos nombres de ThalisAI | LoRA sobre el mismo base | no disponible | no aplica | no disponible | mencionado en la model card; deriva del 4,5% en prompts sin disparador |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art sobre Krea 2 Turbo | no disponible | no aplica | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs); usado para generar los datos de entrenamiento |
| Modelos de personalización de personajes con derechos (p. ej. LoRA de terceros) | LoRA sobre modelos de difusión | no disponible | no aplica | no disponible | no disponible; el autor indica explícitamente que no se usaron |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Deriva en prompts no relacionados: el adaptador eleva la pérdida del modelo base un 6,1% en 256 sprites de retención sin disparador, más que el LoRA de dos nombres del autor (4,5%). Conviene descargar el LoRA cuando se quiera el sprite exacto del modelo base.
- Acciones débiles en personajes humanos: se entrenaron solo de pie y en retrato; prompts de acción como comer producen el personaje sin la acción. Solo Scooby-Doo sigue instrucciones de correr y sentarse.
- Variabilidad por seed: la dirección y el encuadre se siguen la mayoría de las veces, no siempre.
- Compatibilidad estricta: el LoRA solo encaja con los pesos de la release d62-1211; en las variantes Turbo el efecto puede sobrepasar y hay que reducir la fuerza.
- Derechos de terceros: aunque los pesos se publican bajo Apache 2.0, los personajes de Scooby-Doo están sujetos a derechos de propiedad intelectual; el uso comercial de las imágenes generadas debe evaluarse con cuidado.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos ni tasas de alucinación; al tratarse de un modelo de generación de imágenes, el riesgo relevante es la generación de sprites inconsistentes o no fieles al personaje según seed y prompt.
- Idiomas: la model card solo documenta prompts en inglés; no hay información sobre otros idiomas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-scooby-doo-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2 Turbo (generación de datos): https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
