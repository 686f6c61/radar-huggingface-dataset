# ThalisAI/solstice-ahri-lora

## Resumen

Solstice Ahri LoRA es un adaptador LoRA de generación de texto a imagen entrenado por ThalisAI sobre el modelo base Solstice 62M Pixel Art (un modelo de difusión de 62 millones de parámetros, presumiblemente entrenado desde cero o ajustado para sprites en pixel art). El adaptador introduce un personaje concreto, Ahri (personaje de League of Legends), en un formato estrictamente pixel art de 32×32 píxeles, con seis conjuntos de ropa diferentes y capacidad de generar tanto sprites de cuerpo completo como retratos.

El modelo resuelve un problema acotado y útil: la generación consistente y repetible de un personaje concreto en un estilo pixel art de baja resolución, algo que los modelos genéricos de difusión no hacen bien sin un ajuste específico. La versión publicada (v2, "d62-1224") se entrenó con datos sintéticos generados por el modelo base, con un esquema de preservación previa del 50 % para no alterar el comportamiento general del modelo base, y se publica en dos formatos de pesos: fp32 y bf16.

Es relevante ahora porque ejemplifica el patrón de adaptadores LoRA muy pequeños (rank 6 tras la reducción final) sobre modelos de difusión de tamaño reducido (62 M de parámetros), un enfoque que permite entrenar y desplegar adaptadores de personaje en hardware de consumo y con datasets íntegramente sintéticos, evitando problemas de derechos sobre imágenes de origen. Licencia Apache-2.0 para los pesos del adaptador, con advertencia explícita sobre los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión text-to-image (base: ThalisAI/solstice-62m-pixel-art); el adaptador se entrenó en capas de atención y MLP, rank 16 con alpha 16, reducido a rank 6 en la versión final |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62 M de parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplicable a un modelo de difusión; el tamaño de salida son sprites de 32×32 píxeles) |
| Tipos de cuantizacion | fp32 y bf16 (los pesos publicados del adaptador); cuantizaciones adicionales del base no disponibles |
| Idiomas soportados | No disponible (los prompts del ejemplo están en inglés) |
| Licencia | Apache 2.0 para los pesos del adaptador (no cubre derechos sobre el personaje Ahri) |
| Formato de pesos | safetensors (`ahri.safetensors` en fp32 y `ahri.bf16.safetensors` en bf16, aproximadamente la mitad de tamaño) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base Solstice 62M Pixel Art, un modelo de difusión text-to-image de 62 millones de parámetros orientado a pixel art. Durante el entrenamiento se aplicaron adaptadores rank 16 con alpha 16 en las capas de atención y MLP, con un 50 % de preservación previa (imágenes de sprites ordinarios generadas por el modelo base sin el nombre del personaje). Optimizador AdamW a 2e-4 con 100 pasos de calentamiento seguidos de tasa constante, batch de 16 y aumento de datos por espejo horizontal. Posteriormente, el adaptador se redujo a rank 6 mediante el comando `reduce` del "release trainer", verificando con hojas de comparación de semillas fijas que la coincidencia visual se mantenía.

El entrenamiento se realizó sobre sprites sintéticos generados con "Krea 2" (un generador externo), reservando aproximadamente un octavo para validación. La versión 1.0 (etiqueta interna d62-1224) completó 5.000 de 5.000 pasos, con reducción de pérdida de validación de 0,2109 a 0,1135 (mínimo de 0,1127 en el paso 4.250). Sobre sprites ordinarios de retención generados por el base, la pérdida cambió solo un +0,3 % respecto al base, lo que el autor cuantifica como "muy buena preservación" (umbral de referencia: menos del 1 %), aunque advierte explícitamente que esta métrica mide deriva y no parecido del personaje. Existe también una versión beta (d62-1211) entrenada con 2.000/2.000 pasos.

