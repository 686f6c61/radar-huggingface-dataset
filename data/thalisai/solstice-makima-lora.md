# ThalisAI/solstice-makima-lora

## Resumen

Solstice Makima LoRA es un adaptador de tipo LoRA para generación de imágenes texto-a-imagen, desarrollado por ThalisAI, que se aplica sobre el modelo base Solstice 62M Pixel Art. Su función es especializar el modelo base en la generación de sprites de pixel art de 32×32 y retratos de busto del personaje Makima, activando el estilo mediante la palabra clave `Makima` al inicio del prompt.

El adaptador se publica en formato safetensors con dos variantes de precisión (fp32 y bf16), bajo licencia Apache 2.0, y está pensado para cargarse junto al modelo base Solstice 62M Regular (versión d62-1211) con una fuerza inicial de 1.0. El entrenamiento se realizó con 182 ejemplos sintéticos (56 de ellos retratos) y 26 ejemplos de validación, generados con Krea 2 Turbo y un adaptador de pixel art, con rank y alpha de 16 sobre capas de atención y MLP.

Es relevante ahora porque demuestra un flujo de trabajo de ajuste fino ligero y de bajo coste computacional (LoRA sobre un modelo de 62M de parámetros) para estilos artísticos muy concretos, con documentación explícita de la configuración de entrenamiento y de las limitaciones observadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base text-to-image Solstice 62M Pixel Art |
| Parametros totales | no disponible (el modelo base tiene 62M; el adaptador LoRA no declara su recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`makima.safetensors` en fp32 y `makima.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atención y MLP del modelo base Solstice 62M Pixel Art, un modelo texto-a-imagen de 62 millones de parámetros orientado a pixel art. El entrenamiento utilizó 182 ejemplos sintéticos, de los cuales 56 eran retratos, más 26 ejemplos de validación. Los renders de entrenamiento se generaron con Krea 2 Turbo junto con un adaptador de pixel art. La configuración incluye un 50 % de ejemplos de tipo "prior" (preservación del comportamiento del modelo base).

El entrenamiento se detuvo en el paso 1.250 de 2.000. La pérdida en ejemplos no activados (sin la palabra clave) cambió un +3,00 % respecto al modelo base sobre 256 sprites de validación, lo que mide deriva del modelo base, no fidelidad al personaje. La configuración completa de entrenamiento está publicada en `train-config.json`.

## Capacidades

- Generación de sprites de pixel art de 32×32 del personaje Makima mediante la palabra clave `Makima` al inicio del prompt.
- Generación de retratos de busto (head-and-shoulders) del personaje, incluyendo vistas en tres cuartos.
- Control de proporciones mediante descriptores en el prompt: `game proportions` (figura más baja y cabeza más grande) y `film proportions` (figura más alta).
- Control de encuadre y pose mediante prompt: cuerpo completo, de pie, vista frontal, vista de tres cuartos.
- Generación de variantes controlada por semilla (la model card muestra resultados con semillas 0 y 1).
- Soporte de dos precisiones de pesos: fp32 y bf16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Generación de sprites para videojuegos retro: el adaptador produce sprites de 32×32 listos para ampliar sin suavizado sobre fondo de tablero, adecuados para prototipado rápido de assets de personaje en proyectos de pixel art.
- Creación de retratos de personaje para fichas o diálogos: la variante de retrato de busto permite generar avatares coherentes con el estilo del modelo base para interfaces de juego o narrativa visual.
- Exploración de variantes de diseño de personaje: combinando semillas y descriptores de proporciones (`game proportions` frente a `film proportions`) se pueden comparar siluetas y encuadres antes de fijar un diseño definitivo.
- Prototipado de documentación o material promocional: los retratos en vista de tres cuartos sirven como base para ilustraciones de fichas de personaje en blogs o manuales.
- Evaluación de flujos LoRA de bajo coste: el adaptador y su configuración publicada (`train-config.json`) sirven como referencia para reproducir ajustes finos ligeros sobre modelos text-to-image pequeños.
- Pruebas de integración de adaptadores en pipelines de difusión: al distribuirse en safetensors fp32 y bf16, se puede integrar en flujos que cargan el modelo base Solstice 62M Regular y aplican el adaptador con fuerza 1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica de deriva: la pérdida en ejemplos no activados cambió un +3,00 % respecto al modelo base sobre 256 sprites de validación (paso 1.250 de 2.000).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parámetros, el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del modelo base (62M) sugiere que es viable en GPU de consumo, pero no se documenta.
- Opciones de despliegue: no se especifican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI u otros); el uso indicado es cargar el adaptador con el modelo base Solstice 62M Regular (d62-1211).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Makima LoRA | no disponible (base 62M) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las vistas traseras pueden renderizarse mirando hacia delante; conviene generar las direcciones de forma independiente y revisarlas antes de usarlas.
- Los detalles pequeños y accesorios pueden cambiar entre semillas.
- La métrica de deriva reportada (+3,00 % en pérdida no activada) mide deriva respecto al modelo base, no fidelidad al personaje.
- La licencia de los pesos no concede derechos sobre el personaje ni implica respaldo de sus propietarios.
- El entrenamiento se detuvo en el paso 1.250 de 2.000, por lo que el adaptador no está completamente entrenado.
- Los encabezados de columna de la galería describen peticiones, no resultados garantizados.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma más allá de la ausencia de datos de idiomas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y con un tamaño de repo de 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que las métricas no se han actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-makima-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Configuración de entrenamiento: `train-config.json` (referenciado en la model card)
- Prompts de ejemplo: `prompts.txt` (referenciado en la model card)
