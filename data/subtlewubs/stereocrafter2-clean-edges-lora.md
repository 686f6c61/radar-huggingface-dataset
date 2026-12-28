# subtlewubs/stereocrafter2-clean-edges-lora

## Resumen

StereoCrafter2 Clean Edges LoRA es un adaptador LoRA de rango 16 desarrollado por el usuario de Hugging Face subtlewubs para StereoCrafter2, el modelo de inpainting de vídeo de TencentARC que rellena los huecos generados al deformar vídeo 2D para convertirlo en estéreo 3D. El LoRA corrige un fallo concreto del modelo base: cuando StereoCrafter2 rellena un hueco junto a una persona u objeto, tiende a dibujar parte del sujeto en lugar del fondo que debería quedar detrás.

El adaptador se entrenó sobre StereoCrafter2 con el LoRA de destilación de pasos de lightx2v (Wan2.1 T2V 14B, v2, rango 128) ya fusionado a fuerza 1.0, y está pensado para usarse en 5 pasos LCM dentro de Inpainting V2 de StereoCrafter Studio. El repositorio ocupa 0,2 GB y contiene un único archivo safetensors con 240 pares de tensores float32 correspondientes a las capas de self-attention y feed-forward de los 40 bloques principales del transformer.

Su relevancia es acotada pero práctica: elimina trazos finos junto a pelo y cabezas, halos de piel que sangran al fondo, fragmentos inventados del sujeto (orejas, mejillas, bordes de chaqueta) y rellenos más brillantes que el entorno. Es un recurso comunitario no oficial, con licencia restringida a uso académico y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer 3D WanVACETransformer3DModel de StereoCrafter2 (base Wan2.1-VACE-14B) |
| Parametros totales | No disponible (adaptador de 0,2 GB en float32; el modelo base no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa clips de 33 frames a 480x272 en entrenamiento) |
| Tipos de cuantizacion | No especificados; el autor recomienda cuantizar después de fusionar el LoRA |
| Idiomas soportados | No disponible |
| Licencia | stereocrafter2-license: solo uso académico, de investigación y educativo, sin uso comercial ni de producción |
| Formato de pesos | safetensors (float32, claves `<module>.lora_A` y `<module>.lora_B`, sin alpha) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 compuesto por 240 pares de tensores float32 que cubren las capas de self-attention (q, k, v, out) y feed-forward de los 40 bloques principales del transformer `WanVACETransformer3DModel` de diffusers. Las claves siguen el patrón `<module>.lora_A` con forma `[16, in_features]` y `<module>.lora_B` con forma `[out_features, 16]`, sin término alpha: la actualización se aplica como `W += strength * (lora_B @ lora_A)`. Al no emplear los nombres de clave habituales de PEFT o ComfyUI, los cargadores LoRA estándar pueden no leer el archivo; el autor proporciona una función de fusión manual en Python.

El entrenamiento consistió en 2.000 pasos con AdamW, tasa de aprendizaje 1e-4 y una ponderación extra de la pérdida dentro de los huecos. Se usaron unos 4.000 ejemplos de 33 frames a 480x272, recortados de metraje de cine de 1184 píxeles de ancho. Los huecos se generaron en fotogramas reales, mayoritariamente junto a sujetos cercanos, de modo que el fondo verdadero era conocido. El LoRA se entrenó con el LoRA de destilación de pasos de lightx2v (Wan2.1 T2V 14B, v2, rango 128) fusionado a fuerza 1.0 y 5 pasos LCM; no se ha probado sin esa destilación. Los datos de entrenamiento no se distribuyen.

## Capacidades

- Relleno de huecos en vídeo estéreo (video inpainting) para conversión 2D a 3D, específicamente en los bordes junto a sujetos cercanos.
- Eliminación de trazos finos que delinean el hueco junto a pelo y cabezas.
- Supresión de halos de piel que se filtran desde rostros al fondo.
- Evita inventar fragmentos del sujeto (orejas extra, mejillas, bordes de chaqueta).
- Iguala el brillo del relleno al del fondo circundante.
- Funciona como adaptador sobre StereoCrafter2; no es un modelo autónomo.
- Diseñado para el flujo de Inpainting V2 de StereoCrafter Studio con 5 pasos LCM.
- No dispone de soporte de tool calling, agentes, visión ni capacidades multilingües documentadas.

## Casos de uso