Una innovación destacable es doble: (1) entrenamiento totalmente sintético sin imágenes de origen con derechos, y (2) reducción del rank del LoRA de 16 a 6 sin pérdida apreciable, lo que da un adaptador minúsculo y fácil de distribuir (tamaño del repositorio reportado: 0,0 GB).

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles y retratos del personaje Ahri.
- Soporte de seis conjuntos de ropa (wrap dress rojo y blanco con ribete dorado; chaqueta de escenario K/DA negra y dorada; kimono Spirit Blossom rosa con obi rojo; chaqueta arcade turquesa con auriculares rosas; bikini rojo y blanco; halter de encaje negro con falda negra).
- Control de proporciones mediante etiquetas de prompt: `game proportions` (cabeza más grande, cuerpo más corto), `film proportions` (figura más alta) y sin etiqueta para retratos.
- Control de vista y encuadre: cuerpo completo, retrato cabeza y hombros, vista frontal, tres cuartos, vista trasera.
- Compatibilidad con dos modos del modelo base: Regular y Turbo, con intensidad de LoRA recomendada de 1,0 y la palabra `Ahri` al inicio del prompt.
- Preservación de capacidades generales del modelo base: con prompts no relacionados con el personaje, los cambios son mínimos (según las comparativas del autor; por ejemplo, una manzana o un músico apenas cambian).
- No soporta: tool calling, agentes, razonamiento multi-paso, capacidades multimodales de entrada, generación de vídeo o audio, ni control de idioma del prompt (no disponible).

## Casos de uso

- Generación de hojas de sprites consistentes para videojuegos 2D: el adaptador produce el mismo personaje en seis atuendos y cuatro vistas (frontal, trasera, retrato y juego), con semillas fijas y prompts estandarizados, lo que permite construir directamente atlas de sprites para motores 2D.
- Prototipado rápido de personajes en game jams: un LoRA de tamaño mínimo (repo reportado de 0,0 GB) se puede cargar sobre el base en una GPU de gama media o incluso de consumo, acortando el ciclo de iteración de arte.
- Generación de retratos para diálogos y fichas de personaje: la etiqueta de retrato cabeza y hombros con vista tres cuartos produce iconos de retrato para interfaces de usuario, con un formato fijo de 32×32 píxeles.
- Variaciones de vestuario para un mismo personaje: los seis conjuntos documentados en la tabla de outfits permiten generar colecciones coherentes sin reentrenar y con prompts reproducibles, algo útil para catálogos de cosméticos o pruebas de diseño de vestuario.
- Investigación en adaptadores LoRA de bajo rango: el trabajo documenta un pipeline completo (entrenamiento rank 16, reducción a rank 6, validación con pérdida de retención y hojas de comparación por semilla) que sirve como caso de estudio reproducible para investigar la relación entre rank y preservación del modelo base.
- Pruebas de preservación previa en modelos de difusión pequeños: la métrica de deriva del +0,3 % sobre sprites retenidos ofrece un método cuantitativo para auditar cómo los adaptadores de personaje afectan a prompts no relacionados (un problema típico de contaminación de LoRA).
- Docencia y demostraciones con datasets sintéticos: al no incluir imágenes de origen con derechos, el adaptador es un ejemplo limpio de entrenamiento totalmente sintético para explicar la propiedad de datos en generación de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Únicos datos cuantitativos publicados en la model card (no son benchmarks estándar, sino métricas de entrenamiento y retención):

| Metrica | Valor |
|---|---|
| Pérdida de validación (inicio → final) | 0,2109 → 0,1135 |
| Pérdida de validación mínima | 0,1127 (paso 4.250) |
| Cambio de pérdida en sprites retenidos del base (sin el nombre) | +0,3 % (umbral del autor: <1 %) |
| Pasos completados (v1.0, d62-1224) | 5.000 / 5.000 |
| Rank del adaptador (entrenamiento → publicación) | 16 → 6 |

## Requisitos de hardware

