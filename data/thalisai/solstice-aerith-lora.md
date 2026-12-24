# ThalisAI/solstice-aerith-lora

## Resumen

Solstice Aerith LoRA es un adaptador LoRA de text-to-image para el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de generacion de pixel art de 62 millones de parametros. Desarrollado por ThalisAI, el adaptador especializa el modelo base para generar sprites y retratos de 32x32 pixeles de Aerith Gainsborough, personaje de Final Fantasy VII, en cinco conjuntos de ropa distintos, con vistas de cuerpo completo y retratos en orientaciones frontal, tres cuartos y trasera.

El adaptador se publica como archivos safetensors en fp32 y bf16, con licencia Apache 2.0 sobre los pesos, y funciona tanto en el modo Regular como en el modo Turbo del modelo base. Su relevancia reside en que demuestra un flujo de personalizacion de bajo coste: un LoRA de rango 16 entrenado con 224 sprites sinteticos, con preservacion del 50% del prior para limitar el olvido, que se aplica sobre un modelo generativo de 62M pensado para activos de pixel art en desarrollo de videojuegos.

El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y su tamano registrado es de 0.0 GB. La model card advierte de que el personaje pertenece a Square Enix y de que la licencia del adaptador no concede derechos sobre el personaje, el nombre ni la imagen subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusion de 62M para text-to-image (arquitectura interna del modelo base no disponible) |
| Parametros totales | No disponible (rango 16 y alpha 16 sobre capas de atencion y MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | Pesos del adaptador en fp32 y bf16 (aerith.safetensors y aerith.bf16.safetensors) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base solstice-62m-pixel-art, un modelo de 62M de parametros dedicado a pixel art. El entrenamiento se realizo con 256 sprites sinteticos generados con Krea 2, de los cuales 224 se usaron para entrenar (incluidos 70 retratos) y 32 quedaron como conjunto de retencion. Se aplico una preservacion de prior del 50% para reducir el olvido de las capacidades del modelo base.

El proceso se detuvo en el paso 1.250 de 2.000 programados. La perdida de validacion evoluciono de 0,1673 a 0,1033. Sobre 256 sprites ordinarios sin el nombre del personaje en el prompt, la perdida cambio un +3,46% respecto al modelo base, metrica que la model card califica explicitamente como medida de deriva y no de semejanza con el personaje. El adaptador incluye control de proporciones mediante los modificadores "game proportions" y "film proportions", y funciona en los modos Regular y Turbo del modelo base.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles y retratos de personaje.
- Especializacion en Aerith Gainsborough con cinco conjuntos de ropa: vestido rosa largo con chaqueta roja, vestido azul claro de noche, blusa crema con falda verde oscuro y cesta, abrigo de invierno rosa palido con bufanda, y camiseta blanca con falda plisada rosa.
- Control de proporciones: "game proportions" (cabeza mas grande y cuerpo mas corto) y "film proportions" (figura mas alta), o ninguno para retratos.
- Vistas de cuerpo completo y retratos en vistas frontal, tres cuartos y trasera.
- Funciona con los modos Regular y Turbo del modelo base.
- Soporte de tool calling, function calling y razonamiento multi-paso: no aplica, es un modelo de generacion de imagen.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de personajes para videojuegos independientes: generar hojas de sprites de 32x32 de un personaje concreto en cinco atuendos y varias orientaciones para evaluar estilos de arte antes de encargar trabajo manual al pixel artist.
- Generacion de retratos y avatares para interfaz de juego: con prompts de retrato y los modificadores de proporciones se obtienen cabezas y bustos coherentes con los sprites de cuerpo completo del mismo personaje.
- Creacion de ilustraciones para merchandising y fan art: la model card muestra prompts completos para cada atuendo, lo que permite reproducir poses y vistas concretas partiendo de una semilla fija.
- Flujos de trabajo en ComfyUI: el adaptador se integra mediante el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos del estudio para generar lotes de sprites y comparar variantes en un mismo grafo.
- Investigacion sobre LoRA de pocos datos: el repositorio documenta configuracion de entrenamiento, numero de pasos, perdida de validacion y deriva sobre prompts no relacionados, lo que sirve como referencia reproducible para experimentos de personalizacion con conjuntos sinteticos pequenos.
- Evaluacion de deriva en adaptadores de personaje: los controles de la model card, con pares de semillas sin el nombre del personaje, muestran una metodologia concreta para medir cuanto afecta un adaptador a prompts ajenos al personaje.
- Generacion de assets para demos y prototipos de juego en 2D: sprites de 32x32 ligeros y listos para integrar en motores de pixel art sin trabajo de arte previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card solo reporta las metricas de entrenamiento del adaptador:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 1.250 de 2.000 |
| Perdida de validacion | 0,1673 a 0,1033 |
| Cambio de perdida en 256 sprites sin el nombre | +3,46% respecto al modelo base |
| Sprites de entrenamiento | 224 (incluidos 70 retratos) |
| Sprites de retencion | 32 |

## Requisitos de hardware

- No se dispone de datos de VRAM especificos del modelo base ni del adaptador en la informacion proporcionada.
- El modelo base tiene 62 millones de parametros, por lo que se puede inferir que es un modelo muy ligero y que el adaptador, de rango 16 sobre capas de atencion y MLP, anade una carga minima; no se publican cifras exactas de VRAM.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible, aunque por el tamano del modelo base es probable en tarjetas de gama media y baja; no se confirma con datos.
- Opciones de despliegue: script generate.py del repositorio del modelo base con las opciones --lora, --prompt, --seed y --output; nodo LoRA de Pixel Art Nodes para ComfyUI; pesos en fp32 y bf16 intercambiables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria en la informacion consultada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-aerith-lora | No disponible (LoRA rango 16 sobre base de 62M) | No aplica | Solo metricas de entrenamiento | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador se entreno con solo 1.250 pasos de los 2.000 programados, por lo que puede no haber convergido completamente.
- La model card indica que el cambio de perdida del +3,46% sobre sprites sin el nombre mide deriva y no semejanza; la fidelidad al personaje no esta cuantificada con metricas objetivas.
- Riesgo de alucinacion: como modelo generativo de imagen, puede producir detalles inconsistentes en los atuendos, proporciones o vistas, especialmente en orientaciones poco representadas del conjunto de entrenamiento.
- Todos los datos de entrenamiento son sinteticos (generados con Krea 2), lo que puede introducir sesgos y artefactos propios del generador.
- El personaje Aerith Gainsborough pertenece a Square Enix; el repositorio no esta afiliado ni respaldado por Square Enix y la licencia Apache 2.0 sobre los pesos no concede derechos sobre el personaje, el nombre ni la imagen. El uso comercial requiere revisar las normas aplicables.
- Aplican por separado las licencias de Krea 2 y del LoRA de pixel art de ThalisAI.
- No se incluyen fotogramas de juego ni imagenes de origen con derechos de autor en el repositorio.
- El repositorio registra 0 descargas y 0 likes, sin evidencia publica de validacion por terceros.
- Idioma de los prompts: los ejemplos de la model card estan en ingles y no se documentan capacidades en otros idiomas.
- El tamano del repositorio figura como 0.0 GB y los enlaces de la model card apuntan a una ruta distinta (solstice-aerith-gainsborough-lora) del ID del repositorio (solstice-aerith-lora), lo que puede indicar un renombrado o una discrepancia en la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-aerith-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=aerith
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio de referencia para el script de generacion: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