- Postproducción de metraje 2D a estéreo 3D: al deformar fotogramas para generar los pares izquierdo y derecho quedan huecos en los bordes de sujetos cercanos; este LoRA rellena esos huecos con el fondo real en lugar de extender el sujeto.
- Limpieza de bordes en planos con pelo o cabezas: elimina los trazos finos que el modelo base dibuja siguiendo el contorno del hueco, un artefacto muy visible en primeros planos.
- Restauración de fondos en escenas con sujetos en movimiento: corrige los halos de piel que sangran desde rostros al fondo y los rellenos sobreexpuestos respecto al entorno.
- Investigación académica en inpainting de vídeo: permite comparar el comportamiento del modelo base con y sin el adaptador en clips controlados, con métricas de brillo del borde (5-6 niveles de error sin LoRA frente a ~1 nivel con LoRA).
- Prototipado en StereoCrafter Studio (Inpainting V2): se fusiona tras el LoRA de destilación de pasos y se ejecuta en 5 pasos LCM para iterar rápido sobre resultados.
- Evaluación de pipelines de conversión 2D-3D en laboratorio: útil para medir cuánto reduce el adaptador los artefactos de borde antes de decidir si merece la pena integrar StereoCrafter2 en un flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta una evaluación cualitativa y de brillo sobre cuatro clips reales excluidos del entrenamiento: el borde relleno quedaba 5-6 niveles (sobre 255) demasiado brillante sin el LoRA y aproximadamente 1 nivel desviado con él. Los contornos trazados desaparecieron en dos clips y una neblina de tono piel en un tercero; el cuarto fue mixto (una columna pálida desapareció, pero un borde de cabeza oscuro y desenfocado se extendió más hacia el hueco).

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB y se fusiona en los pesos del transformer; el requisito real lo marca StereoCrafter2 (basado en Wan2.1-VACE-14B).
- VRAM estimada para el modelo base fusionado: no disponible en la información proporcionada; por el tamaño del backbone (14B) no cabe en GPU de consumo en precisión completa.
- GPU recomendadas: no disponibles en la documentación del adaptador; un backbone de 14B requiere GPUs de gama profesional (A100, H100 o similares) o cuantización agresiva.
- Opciones de despliegue: el autor indica fusionar primero el LoRA de destilación de pasos, después este LoRA y cuantizar al final; el flujo de referencia es StereoCrafter Studio (Inpainting V2) con 5 pasos LCM.
- Latencia y throughput: no disponibles; el entrenamiento y la inferencia de referencia usan 33 frames a 480x272.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / frames | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StereoCrafter2 Clean Edges LoRA | LoRA r16 sobre StereoCrafter2 | No disponible (adaptador de 0,2 GB) | Clips de 33 frames a 480x272 en entrenamiento | Solo académico/investigación, sin uso comercial | Hugging Face (subtlewubs/stereocrafter2-clean-edges-lora) |
| StereoCrafter2 (base) | Modelo de inpainting de vídeo estéreo | No disponible en la información | No disponible | Solo académico/investigación, sin uso comercial | Hugging Face (TencentARC/StereoCrafter2) |
| Wan2.1-VACE-14B | Modelo base de generación/edición de vídeo | 14B | No disponible en la información | Apache 2.0 | Hugging Face (Wan-AI) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia de StereoCrafter2 limita el uso a fines académicos, de investigación y educativos, prohibiendo el uso comercial y en producción. Ver LICENSE y NOTICE.
- Es un LoRA no oficial hecho por la comunidad; no está respaldado por Tencent, el equipo de Wan ni lightx2v.
- No se ha probado sin el LoRA de destilación de pasos de lightx2v fusionado a 1.0; usarlo sin él puede degradar los resultados.
- Los nombres de clave no son los habituales de PEFT o ComfyUI, por lo que los cargadores LoRA estándar pueden fallar al leer el archivo; es necesaria una fusión manual.
- En fondos con mucho detalle y desenfocados el relleno puede verse "con brillo" (glittery).
- Puede seguir inventando detalle cuando el fondo oculto es difícil de inferir.
- En clips con fondos simples puede aportar poca mejora.
- Riesgo de alucinación de contenido en las zonas rellenadas; no hay datos sobre sesgos ni idiomas.
- En uno de los cuatro clips de evaluación el borde de una cabeza oscura y desenfocada se extendió más hacia el hueco, empeorando respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/subtlewubs/stereocrafter2-clean-edges-lora
- Modelo base StereoCrafter2: https://huggingface.co/TencentARC/StereoCrafter2
- StereoCrafter Studio: https://github.com/NowIAmBecomeDepth/StereoCrafterStudio
- Licencia (LICENSE) y NOTICE: incluidos en el repositorio del LoRA, copiados de StereoCrafter2