- Base de 62 M de parámetros, por lo que la VRAM de inferencia es muy reducida comparada con modelos de difusión de miles de millones de parámetros; no se publican cifras exactas de VRAM (no disponible).
- Debe caber en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) con margen sobrado, dado el tamaño del base; el adaptador en bf16 ocupa aproximadamente la mitad que el fichero fp32, aunque el tamaño exacto de los ficheros no se detalla en la informacion proporcionada.
- GPU recomendadas por modelo: no hay datos específicos del autor; cualquier GPU con soporte bf16 y al menos unos pocos GB de VRAM debería ser suficiente para el base (sin cifra confirmada).
- Opciones de despliegue documentadas: nodo LoRA de Pixel Art Nodes para ComfyUI y el script `generate.py` del repositorio del modelo base (`python generate.py pytorch/d62-1224/teacher.safetensors --lora path/to/ahri.safetensors --prompt ... --seed 0 --output ahri.png`).
- Latencia y throughput: no disponibles.
- Compatibilidad: el LoRA funciona tanto con el modo Regular (normal) como con Turbo del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ahri LoRA (v2, d62-1224) | LoRA de personaje sobre difusión text-to-image | Base 62 M; adaptador rank 6 | Sprites 32×32 por píxeles, retratos, 6 atuendos | Apache 2.0 (pesos del adaptador) | Hugging Face, repo de 0,0 GB |
| Solstice Ahri LoRA beta (d62-1211) | Versión beta del mismo adaptador | Misma base 62 M | Igual que la v1.0; entrenamiento de 2.000 pasos | Apache 2.0 | Hugging Face, carpeta `d62-1211/` |
| Solstice 62M Pixel Art (base) | Difusión text-to-image para pixel art | 62 M | Sprites pixel art (el base al que se aplica el LoRA) | No disponible en la informacion proporcionada | Hugging Face, ThalisAI/solstice-62m-pixel-art |
| Krea 2 Pixel Art LoRAs | Adaptadores de estilo pixel art de Krea 2 | No disponible | Pixel art en SDXL y Flux | Licencia propia de Krea 2 (aplica por separado) | Hugging Face, ThalisAI/Krea-2-Pixel-Art-LoRAs |

No se dispone de datos de benchmarks para comparar el rendimiento numérico con alternativas de personaje, como los LoRA de personajes de SDXL o de modelos de difusión de gran tamaño. La comparativa se limita a tamaño, formato de salida, licencia y disponibilidad. Hay que señalar que el modelo base y su adaptador son de una categoría distinta a los modelos habituales de difusión de código abierto (Stable Diffusion, FLUX): el tamaño de 62 M hace que este modelo no sea directamente comparable en calidad fotográfica ni en resolución, sino específicamente en pixel art de 32×32.

## Limitaciones y advertencias

- Derechos de personaje: Ahri pertenece a Riot Games. El repositorio declara explícitamente que no está afiliado ni respaldado por Riot Games, y que la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, su nombre ni su imagen. Revisar las reglas aplicables antes de cualquier uso comercial.
- Licencias de terceros: las licencias de Krea 2 y del LoRA Krea 2 Pixel Art se aplican por separado a esas herramientas, aunque el autor indica que no se usó ningún adaptador de personaje de terceros en el entrenamiento.
- Riesgo de alucinación: la métrica de retención (+0,3 % de deriva) mide el efecto sobre prompts no relacionados, pero el propio autor advierte que no mide parecido del personaje; la fidelidad del personaje no está cuantificada con métricas objetivas, solo con revisión visual de hojas por semilla.
- Efecto en prompts no relacionados: con la palabra `Ahri` en el prompt pero sin atuendo, aparecen cambios como pelo oscuro más largo sin orejas ni colas; conviene comprobar los prompts propios con semillas fijas.
- Limitación de resolución y estilo: salida pixel art de 32×32; no es apto para imágenes fotorrealistas, ilustración de alta resolución ni otros estilos artísticos.
- Idioma: no hay información sobre soporte multilingüe; los prompts documentados están en inglés y `generate.py` añade un prefijo de estilo pixel art que puede no estar localizado.
- Selección de checkpoints: el checkpoint publicado se eligió a ojo sobre hojas de semillas fijas ("picked by eye"), no mediante una métrica objetiva; la pérdida mínima estaba en el paso 4.250, no en el final.
- Repositorio y adopción: 0 descargas y 0 likes en el momento de la ficha, modelo recién creado (16-12-2026) y actualizado un día antes de esta ficha; poca validación comunitaria.
- Existe una versión beta anterior (d62-1211) cuyos resultados pueden diferir; comprobar con qué versión se está trabajando.
- No se publican tiempos de inferencia ni pruebas con cuantizaciones adicionales del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-ahri-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ahri
- Embedding Atlas (prompts): https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Krea 2 Pixel Art (herramienta relacionada): https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Ficheros citados en la model card: `ahri.safetensors`, `ahri.bf16.safetensors`, `prompts.txt`, `train-config.json`, `LICENSE`, `d62-1211/train-config.json`, `images/showcase.png`, `images/base-model.png`, `images/untriggered.png`
